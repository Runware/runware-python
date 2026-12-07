"""
What the REST transport sends again after a failure.

The server dedupes reads and, for most task types, async submissions, so those
are sent again after any failure. Anything else (sync inference, uploads, async
text and audio) is sent again only when the request certainly did not reach
the server, since a repeat would run and bill it again.
"""

from __future__ import annotations

import asyncio
from typing import Any, cast

import aiohttp
import pytest
from aiohttp.client_reqrep import ConnectionKey

from runware import LogEntry, RuntimeDependencies, RunwareError
from runware.config import create_config
from runware.transport.rest import RestTransport
from runware.types.transport import RequestOptions

from ._mocks import MockResponse, MockSession

URL = "https://api.runware.ai/v1"

SYNC_TASK: dict[str, Any] = {
    "taskType": "imageInference",
    "taskUUID": "s1",
    "model": "x",
    "deliveryMethod": "sync",
}
ASYNC_TASK: dict[str, Any] = {
    "taskType": "imageInference",
    "taskUUID": "a1",
    "model": "x",
    "deliveryMethod": "async",
}
READ_TASK: dict[str, Any] = {"taskType": "getResponse", "taskUUID": "r1"}


def _no_jitter_randint(_low: int, _high: int) -> int:
    return 0


@pytest.fixture(autouse=True)
def _no_jitter(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("runware.utils.retry.random.randint", _no_jitter_randint)


def _conflict(task_uuid: str) -> dict[str, Any]:
    return {"code": "conflictTaskUUID", "message": "Conflicting taskUUID", "taskUUID": task_uuid}


def _transport(session: MockSession, retries: list[str] | None = None, **overrides: object) -> RestTransport:
    def sink(entry: LogEntry) -> None:
        if retries is not None and entry.category == "retry":
            retries.append(entry.message)

    settings: dict[str, object] = {
        "transport": "rest",
        "timeout": 20,
        "max_retries": 3,
        "retry_delay": 1,
        "retry_strategy": "linear",
        "debug": True,
        "log_sink": sink,
        "dependencies": RuntimeDependencies(session=cast(aiohttp.ClientSession, cast(object, session))),
    }
    return RestTransport(create_config(api_key="k", **{**settings, **overrides}))


def _timed_out() -> MockResponse:
    return MockResponse(status=200, exception=TimeoutError())


def _reply(status: int, payload: object) -> MockResponse:
    return MockResponse(status=status, payload=payload)


def _connector_error(*, dns: bool = False) -> MockResponse:
    key = ConnectionKey("api.runware.ai", 443, True, True, None, None, None, "api.runware.ai")
    error_type = aiohttp.ClientConnectorDNSError if dns else aiohttp.ClientConnectorError
    return MockResponse(status=200, exception=error_type(key, OSError(61, "Connection refused")))


def _session(*responses: MockResponse) -> MockSession:
    session = MockSession()
    for response in responses:
        session.add("POST", URL, response)
    return session


async def _failure(sending: Any) -> RunwareError:
    with pytest.raises(RunwareError) as exc_info:
        await sending
    return exc_info.value


class TestATaskThatMayRunTwice:
    @pytest.mark.asyncio
    async def test_is_not_sent_again_after_its_own_timeout_and_the_error_names_it(self) -> None:
        session = _session(_timed_out())

        error = await _failure(_transport(session).send_request([SYNC_TASK]))

        assert session.count("POST", URL) == 1
        assert error.code == "timeout"
        assert error.retryable is False
        assert error.task_uuid == "s1"
        assert error.task_type == "imageInference"
        assert str(error).startswith("REST request timed out after 20ms. The task may still be running")
        assert "getTaskDetails for s1" in str(error)

    @pytest.mark.asyncio
    async def test_a_task_with_no_delivery_method_counts_as_sync(self) -> None:
        session = _session(_timed_out())

        _ = await _failure(_transport(session).send_request([{"taskType": "imageUpload", "taskUUID": "u1", "image": "x"}]))

        assert session.count("POST", URL) == 1

    @pytest.mark.asyncio
    @pytest.mark.parametrize("task_type", ["textInference", "audioInference"])
    async def test_an_async_text_or_audio_task_counts_as_one(self, task_type: str) -> None:
        session = _session(_timed_out())

        error = await _failure(_transport(session).send_request([{**ASYNC_TASK, "taskType": task_type}]))

        assert session.count("POST", URL) == 1
        assert error.retryable is False

    @pytest.mark.asyncio
    async def test_is_not_sent_again_after_a_5xx_with_no_body(self) -> None:
        session = _session(_reply(502, None))

        error = await _failure(_transport(session).send_request([SYNC_TASK]))

        assert session.count("POST", URL) == 1
        assert error.retryable is False
        assert error.task_uuid == "s1"

    @pytest.mark.asyncio
    async def test_is_not_sent_again_after_a_timeout_the_server_reports(self) -> None:
        reply = {"errors": [{"code": "failedProviderTimeout", "message": "Provider timed out"}]}
        session = _session(_reply(504, reply))

        error = await _failure(_transport(session).send_request([SYNC_TASK]))

        assert session.count("POST", URL) == 1
        assert error.code == "timeout"
        assert error.retryable is False
        assert "getTaskDetails for s1" in str(error)

    @pytest.mark.asyncio
    async def test_a_failure_the_server_reports_is_kept_as_is(self) -> None:
        session = _session(_reply(502, {"errors": [{"code": "providerBadGateway", "message": "bad gateway"}]}))

        error = await _failure(_transport(session).send_request([SYNC_TASK]))

        assert session.count("POST", URL) == 1
        assert str(error) == "bad gateway"
        assert error.retryable is True

    @pytest.mark.asyncio
    async def test_is_not_sent_again_after_a_disconnect_that_may_have_come_after_sending(self) -> None:
        disconnect = aiohttp.ServerDisconnectedError()
        session = _session(MockResponse(status=200, exception=disconnect))

        error = await _failure(_transport(session).send_request([SYNC_TASK]))

        assert session.count("POST", URL) == 1
        assert error.code == "connection"
        assert error.retryable is False
        assert str(error).startswith("The connection to the API failed: Server disconnected. The task may")
        assert error.__cause__ is disconnect

    @pytest.mark.asyncio
    async def test_a_batch_counts_as_one_when_any_task_in_it_does(self) -> None:
        session = _session(_timed_out())

        error = await _failure(_transport(session).send_request([ASYNC_TASK, SYNC_TASK]))

        assert session.count("POST", URL) == 1
        assert error.task_uuid is None
        assert "Read its result with getResponse or getTaskDetails for a1, s1." in str(error)

    @pytest.mark.asyncio
    @pytest.mark.parametrize("status", [408, 429])
    async def test_is_sent_again_after_a_refusal(self, status: int) -> None:
        session = _session(
            _reply(status, {"errors": [{"code": "refused", "message": "refused"}]}),
            _reply(200, {"data": [{"taskUUID": "s1", "imageURL": "x.jpg"}]}),
        )

        result = await _transport(session).send_request([SYNC_TASK])

        assert session.count("POST", URL) == 2
        assert result.get("data") == [{"taskUUID": "s1", "imageURL": "x.jpg"}]

    @pytest.mark.asyncio
    async def test_waits_the_retry_after_a_refusal_names_before_sending_again(self) -> None:
        session = _session(
            _reply(429, {"errors": [{"code": "serviceOverloaded", "message": "busy", "retryAfter": 0.05}]}),
            _reply(200, {"data": [{"taskUUID": "s1", "imageURL": "x.jpg"}]}),
        )
        retries: list[str] = []

        _ = await _transport(session, retries).send_request([SYNC_TASK])

        assert retries == ["Retrying after HTTP 429, attempt 1/3 in 50ms"]

    @pytest.mark.asyncio
    async def test_takes_the_wait_from_the_retry_after_header_when_the_error_has_none(self) -> None:
        refused = MockResponse(
            status=429,
            payload={"errors": [{"code": "serviceOverloaded", "message": "busy"}]},
            headers={"Retry-After": "0"},
        )
        session = _session(refused, refused, refused, refused)

        error = await _failure(_transport(session).send_request([SYNC_TASK]))

        assert session.count("POST", URL) == 4
        assert error.api_code == "serviceOverloaded"
        assert error.retry_after == 0

    @pytest.mark.asyncio
    @pytest.mark.parametrize("dns", [False, True])
    async def test_is_sent_again_when_the_connection_never_opened(self, dns: bool) -> None:
        session = _session(
            _connector_error(dns=dns),
            _reply(200, {"data": [{"taskUUID": "s1", "imageURL": "x.jpg"}]}),
        )

        _ = await _transport(session).send_request([SYNC_TASK])

        assert session.count("POST", URL) == 2

    @pytest.mark.asyncio
    async def test_is_not_sent_again_when_the_body_stops_arriving(self) -> None:
        session = _session(MockResponse(status=200, exception=aiohttp.ClientPayloadError("cut")))

        error = await _failure(_transport(session).send_request([SYNC_TASK]))

        assert session.count("POST", URL) == 1
        assert error.code == "connection"
        assert error.retryable is False

    @pytest.mark.asyncio
    @pytest.mark.parametrize("status", [521, 522, 523, 525, 526])
    async def test_is_sent_again_after_a_status_that_never_reached_the_api(self, status: int) -> None:
        session = _session(_reply(status, None), _reply(200, {"data": [{"taskUUID": "s1"}]}))

        _ = await _transport(session).send_request([SYNC_TASK])

        assert session.count("POST", URL) == 2

    @pytest.mark.asyncio
    async def test_a_request_that_never_reached_the_api_on_any_attempt_is_not_reported_as_running(
        self,
    ) -> None:
        session = _session(_reply(521, None))

        error = await _failure(_transport(session).send_request([SYNC_TASK]))

        assert session.count("POST", URL) == 4
        assert "may still be running" not in str(error)
        assert error.task_uuid is None

    @pytest.mark.asyncio
    @pytest.mark.parametrize("status", [520, 524])
    async def test_is_not_sent_again_after_a_status_that_may_come_after_the_api_took_it(
        self, status: int,
    ) -> None:
        session = _session(_reply(status, None))

        error = await _failure(_transport(session).send_request([SYNC_TASK]))

        assert session.count("POST", URL) == 1
        assert error.retryable is False

    @pytest.mark.asyncio
    async def test_a_connection_that_never_opened_is_retryable_since_nothing_ran(self) -> None:
        session = _session(_connector_error())

        error = await _failure(_transport(session).send_request([SYNC_TASK]))

        assert session.count("POST", URL) == 4
        assert error.code == "connection"
        assert error.retryable is True
        assert "getTaskDetails" not in str(error)


class TestATaskThatCanBeSentAgain:
    @pytest.mark.asyncio
    @pytest.mark.parametrize("task_type", ["getResponse", "getTaskDetails", "modelSearch", "accountManagement"])
    async def test_a_read_is_sent_again_after_its_timeout(self, task_type: str) -> None:
        retries: list[str] = []
        session = _session(_timed_out(), _reply(200, {"data": [{"taskUUID": "r1"}]}))

        _ = await _transport(session, retries).send_request([{"taskType": task_type, "taskUUID": "r1"}])

        assert session.count("POST", URL) == 2
        assert retries == ["Retrying after timeout, attempt 1/3 in 1ms"]

    @pytest.mark.asyncio
    async def test_a_resent_async_submission_takes_conflict_task_uuid_as_its_ack(self) -> None:
        session = _session(_timed_out(), _reply(400, {"errors": [_conflict("a1")]}))

        result = await _transport(session, retry_delay=0).send_request([ASYNC_TASK])

        assert session.count("POST", URL) == 2
        assert result == {"data": [{"taskType": "imageInference", "taskUUID": "a1"}]}

    @pytest.mark.asyncio
    async def test_the_replys_own_rows_stay_next_to_the_ack(self) -> None:
        reply = {"data": [{"taskType": "imageInference", "taskUUID": "a2"}], "errors": [_conflict("a1")]}
        session = _session(_timed_out(), _reply(200, reply))

        result = await _transport(session, retry_delay=0).send_request([ASYNC_TASK, {**ASYNC_TASK, "taskUUID": "a2"}])

        assert result == {
            "data": [
                {"taskType": "imageInference", "taskUUID": "a2"},
                {"taskType": "imageInference", "taskUUID": "a1"},
            ],
        }

    @pytest.mark.asyncio
    async def test_a_repeated_conflict_gives_one_ack(self) -> None:
        session = _session(_timed_out(), _reply(400, {"errors": [_conflict("a1"), _conflict("a1")]}))

        result = await _transport(session, retry_delay=0).send_request([ASYNC_TASK])

        assert result == {"data": [{"taskType": "imageInference", "taskUUID": "a1"}]}

    @pytest.mark.asyncio
    async def test_an_async_submission_waits_a_second_before_it_is_sent_again_also_next_to_a_read(self) -> None:
        retries: list[str] = []
        session = _session(_timed_out(), _reply(200, {"data": [{"taskType": "imageInference", "taskUUID": "a1"}]}))

        _ = await _transport(session, retries, retry_delay=0).send_request([READ_TASK, ASYNC_TASK])

        assert retries == ["Retrying after timeout, attempt 1/3 in 1000ms"]

    @pytest.mark.asyncio
    async def test_a_read_is_sent_again_when_the_body_stops_arriving(self) -> None:
        session = _session(
            MockResponse(status=200, exception=aiohttp.ClientPayloadError("cut")),
            _reply(200, {"data": [{"taskUUID": "r1"}]}),
        )

        _ = await _transport(session).send_request([READ_TASK])

        assert session.count("POST", URL) == 2

    @pytest.mark.asyncio
    async def test_an_async_submission_may_be_running_when_every_resend_failed(self) -> None:
        refused = _reply(429, {"errors": [{"code": "rateLimitExceeded", "message": "slow down"}]})
        session = _session(_timed_out(), refused)

        error = await _failure(_transport(session, retry_delay=0).send_request([ASYNC_TASK]))

        assert session.count("POST", URL) == 4
        assert error.retryable is False
        assert error.task_uuid == "a1"
        assert "getResponse for a1" in str(error)

    @pytest.mark.asyncio
    async def test_an_async_submission_that_never_reached_the_api_stays_retryable(self) -> None:
        refused = _reply(429, {"errors": [{"code": "rateLimitExceeded", "message": "slow down"}]})
        session = _session(refused)

        error = await _failure(_transport(session, retry_delay=0).send_request([ASYNC_TASK]))

        assert session.count("POST", URL) == 4
        assert error.retryable is True
        assert str(error) == "slow down"

    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        ("status", "body"),
        [
            (400, {"errors": [{"code": "invalidWidth", "message": "Invalid width", "parameter": "width"}]}),
            (402, {"errors": [{"code": "insufficientCredits", "message": "Not enough credits"}]}),
        ],
    )
    async def test_an_async_submission_the_api_turned_down_is_reported_as_it_is(
        self, status: int, body: dict[str, Any],
    ) -> None:
        session = _session(_reply(status, body))

        error = await _failure(_transport(session, retry_delay=0).send_request([ASYNC_TASK]))

        assert session.count("POST", URL) == 1
        assert str(error) == body["errors"][0]["message"]
        assert error.task_uuid is None

    @pytest.mark.asyncio
    async def test_an_async_submission_may_be_running_after_a_500_whose_resends_failed(self) -> None:
        refused = _reply(429, {"errors": [{"code": "rateLimitExceeded", "message": "slow down"}]})
        session = _session(_reply(500, None), refused)

        error = await _failure(_transport(session, retry_delay=0).send_request([ASYNC_TASK]))

        assert error.retryable is False
        assert "getResponse for a1" in str(error)

    @pytest.mark.asyncio
    async def test_an_async_submission_cloudflare_could_not_deliver_stays_retryable(self) -> None:
        session = _session(_reply(521, None))

        error = await _failure(_transport(session, retry_delay=0).send_request([ASYNC_TASK]))

        assert session.count("POST", URL) == 4
        assert "may still be running" not in str(error)

    @pytest.mark.asyncio
    async def test_a_read_that_failed_every_time_stays_retryable(self) -> None:
        refused = _reply(429, {"errors": [{"code": "rateLimitExceeded", "message": "slow down"}]})
        session = _session(_timed_out(), refused)

        error = await _failure(_transport(session).send_request([READ_TASK]))

        assert error.retryable is True
        assert str(error) == "slow down"

    @pytest.mark.asyncio
    async def test_a_timeout_reports_how_many_attempts_it_took(self) -> None:
        session = _session(_timed_out())

        error = await _failure(_transport(session).send_request([READ_TASK]))

        assert session.count("POST", URL) == 4
        assert str(error) == "REST request timed out after 20ms (gave up after 4 attempts)"
        assert error.retryable is True

    @pytest.mark.asyncio
    async def test_an_abort_during_the_wait_before_a_resend_is_an_abort(self) -> None:
        cancel = asyncio.Event()
        session = _session(_timed_out())
        _ = asyncio.get_running_loop().call_later(0.2, cancel.set)

        error = await _failure(
            _transport(session, retry_delay=0).send_request([ASYNC_TASK], RequestOptions(cancel_event=cancel)),
        )

        assert session.count("POST", URL) == 1
        assert error.code == "aborted"


class TestAConflictThatStaysAnError:
    @pytest.mark.asyncio
    async def test_on_the_first_attempt_the_caller_reused_a_task_uuid(self) -> None:
        session = _session(_reply(400, {"errors": [_conflict("a1")]}))

        error = await _failure(_transport(session).send_request([ASYNC_TASK]))

        assert session.count("POST", URL) == 1
        assert "Conflicting taskUUID" in str(error)

    @pytest.mark.asyncio
    async def test_in_a_200_reply_to_the_first_attempt(self) -> None:
        reply = {"data": [], "errors": [_conflict("a1")]}
        session = _session(_reply(200, reply))

        result = await _transport(session).send_request([ASYNC_TASK])

        assert result == reply

    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        "first",
        [
            _reply(429, {"errors": [{"code": "rateLimitExceeded", "message": "slow down"}]}),
            _connector_error(),
        ],
        ids=["after a 429", "after a connection that never opened"],
    )
    async def test_after_a_first_attempt_that_never_reached_the_server(self, first: MockResponse) -> None:
        session = _session(first, _reply(400, {"errors": [_conflict("a1")]}))

        error = await _failure(_transport(session, retry_delay=0).send_request([ASYNC_TASK]))

        assert session.count("POST", URL) == 2
        assert "Conflicting taskUUID" in str(error)

    @pytest.mark.asyncio
    async def test_when_another_error_comes_with_it(self) -> None:
        other = {"code": "invalidWidth", "message": "Invalid width", "taskUUID": "a2"}
        session = _session(_timed_out(), _reply(400, {"errors": [_conflict("a1"), other]}))

        error = await _failure(
            _transport(session, retry_delay=0).send_request([ASYNC_TASK, {**ASYNC_TASK, "taskUUID": "a2"}]),
        )

        assert "Conflicting taskUUID" in str(error)

    @pytest.mark.asyncio
    async def test_when_an_entry_is_not_an_error_object(self) -> None:
        session = _session(_timed_out(), _reply(400, {"errors": [_conflict("a1"), "conflict"]}))

        _ = await _failure(_transport(session, retry_delay=0).send_request([ASYNC_TASK]))

    @pytest.mark.asyncio
    async def test_when_the_reply_carries_no_error_at_all(self) -> None:
        session = _session(_timed_out(), _reply(400, {"errors": []}))

        with pytest.raises(RunwareError):
            _ = await _transport(session, retry_delay=0).send_request([ASYNC_TASK])

    @pytest.mark.asyncio
    async def test_for_a_task_that_is_not_an_async_submission(self) -> None:
        session = _session(_timed_out(), _reply(400, {"errors": [_conflict("r1")]}))

        error = await _failure(_transport(session).send_request([READ_TASK]))

        assert "Conflicting taskUUID" in str(error)
