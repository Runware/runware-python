"""
Errors raised after a task was submitted.

When the task may still be running, the error carries `retryable=False`, the
taskUUID and where to read the result, so code that retries on `retryable`
never runs it twice. A task that certainly did not run keeps its own flag.
"""

from __future__ import annotations

import asyncio
import contextlib
import json
from collections.abc import Callable
from typing import Any, cast

import aiohttp
import pytest

from runware import RunOptions, RuntimeDependencies, Runware, RunwareError

from ._mocks import MockResponse, MockSession
from .test_ws_reconnect import IMAGE_PARAMS, FakeConnection, FakeServer, _client, _wait_for


def _rest_client(session: MockSession) -> Runware:
    return Runware(
        api_key="k",
        transport="rest",
        max_retries=1,
        retry_delay=1,
        dependencies=RuntimeDependencies(session=cast(aiohttp.ClientSession, cast(object, session))),
    )


class _Sequenced(MockSession):
    """Answers the submission with `first`, and every later POST with `then`."""

    def __init__(self, first: MockResponse, then: MockResponse) -> None:
        super().__init__()
        self._first: MockResponse = first
        self._then: MockResponse = then
        self.calls: int = 0

    def _take(self, method: str, url: str, **kwargs: Any) -> MockResponse:
        self.calls += 1
        return self._first if self.calls == 1 else self._then


def _ack(task_uuid: str, **extra: Any) -> MockResponse:
    return MockResponse(status=200, payload={"data": [{"taskType": "imageInference", "taskUUID": task_uuid, **extra}]})


async def _failure(running: Any) -> RunwareError:
    with pytest.raises(RunwareError) as exc_info:
        await running
    return exc_info.value


class TestARestPollThatFails:
    @pytest.mark.asyncio
    async def test_a_network_error_while_polling_may_leave_the_task_running(self) -> None:
        session = _Sequenced(_ack("pa1"), MockResponse(status=200, exception=aiohttp.ServerDisconnectedError()))

        error = await _failure(_rest_client(session).run({**IMAGE_PARAMS, "taskUUID": "pa1"}))

        assert error.retryable is False
        assert error.task_uuid == "pa1"
        assert "getResponse for pa1" in str(error)

    @pytest.mark.asyncio
    async def test_a_sync_task_handed_off_to_polling_is_reported_the_same_way(self) -> None:
        session = _Sequenced(_ack("ps1", status="processing"), MockResponse(status=200, exception=TimeoutError()))

        error = await _failure(
            _rest_client(session).run({**IMAGE_PARAMS, "taskUUID": "ps1", "deliveryMethod": "sync"}),
        )

        assert error.retryable is False
        assert "getResponse for ps1" in str(error)

    @pytest.mark.asyncio
    async def test_a_sync_task_whose_reply_is_not_json_may_have_run(self) -> None:
        not_json = MockResponse(status=200, payload=json.JSONDecodeError("Expecting value", "", 0))
        session = _Sequenced(not_json, not_json)

        error = await _failure(
            _rest_client(session).run({**IMAGE_PARAMS, "taskUUID": "sync-parse", "deliveryMethod": "sync"}),
        )

        assert error.retryable is False
        assert error.task_uuid == "sync-parse"

    @pytest.mark.asyncio
    async def test_an_abort_while_polling_is_not_reported_as_a_task_that_may_be_running(self) -> None:
        cancel = asyncio.Event()

        class _AbortedPoll(MockSession):
            def __init__(self) -> None:
                super().__init__()
                self.calls: int = 0

            def _take(self, method: str, url: str, **kwargs: Any) -> MockResponse:
                self.calls += 1
                if self.calls == 1:
                    return _ack("poll-abort")
                cancel.set()
                return MockResponse(status=200, payload={"data": [{"taskUUID": "poll-abort", "status": "processing"}]})

        error = await _failure(
            _rest_client(_AbortedPoll()).run(
                {**IMAGE_PARAMS, "taskUUID": "poll-abort"}, RunOptions(cancel_event=cancel),
            ),
        )

        assert error.code == "aborted"
        assert "may still be running" not in str(error)

    @pytest.mark.asyncio
    async def test_an_abort_is_not_reported_as_a_task_that_may_be_running(self) -> None:
        class _Hanging(MockSession):
            def _take(self, method: str, url: str, **kwargs: Any) -> MockResponse:
                class _Response(MockResponse):
                    async def __aenter__(self) -> MockResponse:
                        await asyncio.sleep(3600)
                        return self

                return _Response(status=200)

        cancel = asyncio.Event()
        running = asyncio.create_task(
            _rest_client(_Hanging()).run({**IMAGE_PARAMS, "taskUUID": "abort-1"}, RunOptions(cancel_event=cancel)),
        )
        await asyncio.sleep(0.01)
        cancel.set()

        error = await _failure(running)

        assert error.code == "aborted"
        assert "may still be running" not in str(error)


def _acknowledge(server: FakeServer, *, polls: str | None = None) -> None:
    def handler(task: dict[str, Any], conn: FakeConnection) -> None:
        if task["taskType"] == "imageInference":
            conn.deliver({"data": [{"taskType": "imageInference", "taskUUID": task["taskUUID"]}]})
        elif polls is not None:
            conn.deliver({"data": [{"taskType": "getResponse", "taskUUID": task["taskUUID"], "status": polls}]})

    server.handler = handler


class TestATaskCutOffByTheConnection:
    @pytest.mark.asyncio
    async def test_a_sync_task_in_flight_at_disconnect_may_be_running(self) -> None:
        server = FakeServer()
        client = _client(server)
        await client.connect()
        running = asyncio.create_task(client.run({**IMAGE_PARAMS, "taskUUID": "ws1", "deliveryMethod": "sync"}))
        await _wait_for(lambda: len(server.received) == 1)

        await client.disconnect()
        error = await _failure(running)

        assert error.retryable is False
        assert error.task_uuid == "ws1"
        assert "getTaskDetails for ws1" in str(error)

    @pytest.mark.asyncio
    async def test_an_acknowledged_async_task_at_disconnect_may_be_running(self) -> None:
        server = FakeServer()
        _acknowledge(server)
        client = _client(server)
        await client.connect()
        running = asyncio.create_task(client.run({**IMAGE_PARAMS, "taskUUID": "ws2"}))
        await _wait_for(lambda: server.sent_on("getResponse") != [])

        await client.disconnect()
        error = await _failure(running)

        assert error.retryable is False
        assert "getResponse for ws2" in str(error)
        assert str(error).count("may still be running") == 1

    @pytest.mark.asyncio
    async def test_a_disconnect_between_two_polls_says_why_and_that_the_task_may_be_running(self) -> None:
        server = FakeServer()

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            row: dict[str, Any] = {"taskType": "imageInference", "taskUUID": task["taskUUID"]}
            if task["taskType"] == "getResponse":
                row.update(status="processing", progress=10)
            conn.deliver({"data": [row]})

        server.handler = handler
        client = _client(server)
        await client.connect()
        polled = asyncio.Event()
        running = asyncio.create_task(
            client.run({**IMAGE_PARAMS, "taskUUID": "ws8"}, RunOptions(on_progress=lambda _: polled.set())),
        )
        await polled.wait()
        await asyncio.sleep(0.1)  # the poller now sleeps until its next poll, 0.5 s after the first

        await client.disconnect()
        error = await _failure(running)

        assert error.retryable is False
        assert "Client disconnected" in str(error)
        assert "getResponse for ws8" in str(error)

    @pytest.mark.asyncio
    async def test_a_sent_sync_task_may_be_running_when_reconnecting_gives_up(self) -> None:
        server = FakeServer()
        client = _client(server, max_reconnect_attempts=2)
        await client.connect()
        running = asyncio.create_task(client.run({**IMAGE_PARAMS, "taskUUID": "ws3", "deliveryMethod": "sync"}))
        await _wait_for(lambda: len(server.received) == 1)
        server.down = True
        server.drop()

        error = await _failure(running)

        assert error.code == "connection"
        assert error.retryable is False
        assert error.task_uuid == "ws3"
        assert "Permanently disconnected after 2 reconnection attempts" in str(error)
        server.down = False
        await client.close()

    @pytest.mark.asyncio
    async def test_an_async_task_between_polls_may_be_running_when_reconnecting_gives_up(self) -> None:
        server = FakeServer()
        _acknowledge(server, polls="processing")
        client = _client(server, max_reconnect_attempts=2)
        await client.connect()
        running = asyncio.create_task(client.run({**IMAGE_PARAMS, "taskUUID": "ws7"}))
        await _wait_for(lambda: server.sent_on("getResponse") != [])
        server.down = True
        server.drop()

        error = await _failure(running)

        assert error.retryable is False
        assert "getResponse for ws7" in str(error)
        server.down = False
        await client.close()

    @pytest.mark.asyncio
    async def test_an_acknowledged_async_task_whose_held_poll_met_a_rejected_key_may_be_running(self) -> None:
        server = FakeServer()
        _acknowledge(server, polls="processing")
        client = _client(server, retry_delay=3000)
        await client.connect()
        running = asyncio.create_task(client.run({**IMAGE_PARAMS, "taskUUID": "acked-1"}))
        await _wait_for(lambda: server.sent_on("getResponse") != [])
        server.down = True
        server.drop()
        await asyncio.sleep(1.3)
        server.down = False
        server.reject_key = True
        with contextlib.suppress(RunwareError):
            await client.connect()

        error = await _failure(running)

        assert error.code == "auth"
        assert error.retryable is False
        assert "getResponse for acked-1" in str(error)
        await client.close()

    @pytest.mark.asyncio
    async def test_a_failure_the_task_reported_while_polling_is_kept_as_it_is(self) -> None:
        server = FakeServer()

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "imageInference":
                conn.deliver({"data": [{"taskType": "imageInference", "taskUUID": task["taskUUID"]}]})
            else:
                conn.deliver({"errors": [{
                    "code": "providerBadGateway", "message": "bad gateway", "taskUUID": task["taskUUID"],
                }]})

        server.handler = handler
        client = _client(server)

        error = await _failure(client.run({**IMAGE_PARAMS, "taskUUID": "ws-failed"}))

        assert str(error) == "bad gateway"
        assert error.retryable is True
        await client.close()

    @pytest.mark.asyncio
    async def test_a_request_held_at_disconnect_did_not_run(self) -> None:
        server = FakeServer()
        client = _client(server)
        await client.connect()
        server.down = True
        server.drop()
        await asyncio.sleep(0.05)
        assert client._ws_transport is not None
        frames: list[Any] = []
        client._ws_transport.subscribe_to_task("held", frames.append)
        await client._ws_transport.send_request({"taskType": "imageInference", "taskUUID": "held"})

        await client.disconnect()

        assert frames == [{"error": [{"code": "disconnected", "message": "Client disconnected", "taskUUID": "held"}]}]


def _row(task_uuid: str) -> dict[str, Any]:
    return {
        "taskType": "imageInference", "taskUUID": task_uuid, "imageUUID": "img-1",
        "imageURL": "https://im.runware.ai/x.jpg", "cost": 0.001,
    }


def _details(task_uuid: str, response: Any) -> MockResponse:
    return MockResponse(status=200, payload={
        "data": [{"taskType": "getTaskDetails", "taskUUID": task_uuid, "request": [], "response": response}],
    })


def _not_found(task_uuid: str) -> MockResponse:
    return MockResponse(status=400, payload={
        "errors": [{"code": "taskNotFound", "message": "No task found", "taskUUID": task_uuid}],
    })


def _running(task_uuid: str) -> MockResponse:
    return _details(task_uuid, None)


def _finished(task_uuid: str) -> MockResponse:
    return _details(task_uuid, {"data": [_row(task_uuid)], "errors": []})


def _empty(task_uuid: str) -> MockResponse:
    return _details(task_uuid, {"data": []})


class _ReplyLostThen(MockSession):
    """Drops the submission's reply, then answers each getTaskDetails in turn, repeating the last."""

    def __init__(self, answers: list[Callable[[str], MockResponse]]) -> None:
        super().__init__()
        self._answers: list[Callable[[str], MockResponse]] = answers
        self.calls: list[str] = []

    def _take(self, method: str, url: str, **kwargs: Any) -> MockResponse:
        task = cast(list[dict[str, Any]], kwargs["json"])[0]
        self.calls.append(task["taskType"])
        if task["taskType"] != "getTaskDetails":
            return MockResponse(status=200, exception=aiohttp.ServerDisconnectedError())
        reads = self.calls.count("getTaskDetails")
        return self._answers[min(reads, len(self._answers)) - 1](task["taskUUID"])


_SYNC_IMAGE: dict[str, Any] = {**IMAGE_PARAMS, "deliveryMethod": "sync"}


@pytest.mark.usefixtures("fake_clock")
class TestASyncTaskWhoseReplyWasLost:
    @pytest.mark.asyncio
    async def test_reads_back_the_result_over_rest_once_the_task_is_recorded(self) -> None:
        session = _ReplyLostThen([_not_found, _running, _empty, _finished])
        seen: list[Any] = []

        results = await _rest_client(session).run(
            {**_SYNC_IMAGE, "taskUUID": "lost-1"}, RunOptions(on_result=seen.append),
        )

        assert results == [_row("lost-1")]
        assert seen == [_row("lost-1")]
        assert session.calls == ["imageInference"] + ["getTaskDetails"] * 4

    @pytest.mark.asyncio
    async def test_fails_with_the_error_the_task_itself_recorded(self) -> None:
        # The recorded error may come without the taskUUID, which the SDK then fills in.
        def failed(task_uuid: str) -> MockResponse:
            return _details(task_uuid, {
                "data": [], "errors": [{"code": "inferenceError", "message": "The model failed"}],
            })

        error = await _failure(_rest_client(_ReplyLostThen([failed])).run({**_SYNC_IMAGE, "taskUUID": "lost-2"}))

        assert error.code == "provider"
        assert str(error) == "The model failed"
        assert error.task_uuid == "lost-2"

    @pytest.mark.asyncio
    async def test_gives_up_with_the_original_error_when_the_task_stays_unknown_for_30_s(
        self, fake_clock: dict[str, float],
    ) -> None:
        session = _ReplyLostThen([_not_found])
        started = fake_clock["now"]

        error = await _failure(_rest_client(session).run({**_SYNC_IMAGE, "taskUUID": "lost-3"}))

        assert error.retryable is False
        assert "getTaskDetails for lost-3" in str(error)
        # Reads at 1 s, 2.5 s, 4.75 s and on, slowing to one every 10 s, until 30 s have passed.
        assert session.calls.count("getTaskDetails") == 7
        assert 30 <= fake_clock["now"] - started < 32

    @pytest.mark.asyncio
    async def test_gives_up_with_the_original_error_at_the_deadline_while_the_task_still_runs(
        self, fake_clock: dict[str, float],
    ) -> None:
        started = fake_clock["now"]

        error = await _failure(
            _rest_client(_ReplyLostThen([_running])).run(
                {**_SYNC_IMAGE, "taskUUID": "lost-4"}, RunOptions(timeout=60_000),
            ),
        )

        assert error.retryable is False
        assert "getTaskDetails for lost-4" in str(error)
        assert fake_clock["now"] - started == pytest.approx(60, abs=0.01)

    @pytest.mark.asyncio
    async def test_gives_up_with_the_original_error_when_the_read_fails_for_another_reason(self) -> None:
        def rejected(_task_uuid: str) -> MockResponse:
            return MockResponse(status=401, payload={"errors": [{"code": "invalidApiKey", "message": "Invalid API key"}]})

        session = _ReplyLostThen([rejected])

        error = await _failure(_rest_client(session).run({**_SYNC_IMAGE, "taskUUID": "lost-5"}))

        assert "getTaskDetails for lost-5" in str(error)
        assert session.calls == ["imageInference", "getTaskDetails"]

    @pytest.mark.asyncio
    async def test_gives_up_at_the_deadline_when_a_read_hangs_retries_included(
        self, fake_clock: dict[str, float],
    ) -> None:
        reads: list[float] = []

        class _HangingReads(_ReplyLostThen):
            def _take(self, method: str, url: str, **kwargs: Any) -> MockResponse:
                task = cast(list[dict[str, Any]], kwargs["json"])[0]
                if task["taskType"] != "getTaskDetails":
                    return MockResponse(status=200, exception=aiohttp.ServerDisconnectedError())
                reads.append(fake_clock["now"])

                class _Response(MockResponse):
                    async def __aenter__(self) -> MockResponse:
                        await asyncio.sleep(3600)
                        return self

                return _Response(status=200)

        client = Runware(
            api_key="k", transport="rest", max_retries=3, retry_delay=1,
            dependencies=RuntimeDependencies(session=cast(aiohttp.ClientSession, cast(object, _HangingReads([])))),
        )

        error = await asyncio.wait_for(
            _failure(client.run({**_SYNC_IMAGE, "taskUUID": "lost-14"}, RunOptions(timeout=2000))), timeout=5,
        )

        assert error.retryable is False
        assert "getTaskDetails for lost-14" in str(error)
        assert len(reads) == 1

    @pytest.mark.asyncio
    async def test_stops_when_the_call_is_aborted_during_a_read(self) -> None:
        cancel = asyncio.Event()

        class _HangingRead(_ReplyLostThen):
            def _take(self, method: str, url: str, **kwargs: Any) -> MockResponse:
                task = cast(list[dict[str, Any]], kwargs["json"])[0]
                if task["taskType"] != "getTaskDetails":
                    return MockResponse(status=200, exception=aiohttp.ServerDisconnectedError())

                class _Response(MockResponse):
                    async def __aenter__(self) -> MockResponse:
                        cancel.set()
                        await asyncio.sleep(3600)
                        return self

                return _Response(status=200)

        running = _rest_client(_HangingRead([])).run(
            {**_SYNC_IMAGE, "taskUUID": "lost-6"}, RunOptions(cancel_event=cancel),
        )

        error = await _failure(running)

        assert error.code == "aborted"

    @pytest.mark.asyncio
    @pytest.mark.parametrize("params", [
        {**_SYNC_IMAGE, "numberResults": 2},
        {"taskType": "textInference", "model": "x:1@1", "deliveryMethod": "async"},
        {"taskType": "controlNetPreprocess", "model": "x:1@1", "deliveryMethod": "sync"},
    ], ids=["several results", "async text", "a type the server does not record"])
    async def test_leaves_to_the_caller(self, params: dict[str, Any]) -> None:
        session = _ReplyLostThen([_finished])

        error = await _failure(_rest_client(session).run({**params, "taskUUID": "lost-7"}))

        assert error.retryable is False
        assert "getTaskDetails" not in session.calls


class TestASyncTaskWhoseReplyWasLostOnTheRealClock:
    @pytest.mark.asyncio
    async def test_does_not_read_back_a_sync_task_that_reached_the_timeout_of_the_call(self) -> None:
        calls: list[str] = []

        # aiohttp enforces the timeout, which the mock session ignores, so
        # every request fails as aiohttp would once 300 ms have passed.
        class _TimingOut(MockSession):
            def _take(self, method: str, url: str, **kwargs: Any) -> MockResponse:
                calls.append(cast(list[dict[str, Any]], kwargs["json"])[0]["taskType"])

                class _Response(MockResponse):
                    async def __aenter__(self) -> MockResponse:
                        await asyncio.sleep(0.35)
                        raise TimeoutError

                return _Response(status=200)

        error = await _failure(
            _rest_client(_TimingOut()).run({**_SYNC_IMAGE, "taskUUID": "lost-9"}, RunOptions(timeout=300)),
        )

        assert error.code == "timeout"
        assert calls == ["imageInference"]

    @pytest.mark.asyncio
    async def test_reads_back_a_sync_task_cut_off_by_a_dropped_connection_over_the_new_socket(self) -> None:
        server = FakeServer()

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "getTaskDetails":
                conn.deliver({"data": [{
                    "taskType": "getTaskDetails", "taskUUID": task["taskUUID"], "request": [],
                    "response": {"data": [_row(task["taskUUID"])]},
                }]})
            elif conn.id == 1:
                conn.drop()

        server.handler = handler
        client = _client(server)

        results = await asyncio.wait_for(client.run({**_SYNC_IMAGE, "taskUUID": "lost-10"}), timeout=10)

        assert results == [_row("lost-10")]
        assert server.sent_on("imageInference") == [1]
        assert server.sent_on("getTaskDetails") == [2]
        await client.close()

    @pytest.mark.asyncio
    async def test_stops_reading_back_after_close(self) -> None:
        session = _ReplyLostThen([_running])
        client = _rest_client(session)
        running = asyncio.create_task(client.run({**_SYNC_IMAGE, "taskUUID": "lost-17"}))
        await asyncio.sleep(0.3)

        await client.close()
        error = await asyncio.wait_for(_failure(running), timeout=5)

        assert "getTaskDetails for lost-17" in str(error)
        assert "getTaskDetails" not in session.calls

    @pytest.mark.asyncio
    async def test_keeps_an_error_the_server_answered_over_websocket_as_it_is(self) -> None:
        server = FakeServer()

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "getTaskDetails":
                conn.deliver({"data": [{
                    "taskType": "getTaskDetails", "taskUUID": task["taskUUID"], "request": [],
                    "response": {"data": [_row(task["taskUUID"])]},
                }]})
                return
            conn.deliver({"errors": [{"code": "invalidWidth", "message": "Invalid width", "taskUUID": task["taskUUID"]}]})

        server.handler = handler
        client = _client(server)

        error = await asyncio.wait_for(_failure(client.run({**_SYNC_IMAGE, "taskUUID": "lost-13"})), timeout=10)

        assert error.code == "validation"
        assert server.sent_on("getTaskDetails") == []
        await client.close()

    @pytest.mark.asyncio
    async def test_stops_over_websocket_when_the_call_is_cancelled_during_a_read(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: conn.drop() if conn.id == 1 and task["taskType"] != "getTaskDetails" else None
        client = _client(server)
        cancel = asyncio.Event()
        running = asyncio.create_task(
            client.run({**_SYNC_IMAGE, "taskUUID": "lost-18"}, RunOptions(cancel_event=cancel)),
        )
        await _wait_for(lambda: server.sent_on("getTaskDetails") != [])

        cancel.set()
        error = await asyncio.wait_for(_failure(running), timeout=5)

        assert error.code == "aborted"
        await client.close()

    @pytest.mark.asyncio
    async def test_settles_at_once_when_disconnect_comes_while_it_waits_to_read_again(self) -> None:
        server = FakeServer()

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "getTaskDetails":
                conn.deliver({"data": [{
                    "taskType": "getTaskDetails", "taskUUID": task["taskUUID"], "request": [], "response": None,
                }]})
            elif conn.id == 1:
                conn.drop()

        server.handler = handler
        client = _client(server)
        running = asyncio.create_task(client.run({**_SYNC_IMAGE, "taskUUID": "lost-16"}))
        await _wait_for(lambda: server.sent_on("getTaskDetails") != [])
        await asyncio.sleep(0.05)

        disconnected_at = asyncio.get_running_loop().time()
        await client.disconnect()
        error = await asyncio.wait_for(_failure(running), timeout=10)

        assert asyncio.get_running_loop().time() - disconnected_at < 0.5
        assert "getTaskDetails for lost-16" in str(error)
        assert len(server.sockets) == 2

    @pytest.mark.asyncio
    async def test_does_not_connect_for_a_read_once_reconnecting_gave_up(self) -> None:
        server = FakeServer()
        attempts = 0
        connect = server.connect

        async def counting_connect(url: str) -> FakeConnection:
            nonlocal attempts
            attempts += 1
            return await connect(url)

        server.connect = counting_connect  # pyright: ignore[reportAttributeAccessIssue]

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "getTaskDetails":
                conn.deliver({"data": [{
                    "taskType": "getTaskDetails", "taskUUID": task["taskUUID"], "request": [], "response": None,
                }]})
            elif conn.id == 1:
                conn.drop()

        server.handler = handler
        client = _client(server, max_reconnect_attempts=2)
        running = asyncio.create_task(client.run({**_SYNC_IMAGE, "taskUUID": "lost-19"}))
        await _wait_for(lambda: server.sent_on("getTaskDetails") != [])
        await asyncio.sleep(0.05)

        server.down = True
        server.drop()
        error = await asyncio.wait_for(_failure(running), timeout=10)

        # The first connection, the reconnect after the first drop and two failed attempts.
        assert attempts == 4
        assert "getTaskDetails for lost-19" in str(error)
        server.down = False
        await client.close()

    @pytest.mark.asyncio
    async def test_stops_reading_back_after_disconnect_without_reconnecting(self) -> None:
        server = FakeServer()

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "getTaskDetails":
                conn.deliver({"data": [{
                    "taskType": "getTaskDetails", "taskUUID": task["taskUUID"], "request": [], "response": None,
                }]})
            elif conn.id == 1:
                conn.drop()

        server.handler = handler
        client = _client(server)
        running = asyncio.create_task(client.run({**_SYNC_IMAGE, "taskUUID": "lost-11"}))
        await _wait_for(lambda: server.sent_on("getTaskDetails") != [])

        await client.disconnect()
        error = await asyncio.wait_for(_failure(running), timeout=10)

        assert error.retryable is False
        assert "getTaskDetails for lost-11" in str(error)
        assert len(server.sockets) == 2
