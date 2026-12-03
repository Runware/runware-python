"""Runware async client."""

from __future__ import annotations

import asyncio
import contextlib
import time
import uuid
from collections.abc import Sequence
from typing import Any, Self, TypeVar, cast, overload

import aiohttp

from .config import create_config
from .constants import SCHEMAS_BASE_URL
from .content import ContentClient
from .errors import RunwareError, create_runware_error, parse_api_error
from .registry import Registry, RegistryData, create_registry
from .serverless import ServerlessApi
from .stream import TextStream, create_text_stream
from .transport.resend import (
    can_recover,
    can_resend,
    is_reply_lost,
    mark_may_still_run,
    mark_reply_lost,
)
from .transport.rest import RestTransport
from .transport.websocket import WebSocketTransport
from .types.sdk import LoosePayload, RunOptions, SDKConfig, StreamOptions, SubmittedTask
from .types.serverless import GetTaskOptions, InvokeOptions, ServerlessTask
from .types.task_map import (
    AccountManagementParams,
    AccountManagementResult,
    AudioInferenceModelParams,
    AudioInferenceParams,
    AudioInferenceResult,
    CaptionImageParams,
    CaptionModelParams,
    CaptionParams,
    CaptionResult,
    CaptionVideoParams,
    ControlNetPreprocessModelParams,
    ControlnetPreprocessParams,
    ControlNetPreprocessResult,
    GetResponseParams,
    GetResponseResult,
    GetTaskDetailsParams,
    GetTaskDetailsResult,
    ImageInferenceModelParams,
    ImageInferenceParams,
    ImageInferenceResult,
    ImageMaskingModelParams,
    ImageMaskingResult,
    ImageUploadParams,
    ImageUploadResult,
    MaskingParams,
    MediaStorageParams,
    MediaStorageResult,
    ModelSearchParams,
    ModelSearchResult,
    ModelUploadParams,
    ModelUploadResult,
    PromptEnhanceModelParams,
    PromptEnhanceParams,
    PromptEnhanceResult,
    RemoveBackgroundImageParams,
    RemoveBackgroundModelParams,
    RemoveBackgroundParams,
    RemoveBackgroundResult,
    RemoveBackgroundVideoParams,
    RoutedAudioInferenceParams,
    RoutedCaptionParams,
    RoutedControlNetPreprocessParams,
    RoutedImageInferenceParams,
    RoutedImageMaskingParams,
    RoutedPromptEnhanceParams,
    RoutedRemoveBackgroundParams,
    RoutedTextInferenceParams,
    RoutedThreeDInferenceParams,
    RoutedUpscaleParams,
    RoutedVectorizeParams,
    RoutedVideoInferenceParams,
    TextInferenceModelParams,
    TextInferenceParams,
    TextInferenceResult,
    ThreeDInferenceModelParams,
    ThreeDInferenceParams,
    ThreeDInferenceResult,
    ToolsModelParams,
    ToolsResult,
    TrainingModelParams,
    TrainingParams,
    TrainingResult,
    UpscaleImageParams,
    UpscaleModelParams,
    UpscaleParams,
    UpscaleResult,
    UpscaleVideoParams,
    VectorizeModelParams,
    VectorizeParams,
    VectorizeResult,
    VideoInferenceModelParams,
    VideoInferenceParams,
    VideoInferenceResult,
)
from .types.task_map import (
    architecture_task_types as _bundled_arch_task_types,
)
from .types.task_map import (
    modality_task_types as _bundled_modality_task_types,
)
from .types.task_map import (
    models as _bundled_models,
)
from .types.task_map import (
    operation_task_types as _bundled_operation_task_types,
)
from .types.transport import RequestOptions, WireFrame
from .validate import validate_tasks

_ACK_TIMEOUT_SECONDS = 30.0
# `getTaskDetails` answers `taskNotFound` until the task's first event reaches
# the store it reads, about 5 s, since the server writes its events in
# 5 s batches. Much longer than that, the task most likely never arrived.
_RECOVERY_NOT_FOUND_SECONDS = 30.0
# getResponse answers a taskUUID it has no record of with a row of its own
# type, processing, for as long as it is asked. A task it knows shows its own
# type within a second of its ACK, so one unknown for this long is not coming.
_UNKNOWN_TASK_SECONDS = 30.0

class Runware:
    """Async Runware client. Use as a context manager or call `close()` manually."""

    def __init__(self, *, api_key: str | None = None, **config_overrides: object) -> None:
        self._config: SDKConfig = create_config(api_key=api_key, **config_overrides)
        injected_session = (
            self._config.dependencies.session if self._config.dependencies else None
        )
        self._registry: Registry = create_registry(
            url=f"{SCHEMAS_BASE_URL}/registry.json",
            log=self._config.log,
            fallback=_build_registry_fallback(),
            session=injected_session,
        )
        # Reused for both validate `/resolve` calls and SSE streaming. Pull from
        # injected dependencies if available; otherwise create lazily.
        self._validation_session: aiohttp.ClientSession | None = injected_session
        self._owns_validation_session: bool = injected_session is None

        self._rest_transport: RestTransport | None = None
        self._ws_transport: WebSocketTransport | None = None
        if self._config.transport == "websocket":
            self._ws_transport = WebSocketTransport(self._config)
        else:
            self._rest_transport = RestTransport(self._config)

        # Tracks in-flight TextStream pumps so close() can abort them cleanly
        # instead of having them surface opaque ClientConnectorError when the
        # session is yanked from underneath. Lazily created when needed so the
        # event is bound to the current event loop.
        self._active_streams: set[TextStream] = set()
        self._closed: bool = False

        # Public read-only metadata about Runware's curated model catalog
        # (listings, single model details, examples, pricing, capabilities,
        # creators). Hits the content service, separate from the inference API.
        self.content: ContentClient = ContentClient(self._ensure_validation_session)

        # Calling your own serverless apps. A different origin from the
        # inference API, sharing this client's session and retry settings.
        self._serverless: ServerlessApi = ServerlessApi(
            self._ensure_validation_session, self._config,
        )

    async def __aenter__(self) -> Self:
        await self.connect()
        return self

    async def __aexit__(self, *exc_info: object) -> None:
        await self.close()

    async def close(self) -> None:
        # No early return when already closed: a call after disconnect() reopens
        # a transport, and every step below is safe to repeat.
        self._closed = True
        # Abort any in-flight streams first so they raise a clean `aborted`
        # error instead of an opaque ClientConnectorError when the validation
        # session closes underneath them.
        for stream in list(self._active_streams):
            stream._signal_shutdown()  # pyright: ignore[reportPrivateUsage]
        if self._rest_transport is not None:
            await self._rest_transport.close()
        if self._ws_transport is not None:
            await self._ws_transport.disconnect()
        if (
            self._owns_validation_session
            and self._validation_session is not None
        ):
            await self._validation_session.close()
            self._validation_session = None
        await self._registry.close()

    async def connect(self) -> None:
        """Open the underlying transport. No-op on REST."""
        if self._rest_transport is not None:
            await self._rest_transport.__aenter__()
        if self._ws_transport is not None:
            await self._ws_transport.connect()

    async def disconnect(self) -> None:
        """Close the underlying transport."""
        await self.close()

    @property
    def is_connected(self) -> bool:
        if self._ws_transport is not None:
            return self._ws_transport.is_connected
        return True

    async def refresh_registry(self) -> None:
        await self._registry.refresh()

    # ----------------------------------------------------------- run / stream

    # ---- Overloads narrow the return type when params is annotated with one
    # of the generated TypedDicts: a model's, an architecture's, a modality's
    # or an operation's.

    # A dict literal stays loose, as the docs write it: a narrowed result
    # would make `results[0]["imageURL"]` a type error, since the key is not
    # required. A TypedDict never matches `dict[str, Any]`, so annotated
    # params go on to the overloads below.
    @overload
    async def run(
        self,
        params: dict[str, Any],  # pyright: ignore[reportExplicitAny]
        options: RunOptions | None = None,
    ) -> list[dict[str, Any]]: ...  # pyright: ignore[reportExplicitAny]

    # Modalities (5)
    @overload
    async def run(
        self,
        params: ImageInferenceParams | RoutedImageInferenceParams | ImageInferenceModelParams,
        options: RunOptions | None = None,
    ) -> list[ImageInferenceResult]: ...
    @overload
    async def run(
        self,
        params: VideoInferenceParams | RoutedVideoInferenceParams | VideoInferenceModelParams,
        options: RunOptions | None = None,
    ) -> list[VideoInferenceResult]: ...
    @overload
    async def run(
        self,
        params: AudioInferenceParams | RoutedAudioInferenceParams | AudioInferenceModelParams,
        options: RunOptions | None = None,
    ) -> list[AudioInferenceResult]: ...
    @overload
    async def run(
        self,
        params: TextInferenceParams | RoutedTextInferenceParams | TextInferenceModelParams,
        options: RunOptions | None = None,
    ) -> list[TextInferenceResult]: ...
    @overload
    async def run(
        self,
        params: ThreeDInferenceParams | RoutedThreeDInferenceParams | ThreeDInferenceModelParams,
        options: RunOptions | None = None,
    ) -> list[ThreeDInferenceResult]: ...

    # Operations — slug variants collapse to one canonical Result per taskType.
    @overload
    async def run(
        self,
        params: (
            CaptionParams
            | CaptionImageParams
            | CaptionVideoParams
            | RoutedCaptionParams
            | CaptionModelParams
        ),
        options: RunOptions | None = None,
    ) -> list[CaptionResult]: ...
    @overload
    async def run(
        self,
        params: (
            UpscaleParams
            | UpscaleImageParams
            | UpscaleVideoParams
            | RoutedUpscaleParams
            | UpscaleModelParams
        ),
        options: RunOptions | None = None,
    ) -> list[UpscaleResult]: ...
    @overload
    async def run(
        self,
        params: (
            RemoveBackgroundParams
            | RemoveBackgroundImageParams
            | RemoveBackgroundVideoParams
            | RoutedRemoveBackgroundParams
            | RemoveBackgroundModelParams
        ),
        options: RunOptions | None = None,
    ) -> list[RemoveBackgroundResult]: ...
    @overload
    async def run(
        self,
        params: MaskingParams | RoutedImageMaskingParams | ImageMaskingModelParams,
        options: RunOptions | None = None,
    ) -> list[ImageMaskingResult]: ...
    @overload
    async def run(
        self,
        params: ControlnetPreprocessParams | RoutedControlNetPreprocessParams | ControlNetPreprocessModelParams,
        options: RunOptions | None = None,
    ) -> list[ControlNetPreprocessResult]: ...
    @overload
    async def run(
        self,
        params: PromptEnhanceParams | RoutedPromptEnhanceParams | PromptEnhanceModelParams,
        options: RunOptions | None = None,
    ) -> list[PromptEnhanceResult]: ...
    @overload
    async def run(
        self,
        params: VectorizeParams | RoutedVectorizeParams | VectorizeModelParams,
        options: RunOptions | None = None,
    ) -> list[VectorizeResult]: ...
    @overload
    async def run(
        self, params: TrainingParams | TrainingModelParams, options: RunOptions | None = None,
    ) -> list[TrainingResult]: ...
    @overload
    async def run(
        self, params: ToolsModelParams, options: RunOptions | None = None,
    ) -> list[ToolsResult]: ...

    async def run(  # pyright: ignore[reportInconsistentOverload]
        self,
        params: dict[str, Any],  # pyright: ignore[reportExplicitAny]
        options: RunOptions | None = None,
    ) -> list[dict[str, Any]]:  # pyright: ignore[reportExplicitAny]
        """Run an inference task."""
        # Default to 'async' on both transports, matching the TS SDK. Users
        # can opt into 'sync' explicitly for wire-level single-roundtrip delivery
        # (server holds the response open instead of ACK + polling).
        delivery_method = cast(str, params.get("deliveryMethod") or "async")
        wire_task, expected_count = await self._wire_task(params, delivery_method)
        task_type = cast(str, wire_task["taskType"])
        task_uuid = cast(str, wire_task["taskUUID"])

        await self._maybe_validate([wire_task], options)

        deadline = time.monotonic() + (
            (options.timeout if options else None) or self._config.timeout
        ) / 1000.0
        try:
            if self._ws_transport is not None:
                return await self._run_over_ws(
                    wire_task=wire_task,
                    expected_count=expected_count,
                    delivery_method=delivery_method,
                    options=options,
                )

            if self._rest_transport is None:
                raise RuntimeError("REST transport unavailable on a REST-selected code path")
            return await self._run_over_rest(
                wire_task=wire_task,
                task_type=task_type,
                task_uuid=task_uuid,
                expected_count=expected_count,
                delivery_method=delivery_method,
                options=options,
            )
        except RunwareError as error:
            error.task_uuid = task_uuid
            if not is_reply_lost(error) or not can_recover(wire_task):
                raise
            return await self._recover_sync_task(wire_task, error, deadline, options)

    async def _wire_task(
        self,
        params: dict[str, Any],  # pyright: ignore[reportExplicitAny]
        delivery_method: str,
    ) -> tuple[LoosePayload, int]:
        """The task as sent, and how many results it asks for."""
        params = await self._normalize_model_param(params)
        task_type = await self._resolve_task_type(params)
        try:
            expected_count = max(int(params.get("numberResults") or 1), 1)
        except (ValueError, TypeError):
            expected_count = 1
        # Pass-through of user-supplied params: values are inherently Any
        # because the request shape is per-taskType. Server-side schemas
        # and the optional `validate=True` path do the actual checking.
        wire_task: LoosePayload = {
            k: v
            for k, v in params.items()  # pyright: ignore[reportAny]
            if k not in ("taskType", "taskUUID")
        }
        wire_task["taskType"] = task_type
        wire_task["taskUUID"] = str(params.get("taskUUID") or uuid.uuid4())
        wire_task["deliveryMethod"] = delivery_method
        return wire_task, expected_count

    @overload
    async def submit(
        self,
        params: dict[str, Any],  # pyright: ignore[reportExplicitAny]
        options: RunOptions | None = None,
    ) -> SubmittedTask[dict[str, Any]]: ...  # pyright: ignore[reportExplicitAny]

    # Modalities (5)
    @overload
    async def submit(
        self,
        params: ImageInferenceParams | RoutedImageInferenceParams | ImageInferenceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[ImageInferenceResult]: ...
    @overload
    async def submit(
        self,
        params: VideoInferenceParams | RoutedVideoInferenceParams | VideoInferenceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[VideoInferenceResult]: ...
    @overload
    async def submit(
        self,
        params: AudioInferenceParams | RoutedAudioInferenceParams | AudioInferenceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[AudioInferenceResult]: ...
    @overload
    async def submit(
        self,
        params: TextInferenceParams | RoutedTextInferenceParams | TextInferenceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[TextInferenceResult]: ...
    @overload
    async def submit(
        self,
        params: ThreeDInferenceParams | RoutedThreeDInferenceParams | ThreeDInferenceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[ThreeDInferenceResult]: ...

    # Operations — slug variants collapse to one canonical Result per taskType.
    @overload
    async def submit(
        self,
        params: (
            CaptionParams
            | CaptionImageParams
            | CaptionVideoParams
            | RoutedCaptionParams
            | CaptionModelParams
        ),
        options: RunOptions | None = None,
    ) -> SubmittedTask[CaptionResult]: ...
    @overload
    async def submit(
        self,
        params: (
            UpscaleParams
            | UpscaleImageParams
            | UpscaleVideoParams
            | RoutedUpscaleParams
            | UpscaleModelParams
        ),
        options: RunOptions | None = None,
    ) -> SubmittedTask[UpscaleResult]: ...
    @overload
    async def submit(
        self,
        params: (
            RemoveBackgroundParams
            | RemoveBackgroundImageParams
            | RemoveBackgroundVideoParams
            | RoutedRemoveBackgroundParams
            | RemoveBackgroundModelParams
        ),
        options: RunOptions | None = None,
    ) -> SubmittedTask[RemoveBackgroundResult]: ...
    @overload
    async def submit(
        self,
        params: MaskingParams | RoutedImageMaskingParams | ImageMaskingModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[ImageMaskingResult]: ...
    @overload
    async def submit(
        self,
        params: ControlnetPreprocessParams | RoutedControlNetPreprocessParams | ControlNetPreprocessModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[ControlNetPreprocessResult]: ...
    @overload
    async def submit(
        self,
        params: PromptEnhanceParams | RoutedPromptEnhanceParams | PromptEnhanceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[PromptEnhanceResult]: ...
    @overload
    async def submit(
        self,
        params: VectorizeParams | RoutedVectorizeParams | VectorizeModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[VectorizeResult]: ...
    @overload
    async def submit(
        self, params: TrainingParams | TrainingModelParams, options: RunOptions | None = None,
    ) -> SubmittedTask[TrainingResult]: ...
    @overload
    async def submit(
        self, params: ToolsModelParams, options: RunOptions | None = None,
    ) -> SubmittedTask[ToolsResult]: ...

    async def submit(  # pyright: ignore[reportInconsistentOverload]
        self,
        params: dict[str, Any],  # pyright: ignore[reportExplicitAny]
        options: RunOptions | None = None,
    ) -> SubmittedTask[dict[str, Any]]:  # pyright: ignore[reportExplicitAny]
        """
        Send an inference task and return once the API has accepted it,
        without waiting for its results. Pass what it returns to ``result()``.
        The task runs, and is billed, whether or not anything waits for it.

            task = await client.submit({"model": "...", "positivePrompt": "..."})
            videos = await client.result(task)
        """
        if params.get("deliveryMethod") not in (None, "async"):
            raise create_runware_error(
                "unsupportedDeliveryMethod",
                "submit() sends an async task. Leave deliveryMethod unset, or use run() for sync delivery.",
            )
        wire_task, expected_count = await self._wire_task(params, "async")
        await self._maybe_validate([wire_task], options)
        task_uuid = cast(str, wire_task["taskUUID"])
        try:
            if self._ws_transport is not None:
                _ = await self._ws_submit(
                    wire_task=wire_task,
                    task_uuid=task_uuid,
                    poll_timeout_seconds=self._poll_timeout_seconds(options),
                    options=options,
                )
            else:
                _ = await self._rest_send(wire_task, options)
        except RunwareError as error:
            error.task_uuid = task_uuid
            raise
        return SubmittedTask(
            task_uuid=task_uuid,
            task_type=cast(str, wire_task["taskType"]),
            number_results=expected_count,
        )

    @overload
    async def result(
        self, task: SubmittedTask[_R], options: RunOptions | None = None,
    ) -> list[_R]: ...
    @overload
    async def result(
        self, task: str, options: RunOptions | None = None,
    ) -> list[dict[str, Any]]: ...  # pyright: ignore[reportExplicitAny]

    async def result(
        self,
        task: SubmittedTask[Any] | str,  # pyright: ignore[reportExplicitAny]
        options: RunOptions | None = None,
    ) -> list[Any]:  # pyright: ignore[reportExplicitAny]
        """
        Wait for every result of a submitted task, as ``run()`` does. Takes what
        ``submit()`` returned, or the taskUUID of a task submitted elsewhere. A
        ``cancel_event`` or ``timeout`` stops the wait, not the task, so a later
        call can wait for it again.
        """
        if isinstance(task, str):
            # A bare taskUUID has no taskType, and its errors link to the polling docs.
            wire_task: LoosePayload = {"taskType": "getResponse", "taskUUID": task}
            expected_count = 1
        else:
            wire_task = {"taskType": task.task_type, "taskUUID": task.task_uuid}
            expected_count = max(task.number_results, 1)
        try:
            if self._ws_transport is not None:
                return await self._ws_poll(
                    wire_task=wire_task,
                    expected_count=expected_count,
                    initial_items=[],
                    poll_timeout_seconds=self._poll_timeout_seconds(options),
                    options=options,
                    fail_unknown=True,
                )
            return await self._poll_rest(
                task_type=cast(str, wire_task["taskType"]),
                task_uuid=cast(str, wire_task["taskUUID"]),
                expected_count=expected_count,
                initial_response=None,
                options=options,
                fail_unknown=True,
            )
        except RunwareError as error:
            # An abort stops the wait, not the task, so the error names the task to wait for again.
            error.task_uuid = cast(str, wire_task["taskUUID"])
            raise

    def _poll_timeout_seconds(self, options: RunOptions | None) -> float:
        return ((options.timeout if options else None) or self._config.poll_timeout) / 1000.0

    async def stream(
        self,
        params: LoosePayload,
        options: StreamOptions | None = None,
    ) -> TextStream:
        """Stream LLM text via SSE. Forces the REST/SSE path regardless of transport."""
        if isinstance(params.get("numberResults"), int) and params["numberResults"] > 1:
            raise create_runware_error(
                "notImplemented",
                (
                    "stream() with numberResults > 1 is not supported "
                    "(the backend doesn't emit resultIndex on stream chunks)."
                ),
            )
        params = await self._normalize_model_param(params)
        task_type = await self._resolve_task_type(params)
        # User-supplied passthrough: values are Any by the same per-taskType reasoning.
        wire_task: LoosePayload = {
            k: v
            for k, v in params.items()  # pyright: ignore[reportAny]
            if k not in ("taskType",)
        }
        wire_task["taskType"] = task_type
        wire_task["deliveryMethod"] = "stream"
        wire_task.setdefault("taskUUID", str(uuid.uuid4()))

        await self._maybe_validate([wire_task], options)

        timeout_seconds: float | None = None
        if options is not None and options.timeout is not None:
            timeout_seconds = options.timeout / 1000.0

        session = await self._ensure_validation_session()
        stream = await create_text_stream(
            config=self._config,
            session=session,
            params=wire_task,
            cancel_event=options.cancel_event if options else None,
            timeout_seconds=timeout_seconds,
        )
        # Track for shutdown. Stream removes itself when its pump completes.
        self._active_streams.add(stream)
        stream._set_on_finish(  # pyright: ignore[reportPrivateUsage]
            lambda: self._active_streams.discard(stream)
        )
        return stream

    # ----------------------------------------------------------- utility methods

    async def model_search(
        self, params: ModelSearchParams, options: RunOptions | None = None,
    ) -> list[ModelSearchResult]:
        return cast(
            list[ModelSearchResult],
            await self._utility("modelSearch", dict(params), options),
        )

    async def model_upload(
        self, params: ModelUploadParams, options: RunOptions | None = None,
    ) -> list[ModelUploadResult]:
        return cast(
            list[ModelUploadResult],
            await self._utility("modelUpload", dict(params), options),
        )

    async def image_upload(
        self, params: ImageUploadParams, options: RunOptions | None = None,
    ) -> list[ImageUploadResult]:
        """Deprecated: use :meth:`media_storage`, which handles any media type and supports deletion."""
        return cast(
            list[ImageUploadResult],
            await self._utility("imageUpload", dict(params), options),
        )

    async def media_storage(
        self, params: MediaStorageParams, options: RunOptions | None = None,
    ) -> list[MediaStorageResult]:
        return cast(
            list[MediaStorageResult],
            await self._utility("mediaStorage", dict(params), options),
        )

    async def account_management(
        self,
        params: AccountManagementParams,
        options: RunOptions | None = None,
    ) -> list[AccountManagementResult]:
        return cast(
            list[AccountManagementResult],
            await self._utility("accountManagement", dict(params), options),
        )

    async def get_response(
        self, params: GetResponseParams, options: RunOptions | None = None,
    ) -> list[GetResponseResult]:
        """
        Read the state of an async task once: one row per result, each with its
        ``status``. ``result()`` waits until they are all done.
        """
        return cast(
            list[GetResponseResult],
            await self._utility("getResponse", dict(params), options),
        )

    async def get_task_details(
        self, params: GetTaskDetailsParams, options: RunOptions | None = None,
    ) -> list[GetTaskDetailsResult]:
        return cast(
            list[GetTaskDetailsResult],
            await self._utility("getTaskDetails", dict(params), options),
        )

    # ------------------------------------------------------------- serverless

    async def invoke(
        self,
        app_id: str,
        endpoint_path: str,
        payload: dict[str, Any] | None = None,  # pyright: ignore[reportExplicitAny]
        *,
        task_id: str | None = None,
        environment: str | None = None,
        options: InvokeOptions | None = None,
    ) -> ServerlessTask:
        """
        Call an endpoint on one of your serverless apps and return the
        finished task.

            task = await client.invoke("my-app", "generate", {"prompt": "a cat"})
            print(task["output"])

        ``delivery_method`` decides how the wait happens, not whether you get
        a result: ``async`` (the default) takes an acknowledgement and polls,
        ``sync`` holds one request open and is the fast path for work that
        finishes in seconds. ``wait=False`` returns the accepted task instead,
        for a job you mean to pick up later with ``get_task``.

        Every invocation carries a task id, generated unless you pass one.
        Sending the same id again returns the task it already names instead of
        starting a second, so a call whose response was lost is safe to repeat.

        ``environment`` selects which copy of the app to call, falling back to
        ``config.serverless_environment`` and then to ``production``. Waiting
        polls the task in that same environment.

        Raises a ``RunwareError`` when the task fails to start. A task that
        runs and fails comes back with ``status`` ``failed`` and its ``error``
        set, because that is an outcome rather than a broken call.
        """
        return await self._serverless.invoke(
            app_id,
            endpoint_path,
            payload,
            task_id=task_id,
            environment=environment,
            options=options,
        )

    async def get_task(
        self,
        app_id: str,
        task_id: str,
        options: GetTaskOptions | None = None,
        *,
        environment: str | None = None,
    ) -> ServerlessTask:
        """
        Read one serverless task by id.

        ``invoke`` already waits for you, so reach for this when you want to
        poll yourself: after ``invoke`` with ``wait=False``, or from a
        different process than the one that submitted the task.

        Pass the ``environment`` the task was invoked in. It falls back to
        ``config.serverless_environment`` and then to ``production``.
        """
        return await self._serverless.get_task(
            app_id, task_id, options, environment=environment,
        )

    # ----------------------------------------------------------- internal

    async def _utility(
        self,
        task_type: str,
        params: LoosePayload,
        options: RunOptions | None = None,
    ) -> list[LoosePayload]:
        # User-supplied passthrough: values are Any by the same per-taskType reasoning.
        wire_task: LoosePayload = {
            k: v
            for k, v in params.items()  # pyright: ignore[reportAny]
            if k not in ("taskType", "taskUUID")
        }
        wire_task["taskType"] = task_type
        wire_task["taskUUID"] = str(params.get("taskUUID") or uuid.uuid4())

        if self._ws_transport is not None:
            timeout_seconds = (
                (options.timeout if options else None) or self._config.timeout
            ) / 1000.0
            # Utility responses don't carry inference-result markers
            # (imageURL/videoURL/etc.), so the inference-style terminal check
            # never fires. Treat the first data frame as the full result.
            return await self._ws_send_and_collect(
                wire_task=wire_task,
                task_uuid=wire_task["taskUUID"],
                expected_count=1,
                timeout_seconds=timeout_seconds,
                options=options,
                any_item_is_terminal=True,
            )

        if self._rest_transport is None:
            raise RuntimeError("REST transport unavailable on a REST-selected code path")
        request_options = RequestOptions(
            timeout=options.timeout if options else None,
            cancel_event=options.cancel_event if options else None,
        )
        response = await self._rest_transport.send_request(wire_task, request_options)
        return _extract_items(response)

    async def _resolve_task_type(self, params: LoosePayload) -> str:
        explicit = params.get("taskType")
        if isinstance(explicit, str) and explicit:
            return explicit
        model = params.get("model")
        if isinstance(model, str):
            resolved = await self._registry.get_model_task_type(model)
            if resolved:
                return resolved
        raise create_runware_error(
            "unknownModel",
            (
                f"Unknown model {params.get('model')!r}. Pass `taskType=...` explicitly "
                "or call refresh_registry() if this is a recently launched model."
            ),
            parameter="taskType",
        )

    async def _normalize_model_param(self, params: LoosePayload) -> LoosePayload:
        """
        If the user passed a curated-model slug (e.g. ``flux-1-dev``) instead
        of an AIR (e.g. ``runware:101@1``), swap it for the canonical AIR
        before sending — the server only knows the AIR form. Non-curated
        models, fine-tune AIRs, and unknown identifiers pass through.
        """
        model = params.get("model")
        if not isinstance(model, str):
            return params
        # AIR-shaped? Skip the registry lookup. This is the hot path.
        if ":" in model and "@" in model:
            return params
        air = await self._registry.resolve_model_air(model)
        if not air or air == model:
            return params
        return {**params, "model": air}

    async def _maybe_validate(
        self,
        tasks: list[LoosePayload],
        options: RunOptions | StreamOptions | None,
    ) -> None:
        per_call = options.validate if options is not None else None
        enabled = per_call if per_call is not None else self._config.validate
        if not enabled:
            return
        session = await self._ensure_validation_session()
        await validate_tasks(tasks, log=self._config.log, session=session)

    async def _ensure_validation_session(self) -> aiohttp.ClientSession:
        if self._validation_session is None or self._validation_session.closed:
            self._validation_session = aiohttp.ClientSession()
            self._owns_validation_session = True
        return self._validation_session

    # ----------------------------------------------------------- lost replies

    async def _recover_sync_task(
        self,
        wire_task: LoosePayload,
        lost: RunwareError,
        deadline: float,
        options: RunOptions | None,
    ) -> list[LoosePayload]:
        """
        Read the result of a sync task whose reply was lost with
        `getTaskDetails`, until the call's deadline. It waits while the task is
        unknown for a short while, or recorded with no response yet. Any other
        answer that is not the task's outcome gives up with the original error,
        which says how to read it.
        """
        task_uuid = cast(str, wire_task["taskUUID"])
        cancel_event = options.cancel_event if options else None
        not_found_until = time.monotonic() + _RECOVERY_NOT_FOUND_SECONDS
        self._config.log.request(f"Reply to {task_uuid} lost, reading its result with getTaskDetails")

        delay = 1.0
        while True:
            await self._wait_before_read(task_uuid, min(delay, deadline - time.monotonic()), cancel_event)
            if self._closed or time.monotonic() >= deadline:
                raise lost
            delay = min(delay * 1.5, 10.0)

            try:
                # Bounds the read, retries included, by the call's deadline.
                async with asyncio.timeout(deadline - time.monotonic()):
                    details = await self._read_task_details(
                        task_uuid, deadline - time.monotonic(), cancel_event,
                    )
            except TimeoutError as error:
                raise lost from error
            except RunwareError as error:
                if error.code == "aborted":
                    raise
                if error.code == "notFound" and time.monotonic() < not_found_until:
                    continue
                raise lost from error

            response = details.get("response") if details else None
            if not isinstance(response, dict):
                continue
            response = cast(LoosePayload, response)
            errors = response.get("errors")
            if isinstance(errors, list) and errors:
                failure = parse_api_error(
                    {"errors": cast(list[object], errors)},
                    task_type=cast(str | None, wire_task.get("taskType")),
                    model=cast(str | None, wire_task.get("model")),
                )
                if not failure.task_uuid:
                    failure.task_uuid = task_uuid
                raise failure
            data = response.get("data")
            if isinstance(data, list) and data:
                results = cast(list[LoosePayload], data)
                _AsyncCollector(len(results), options).ingest(results)
                return results

    async def _wait_before_read(
        self,
        task_uuid: str,
        seconds: float,
        cancel_event: asyncio.Event | None,
    ) -> None:
        """
        Wait before the next read. Over WebSocket it also wakes when the
        transport fails the task's subscribers, as disconnect() does, so the
        call settles then instead of after the wait.
        """
        if self._ws_transport is None:
            await _interruptible_sleep(seconds, cancel_event)
            return
        woken = asyncio.Event()

        def wake(_frame: WireFrame) -> None:
            woken.set()

        self._ws_transport.subscribe_to_task(task_uuid, wake)
        sleeping = asyncio.create_task(_interruptible_sleep(seconds, cancel_event))
        waking = asyncio.create_task(woken.wait())
        try:
            done, _pending = await asyncio.wait({sleeping, waking}, return_when=asyncio.FIRST_COMPLETED)
            if sleeping in done:
                sleeping.result()
        finally:
            _ = sleeping.cancel()
            _ = waking.cancel()
            self._ws_transport.unsubscribe_from_task(task_uuid, wake)

    async def _read_task_details(
        self,
        task_uuid: str,
        timeout_seconds: float,
        cancel_event: asyncio.Event | None,
    ) -> LoosePayload | None:
        task: LoosePayload = {"taskType": "getTaskDetails", "taskUUID": task_uuid}
        if self._ws_transport is not None:
            # Never reconnect for a read: after disconnect() it fails instead.
            items = await self._ws_send_and_collect(
                wire_task=task,
                task_uuid=task_uuid,
                expected_count=1,
                timeout_seconds=timeout_seconds,
                options=RunOptions(cancel_event=cancel_event),
                any_item_is_terminal=True,
                connect=False,
            )
        else:
            if self._rest_transport is None:
                raise RuntimeError("REST transport unavailable on a REST-selected code path")
            # An answer with errors arrives as a 4xx, which the transport raises.
            response = await self._rest_transport.send_request(
                task,
                RequestOptions(timeout=max(round(timeout_seconds * 1000), 1), cancel_event=cancel_event),
            )
            items = _extract_items(response)
        return items[0] if items else None

    # ----------------------------------------------------------- REST path

    async def _run_over_rest(
        self,
        *,
        wire_task: LoosePayload,
        task_type: str,
        task_uuid: str,
        expected_count: int,
        delivery_method: str,
        options: RunOptions | None,
    ) -> list[LoosePayload]:
        if self._rest_transport is None:
            raise RuntimeError("REST transport unavailable on a REST-selected code path")
        response = await self._rest_send(wire_task, options)

        if delivery_method == "sync":
            items = _extract_items(response)
            if any(
                item.get("taskUUID") == task_uuid and item.get("status") == "processing"
                for item in items
            ):
                self._config.log.request(
                    f"Sync task {task_uuid} still processing after the server wait"
                )
                return await self._poll_rest(
                    task_type=task_type,
                    task_uuid=task_uuid,
                    expected_count=expected_count,
                    initial_response=None,
                    options=options,
                    fail_unknown=False,
                )
            # Use the collector so per-item errors fire callbacks and raise,
            # matching the async-polling and WS paths.
            collector = _AsyncCollector(
                expected_count, options, any_item_is_terminal=False,
            )
            collector.ingest(items)
            _maybe_raise_item_errors(
                collector, task_type=task_type, task_uuid=task_uuid,
            )
            return items

        return await self._poll_rest(
            task_type=task_type,
            task_uuid=task_uuid,
            expected_count=expected_count,
            initial_response=response,
            options=options,
            fail_unknown=False,
        )

    async def _rest_send(self, wire_task: LoosePayload, options: RunOptions | None) -> WireFrame:
        if self._rest_transport is None:
            raise RuntimeError("REST transport unavailable on a REST-selected code path")
        request_options = RequestOptions(
            timeout=options.timeout if options else None,
            cancel_event=options.cancel_event if options else None,
        )
        return await self._rest_transport.send_request(wire_task, request_options)

    async def _poll_rest(
        self,
        *,
        task_type: str,
        task_uuid: str,
        expected_count: int,
        initial_response: WireFrame | None,
        options: RunOptions | None,
        fail_unknown: bool,
    ) -> list[LoosePayload]:
        if self._rest_transport is None:
            raise RuntimeError("REST transport unavailable on a REST-selected code path")
        cancel_event = options.cancel_event if options else None
        clock = _UnknownTaskClock(task_uuid, fail_unknown=fail_unknown)
        poll_timeout_seconds = (
            (options.timeout if options else None) or self._config.poll_timeout
        ) / 1000.0

        collector = _AsyncCollector(expected_count, options)
        if initial_response is not None:
            collector.ingest(_extract_items(initial_response), state=True)
            _maybe_raise_item_errors(collector, task_type=task_type, task_uuid=task_uuid)
            if collector.done():
                return collector.sorted_results()

        start = time.monotonic()
        delay = 1.0
        poll_number = 0

        while not collector.done():
            if cancel_event is not None and cancel_event.is_set():
                raise create_runware_error("aborted", "Request aborted during polling")
            elapsed = time.monotonic() - start
            if elapsed >= poll_timeout_seconds:
                raise mark_may_still_run(
                    create_runware_error(
                        "timeout",
                        (
                            f"Polling for task {task_uuid} (taskType={task_type}) "
                            f"timed out after {elapsed:.0f}s"
                        ),
                    ),
                    [{"taskType": task_type, "taskUUID": task_uuid}],
                    "getResponse",
                )

            await _interruptible_sleep(delay, cancel_event)

            poll_payload: LoosePayload = {
                "taskType": "getResponse",
                "taskUUID": task_uuid,
            }
            # Cap each inner POST at whichever is smaller: the remaining poll
            # budget or the transport's per-call timeout. Without this, a hung
            # `getResponse` can sit on the 20-min transport default and outrun
            # the outer poll_timeout we're trying to enforce here.
            remaining_ms = int(
                max(poll_timeout_seconds - (time.monotonic() - start), 0) * 1000,
            )
            inner_timeout = min(remaining_ms, self._config.timeout) or None
            try:
                poll_response = await self._rest_transport.send_request(
                    poll_payload,
                    RequestOptions(
                        timeout=inner_timeout, cancel_event=cancel_event, on_retry=clock.restart,
                    ),
                )
            except RunwareError as error:
                # The poll failed, not the task, which may be running.
                if error.code != "aborted":
                    _ = mark_may_still_run(
                        error, [{"taskType": task_type, "taskUUID": task_uuid}], "getResponse",
                    )
                raise
            rows = _extract_rows(poll_response)
            collector.ingest(rows, state=True)
            _maybe_raise_item_errors(
                collector, task_type=task_type, task_uuid=task_uuid
            )
            if not collector.done():
                clock.check(rows)
            poll_number += 1
            delay = _next_poll_delay(poll_number, delay)

        return collector.sorted_results()

    # ----------------------------------------------------------- WebSocket path

    async def _run_over_ws(
        self,
        *,
        wire_task: LoosePayload,
        expected_count: int,
        delivery_method: str,
        options: RunOptions | None,
    ) -> list[LoosePayload]:
        timeout_seconds = (
            (options.timeout if options else None) or self._config.timeout
        ) / 1000.0
        # wire_task is LoosePayload so wire_task["taskUUID"] is Any. Narrow
        # at the call boundary — callers above already populated taskUUID with
        # a str, so this is sound.
        task_uuid = cast(str, wire_task["taskUUID"])
        if delivery_method == "async":
            poll_timeout_seconds = (
                (options.timeout if options else None) or self._config.poll_timeout
            ) / 1000.0
            return await self._ws_run_async(
                wire_task=wire_task,
                task_uuid=task_uuid,
                expected_count=expected_count,
                poll_timeout_seconds=poll_timeout_seconds,
                options=options,
            )
        return await self._ws_send_and_collect(
            wire_task=wire_task,
            task_uuid=task_uuid,
            expected_count=expected_count,
            timeout_seconds=timeout_seconds,
            options=options,
        )

    async def _ws_run_async(
        self,
        *,
        wire_task: LoosePayload,
        task_uuid: str,
        expected_count: int,
        poll_timeout_seconds: float,
        options: RunOptions | None,
    ) -> list[LoosePayload]:
        ack_items = await self._ws_submit(
            wire_task=wire_task,
            task_uuid=task_uuid,
            poll_timeout_seconds=poll_timeout_seconds,
            options=options,
        )
        return await self._ws_poll(
            wire_task=wire_task,
            expected_count=expected_count,
            initial_items=ack_items,
            poll_timeout_seconds=poll_timeout_seconds,
            options=options,
            fail_unknown=False,
        )

    async def _ws_submit(
        self,
        *,
        wire_task: LoosePayload,
        task_uuid: str,
        poll_timeout_seconds: float,
        options: RunOptions | None,
    ) -> list[LoosePayload]:
        """
        Send an async task and wait for its ACK, or the error that comes
        instead. Returns any results the ACK frame carried.
        """
        if self._ws_transport is None:
            raise RuntimeError("WebSocket transport unavailable on a WS-selected code path")
        await self._ws_transport.ensure_connected()

        cancel_event = options.cancel_event if options else None
        ack_future: asyncio.Future[list[LoosePayload]] = asyncio.get_running_loop().create_future()

        def on_frame(response: WireFrame) -> None:
            if ack_future.done():
                return
            errors_raw = response.get("error") or response.get("errors")
            if errors_raw:
                err_list: list[object] = (
                    cast(list[object], errors_raw)
                    if isinstance(errors_raw, list)
                    else [errors_raw]
                )
                err = parse_api_error(
                    {"errors": err_list},
                    task_type=cast(str | None, wire_task.get("taskType")),
                    model=cast(str | None, wire_task.get("model")),
                )
                if not err.task_uuid:
                    err.task_uuid = task_uuid
                ack_future.set_exception(err)
                return
            ack_future.set_result(_extract_items(response))

        self._ws_transport.subscribe_to_task(task_uuid, on_frame)
        try:
            await self._ws_transport.send_request(wire_task)
            await self._wait_for_ack(ack_future, task_uuid, poll_timeout_seconds, cancel_event)
            return ack_future.result()
        finally:
            self._ws_transport.unsubscribe_from_task(task_uuid, on_frame)

    async def _ws_poll(
        self,
        *,
        wire_task: LoosePayload,
        expected_count: int,
        initial_items: list[LoosePayload],
        poll_timeout_seconds: float,
        options: RunOptions | None,
        fail_unknown: bool,
    ) -> list[LoosePayload]:
        """Poll getResponse over the socket until the task has every result."""
        if self._ws_transport is None:
            raise RuntimeError("WebSocket transport unavailable on a WS-selected code path")
        await self._ws_transport.ensure_connected()
        task_uuid = cast(str, wire_task["taskUUID"])
        task_type = cast(str | None, wire_task.get("taskType"))
        cancel_event = options.cancel_event if options else None
        terminal_error: LoosePayload = {"err": None}
        poll_wake = asyncio.Event()
        collector = _AsyncCollector(expected_count, options)
        collector.ingest(initial_items, state=True)
        _maybe_raise_item_errors(collector, task_type=task_type, task_uuid=task_uuid)
        if collector.done():
            return collector.sorted_results()
        last_reply: list[object] = []
        clock = _UnknownTaskClock(task_uuid, fail_unknown=fail_unknown)

        def on_frame(response: WireFrame) -> None:
            errors_raw = response.get("error") or response.get("errors")
            if errors_raw:
                err_list: list[object] = (
                    cast(list[object], errors_raw)
                    if isinstance(errors_raw, list)
                    else [errors_raw]
                )
                err = parse_api_error(
                    {"errors": err_list},
                    task_type=task_type,
                    model=cast(str | None, wire_task.get("model")),
                )
                if not err.task_uuid:
                    err.task_uuid = task_uuid
                terminal_error["err"] = err
                poll_wake.set()
                return
            last_reply[:] = _extract_rows(response)
            collector.ingest(last_reply, state=True)
            # Any reply with a record of the task starts the count over, also
            # one a later frame replaces before the check, such as the reply
            # to another wait on the same task.
            if not _has_no_record(last_reply):
                clock.restart()
            poll_wake.set()

        def raise_terminal_error() -> None:
            err = cast(RunwareError | None, terminal_error["err"])
            if err is None:
                return
            # The poll lost its connection or its key, not the task, which was acknowledged.
            if err.code in ("connection", "auth"):
                _ = mark_may_still_run(err, [wire_task], "getResponse")
            raise err

        self._ws_transport.subscribe_to_task(task_uuid, on_frame)
        try:
            start = time.monotonic()
            delay = 1.0
            poll_number = 0

            while not collector.done():
                if cancel_event is not None and cancel_event.is_set():
                    raise create_runware_error(
                        "aborted", "Request aborted during polling"
                    )
                elapsed = time.monotonic() - start
                if elapsed >= poll_timeout_seconds:
                    raise mark_may_still_run(
                        create_runware_error(
                            "timeout",
                            (
                                f"Polling for task {task_uuid} timed out after "
                                f"{elapsed:.0f}s"
                            ),
                        ),
                        [wire_task],
                        "getResponse",
                    )

                await _interruptible_sleep(delay, cancel_event)
                # The transport can fail the task between polls, and the next
                # send would then hide why behind a retryable notConnected.
                raise_terminal_error()
                poll_wake.clear()

                poll_payload: LoosePayload = {
                    "taskType": "getResponse",
                    "taskUUID": task_uuid,
                }
                await self._ws_transport.send_request(poll_payload)
                # A poll goes out on this connection, or on the next one when
                # the transport holds it. Answered on any later one, it was sent
                # again after a drop, so it did not get through.
                sent_on = self._ws_transport.connections + (1 if self._ws_transport.is_held(task_uuid) else 0)

                # Wait briefly for poll response. If the server doesn't reply,
                # we still want to bound the loop iteration so we re-check
                # cancel / timeout regularly.
                wake_task = asyncio.create_task(poll_wake.wait())
                try:
                    answered = await _finished_within(wake_task, cancel_event, delay + 5.0)
                finally:
                    if not wake_task.done():
                        _ = wake_task.cancel()

                raise_terminal_error()

                _maybe_raise_item_errors(collector, task_type=task_type, task_uuid=task_uuid)
                if not answered or self._ws_transport.connections != sent_on:
                    clock.restart()
                if answered and not collector.done():
                    clock.check(last_reply)

                poll_number += 1
                delay = _next_poll_delay(poll_number, delay)

            return collector.sorted_results()
        finally:
            self._ws_transport.unsubscribe_from_task(task_uuid, on_frame)

    async def _wait_for_ack(
        self,
        ack_future: asyncio.Future[list[LoosePayload]],
        task_uuid: str,
        poll_timeout_seconds: float,
        cancel_event: asyncio.Event | None,
    ) -> None:
        """
        Wait for the ACK, counting only connected time against the ACK window.

        A reconnect sends the request again, so time spent reconnecting must
        not fail the run. The whole wait stays bounded by the poll budget.
        """
        if self._ws_transport is None:
            raise RuntimeError("WebSocket transport unavailable on a WS-selected code path")
        submitted_at = time.monotonic()
        window = _ACK_TIMEOUT_SECONDS
        while True:
            if await _finished_within(ack_future, cancel_event, window):
                ack_future.result()
                return
            connected_at = self._ws_transport.connected_at
            connected_for = (
                time.monotonic() - connected_at
                if self._ws_transport.is_connected and connected_at is not None
                else 0.0
            )
            within_budget = time.monotonic() - submitted_at < poll_timeout_seconds
            if connected_for < _ACK_TIMEOUT_SECONDS and within_budget:
                window = _ACK_TIMEOUT_SECONDS - connected_for
                continue
            if self._ws_transport.is_held(task_uuid):
                raise create_runware_error(
                    "timeout",
                    (
                        f"Task {task_uuid} timed out after {time.monotonic() - submitted_at:.1f}s "
                        "waiting for the connection, and was never sent"
                    ),
                )
            raise mark_may_still_run(
                create_runware_error(
                    "timeout",
                    (
                        f"ACK not received for task {task_uuid} after "
                        f"{_ACK_TIMEOUT_SECONDS:.0f}s"
                    ),
                ),
                [{"taskUUID": task_uuid, "deliveryMethod": "async"}],
            )

    async def _ws_send_and_collect(
        self,
        *,
        wire_task: LoosePayload,
        task_uuid: str,
        expected_count: int,
        timeout_seconds: float,
        options: RunOptions | None,
        any_item_is_terminal: bool = False,
        connect: bool = True,
    ) -> list[LoosePayload]:
        if self._ws_transport is None:
            raise RuntimeError("WebSocket transport unavailable on a WS-selected code path")
        if connect:
            await self._ws_transport.ensure_connected()

        loop = asyncio.get_running_loop()
        future: asyncio.Future[list[LoosePayload]] = loop.create_future()
        collector = _AsyncCollector(
            expected_count, options, any_item_is_terminal=any_item_is_terminal
        )

        def on_frame(response: WireFrame) -> None:
            if future.done():
                return
            errors = response.get("error") or response.get("errors")
            if errors:
                err_list: list[object] = (
                    cast(list[object], errors) if isinstance(errors, list) else [errors]
                )
                first: LoosePayload = (
                    cast(LoosePayload, err_list[0])
                    if err_list and isinstance(err_list[0], dict)
                    else {}
                )
                err = parse_api_error(
                    {"errors": err_list},
                    task_type=cast(str | None, wire_task.get("taskType")),
                    model=cast(str | None, wire_task.get("model")),
                )
                if not err.task_uuid:
                    err.task_uuid = first.get("taskUUID") or task_uuid
                # The transport lost the connection after sending this task.
                codes = [cast(LoosePayload, e).get("code") for e in err_list if isinstance(e, dict)]
                if "connectionLost" in codes:
                    _ = mark_reply_lost(err)
                future.set_exception(err)
                return
            items_raw: object = response.get("data")
            if isinstance(items_raw, list):
                collector.ingest(cast(list[LoosePayload], items_raw))
                # Per-item errors (`status: error`) terminate the call. Fire
                # callbacks BEFORE rejecting so partial successes are visible.
                item_errors = collector.take_errors()
                if item_errors:
                    flattened_errors: list[LoosePayload] = [
                        {**(e.get("error") or {}), "taskUUID": e.get("taskUUID") or task_uuid}
                        for e in item_errors
                    ]
                    err = parse_api_error(
                        {"errors": flattened_errors},
                        task_type=cast(str | None, wire_task.get("taskType")),
                        model=cast(str | None, wire_task.get("model")),
                    )
                    if not err.task_uuid:
                        err.task_uuid = task_uuid
                    future.set_exception(err)
                    return
            if collector.done():
                future.set_result(collector.sorted_results())

        self._ws_transport.subscribe_to_task(task_uuid, on_frame)

        try:
            await self._ws_transport.send_request(wire_task)
        except Exception:
            self._ws_transport.unsubscribe_from_task(task_uuid, on_frame)
            raise

        cancel_event = options.cancel_event if options else None
        try:
            return await asyncio.wait_for(
                _await_with_cancel(future, cancel_event),
                timeout=timeout_seconds,
            )
        except TimeoutError as exc:
            if self._ws_transport.is_held(task_uuid):
                raise create_runware_error(
                    "timeout",
                    (
                        f"WebSocket task {task_uuid} timed out after {timeout_seconds:g}s "
                        "waiting for the connection, and was never sent"
                    ),
                ) from exc
            error = create_runware_error(
                "timeout",
                f"WebSocket task {task_uuid} timed out after {timeout_seconds:.0f}s",
            )
            raise (error if can_resend(wire_task) else mark_may_still_run(error, [wire_task])) from exc
        finally:
            self._ws_transport.unsubscribe_from_task(task_uuid, on_frame)


# ----------------------------------------------------------------- helpers

class _AsyncCollector:
    """Per-task result collector with deduplication by resultIndex."""

    # Per-item stable identifiers the server returns on terminal items, in
    # priority order. The first one present wins; if none are present we fall
    # back to a monotonic anonymous slot.
    _STABLE_ID_KEYS: tuple[str, ...] = (
        "imageUUID",
        "videoUUID",
        "audioUUID",
        "modelUUID",
        "maskImageUUID",
        "guideImageUUID",
        "mediaUUID",
    )

    def __init__(
        self,
        expected_count: int,
        options: RunOptions | None,
        *,
        any_item_is_terminal: bool = False,
    ) -> None:
        self._expected: int = expected_count
        self._options: RunOptions | None = options
        self._any_item_is_terminal: bool = any_item_is_terminal
        self._results: dict[str | int, LoosePayload] = {}
        self._rows: int = 0
        # getResponse lists a row per result from the start, so a task read
        # without its numberResults still waits for every one. Keyed by the
        # row's position, whether the task waits for that row. A shorter reply
        # leaves the rows past its end as they were.
        self._waits: dict[int, bool] = {}
        self._seen_progress: dict[str | int, float] = {}
        self._seen_terminal: set[str | int] = set()
        # Per-item errors accumulated across `ingest()` calls. Drained by the
        # caller via `take_errors()`. Mirrors TS executeRest/executeWebSocketAsync
        # — error items fire on_result first, then the call rejects.
        self._errors: list[LoosePayload] = []
        # Fallback counter for terminal items that don't carry any stable id
        # field — preserves ordering so the result list isn't shuffled.
        self._next_anon_slot: int = 0

    def take_errors(self) -> list[LoosePayload]:
        """Return and clear any per-item errors seen since the last call."""
        errs, self._errors = self._errors, []
        return errs

    def _safe_on_result(self, item: LoosePayload) -> None:
        if self._options is None or self._options.on_result is None:
            return
        with contextlib.suppress(Exception):  # user callback throws don't kill polling
            self._options.on_result(item)

    def _safe_on_progress(self, item: LoosePayload) -> None:
        if self._options is None or self._options.on_progress is None:
            return
        with contextlib.suppress(Exception):
            self._options.on_progress(item)

    def ingest(self, items: Sequence[object], *, state: bool = False) -> None:
        """
        ``state`` marks a getResponse reply, which lists every row of the task
        in the same order each time. Its rows are known by position, since a
        text result carries no id of its own.
        """
        if not state:
            self._rows = max(self._rows, len(items))
        for position, row in enumerate(items):
            if not isinstance(row, dict):
                continue
            item = cast(LoosePayload, row)
            key = position if state else self._stable_id(item)
            # An error item (status='error') is terminal — fire on_result for
            # it so the user sees the partial outcome, record the error for the
            # caller to raise, but do NOT add it to `_results` (which only
            # holds successes the caller eventually returns).
            is_error = cast(object, item.get("status")) == "error"
            if is_error or self._any_item_is_terminal or _is_terminal(item):
                if key is None:
                    key = self._next_anon_slot
                    self._next_anon_slot += 1
                if key in self._seen_terminal:
                    # REST polling returns cumulative state on every poll;
                    # re-seeing the same row is expected and must not produce
                    # a duplicate entry.
                    continue
                self._seen_terminal.add(key)
                if is_error:
                    self._errors.append(item)
                else:
                    self._results[key] = item
                self._safe_on_result(item)
                continue
            progress_key = -1 if key is None else key
            progress = _progress_value(item)
            if progress is None or self._seen_progress.get(progress_key) == progress:
                continue
            self._seen_progress[progress_key] = progress
            self._safe_on_progress(item)
        # A reply with no record of the task says nothing about its rows, and
        # a row that has succeeded stays a result whatever a later reply lists.
        if state and not _has_no_record(items):
            for position, row in enumerate(items):
                self._waits[position] = position in self._seen_terminal or _waits_for(row)

    @classmethod
    def _stable_id(cls, item: LoosePayload) -> str | int | None:
        raw_idx = item.get("resultIndex")
        if isinstance(raw_idx, int):
            return raw_idx
        for key in cls._STABLE_ID_KEYS:
            value = item.get(key)
            if isinstance(value, str) and value:
                return value
        return None

    def done(self) -> bool:
        rows = max(self._rows, sum(self._waits.values()))
        return len(self._seen_terminal) >= max(self._expected, rows)

    def sorted_results(self) -> list[LoosePayload]:
        # When all keys are ints (resultIndex, or a row's position in a
        # getResponse reply), sort by them so the order matches the server's
        # intended ordering. Otherwise (UUID-keyed),
        # preserve insertion order — Python dicts have ordered insertion
        # semantics since 3.7.
        keys = list(self._results)
        if keys and all(isinstance(k, int) for k in keys):
            keys.sort()
        return [self._results[k] for k in keys]


def _maybe_raise_item_errors(
    collector: _AsyncCollector,
    *,
    task_type: str | None,
    task_uuid: str,
) -> None:
    """
    Drain per-item errors from the collector. If any are present, raise a
    `RunwareError` for the first one. Callbacks fire during ingest() so the
    user sees partial outcomes before this raise.
    """
    errors = collector.take_errors()
    if not errors:
        return
    # Each error item has the shape {status: 'error', error: {code, message, ...}, taskUUID?}.
    # parse_api_error accepts the standard {errors: [...]} envelope.
    err_payloads: list[LoosePayload] = [
        {
            # The row names its task's type, which a read by taskUUID alone does not know.
            "taskType": item.get("taskType"),
            **cast(LoosePayload, item.get("error") or {}),
            "taskUUID": item.get("taskUUID") or task_uuid,
        }
        for item in errors
    ]
    raise parse_api_error(
        {"errors": err_payloads},
        task_type=task_type,
    )


def _build_registry_fallback() -> RegistryData:
    """Build a RegistryData snapshot from the bundled generated types.

    Operation task types (caption-image, upscale-video, etc.) are merged into
    the architecture map — they're keyed the same way (slug → taskType) and
    looked up through the same code path, matching the TS SDK's fallback shape.
    """
    from .registry import RegistryModelEntry  # avoid circular import at module load

    models_data: dict[str, RegistryModelEntry] = {
        air: RegistryModelEntry(task_type=entry.task_type, id=entry.id)
        for air, entry in _bundled_models.items()
    }
    architecture_fallback: dict[str, str] = {
        **_bundled_arch_task_types,
        **_bundled_operation_task_types,
    }
    return RegistryData(
        models=models_data,
        architecture_task_types=architecture_fallback,
        modality_task_types=dict(_bundled_modality_task_types),
    )


def _progress_value(item: LoosePayload) -> float | None:
    raw = item.get("progress")
    if isinstance(raw, (int, float)):
        return float(raw)
    return None


# Media results always arrive as `<thing>URL`, `<thing>Base64Data`, or
# `<thing>DataURI` (image, video, audio, maskImage, guideImage, media), so
# matching the suffix recognizes every task type today and any media param added
# later. UUID keys are deliberately excluded: an in-flight progress frame
# carries `imageUUID` with no output attached yet.
_RESULT_SUFFIXES: tuple[str, ...] = ("URL", "Base64Data", "DataURI")

# Results that share no common suffix.
_RESULT_KEYS: frozenset[str] = frozenset({
    "text",            # text inference, prompt enhance, caption
    "structuredData",  # classification captions
    "outputs",         # 3D inference, training
    "air",             # training
    "result",
})


def _is_terminal(item: LoosePayload) -> bool:
    # `success` is the terminal status returned while polling; the statuses are
    # processing, success, and error.
    if item.get("status") == "success":
        return True
    for key in item:
        if (
            (key in _RESULT_KEYS or key.endswith(_RESULT_SUFFIXES))
            and item.get(key) is not None
        ):
            return True
    return False


def _is_no_record(row: object) -> bool:
    # A row this client cannot read is no proof that getResponse lacks the task.
    return isinstance(row, dict) and cast(LoosePayload, row).get("taskType") == "getResponse"


def _has_no_record(rows: Sequence[object]) -> bool:
    return bool(rows) and all(_is_no_record(row) for row in rows)


def _waits_for(row: object) -> bool:
    """
    Whether a task waits for this row: one that can still succeed, or one this
    client cannot read. Waiting for any other row would never end. A null row
    reads as an empty one.
    """
    if not isinstance(row, dict):
        return row is not None
    item = cast(LoosePayload, row)
    return not _is_no_record(item) and item.get("status") in ("success", "processing")


class _UnknownTaskClock:
    """
    Times the replies with no record of a task, in a row. Only ``result()``
    fails on them: ``run()`` saw the API take the task, and failing
    would leave it running and billed while the caller sends it again.
    """

    def __init__(self, task_uuid: str, *, fail_unknown: bool) -> None:
        self._task_uuid: str = task_uuid
        self._fail_unknown: bool = fail_unknown
        self._since: float | None = None

    def restart(self) -> None:
        self._since = None

    def check(self, rows: Sequence[object]) -> None:
        if not self._fail_unknown:
            return
        if not _has_no_record(rows):
            self._since = None
            return
        now = time.monotonic()
        if self._since is None:
            self._since = now
            return
        if now - self._since < _UNKNOWN_TASK_SECONDS:
            return
        raise create_runware_error(
            "taskNotFound",
            (
                f"getResponse has had no record of task {self._task_uuid} for "
                f"{_UNKNOWN_TASK_SECONDS:.0f}s. Check the taskUUID."
            ),
        )


def _next_poll_delay(poll_number: int, current: float) -> float:
    if poll_number == 1:
        return 0.5
    return min(current * 1.5, 10.0)


async def _interruptible_sleep(seconds: float, cancel_event: asyncio.Event | None) -> None:
    if cancel_event is None:
        await asyncio.sleep(seconds)
        return
    sleep_task = asyncio.create_task(asyncio.sleep(seconds))
    cancel_task = asyncio.create_task(cancel_event.wait())
    try:
        done, _pending = await asyncio.wait(
            {sleep_task, cancel_task}, return_when=asyncio.FIRST_COMPLETED
        )
        if cancel_task in done:
            sleep_task.cancel()
            raise create_runware_error("aborted", "Request aborted during polling")
        cancel_task.cancel()
    except asyncio.CancelledError:
        sleep_task.cancel()
        cancel_task.cancel()
        raise


_T = TypeVar("_T")
_R = TypeVar("_R")


async def _finished_within(
    future: asyncio.Future[_T],
    cancel_event: asyncio.Event | None,
    within: float,
) -> bool:
    """Whether `future` finished within `within` seconds. Raises `aborted` once `cancel_event` is set."""
    cancel_task = asyncio.create_task(cancel_event.wait()) if cancel_event is not None else None
    waiters: set[asyncio.Future[Any]] = {future}  # pyright: ignore[reportExplicitAny]
    if cancel_task is not None:
        waiters.add(cancel_task)
    try:
        done, _pending = await asyncio.wait(
            waiters, timeout=within, return_when=asyncio.FIRST_COMPLETED,
        )
    finally:
        if cancel_task is not None and not cancel_task.done():
            _ = cancel_task.cancel()
    if future in done:
        return True
    if cancel_task is not None and cancel_task in done:
        raise create_runware_error("aborted", "Request aborted")
    return False


async def _await_with_cancel(
    future: asyncio.Future[list[LoosePayload]],
    cancel_event: asyncio.Event | None,
) -> list[LoosePayload]:
    if cancel_event is None:
        return await future
    cancel_task = asyncio.create_task(cancel_event.wait())
    try:
        done, _pending = await asyncio.wait(
            {future, cancel_task}, return_when=asyncio.FIRST_COMPLETED
        )
        if cancel_task in done and not future.done():
            future.cancel()
            raise create_runware_error("aborted", "Request aborted")
        cancel_task.cancel()
        return await future
    finally:
        if not cancel_task.done():
            cancel_task.cancel()


def _extract_rows(response: WireFrame | object) -> list[object]:
    """The rows of a reply, those that are not objects included."""
    if isinstance(response, dict):
        obj = cast(dict[str, object], response)
        if "errors" in obj or "error" in obj:
            raise parse_api_error(obj)
        data = obj.get("data")
        return cast(list[object], data) if isinstance(data, list) else []
    if isinstance(response, list):
        return cast(list[object], response)
    return []


def _extract_items(response: WireFrame | object) -> list[LoosePayload]:
    return [cast(LoosePayload, item) for item in _extract_rows(response) if isinstance(item, dict)]
