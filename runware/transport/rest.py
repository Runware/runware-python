"""
REST transport over aiohttp.

One POST per request. Async-task results come back via the same POST when
`deliveryMethod='sync'`; with the default `deliveryMethod='async'` the server
returns an ACK and the client polls `getResponse` until results arrive
(polling lives in `client.py`, not here).
"""

from __future__ import annotations

import asyncio
import json
import weakref
from typing import Self, cast

import aiohttp

from ..errors import RunwareError, create_runware_error, is_runware_error, parse_api_error
from ..types.sdk import LoosePayload, SDKConfig
from ..types.transport import RequestOptions, WireFrame
from ..user_agent import user_agent
from ..utils.retry import parse_retry_after, with_retry
from .resend import (
    ASYNC_RESEND_MIN_AGE_SECONDS,
    can_resend,
    is_deduped_async_submission,
    mark_may_still_run,
    mark_reply_lost,
)

# The request never reached the API: it answered 408 or 429 without taking
# it, or Cloudflare in front of it could not reach it (521, 522, 523, 525,
# 526). A 520 or 524 may come after the API took the request.
_REFUSED_STATUS = {408, 429, 521, 522, 523, 525, 526}

# Replies that leave the task's outcome unknown: a 5xx with no body, or a
# timeout the server reports.
_outcome_unknown: weakref.WeakSet[BaseException] = weakref.WeakSet()


def _is_retryable_status(status: int) -> bool:
    return status in _REFUSED_STATUS or 500 <= status < 600


def _was_refused(error: BaseException) -> bool:
    return (
        is_runware_error(error)
        and error.status_code is not None
        and error.status_code in _REFUSED_STATUS
    )


def _named_wait_ms(error: BaseException) -> int | None:
    if is_runware_error(error) and error.retry_after is not None:
        return round(error.retry_after * 1000)
    return None


def _was_turned_down(error: BaseException) -> bool:
    # The API answered with a 4xx, so the task did not run: a refused or invalid
    # request, missing credits or flagged content.
    return (
        is_runware_error(error)
        and error.status_code is not None
        and 400 <= error.status_code < 500
    )


def _never_reached_server(error: BaseException) -> bool:
    # Failed to connect, so nothing was sent.
    return isinstance(error, aiohttp.ClientConnectorError)


def _is_network_error(error: BaseException) -> bool:
    return isinstance(error, (aiohttp.ClientConnectionError, aiohttp.ClientPayloadError))


def _may_have_run(error: BaseException) -> bool:
    return (
        isinstance(error, TimeoutError)
        or (_is_network_error(error) and not _never_reached_server(error))
        or error in _outcome_unknown
    )


def _conflicts_as_ack(body: object, payload: list[LoosePayload]) -> WireFrame | None:
    """
    A resent async submission that the server answers with `conflictTaskUUID`
    reached it before, so the conflict is its ACK. Only when every error is
    such a conflict, since anything else is a real failure.
    """
    if not isinstance(body, dict):
        return None
    errors = cast(dict[str, object], body).get("errors")
    if not isinstance(errors, list) or not errors:
        return None

    async_tasks = {
        str(task.get("taskUUID")): task for task in payload if is_deduped_async_submission(task)
    }
    conflicted: list[str] = []
    for error in cast(list[object], errors):
        if not isinstance(error, dict):
            return None
        entry = cast(dict[str, object], error)
        task_uuid = entry.get("taskUUID")
        if entry.get("code") != "conflictTaskUUID" or not isinstance(task_uuid, str):
            return None
        if task_uuid not in async_tasks:
            return None
        if task_uuid not in conflicted:
            conflicted.append(task_uuid)

    data = cast(dict[str, object], body).get("data")
    rows = list(cast(list[dict[str, object]], data)) if isinstance(data, list) else []
    rows.extend(
        {"taskType": async_tasks[task_uuid].get("taskType"), "taskUUID": task_uuid}
        for task_uuid in conflicted
    )
    return {"data": rows}


class RestTransport:
    """
    REST transport.

    Owns an aiohttp.ClientSession across calls. Use as an async context
    manager (`async with`) for explicit lifecycle, or call `close()` manually.
    """

    def __init__(self, config: SDKConfig) -> None:
        self._config: SDKConfig = config
        injected = config.dependencies.session if config.dependencies else None
        self._session: aiohttp.ClientSession | None = injected
        self._owned_session: bool = injected is None

    async def __aenter__(self) -> Self:
        await self._ensure_session()
        return self

    async def __aexit__(self, *exc_info: object) -> None:
        await self.close()

    async def close(self) -> None:
        if self._owned_session and self._session is not None:
            await self._session.close()
            self._session = None

    async def _ensure_session(self) -> aiohttp.ClientSession:
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession()
            self._owned_session = True
        return self._session

    async def send_request(
        self,
        data: LoosePayload | list[LoosePayload],
        options: RequestOptions | None = None,
    ) -> WireFrame:
        """
        POST a task or batch of tasks. Returns the parsed JSON response.

        The response shape depends on delivery semantics:
          - deliveryMethod='sync'  : the full result is in the response.
          - deliveryMethod='async' : the response is an ACK; client.py polls.
        """
        payload = data if isinstance(data, list) else [data]
        url = self._config.http_base_url
        per_request_timeout = (options.timeout if options else None) or self._config.timeout
        cancel_event = options.cancel_event if options else None
        resendable = all(can_resend(task) for task in payload)
        has_async_submission = any(is_deduped_async_submission(task) for task in payload)
        attempts = 0
        # Whether a failed attempt may have reached the server.
        may_have_arrived = False

        async def attempt() -> WireFrame:
            nonlocal attempts, may_have_arrived
            attempts += 1
            try:
                return await self._do_post(
                    url, payload, per_request_timeout, cancel_event, resent=may_have_arrived,
                )
            except BaseException as error:
                if not (_was_refused(error) or _was_turned_down(error) or _never_reached_server(error)):
                    may_have_arrived = True
                raise

        def should_retry(error: BaseException) -> bool:
            if resendable:
                return self._should_retry(error)
            return _was_refused(error) or _never_reached_server(error)

        try:
            return await with_retry(
                attempt,
                max_retries=self._config.max_retries,
                retry_delay_ms=self._config.retry_delay,
                retry_strategy=self._config.retry_strategy,
                cancel_event=cancel_event,
                should_retry=should_retry,
                on_retry=self._log_retry,
                min_delay_ms=(
                    round(ASYNC_RESEND_MIN_AGE_SECONDS * 1000) if has_async_submission else 0
                ),
                # A refusal that names a wait gets it, since an earlier attempt is refused again.
                wait_for=_named_wait_ms,
            )
        except (TimeoutError, aiohttp.ClientError, RunwareError) as exc:
            failure = self._as_runware_error(exc, per_request_timeout, attempts)
            # A resent async submission whose first attempt may have arrived
            # can be running even when every resend failed.
            unknown_outcome = (
                may_have_arrived and has_async_submission if resendable else _may_have_run(exc)
            )
            aborted = is_runware_error(exc) and exc.code == "aborted"
            if unknown_outcome and not aborted:
                _ = mark_reply_lost(mark_may_still_run(failure, payload))
            if failure is exc:
                raise
            raise failure from exc

    @staticmethod
    def _as_runware_error(error: BaseException, timeout_ms: int, attempts: int) -> RunwareError:
        if isinstance(error, RunwareError):
            return error
        if isinstance(error, TimeoutError):
            retried = f" (gave up after {attempts} attempts)" if attempts > 1 else ""
            return create_runware_error(
                "timeout", f"REST request timed out after {timeout_ms}ms{retried}",
            )
        return create_runware_error("connectionFailed", f"The connection to the API failed: {error}")

    async def _do_post(
        self,
        url: str,
        payload: list[LoosePayload],
        timeout_ms: int,
        cancel_event: asyncio.Event | None,
        *,
        resent: bool = False,
    ) -> WireFrame:
        session = await self._ensure_session()
        timeout = aiohttp.ClientTimeout(total=timeout_ms / 1000.0)

        async def do_request() -> WireFrame:
            self._config.log.send(json.dumps(payload, default=str))
            async with session.post(
                url,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self._config.api_key}",
                    "User-Agent": user_agent(self._config.user_agent_prefix),
                },
                json=payload,
                timeout=timeout,
            ) as response:
                if not response.ok:
                    body_text = await response.text()
                    body: object | None
                    try:
                        body = cast(object, json.loads(body_text))
                    except json.JSONDecodeError:
                        body = None

                    ack = _conflicts_as_ack(body, payload) if resent else None
                    if ack is not None:
                        return ack

                    context_task_type: str | None = None
                    context_model: str | None = None
                    first_task = payload[0] if payload else None
                    if first_task:
                        context_task_type = first_task.get("taskType")
                        context_model = first_task.get("model")

                    if body:
                        err = parse_api_error(
                            body,
                            task_type=context_task_type,
                            model=context_model,
                        )
                        err.status_code = response.status
                        if err.retry_after is None:
                            err.retry_after = parse_retry_after(response.headers.get("Retry-After"))
                        if err.code == "timeout":
                            _outcome_unknown.add(err)
                        raise err

                    if response.status == 401:
                        raise create_runware_error(
                            "invalidApiKey",
                            (
                                f"Authentication failed: invalid API key "
                                f"(HTTP 401 {response.reason or ''})"
                            ),
                            status_code=401,
                        )

                    failure = create_runware_error(
                        "httpError",
                        f"HTTP {response.status}: {response.reason or ''}",
                        status_code=response.status,
                    )
                    if response.status >= 500 and response.status not in _REFUSED_STATUS:
                        _outcome_unknown.add(failure)
                    raise failure

                try:
                    # aiohttp.json() is untyped (returns Any). Narrow at the
                    # boundary; downstream code reads data/errors against the
                    # WireFrame shape.
                    body_json = cast(WireFrame, await response.json())
                except (
                    aiohttp.ContentTypeError,
                    json.JSONDecodeError,
                    ValueError,
                ) as exc:
                    failure = create_runware_error(
                        "parseError",
                        (
                            f"Server returned HTTP {response.status} with a "
                            f"non-JSON body ({type(exc).__name__})"
                        ),
                        status_code=response.status,
                    )
                    # The API took the request, so the task may have run.
                    _outcome_unknown.add(failure)
                    raise failure from exc
                self._config.log.receive(json.dumps(body_json, default=str))
                ack = _conflicts_as_ack(body_json, payload) if resent else None
                return ack if ack is not None else body_json

        if cancel_event is None:
            return await do_request()

        request_task = asyncio.create_task(do_request())
        cancel_task = asyncio.create_task(cancel_event.wait())
        try:
            done, _pending = await asyncio.wait(
                {request_task, cancel_task}, return_when=asyncio.FIRST_COMPLETED
            )
            if cancel_task in done:
                request_task.cancel()
                raise create_runware_error("aborted", "Request aborted")
            cancel_task.cancel()
            return request_task.result()
        except asyncio.CancelledError:
            request_task.cancel()
            cancel_task.cancel()
            raise

    @staticmethod
    def _should_retry(error: BaseException) -> bool:
        if is_runware_error(error) and error.code == "aborted":
            return False
        if isinstance(error, TimeoutError):
            return True
        if (
            is_runware_error(error)
            and error.status_code is not None
            and _is_retryable_status(error.status_code)
        ):
            return True
        # Connection-level failures (TCP reset, DNS, etc.) AND payload-level
        # failures (mid-body truncation, chunked-encoding errors). Both are
        # transient and benefit from a retry.
        return isinstance(
            error, (aiohttp.ClientConnectionError, aiohttp.ClientPayloadError),
        )

    def _log_retry(self, error: BaseException, attempt: int, delay_ms: int) -> None:
        reason = "unknown"
        if isinstance(error, TimeoutError):
            reason = "timeout"
        elif is_runware_error(error) and error.status_code is not None:
            reason = f"HTTP {error.status_code}"
        elif isinstance(error, aiohttp.ClientConnectionError):
            reason = "connection error"
        max_retries = self._config.max_retries
        self._config.log.retry(
            f"Retrying after {reason}, attempt {attempt}/{max_retries} in {delay_ms}ms",
        )
