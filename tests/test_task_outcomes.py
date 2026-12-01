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
