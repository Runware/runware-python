"""
Reconnect behavior of the WebSocket transport against a fake server.

The fake server plays the API over an injected `ws_connect`: it answers
authentication and pings, records every task it receives per socket, and can
drop a connection, refuse new ones (network down), or reply to tasks through a
per-test handler.
"""

from __future__ import annotations

import asyncio
import json
import re
import time
from collections.abc import Callable
from typing import Any

import pytest
from websockets.exceptions import ConnectionClosed

from runware import Runware, RunwareError
from runware.errors import parse_api_error
from runware.transport.websocket import WebSocketTransport
from runware.types.sdk import RunOptions, RuntimeDependencies, SDKConfig

Handler = Callable[[dict[str, Any], "FakeConnection"], None]


class FakeConnection:
    def __init__(self, server: FakeServer, socket_id: int) -> None:
        self.server = server
        self.id = socket_id
        self.dead = False
        self.closed_by_client = False
        self.inbox: asyncio.Queue[str | None] = asyncio.Queue()

    async def send(self, data: str) -> None:
        if self.dead:
            raise ConnectionClosed(None, None)
        for task in json.loads(data):
            task_type = task["taskType"]
            if task_type == "authentication":
                self.server.log.append(f"s{self.id}:auth")
                asyncio.get_running_loop().call_later(self.server.auth_delay, self._auth_ok)
                continue
            if task_type == "ping":
                if self.server.silent_socket != self.id:
                    self.deliver({"data": [{"taskType": "ping", "pong": True}]})
                continue
            self.server.log.append(f"s{self.id}:{task_type}")
            self.server.received.append((self.id, task))
            self.server.received_at.append(time.monotonic())
            self.server.handler(task, self)

    def _auth_ok(self) -> None:
        if self.server.reject_key:
            self.server.log.append(f"s{self.id}:auth-rejected")
            self.deliver({"errors": [
                {"code": "invalidApiKey", "message": "Invalid API key", "taskUUID": "N/A"},
            ]})
            self.drop()
            return
        self.server.log.append(f"s{self.id}:auth-ok")
        self.deliver({"data": [{"taskType": "authentication", "connectionSessionUUID": "s-1"}]})

    def deliver(self, frame: dict[str, Any]) -> None:
        if not self.dead:
            self.inbox.put_nowait(json.dumps(frame))

    def drop(self) -> None:
        if self.dead:
            return
        self.dead = True
        self.inbox.put_nowait(None)

    async def recv(self) -> str:
        item = await self.inbox.get()
        if item is None:
            raise ConnectionClosed(None, None)
        return item

    def __aiter__(self) -> FakeConnection:
        return self

    async def __anext__(self) -> str:
        return await self.recv()

    async def close(self) -> None:
        self.closed_by_client = True
        self.drop()


class FakeServer:
    def __init__(self) -> None:
        self.sockets: list[FakeConnection] = []
        self.log: list[str] = []
        self.received: list[tuple[int, dict[str, Any]]] = []
        self.received_at: list[float] = []
        self.down = False
        self.silent_socket = 0
        self.auth_delay = 0.0
        self.reject_key = False
        self.handler: Handler = lambda task, conn: None

    async def connect(self, url: str) -> FakeConnection:
        if self.down:
            raise OSError("network down")
        conn = FakeConnection(self, len(self.sockets) + 1)
        self.sockets.append(conn)
        return conn

    def drop(self) -> None:
        self.sockets[-1].drop()

    def sent_on(self, task_type: str) -> list[int]:
        return [socket_id for socket_id, task in self.received if task["taskType"] == task_type]


def _transport(server: FakeServer) -> WebSocketTransport:
    config = SDKConfig(
        api_key="sk-test",
        transport="websocket",
        timeout=5_000,
        poll_timeout=5_000,
        auth_timeout=5_000,
        retry_delay=10,
        dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
    )
    return WebSocketTransport(config)


def _client(server: FakeServer, **overrides: Any) -> Runware:
    return Runware(
        api_key="sk-test",
        transport="websocket",
        dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
        **{"retry_delay": 10, **overrides},
    )


async def _wait_for(condition: Callable[[], bool], within: float = 10.0) -> None:
    deadline = asyncio.get_running_loop().time() + within
    while not condition():
        if asyncio.get_running_loop().time() > deadline:
            raise AssertionError("condition not met in time")
        await asyncio.sleep(0.005)


async def _wait_until_dropped(transport: WebSocketTransport) -> None:
    await _wait_for(lambda: not transport.is_connected)


def _conflict(task_uuid: str) -> dict[str, Any]:
    return {"errors": [{"code": "conflictTaskUUID", "message": "Conflict", "taskUUID": task_uuid}]}


def _success(task_uuid: str) -> dict[str, Any]:
    return {"data": [{
        "taskUUID": task_uuid,
        "taskType": "imageInference",
        "status": "success",
        "imageUUID": "i1",
        "imageURL": "https://example.com/img.jpg",
    }]}


IMAGE_PARAMS: dict[str, Any] = {
    "taskType": "imageInference",
    "model": "runware:101@1",
    "positivePrompt": "x",
    "width": 1024,
    "height": 1024,
}


@pytest.fixture(autouse=True)
def _no_jitter(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("runware.transport.websocket.secrets.randbelow", lambda _bound: 0)  # pyright: ignore[reportUnknownLambdaType]


class TestHoldAndResend:
    async def test_holds_a_request_sent_while_reconnecting_until_authenticated(self) -> None:
        server = FakeServer()
        transport = _transport(server)
        await transport.connect()

        server.auth_delay = 0.05
        server.drop()
        await _wait_until_dropped(transport)
        await transport.send_request({"taskType": "getResponse", "taskUUID": "t1"})

        await _wait_for(lambda: len(server.received) == 1)
        assert server.received[0][0] == 2
        assert [entry for entry in server.log if entry.startswith("s2")] == [
            "s2:auth", "s2:auth-ok", "s2:getResponse",
        ]
        await transport.disconnect()

    async def test_sends_a_task_again_until_its_last_subscriber_leaves(self) -> None:
        server = FakeServer()
        transport = _transport(server)
        await transport.connect()

        def first(_frame: Any) -> None: ...
        def second(_frame: Any) -> None: ...

        transport.subscribe_to_task("t1", first)
        transport.subscribe_to_task("t1", second)
        await transport.send_request({"taskType": "getResponse", "taskUUID": "t1"})
        transport.unsubscribe_from_task("t1", first)
        server.drop()
        await _wait_for(lambda: server.sent_on("getResponse") == [1, 2])

        transport.unsubscribe_from_task("t1", second)
        server.drop()
        await _wait_for(lambda: len(server.sockets) == 3 and transport.is_connected)
        await asyncio.sleep(0.05)
        assert server.sent_on("getResponse") == [1, 2]
        await transport.disconnect()

    async def test_sends_an_unanswered_get_response_again(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: None if conn.id == 1 else conn.deliver(
            {"data": [{"taskUUID": task["taskUUID"], "status": "processing"}]},
        )
        transport = _transport(server)
        await transport.connect()

        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request({"taskType": "getResponse", "taskUUID": "t1"})
        server.drop()

        await _wait_for(lambda: len(frames) == 1)
        assert server.sent_on("getResponse") == [1, 2]
        assert frames[0]["data"][0]["status"] == "processing"
        await transport.disconnect()

    async def test_conflict_on_a_resent_async_submission_is_its_ack(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: None if conn.id == 1 else conn.deliver(
            _conflict(task["taskUUID"]),
        )
        transport = _transport(server)
        await transport.connect()

        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request(
            {"taskType": "imageInference", "taskUUID": "t1", "deliveryMethod": "async"},
        )
        server.drop()

        await _wait_for(lambda: len(frames) == 1)
        assert server.sent_on("imageInference") == [1, 2]
        assert frames[0] == {"data": [{"taskType": "imageInference", "taskUUID": "t1"}]}
        await transport.disconnect()

    async def test_waits_a_second_after_the_original_before_resending_async(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: None if conn.id == 1 else conn.deliver(
            _conflict(task["taskUUID"]),
        )
        transport = _transport(server)
        await transport.connect()

        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request(
            {"taskType": "imageInference", "taskUUID": "t1", "deliveryMethod": "async"},
        )
        server.drop()

        await _wait_for(lambda: len(server.sockets) == 2 and transport.is_connected)
        assert server.sent_on("imageInference") == [1]

        await _wait_for(lambda: len(frames) == 1)
        assert server.received_at[1] - server.received_at[0] >= 1.0
        assert frames[0] == {"data": [{"taskType": "imageInference", "taskUUID": "t1"}]}
        await transport.disconnect()

    async def test_conflict_on_a_single_send_stays_an_error(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: conn.deliver(_conflict(task["taskUUID"]))
        transport = _transport(server)
        await transport.connect()

        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request(
            {"taskType": "imageInference", "taskUUID": "t1", "deliveryMethod": "async"},
        )

        await _wait_for(lambda: len(frames) == 1)
        assert parse_api_error(frames[0]["error"]).code == "validation"
        await transport.disconnect()

    async def test_fails_a_sync_request_that_may_have_run_instead_of_resending(self) -> None:
        server = FakeServer()
        transport = _transport(server)
        await transport.connect()

        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request({"taskType": "imageInference", "taskUUID": "t1"})
        server.drop()

        await _wait_for(lambda: len(frames) == 1)
        await asyncio.sleep(0.05)
        assert server.sent_on("imageInference") == [1]
        error = parse_api_error(frames[0]["error"])
        assert error.code == "connection"
        assert error.retryable is False
        assert error.task_uuid == "t1"
        assert "may still be running" in str(error)
        assert "getTaskDetails for t1" in str(error)
        await transport.disconnect()

    async def test_fails_an_async_text_task_that_may_have_run_instead_of_resending(self) -> None:
        server = FakeServer()
        transport = _transport(server)
        await transport.connect()

        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request({"taskType": "textInference", "taskUUID": "t1", "deliveryMethod": "async"})
        server.drop()

        await _wait_for(lambda: len(frames) == 1)
        await asyncio.sleep(1.1)
        assert server.sent_on("textInference") == [1]
        error = parse_api_error(frames[0]["error"])
        assert error.retryable is False
        assert "getResponse for t1" in str(error)
        await transport.disconnect()

    async def test_keeps_a_conflict_on_a_resent_read_as_an_error(self) -> None:
        server = FakeServer()

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if conn.id > 1:
                conn.deliver(_conflict(task["taskUUID"]))

        server.handler = handler
        transport = _transport(server)
        await transport.connect()

        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request({"taskType": "getResponse", "taskUUID": "t1"})
        server.drop()

        await _wait_for(lambda: len(frames) == 1)
        assert server.sent_on("getResponse") == [1, 2]
        assert "error" in frames[0]
        await transport.disconnect()

    async def test_sends_a_sync_request_held_during_the_reconnect_once(self) -> None:
        server = FakeServer()
        transport = _transport(server)
        await transport.connect()

        server.drop()
        await _wait_until_dropped(transport)
        await transport.send_request({"taskType": "imageInference", "taskUUID": "t1"})

        await _wait_for(lambda: len(server.received) == 1)
        await asyncio.sleep(0.05)
        assert server.sent_on("imageInference") == [2]
        await transport.disconnect()

    async def test_still_raises_when_no_reconnect_is_coming(self) -> None:
        server = FakeServer()
        transport = _transport(server)

        with pytest.raises(RunwareError, match="Not connected"):
            await transport.send_request({"taskType": "getResponse", "taskUUID": "t1"})

        await transport.connect()
        await transport.disconnect()
        with pytest.raises(RunwareError, match="Not connected"):
            await transport.send_request({"taskType": "getResponse", "taskUUID": "t1"})

    async def test_disconnect_releases_requests_held_during_an_outage(self) -> None:
        server = FakeServer()
        transport = _transport(server)
        await transport.connect()

        server.down = True
        server.drop()
        await _wait_until_dropped(transport)
        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request({"taskType": "getResponse", "taskUUID": "t1"})
        await asyncio.sleep(0.05)

        await transport.disconnect()
        assert len(frames) == 1
        assert frames[0]["error"][0]["code"] == "disconnected"
        with pytest.raises(RunwareError, match="Not connected"):
            await transport.send_request({"taskType": "getResponse", "taskUUID": "t2"})


class TestKeyRejectionAndClose:
    async def test_a_rejected_api_key_fails_connect_as_auth_without_reconnecting(self) -> None:
        server = FakeServer()
        server.reject_key = True
        transport = _transport(server)

        with pytest.raises(RunwareError) as exc_info:
            await transport.connect()
        await asyncio.sleep(0.3)

        assert exc_info.value.code == "auth"
        assert "Invalid API key" in str(exc_info.value)
        assert len(server.sockets) == 1
        await transport.disconnect()

    async def test_stops_reconnecting_when_the_key_is_rejected_on_a_reconnect(self) -> None:
        server = FakeServer()
        transport = _transport(server)
        await transport.connect()

        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request({"taskType": "getResponse", "taskUUID": "t1"})
        server.reject_key = True
        server.drop()

        await _wait_for(lambda: len(frames) == 1)
        await asyncio.sleep(0.3)
        assert len(server.sockets) == 2
        assert parse_api_error(frames[0]["error"]).code == "auth"
        assert not transport.is_connected
        with pytest.raises(RunwareError, match="Not connected"):
            await transport.send_request({"taskType": "getResponse", "taskUUID": "t2"})
        await transport.disconnect()

    async def test_a_connect_whose_key_is_rejected_fails_the_requests_held_for_a_reconnect(self) -> None:
        server = FakeServer()
        client = _client(server, retry_delay=3000)
        await client.connect()
        transport = client._ws_transport
        assert transport is not None
        server.down = True
        server.drop()
        await _wait_until_dropped(transport)
        frames: list[Any] = []
        transport.subscribe_to_task("held-9", frames.append)
        await transport.send_request({"taskType": "getResponse", "taskUUID": "held-9"})
        server.down = False
        server.reject_key = True

        with pytest.raises(RunwareError):
            await transport.connect()

        assert len(frames) == 1
        assert parse_api_error(frames[0]["error"]).code == "auth"
        await client.close()

    async def test_close_closes_the_socket(self) -> None:
        server = FakeServer()
        client = _client(server)
        await client.connect()

        await client.close()

        assert len(server.sockets) == 1
        assert server.sockets[0].closed_by_client


class TestConnectRaces:
    async def test_concurrent_connects_open_one_socket(self) -> None:
        server = FakeServer()
        transport = _transport(server)

        await asyncio.gather(transport.connect(), transport.connect())
        await asyncio.sleep(0.1)

        assert len(server.sockets) == 1
        assert transport.is_connected
        await transport.disconnect()

    async def test_background_reconnect_keeps_a_socket_opened_by_connect(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: conn.deliver(
            {"data": [{"taskUUID": task["taskUUID"], "status": "processing"}]},
        )
        transport = _transport(server)
        await transport.connect()

        server.drop()
        await _wait_until_dropped(transport)
        await transport.connect()
        await asyncio.sleep(0.1)

        assert len(server.sockets) == 2
        assert not server.sockets[1].dead
        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request({"taskType": "getResponse", "taskUUID": "t1"})
        await _wait_for(lambda: len(frames) == 1)
        await transport.disconnect()

    async def test_ensure_connected_leaves_an_ongoing_reconnect_alone(self) -> None:
        server = FakeServer()
        transport = _transport(server)
        await transport.connect()

        server.down = True
        server.drop()
        await _wait_until_dropped(transport)
        await transport.ensure_connected()
        assert len(server.sockets) == 1

        server.down = False
        await _wait_for(lambda: transport.is_connected)
        assert len(server.sockets) == 2
        await transport.disconnect()


    async def test_a_connect_that_fails_during_a_backoff_leaves_held_requests_to_the_reconnect(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: conn.deliver(
            {"data": [{"taskUUID": task["taskUUID"], "status": "processing"}]},
        )
        client = _client(server, retry_delay=300)
        await client.connect()
        transport = client._ws_transport
        assert transport is not None
        server.down = True
        server.drop()
        await _wait_until_dropped(transport)
        frames: list[Any] = []
        transport.subscribe_to_task("held-5", frames.append)
        await transport.send_request({"taskType": "getResponse", "taskUUID": "held-5"})

        with pytest.raises(RunwareError):
            await transport.connect()
        assert frames == []
        server.down = False

        await _wait_for(lambda: len(frames) == 1)
        assert frames[0]["data"][0]["status"] == "processing"
        await client.close()

    async def test_stays_disconnected_when_the_auth_reply_lands_after_disconnect(
        self, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        async def close_with_the_reply_in_flight(conn: FakeConnection) -> None:
            conn.deliver({"data": [{"taskType": "authentication", "connectionSessionUUID": "s-1"}]})
            conn.closed_by_client = True
            conn.drop()

        monkeypatch.setattr(FakeConnection, "close", close_with_the_reply_in_flight)
        server = FakeServer()
        server.auth_delay = 60
        server.handler = lambda task, conn: conn.deliver(
            {"data": [{"taskUUID": task["taskUUID"], "status": "processing"}]},
        )
        transport = _transport(server)
        connecting = asyncio.create_task(transport.connect())
        await _wait_for(lambda: server.log == ["s1:auth"])

        await transport.disconnect()

        with pytest.raises(RunwareError):
            await connecting
        assert not transport.is_connected
        server.auth_delay = 0
        await transport.connect()
        frames: list[Any] = []
        transport.subscribe_to_task("t1", frames.append)
        await transport.send_request({"taskType": "getResponse", "taskUUID": "t1"})
        await _wait_for(lambda: len(frames) == 1)
        await transport.disconnect()


class TestRunOverADroppingConnection:
    async def test_completes_when_the_connection_drops_before_the_ack(self) -> None:
        server = FakeServer()

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "imageInference" and conn.id == 1:
                conn.drop()
            elif task["taskType"] == "imageInference":
                conn.deliver(_conflict(task["taskUUID"]))
            else:
                conn.deliver(_success(task["taskUUID"]))

        server.handler = handler
        client = _client(server)
        await client.connect()

        results = await asyncio.wait_for(client.run(IMAGE_PARAMS), timeout=10)
        assert results[0]["imageURL"] == "https://example.com/img.jpg"
        assert server.sent_on("imageInference") == [1, 2]
        await client.close()

    async def test_completes_when_the_connection_is_down_while_a_poll_is_due(self) -> None:
        server = FakeServer()

        def restore() -> None:
            server.down = False

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "imageInference":
                conn.deliver({"data": [{"taskType": "imageInference", "taskUUID": task["taskUUID"]}]})
                server.down = True
                conn.drop()
                asyncio.get_running_loop().call_later(1.2, restore)
            else:
                conn.deliver(_success(task["taskUUID"]))

        server.handler = handler
        client = _client(server)
        await client.connect()

        results = await asyncio.wait_for(client.run(IMAGE_PARAMS), timeout=10)
        assert results[0]["imageURL"] == "https://example.com/img.jpg"
        assert all(socket_id > 1 for socket_id in server.sent_on("getResponse"))
        await client.close()

    async def test_settles_every_request_in_flight_when_the_connection_dropped(self) -> None:
        server = FakeServer()
        expected: dict[str, int] = {}
        submissions = 0

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            nonlocal submissions
            task_uuid = task["taskUUID"]
            if task["taskType"] == "imageInference" and task.get("deliveryMethod") == "async":
                if conn.id > 1:
                    conn.deliver(_conflict(task_uuid))
                    return
                expected[task_uuid] = int(task.get("numberResults") or 1)
                submissions += 1
                if submissions == 3:
                    conn.drop()
                    return
                conn.deliver({"data": [{"taskType": "imageInference", "taskUUID": task_uuid}]})
                return
            if conn.id == 1:
                return
            if task["taskType"] == "getTaskDetails":
                conn.deliver({"data": [{
                    "taskType": "getTaskDetails", "taskUUID": task_uuid, "request": [],
                    "response": _success(task_uuid),
                }]})
                return
            if task["taskType"] == "modelSearch":
                conn.deliver({"data": [{
                    "taskType": "modelSearch", "taskUUID": task_uuid, "results": [], "totalResults": 0,
                }]})
                return
            items = [
                {**_success(task_uuid)["data"][0], "imageUUID": f"{task_uuid}-{index}"}
                for index in range(expected.get(task_uuid, 1))
            ]
            conn.deliver({"data": items})

        server.handler = handler
        client = _client(server)
        await client.connect()

        sync = asyncio.create_task(client.run({**IMAGE_PARAMS, "deliveryMethod": "sync"}))
        search = asyncio.create_task(client.model_search({"search": "flux"}))
        single = asyncio.create_task(client.run(IMAGE_PARAMS))
        double = asyncio.create_task(client.run({**IMAGE_PARAMS, "numberResults": 2}))
        await _wait_for(lambda: len(server.received) == 4)
        last = asyncio.create_task(client.run(IMAGE_PARAMS))

        outcomes = await asyncio.wait_for(
            asyncio.gather(sync, search, single, double, last, return_exceptions=True), timeout=15,
        )
        sync_outcome, search_outcome, single_outcome, double_outcome, last_outcome = outcomes
        # The sync task is read back, never sent again.
        assert not isinstance(sync_outcome, BaseException) and len(sync_outcome) == 1
        assert server.sent_on("getTaskDetails") == [2]
        assert not isinstance(search_outcome, BaseException)
        assert not isinstance(single_outcome, BaseException) and len(single_outcome) == 1
        assert not isinstance(double_outcome, BaseException) and len(double_outcome) == 2
        assert not isinstance(last_outcome, BaseException) and len(last_outcome) == 1
        assert server.sent_on("modelSearch") == [1, 2]
        sync_sends = [
            socket_id for socket_id, task in server.received
            if task["taskType"] == "imageInference" and task.get("deliveryMethod") == "sync"
        ]
        assert sync_sends == [1]
        await client.close()

    async def test_raises_as_soon_as_it_is_cancelled_while_waiting_for_the_ack(self) -> None:
        server = FakeServer()
        client = _client(server)
        await client.connect()

        cancel = asyncio.Event()
        started = time.monotonic()
        run = asyncio.create_task(client.run(IMAGE_PARAMS, RunOptions(cancel_event=cancel)))
        await _wait_for(lambda: len(server.received) == 1)
        cancel.set()

        with pytest.raises(RunwareError) as exc_info:
            await asyncio.wait_for(run, timeout=5)
        assert exc_info.value.code == "aborted"
        assert time.monotonic() - started < 1.0
        await client.close()

    async def test_raises_as_soon_as_it_is_cancelled_while_a_poll_reply_is_pending(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: conn.deliver(
            {"data": [{"taskType": "imageInference", "taskUUID": task["taskUUID"]}]},
        ) if task["taskType"] == "imageInference" else None
        client = _client(server)
        await client.connect()

        cancel = asyncio.Event()
        run = asyncio.create_task(client.run(IMAGE_PARAMS, RunOptions(cancel_event=cancel)))
        await _wait_for(lambda: len(server.sent_on("getResponse")) == 1)
        cancelled_at = time.monotonic()
        cancel.set()

        with pytest.raises(RunwareError) as exc_info:
            await asyncio.wait_for(run, timeout=10)
        assert exc_info.value.code == "aborted"
        assert time.monotonic() - cancelled_at < 0.3
        await client.close()

    async def test_keeps_waiting_for_the_ack_while_an_outage_outlasts_the_window(
        self, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        monkeypatch.setattr("runware.client._ACK_TIMEOUT_SECONDS", 0.3, raising=False)
        server = FakeServer()

        def restore() -> None:
            server.down = False

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "imageInference" and conn.id == 1:
                server.down = True
                conn.drop()
                asyncio.get_running_loop().call_later(1.0, restore)
            elif task["taskType"] == "imageInference":
                conn.deliver(_conflict(task["taskUUID"]))
            else:
                conn.deliver(_success(task["taskUUID"]))

        server.handler = handler
        client = _client(server)
        await client.connect()

        results = await asyncio.wait_for(client.run(IMAGE_PARAMS), timeout=10)
        assert results[0]["imageURL"] == "https://example.com/img.jpg"
        assert server.sent_on("imageInference") == [1, len(server.sockets)]
        await client.close()


class TestTimeoutsOverWebSocket:
    async def test_a_sync_task_that_timed_out_may_still_be_running(self) -> None:
        server = FakeServer()
        client = _client(server)

        with pytest.raises(RunwareError) as exc_info:
            _ = await client.run(
                {**IMAGE_PARAMS, "taskUUID": "t1", "deliveryMethod": "sync"}, RunOptions(timeout=50),
            )

        assert exc_info.value.code == "timeout"
        assert exc_info.value.retryable is False
        assert exc_info.value.task_uuid == "t1"
        assert "getTaskDetails for t1" in str(exc_info.value)
        await client.close()

    async def test_a_read_that_timed_out_stays_retryable(self) -> None:
        server = FakeServer()
        client = _client(server)

        with pytest.raises(RunwareError) as exc_info:
            _ = await client.model_search({"search": "x"}, RunOptions(timeout=50))

        assert exc_info.value.code == "timeout"
        assert exc_info.value.retryable is True
        await client.close()

    async def test_an_async_task_still_processing_at_the_deadline_may_still_be_running(self) -> None:
        server = FakeServer()

        def handler(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "imageInference":
                conn.deliver({"data": [{"taskType": "imageInference", "taskUUID": task["taskUUID"]}]})
            else:
                conn.deliver({"data": [{"taskUUID": task["taskUUID"], "status": "processing"}]})

        server.handler = handler
        client = _client(server)

        with pytest.raises(RunwareError) as exc_info:
            _ = await asyncio.wait_for(
                client.run({**IMAGE_PARAMS, "taskUUID": "t1"}, RunOptions(timeout=300)), timeout=10,
            )

        assert exc_info.value.code == "timeout"
        assert exc_info.value.retryable is False
        assert exc_info.value.task_uuid == "t1"
        assert "getResponse for t1" in str(exc_info.value)
        await client.close()

    async def test_an_async_task_with_no_ack_may_still_be_running(
        self, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        monkeypatch.setattr("runware.client._ACK_TIMEOUT_SECONDS", 0.3, raising=False)
        server = FakeServer()
        client = _client(server)
        await client.connect()

        with pytest.raises(RunwareError) as exc_info:
            _ = await asyncio.wait_for(client.run({**IMAGE_PARAMS, "taskUUID": "t1"}), timeout=10)

        assert "ACK not received for task t1" in str(exc_info.value)
        assert exc_info.value.retryable is False
        assert "getResponse for t1" in str(exc_info.value)
        await client.close()

    async def test_a_sync_task_that_timed_out_after_part_of_its_results_may_still_be_running(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: conn.deliver(_success(task["taskUUID"]))
        client = _client(server)

        with pytest.raises(RunwareError) as exc_info:
            _ = await client.run(
                {**IMAGE_PARAMS, "taskUUID": "partial-1", "deliveryMethod": "sync", "numberResults": 2},
                RunOptions(timeout=100),
            )

        assert exc_info.value.code == "timeout"
        assert exc_info.value.retryable is False
        assert "getTaskDetails for partial-1" in str(exc_info.value)
        await client.close()

    async def test_a_sync_request_held_through_an_outage_never_ran(self) -> None:
        server = FakeServer()
        client = _client(server, retry_delay=200)
        await client.connect()
        assert client._ws_transport is not None
        transport = client._ws_transport
        server.down = True
        server.drop()
        await _wait_until_dropped(transport)

        with pytest.raises(RunwareError) as exc_info:
            _ = await client.run(
                {**IMAGE_PARAMS, "taskUUID": "held-1", "deliveryMethod": "sync"}, RunOptions(timeout=100),
            )

        assert server.received == []
        assert exc_info.value.code == "timeout"
        assert exc_info.value.retryable is True
        assert "timed out after 0.1s waiting for the connection, and was never sent" in str(exc_info.value)
        assert "may still be running" not in str(exc_info.value)
        server.down = False
        await client.close()

    async def test_an_async_request_held_through_an_outage_never_ran(
        self, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        monkeypatch.setattr("runware.client._ACK_TIMEOUT_SECONDS", 0.3, raising=False)
        server = FakeServer()
        client = _client(server, retry_delay=200, poll_timeout=500)
        await client.connect()
        assert client._ws_transport is not None
        transport = client._ws_transport
        server.down = True
        server.drop()
        await _wait_until_dropped(transport)

        with pytest.raises(RunwareError) as exc_info:
            _ = await asyncio.wait_for(client.run({**IMAGE_PARAMS, "taskUUID": "held-2"}), timeout=10)

        assert server.received == []
        assert exc_info.value.code == "timeout"
        assert exc_info.value.retryable is True
        assert re.search(r"after 0\.[6-9]s waiting for the connection, and was never sent", str(exc_info.value))
        assert "may still be running" not in str(exc_info.value)
        server.down = False
        await client.close()


LATE_ERROR: dict[str, Any] = {
    "errors": [{"code": "invalidParams", "message": "Late error", "taskUUID": "gone"}],
}


class TestLateErrors:
    """The API keeps running a task the client gave up on, so its error can still arrive."""

    @pytest.mark.asyncio
    async def test_a_canceled_run_does_not_fail_another_one(self) -> None:
        server = FakeServer()
        client = _client(server)
        canceled = asyncio.create_task(
            client.run({**IMAGE_PARAMS, "taskUUID": "gone", "deliveryMethod": "sync"}),
        )
        other = asyncio.create_task(client.run({**IMAGE_PARAMS, "taskUUID": "other", "deliveryMethod": "sync"}))
        await _wait_for(lambda: len(server.received) == 2)

        _ = canceled.cancel()
        with pytest.raises(asyncio.CancelledError):
            _ = await canceled
        server.sockets[-1].deliver(LATE_ERROR)
        server.sockets[-1].deliver(_success("other"))

        results = await asyncio.wait_for(other, timeout=5)
        assert results[0]["taskUUID"] == "other"
        await client.close()

    @pytest.mark.asyncio
    async def test_a_run_that_timed_out_does_not_fail_another_one(self) -> None:
        server = FakeServer()
        client = _client(server)
        expired = asyncio.create_task(client.run(
            {**IMAGE_PARAMS, "taskUUID": "gone", "deliveryMethod": "sync"}, RunOptions(timeout=100),
        ))
        other = asyncio.create_task(client.run({**IMAGE_PARAMS, "taskUUID": "other", "deliveryMethod": "sync"}))
        await _wait_for(lambda: len(server.received) == 2)

        with pytest.raises(RunwareError) as exc_info:
            _ = await expired
        assert exc_info.value.code == "timeout"
        server.sockets[-1].deliver(LATE_ERROR)
        server.sockets[-1].deliver(_success("other"))

        results = await asyncio.wait_for(other, timeout=5)
        assert results[0]["taskUUID"] == "other"
        await client.close()
