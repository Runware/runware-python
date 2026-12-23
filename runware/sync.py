"""
Blocking client for scripts and notebooks: the async client, run on an event
loop of its own in a background thread.
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import contextlib
import os
import threading
import warnings
import weakref
from collections.abc import AsyncIterator, Callable, Coroutine, Iterator
from typing import Any, Self, TypeVar, overload

import aiohttp

from .client import Runware
from .content import ContentClient
from .errors import RunwareError, create_runware_error
from .stream import TextStream
from .types.content import (
    Capability,
    CollectionWithModels,
    CreatorWithModels,
    ExampleMetadata,
    GetModelExamplesOptions,
    GuideMetadata,
    ListCollectionsOptions,
    ListModelsOptions,
    ModelMetadata,
    PaginatedResponse,
    PricingModelListItem,
)
from .types.sdk import LoosePayload, RunOptions, StreamOptions, SubmittedTask
from .types.serverless import GetTaskOptions, InvokeOptions, ServerlessTask
from .types.stream import TextStreamResult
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
    WorldInferenceModelParams,
    WorldInferenceParams,
    WorldInferenceResult,
)

_T = TypeVar("_T")
_R = TypeVar("_R")

_WAKE_SECONDS = 0.2


def _unusable(message: str) -> RunwareError:
    error = create_runware_error("notOpen", message)
    error.retryable = False
    return error


def _closed() -> RunwareError:
    return _unusable("This SyncRunware client is closed.")


class _LoopThread:
    """An event loop on a daemon thread, which every call of one client goes through."""

    def __init__(self, cleanup: Callable[[], Coroutine[Any, Any, None]]) -> None:  # pyright: ignore[reportExplicitAny]
        self._cleanup: Callable[[], Coroutine[Any, Any, None]] = cleanup  # pyright: ignore[reportExplicitAny]
        self._cleanup_error: BaseException | None = None
        self._loop: asyncio.AbstractEventLoop = asyncio.new_event_loop()
        # Resolved to end the loop. A loop.stop() could land during the cleanup
        # that follows a loop a callback stopped, and cut it short.
        self._stop: asyncio.Future[None] = self._loop.create_future()
        self._pid: int = os.getpid()
        self._lock: threading.Lock = threading.Lock()
        self._closing: bool = False
        self._exit: BaseException | None = None
        self._thread: threading.Thread = threading.Thread(
            target=self._run, name="runware-sync", daemon=True,
        )
        self._thread.start()

    def _run(self) -> None:
        asyncio.set_event_loop(self._loop)
        try:
            self._loop.run_until_complete(self._stop)
        except (KeyboardInterrupt, SystemExit) as error:
            # A callback raised it and stopped the loop. The calls it cut short
            # raise it to their callers, as the async client would.
            self._exit = error
        finally:
            try:
                self._finish()
            finally:
                self._loop.close()

    # The client is closed here whatever stopped the loop, then the rest is what
    # asyncio.run does on the way out. Settling every task also settles the calls
    # still waiting on one.
    def _finish(self) -> None:
        try:
            self._loop.run_until_complete(self._cleanup())
        # Closing waits on the task a callback's SystemExit came from, which
        # raises it again. Whatever it is, close() reports it.
        except BaseException as error:
            self._cleanup_error = error
        tasks = asyncio.all_tasks(self._loop)
        for task in tasks:
            _ = task.cancel()
        _ = self._loop.run_until_complete(asyncio.gather(*tasks, return_exceptions=True))
        self._loop.run_until_complete(self._loop.shutdown_asyncgens())
        self._loop.run_until_complete(self._loop.shutdown_default_executor())

    def call(self, coroutine: Coroutine[Any, Any, _T]) -> _T:  # pyright: ignore[reportExplicitAny]
        if threading.current_thread() is self._thread:
            coroutine.close()
            message = (
                "A SyncRunware method was called from a callback such as on_result, which "
                + "runs on the client's own thread and would wait for itself forever."
            )
            # The client drops what a callback raises, so the warning is what shows.
            warnings.warn(message, RuntimeWarning, stacklevel=3)
            raise RuntimeError(message)
        if os.getpid() != self._pid:
            coroutine.close()
            raise _unusable(
                "This SyncRunware client was created in another process. Create one in this process.",
            )
        with self._lock:
            if self._closing or not self._thread.is_alive():
                coroutine.close()
                raise _closed()
            future = asyncio.run_coroutine_threadsafe(coroutine, self._loop)
        try:
            # A wait that never wakes misses Ctrl-C on Windows, and on POSIX when
            # the signal reaches the loop's thread.
            while not concurrent.futures.wait([future], timeout=_WAKE_SECONDS).done:
                if not self._thread.is_alive():
                    raise _closed()
        except BaseException:
            # A KeyboardInterrupt would otherwise leave the call running on the loop.
            if not self._loop.is_closed():
                _ = future.cancel()
            raise
        if future.cancelled():
            if self._exit is not None:
                raise self._exit
            raise create_runware_error("aborted", "This SyncRunware client was closed during the call.")
        return future.result()

    def _end(self) -> None:
        self._stop.set_result(None)

    def call_soon(self, callback: Callable[[], None]) -> None:
        with contextlib.suppress(RuntimeError):
            _ = self._loop.call_soon_threadsafe(callback)

    def close(self) -> None:
        with self._lock:
            self._closing = True
        if os.getpid() != self._pid or not self._thread.is_alive():
            return
        self.call_soon(self._end)
        # From a callback, or a collection on this thread, waiting would never end.
        if threading.current_thread() is self._thread:
            return
        self._thread.join()
        if self._cleanup_error is not None:
            raise self._cleanup_error


def _refuse_cancel_event(
    options: RunOptions | StreamOptions | InvokeOptions | GetTaskOptions | None,
) -> None:
    if options is not None and options.cancel_event is not None:
        raise create_runware_error(
            "invalidConfig",
            "cancel_event works only with the async client. Bound a SyncRunware call with "
            + "a timeout, or interrupt it.",
        )


async def _next(items: AsyncIterator[_T]) -> _T:
    return await anext(items)


def _close(loop: _LoopThread) -> None:
    loop.close()


class SyncTextStream:
    """
    A :class:`TextStream` read without ``await``: iterate ``text_stream`` with
    a plain ``for``, or call ``text()`` for the whole answer.
    """

    def __init__(self, stream: TextStream, loop: _LoopThread) -> None:
        self._stream: TextStream = stream
        self._loop: _LoopThread = loop

    @property
    def text_stream(self) -> Iterator[str]:
        return self._iterate(self._wait(self._text_iterator()))

    @property
    def reasoning_stream(self) -> Iterator[str]:
        return self._iterate(self._wait(self._reasoning_iterator()))

    def result(self) -> TextStreamResult:
        return self._wait(self._stream.result())

    def text(self) -> str:
        """Wait for the whole stream and return its concatenated text."""
        return self._wait(self._stream.text())

    # The stream's iterators start its request, which needs the loop's thread.
    async def _text_iterator(self) -> AsyncIterator[str]:
        return self._stream.text_stream

    async def _reasoning_iterator(self) -> AsyncIterator[str]:
        return self._stream.reasoning_stream

    def _iterate(self, items: AsyncIterator[str]) -> Iterator[str]:
        while True:
            try:
                yield self._wait(_next(items))
            except StopAsyncIteration:
                return

    def _wait(self, coroutine: Coroutine[Any, Any, _T]) -> _T:  # pyright: ignore[reportExplicitAny]
        try:
            return self._loop.call(coroutine)
        except KeyboardInterrupt:
            # Cancelling the wait leaves the request running, so stop it as well.
            self._loop.call_soon(self._stream._signal_shutdown)  # pyright: ignore[reportPrivateUsage]
            raise


class SyncContentClient:
    """The model catalog of :class:`SyncRunware`, ``client.content``."""

    def __init__(self, content: ContentClient, loop: _LoopThread) -> None:
        self._content: ContentClient = content
        self._loop: _LoopThread = loop

    def list_models(
        self, options: ListModelsOptions | None = None,
    ) -> list[ModelMetadata] | PaginatedResponse[ModelMetadata]:
        """List curated models. Returns a flat array by default; pass
        ``{"paginate": True}`` to get a paginated envelope instead."""
        return self._loop.call(self._content.list_models(options))

    def get_model(self, model_id: str) -> ModelMetadata | None:
        """Single curated model by id. Returns ``None`` if not found."""
        return self._loop.call(self._content.get_model(model_id))

    def get_model_examples(
        self, model_id: str, options: GetModelExamplesOptions | None = None,
    ) -> list[ExampleMetadata]:
        """Example outputs for a curated model, optionally filtered by capability."""
        return self._loop.call(self._content.get_model_examples(model_id, options))

    def get_model_pricing(self, model_id: str) -> PricingModelListItem | None:
        """Pricing summary for a single curated model. Null if no pricing."""
        return self._loop.call(self._content.get_model_pricing(model_id))

    def get_model_guides(self, model_id: str) -> list[GuideMetadata]:
        """Written guides attached to a curated model."""
        return self._loop.call(self._content.get_model_guides(model_id))

    def list_collections(
        self, options: ListCollectionsOptions | None = None,
    ) -> list[CollectionWithModels]:
        """List curated collections, each with their models inlined."""
        return self._loop.call(self._content.list_collections(options))

    def get_collection(self, collection_id: str) -> CollectionWithModels | None:
        """Single collection by id."""
        return self._loop.call(self._content.get_collection(collection_id))

    def list_capabilities(self) -> list[Capability]:
        """All capability metadata (io:*, op:*, form:* taxonomies)."""
        return self._loop.call(self._content.list_capabilities())

    def list_creators(self) -> list[CreatorWithModels]:
        """All creators, each with their curated models inlined."""
        return self._loop.call(self._content.list_creators())

    def get_creator(self, creator_id: str) -> CreatorWithModels | None:
        """Single creator by id, with their curated models inlined."""
        return self._loop.call(self._content.get_creator(creator_id))


class SyncRunware:
    """
    Blocking Runware client, for scripts and notebooks. It takes the same
    arguments as :class:`Runware` and has the same methods, without ``await``::

        with SyncRunware() as client:
            images = client.run({"model": "runware:400@2", "positivePrompt": "a cat",
                                 "width": 1024, "height": 1024})

    Calls run on the client's own event loop in a background thread, so it
    works inside a notebook or an async program too, and the WebSocket stays
    open between calls. ``on_result`` and ``on_progress`` run on that thread,
    and must not call the client. ``cancel_event`` is for the async client:
    bound a call with ``timeout``, or interrupt it with Ctrl-C, which cancels
    it. A session passed in ``dependencies`` belongs to another event loop
    and does not work here.

    Close it with ``with``, or ``close()``. One left open is closed when it is
    garbage collected or the program exits.
    """

    def __init__(self, *, api_key: str | None = None, **config_overrides: object) -> None:
        dependencies = config_overrides.get("dependencies")
        if isinstance(getattr(dependencies, "session", None), aiohttp.ClientSession):
            raise create_runware_error(
                "invalidConfig",
                "An aiohttp session belongs to the event loop it was made in, so SyncRunware "
                + "cannot use one. Leave dependencies.session unset.",
            )
        self._client: Runware = Runware(api_key=api_key, **config_overrides)
        self._loop: _LoopThread = _LoopThread(self._client.close)
        self.content: SyncContentClient = SyncContentClient(self._client.content, self._loop)
        self._finalizer: weakref.finalize[[_LoopThread], Self] = weakref.finalize(
            self, _close, self._loop,
        )

    def __enter__(self) -> Self:
        try:
            self.connect()
        except BaseException:
            self.close()
            raise
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    def close(self) -> None:
        self._finalizer()

    def connect(self) -> None:
        """Open the underlying transport. No-op on REST."""
        self._loop.call(self._client.connect())

    def disconnect(self) -> None:
        """Close the underlying transport."""
        self._loop.call(self._client.disconnect())

    @property
    def is_connected(self) -> bool:
        return self._client.is_connected

    def refresh_registry(self) -> None:
        self._loop.call(self._client.refresh_registry())

    @overload
    def run(
        self,
        params: dict[str, Any],  # pyright: ignore[reportExplicitAny]
        options: RunOptions | None = None,
    ) -> list[dict[str, Any]]: ...  # pyright: ignore[reportExplicitAny]

    # Modalities (6)
    @overload
    def run(
        self,
        params: ImageInferenceParams | RoutedImageInferenceParams | ImageInferenceModelParams,
        options: RunOptions | None = None,
    ) -> list[ImageInferenceResult]: ...
    @overload
    def run(
        self,
        params: VideoInferenceParams | RoutedVideoInferenceParams | VideoInferenceModelParams,
        options: RunOptions | None = None,
    ) -> list[VideoInferenceResult]: ...
    @overload
    def run(
        self,
        params: AudioInferenceParams | RoutedAudioInferenceParams | AudioInferenceModelParams,
        options: RunOptions | None = None,
    ) -> list[AudioInferenceResult]: ...
    @overload
    def run(
        self,
        params: TextInferenceParams | RoutedTextInferenceParams | TextInferenceModelParams,
        options: RunOptions | None = None,
    ) -> list[TextInferenceResult]: ...
    @overload
    def run(
        self,
        params: ThreeDInferenceParams | RoutedThreeDInferenceParams | ThreeDInferenceModelParams,
        options: RunOptions | None = None,
    ) -> list[ThreeDInferenceResult]: ...
    @overload
    def run(
        self, params: WorldInferenceParams | WorldInferenceModelParams, options: RunOptions | None = None,
    ) -> list[WorldInferenceResult]: ...

    # Operations — slug variants collapse to one canonical Result per taskType.
    @overload
    def run(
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
    def run(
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
    def run(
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
    def run(
        self,
        params: MaskingParams | RoutedImageMaskingParams | ImageMaskingModelParams,
        options: RunOptions | None = None,
    ) -> list[ImageMaskingResult]: ...
    @overload
    def run(
        self,
        params: ControlnetPreprocessParams | RoutedControlNetPreprocessParams | ControlNetPreprocessModelParams,
        options: RunOptions | None = None,
    ) -> list[ControlNetPreprocessResult]: ...
    @overload
    def run(
        self,
        params: PromptEnhanceParams | RoutedPromptEnhanceParams | PromptEnhanceModelParams,
        options: RunOptions | None = None,
    ) -> list[PromptEnhanceResult]: ...
    @overload
    def run(
        self,
        params: VectorizeParams | RoutedVectorizeParams | VectorizeModelParams,
        options: RunOptions | None = None,
    ) -> list[VectorizeResult]: ...
    @overload
    def run(
        self, params: TrainingParams | TrainingModelParams, options: RunOptions | None = None,
    ) -> list[TrainingResult]: ...
    @overload
    def run(
        self, params: ToolsModelParams, options: RunOptions | None = None,
    ) -> list[ToolsResult]: ...

    def run(  # pyright: ignore[reportInconsistentOverload]
        self,
        params: dict[str, Any],  # pyright: ignore[reportExplicitAny]
        options: RunOptions | None = None,
    ) -> list[dict[str, Any]]:  # pyright: ignore[reportExplicitAny]
        """Run an inference task."""
        _refuse_cancel_event(options)
        return self._loop.call(self._client.run(params, options))

    @overload
    def submit(
        self,
        params: dict[str, Any],  # pyright: ignore[reportExplicitAny]
        options: RunOptions | None = None,
    ) -> SubmittedTask[dict[str, Any]]: ...  # pyright: ignore[reportExplicitAny]

    # Modalities (6)
    @overload
    def submit(
        self,
        params: ImageInferenceParams | RoutedImageInferenceParams | ImageInferenceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[ImageInferenceResult]: ...
    @overload
    def submit(
        self,
        params: VideoInferenceParams | RoutedVideoInferenceParams | VideoInferenceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[VideoInferenceResult]: ...
    @overload
    def submit(
        self,
        params: AudioInferenceParams | RoutedAudioInferenceParams | AudioInferenceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[AudioInferenceResult]: ...
    @overload
    def submit(
        self,
        params: TextInferenceParams | RoutedTextInferenceParams | TextInferenceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[TextInferenceResult]: ...
    @overload
    def submit(
        self,
        params: ThreeDInferenceParams | RoutedThreeDInferenceParams | ThreeDInferenceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[ThreeDInferenceResult]: ...
    @overload
    def submit(
        self, params: WorldInferenceParams | WorldInferenceModelParams, options: RunOptions | None = None,
    ) -> SubmittedTask[WorldInferenceResult]: ...

    # Operations — slug variants collapse to one canonical Result per taskType.
    @overload
    def submit(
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
    def submit(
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
    def submit(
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
    def submit(
        self,
        params: MaskingParams | RoutedImageMaskingParams | ImageMaskingModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[ImageMaskingResult]: ...
    @overload
    def submit(
        self,
        params: ControlnetPreprocessParams | RoutedControlNetPreprocessParams | ControlNetPreprocessModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[ControlNetPreprocessResult]: ...
    @overload
    def submit(
        self,
        params: PromptEnhanceParams | RoutedPromptEnhanceParams | PromptEnhanceModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[PromptEnhanceResult]: ...
    @overload
    def submit(
        self,
        params: VectorizeParams | RoutedVectorizeParams | VectorizeModelParams,
        options: RunOptions | None = None,
    ) -> SubmittedTask[VectorizeResult]: ...
    @overload
    def submit(
        self, params: TrainingParams | TrainingModelParams, options: RunOptions | None = None,
    ) -> SubmittedTask[TrainingResult]: ...
    @overload
    def submit(
        self, params: ToolsModelParams, options: RunOptions | None = None,
    ) -> SubmittedTask[ToolsResult]: ...

    def submit(  # pyright: ignore[reportInconsistentOverload]
        self,
        params: dict[str, Any],  # pyright: ignore[reportExplicitAny]
        options: RunOptions | None = None,
    ) -> SubmittedTask[dict[str, Any]]:  # pyright: ignore[reportExplicitAny]
        """
        Send an inference task and return once the API has accepted it, without
        waiting for its results. Pass what it returns to ``result()``. See
        :meth:`Runware.submit`.
        """
        _refuse_cancel_event(options)
        return self._loop.call(self._client.submit(params, options))

    @overload
    def result(
        self, task: SubmittedTask[_R], options: RunOptions | None = None,
    ) -> list[_R]: ...
    @overload
    def result(
        self, task: str, options: RunOptions | None = None,
    ) -> list[dict[str, Any]]: ...  # pyright: ignore[reportExplicitAny]

    def result(
        self,
        task: SubmittedTask[Any] | str,  # pyright: ignore[reportExplicitAny]
        options: RunOptions | None = None,
    ) -> list[Any]:  # pyright: ignore[reportExplicitAny]
        """
        Wait for every result of a submitted task, as ``run()`` does. See
        :meth:`Runware.result`.
        """
        _refuse_cancel_event(options)
        return self._loop.call(self._client.result(task, options))

    def stream(
        self,
        params: LoosePayload,
        options: StreamOptions | None = None,
    ) -> SyncTextStream:
        """Stream LLM text via SSE. Forces the REST/SSE path regardless of transport."""
        _refuse_cancel_event(options)
        return SyncTextStream(self._loop.call(self._client.stream(params, options)), self._loop)

    def model_search(
        self, params: ModelSearchParams, options: RunOptions | None = None,
    ) -> list[ModelSearchResult]:
        _refuse_cancel_event(options)
        return self._loop.call(self._client.model_search(params, options))

    def model_upload(
        self, params: ModelUploadParams, options: RunOptions | None = None,
    ) -> list[ModelUploadResult]:
        _refuse_cancel_event(options)
        return self._loop.call(self._client.model_upload(params, options))

    def image_upload(
        self, params: ImageUploadParams, options: RunOptions | None = None,
    ) -> list[ImageUploadResult]:
        """Deprecated: use :meth:`media_storage`, which handles any media type and supports deletion."""
        _refuse_cancel_event(options)
        return self._loop.call(self._client.image_upload(params, options))

    def media_storage(
        self, params: MediaStorageParams, options: RunOptions | None = None,
    ) -> list[MediaStorageResult]:
        _refuse_cancel_event(options)
        return self._loop.call(self._client.media_storage(params, options))

    def account_management(
        self,
        params: AccountManagementParams,
        options: RunOptions | None = None,
    ) -> list[AccountManagementResult]:
        _refuse_cancel_event(options)
        return self._loop.call(self._client.account_management(params, options))

    def get_response(
        self, params: GetResponseParams, options: RunOptions | None = None,
    ) -> list[GetResponseResult]:
        """
        Read the state of an async task once: one row per result, each with its
        ``status``. ``result()`` waits until they are all done.
        """
        _refuse_cancel_event(options)
        return self._loop.call(self._client.get_response(params, options))

    def get_task_details(
        self, params: GetTaskDetailsParams, options: RunOptions | None = None,
    ) -> list[GetTaskDetailsResult]:
        _refuse_cancel_event(options)
        return self._loop.call(self._client.get_task_details(params, options))

    def invoke(
        self,
        app_id: str,
        endpoint_path: str,
        payload: dict[str, Any] | None = None,  # pyright: ignore[reportExplicitAny]
        *,
        task_id: str | None = None,
        environment: str | None = None,
        options: InvokeOptions | None = None,
    ) -> ServerlessTask:
        """Call an endpoint on one of your serverless apps and return the finished task. See :meth:`Runware.invoke`."""
        _refuse_cancel_event(options)
        return self._loop.call(self._client.invoke(
            app_id, endpoint_path, payload,
            task_id=task_id, environment=environment, options=options,
        ))

    def get_task(
        self,
        app_id: str,
        task_id: str,
        options: GetTaskOptions | None = None,
        *,
        environment: str | None = None,
    ) -> ServerlessTask:
        """Read one serverless task by id. See :meth:`Runware.get_task`."""
        _refuse_cancel_event(options)
        return self._loop.call(self._client.get_task(
            app_id, task_id, options, environment=environment,
        ))
