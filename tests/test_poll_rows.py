"""
Which getResponse rows a poll waits for, and when ``result()`` gives up on a
task getResponse has no record of, on both transports.
"""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable, Iterator
from contextlib import contextmanager
from typing import Any, Literal, cast

import aiohttp
import pytest

from runware import Runware, RunwareError
from runware.types.sdk import RunOptions, RuntimeDependencies

from ._mocks import MockResponse, MockSession
from .test_ws_reconnect import FakeConnection, FakeServer

Transport = Literal["rest", "websocket"]
# What getResponse answers for each poll: rows, or a poll that does not get
# through (a 503 over REST, a dropped socket over WebSocket).
Reply = Callable[[float], "list[object] | Literal['fail']"]

IMAGE: dict[str, Any] = {
    "taskType": "imageInference",
    "model": "civitai:1@1",
    "positivePrompt": "a cat",
    "width": 512,
    "height": 512,
}

# What getResponse answers for a taskUUID it has no record of.
NO_RECORD: dict[str, Any] = {"taskType": "getResponse", "status": "processing"}
RUNNING: dict[str, Any] = {"taskType": "imageInference", "status": "processing"}
CANCELLED: dict[str, Any] = {"taskType": "imageInference", "status": "cancelled"}


def _done(image_uuid: str) -> dict[str, Any]:
    return {
        "taskType": "imageInference", "status": "success",
        "imageUUID": image_uuid, "imageURL": f"https://im/{image_uuid}.jpg",
    }


def _between(seconds: float) -> bool:
    """The poll between 20 s and 25 s after the first one, which comes at 24.6 s."""
    return 20 <= seconds < 25


class _Api:
    """
    Plays the API: acknowledges an async task, answers a sync one
    ``processing``, and answers each getResponse with ``reply``, given the
    seconds since the first getResponse on the fake clock.
    """

    def __init__(self, clock: dict[str, float], reply: Reply) -> None:
        self.clock: dict[str, float] = clock
        self.reply: Reply = reply
        self.first: float | None = None
        self.polls: list[float] = []

    def answer(self, task_uuid: str) -> list[object] | Literal["fail"]:
        if self.first is None:
            self.first = self.clock["now"]
        seconds = self.clock["now"] - self.first
        self.polls.append(seconds)
        rows = self.reply(seconds)
        if rows == "fail":
            return rows
        return [{**cast(dict[str, Any], row), "taskUUID": task_uuid} if isinstance(row, dict) else row for row in rows]

    def elapsed(self) -> float:
        return self.clock["now"] - (self.first or self.clock["now"])

    @staticmethod
    def acknowledge(task: dict[str, Any]) -> dict[str, Any]:
        row: dict[str, Any] = {"taskType": task["taskType"], "taskUUID": task["taskUUID"]}
        if task.get("deliveryMethod") == "sync":
            row["status"] = "processing"
        return {"data": [row]}


class _RestSession(MockSession):
    def __init__(self, api: _Api) -> None:
        super().__init__()
        self.api: _Api = api

    def post(self, url: str, **kwargs: Any) -> MockResponse:
        task = cast(list[dict[str, Any]], kwargs["json"])[0]
        if task["taskType"] != "getResponse":
            return MockResponse(payload=_Api.acknowledge(task))
        rows = self.api.answer(task["taskUUID"])
        return MockResponse(status=503) if rows == "fail" else MockResponse(payload={"data": rows})


def _client(transport: Transport, api: _Api) -> Runware:
    if transport == "rest":
        session = _RestSession(api)
        return Runware(
            api_key="sk-test",
            transport="rest",
            max_retries=1,
            retry_delay=1,
            dependencies=RuntimeDependencies(session=cast(aiohttp.ClientSession, cast(object, session))),
        )

    server = FakeServer()

    def handle(task: dict[str, Any], conn: FakeConnection) -> None:
        if task["taskType"] != "getResponse":
            conn.deliver(_Api.acknowledge(task))
            return
        rows = api.answer(task["taskUUID"])
        if rows == "fail":
            conn.drop()
            return
        conn.deliver({"data": rows})

    server.handler = handle
    return Runware(
        api_key="sk-test",
        transport="websocket",
        retry_delay=10,
        dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
    )


async def _with_api(
    transport: Transport,
    clock: dict[str, float],
    reply: Reply,
    call: Callable[[Runware], Awaitable[list[Any]]],
) -> tuple[list[Any] | RunwareError, _Api]:
    api = _Api(clock, reply)
    client = _client(transport, api)
    try:
        try:
            outcome: list[Any] | RunwareError = await asyncio.wait_for(call(client), 20)
        except RunwareError as error:
            outcome = error
        return outcome, api
    finally:
        await client.close()


def _image_uuids(outcome: list[Any] | RunwareError) -> list[Any]:
    assert isinstance(outcome, list), outcome
    return [row["imageUUID"] for row in outcome]


def _not_found(outcome: list[Any] | RunwareError) -> tuple[str, str | None]:
    assert isinstance(outcome, RunwareError), outcome
    return outcome.code, outcome.task_uuid


@pytest.mark.parametrize("transport", ["rest", "websocket"])
class TestATaskGetResponseHasNoRecordOf:
    @pytest.mark.asyncio
    async def test_run_waits_past_30_s_of_no_record_since_the_api_acknowledged_the_task(
        self, transport: Transport, fake_clock: dict[str, float],
    ) -> None:
        outcome, api = await _with_api(
            transport, fake_clock, lambda s: [NO_RECORD] if s < 60 else [_done("i1")],
            lambda client: client.run(IMAGE),
        )
        assert _image_uuids(outcome) == ["i1"]
        assert api.elapsed() >= 60

    @pytest.mark.asyncio
    async def test_result_fails_once_every_row_of_each_reply_has_had_no_record_for_30_s(
        self, transport: Transport, fake_clock: dict[str, float],
    ) -> None:
        # No record from the poll at 16.1 s, so it has lasted 28.5 s at 44.6 s and 38.5 s at 54.6 s.
        outcome, api = await _with_api(
            transport, fake_clock, lambda s: [RUNNING] if s < 16 else [NO_RECORD, NO_RECORD],
            lambda client: client.result("typo"),
        )
        assert _not_found(outcome) == ("notFound", "typo")
        assert 50 <= api.elapsed() < 60

    @pytest.mark.asyncio
    async def test_result_counts_no_record_only_in_a_row_and_a_row_of_the_task_starts_it_over(
        self, transport: Transport, fake_clock: dict[str, float],
    ) -> None:
        outcome, api = await _with_api(
            transport, fake_clock, lambda s: [RUNNING] if _between(s) else [NO_RECORD],
            lambda client: client.result("typo"),
        )
        assert _not_found(outcome) == ("notFound", "typo")
        assert 50 <= api.elapsed() < 70

    @pytest.mark.asyncio
    async def test_result_starts_the_count_over_after_a_poll_that_had_to_go_out_again(
        self, transport: Transport, fake_clock: dict[str, float],
    ) -> None:
        failed: list[bool] = []

        def reply(seconds: float) -> list[object] | Literal["fail"]:
            if seconds < 20 or failed:
                return [NO_RECORD]
            failed.append(True)
            return "fail"

        outcome, api = await _with_api(transport, fake_clock, reply, lambda client: client.result("typo"))
        assert _not_found(outcome) == ("notFound", "typo")
        assert failed
        assert 50 <= api.elapsed() < 70
        assert len([s for s in api.polls if 20 <= s < 30]) == 2

    @pytest.mark.asyncio
    async def test_result_reads_a_reply_with_any_row_of_the_task_as_a_record_of_it(
        self, transport: Transport, fake_clock: dict[str, float],
    ) -> None:
        outcome, api = await _with_api(
            transport, fake_clock, lambda s: [NO_RECORD, RUNNING] if s < 60 else [_done("i1"), _done("i2")],
            lambda client: client.result("slow"),
        )
        assert _image_uuids(outcome) == ["i1", "i2"]
        assert api.elapsed() >= 60

    @pytest.mark.asyncio
    async def test_result_keeps_waiting_for_every_row_when_a_reply_has_no_record_of_the_task(
        self, transport: Transport, fake_clock: dict[str, float],
    ) -> None:
        outcome, api = await _with_api(
            transport, fake_clock, lambda s: [_done("i1"), RUNNING] if s == 0 else [NO_RECORD, NO_RECORD],
            lambda client: client.result("t"),
        )
        assert _not_found(outcome) == ("notFound", "t")
        assert 30 <= api.elapsed() < 40

    @pytest.mark.asyncio
    async def test_result_keeps_a_result_whatever_a_later_reply_lists_in_its_place(
        self, transport: Transport, fake_clock: dict[str, float],
    ) -> None:
        def reply(seconds: float) -> list[object]:
            if seconds == 0:
                return [_done("i1"), RUNNING]
            return [NO_RECORD, RUNNING] if seconds < 2 else [NO_RECORD, _done("i2")]

        outcome, api = await _with_api(transport, fake_clock, reply, lambda client: client.result("t"))
        assert _image_uuids(outcome) == ["i1", "i2"]
        assert len(api.polls) == 4

    @pytest.mark.asyncio
    async def test_result_stops_waiting_for_rows_a_mixed_reply_says_cannot_finish(
        self, transport: Transport, fake_clock: dict[str, float],
    ) -> None:
        outcome, api = await _with_api(
            transport, fake_clock,
            lambda s: [_done("i1"), RUNNING] if s == 0 else [_done("i1"), CANCELLED, NO_RECORD],
            lambda client: client.result("t"),
        )
        assert _image_uuids(outcome) == ["i1"]
        assert len(api.polls) == 2

    @pytest.mark.asyncio
    async def test_returns_without_waiting_for_a_row_that_cannot_finish_or_a_row_with_no_record(
        self, transport: Transport, fake_clock: dict[str, float],
    ) -> None:
        outcome, api = await _with_api(
            transport, fake_clock, lambda _: [_done("i1"), CANCELLED, NO_RECORD],
            lambda client: client.run(IMAGE),
        )
        assert _image_uuids(outcome) == ["i1"]
        assert len(api.polls) == 1

    @pytest.mark.asyncio
    async def test_stops_waiting_for_a_row_once_it_can_no_longer_finish(
        self, transport: Transport, fake_clock: dict[str, float],
    ) -> None:
        outcome, api = await _with_api(
            transport, fake_clock, lambda s: [_done("i1"), RUNNING] if s == 0 else [_done("i1"), CANCELLED],
            lambda client: client.result("t"),
        )
        assert _image_uuids(outcome) == ["i1"]
        assert len(api.polls) == 2


class TestOverRestOnly:
    """
    Only REST hands a sync task still running over to polling. The WebSocket
    transport routes each row by its taskUUID and drops a frame with none, so an
    empty reply or a row it cannot read reaches only REST polls.
    """

    @pytest.mark.asyncio
    async def test_run_waits_past_30_s_of_no_record_for_a_sync_task_handed_back_processing(
        self, fake_clock: dict[str, float],
    ) -> None:
        outcome, api = await _with_api(
            "rest", fake_clock, lambda s: [NO_RECORD] if s < 60 else [_done("i1")],
            lambda client: client.run({**IMAGE, "deliveryMethod": "sync"}),
        )
        assert _image_uuids(outcome) == ["i1"]
        assert api.elapsed() >= 60

    @pytest.mark.asyncio
    async def test_result_starts_the_count_over_after_an_empty_reply(self, fake_clock: dict[str, float]) -> None:
        outcome, api = await _with_api(
            "rest", fake_clock, lambda s: [] if _between(s) else [NO_RECORD],
            lambda client: client.result("typo"),
        )
        assert _not_found(outcome) == ("notFound", "typo")
        assert 50 <= api.elapsed() < 70

    @pytest.mark.asyncio
    async def test_result_reads_a_row_it_cannot_read_as_a_record_of_the_task(
        self, fake_clock: dict[str, float],
    ) -> None:
        outcome, api = await _with_api(
            "rest", fake_clock, lambda s: [NO_RECORD, "x"] if s < 60 else [_done("i1"), _done("i2")],
            lambda client: client.result("slow"),
        )
        assert _image_uuids(outcome) == ["i1", "i2"]
        assert api.elapsed() >= 60

    @pytest.mark.asyncio
    async def test_waits_for_a_row_it_cannot_read(self, fake_clock: dict[str, float]) -> None:
        seen: list[Any] = []
        outcome, api = await _with_api(
            "rest", fake_clock, lambda s: [_done("i1"), ["x"]] if s == 0 else [_done("i1"), _done("i2")],
            lambda client: client.run(IMAGE, RunOptions(on_result=lambda row: seen.append(row["imageUUID"]))),
        )
        assert _image_uuids(outcome) == ["i1", "i2"]
        assert len(api.polls) == 2
        assert seen == ["i1", "i2"]

    @pytest.mark.asyncio
    async def test_result_reads_a_null_row_as_a_record_of_the_task(self, fake_clock: dict[str, float]) -> None:
        outcome, api = await _with_api(
            "rest", fake_clock, lambda s: [NO_RECORD, None] if s < 60 else [_done("i1"), _done("i2")],
            lambda client: client.result("slow"),
        )
        assert _image_uuids(outcome) == ["i1", "i2"]
        assert api.elapsed() >= 60

    @pytest.mark.asyncio
    async def test_reads_a_null_row_as_an_empty_one_and_does_not_wait_for_it(
        self, fake_clock: dict[str, float],
    ) -> None:
        outcome, api = await _with_api(
            "rest", fake_clock, lambda _: [_done("i1"), None], lambda client: client.run(IMAGE),
        )
        assert _image_uuids(outcome) == ["i1"]
        assert len(api.polls) == 1


class _YieldingConnection(FakeConnection):
    """Gives the event loop turns after each send, as a real socket can."""

    async def send(self, data: str) -> None:
        await super().send(data)
        for _ in range(10):
            await asyncio.sleep(0)


class _YieldingServer(FakeServer):
    async def connect(self, url: str) -> FakeConnection:
        if self.down:
            raise OSError("network down")
        conn = _YieldingConnection(self, len(self.sockets) + 1)
        self.sockets.append(conn)
        return conn


@contextmanager
def _short_poll_waits(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Waits a moment of real time for a poll reply, rather than several seconds."""
    import runware.client as client_module

    finished_within = client_module._finished_within  # pyright: ignore[reportPrivateUsage]

    async def short(future: asyncio.Future[Any], cancel_event: asyncio.Event | None, within: float) -> bool:
        return await finished_within(future, cancel_event, min(within, 0.3))

    with monkeypatch.context() as patch:
        patch.setattr(client_module, "_finished_within", short)
        yield


class TestOverWebSocketOnly:
    @pytest.mark.asyncio
    async def test_result_keeps_the_count_across_a_poll_held_for_a_reconnect(
        self, fake_clock: dict[str, float],
    ) -> None:
        api = _Api(fake_clock, lambda s: [NO_RECORD])
        server = _YieldingServer()

        def network_back() -> None:
            server.down = False

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            conn.deliver({"data": api.answer(task["taskUUID"])})
            if _between(api.polls[-1]):
                server.down = True
                conn.drop()
                _ = asyncio.get_running_loop().call_later(0.1, network_back)

        server.handler = handle
        client = Runware(
            api_key="sk-test",
            transport="websocket",
            retry_delay=10,
            dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
        )
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await asyncio.wait_for(client.result("typo"), 20)
            assert (caught.value.code, caught.value.task_uuid) == ("notFound", "typo")
            assert len(server.sockets) > 1
            assert 30 <= api.elapsed() < 40
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_result_starts_the_count_over_when_a_held_poll_is_lost_on_the_next_connection(
        self, fake_clock: dict[str, float],
    ) -> None:
        api = _Api(fake_clock, lambda s: [NO_RECORD])
        server = FakeServer()
        stage: list[str] = []

        def network_back() -> None:
            server.down = False

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            if stage == ["outage"]:
                # The held poll goes out on the new connection, which drops before answering.
                stage.append("lost")
                conn.drop()
                return
            conn.deliver({"data": api.answer(task["taskUUID"])})
            if _between(api.polls[-1]) and not stage:
                stage.append("outage")
                server.down = True
                conn.drop()
                _ = asyncio.get_running_loop().call_later(0.1, network_back)

        server.handler = handle
        client = Runware(
            api_key="sk-test",
            transport="websocket",
            retry_delay=10,
            dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
        )
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await asyncio.wait_for(client.result("typo"), 20)
            assert (caught.value.code, caught.value.task_uuid) == ("notFound", "typo")
            assert stage == ["outage", "lost"]
            assert 60 <= api.elapsed() < 70
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_result_keeps_the_count_across_a_poll_held_after_its_write_failed(
        self, fake_clock: dict[str, float],
    ) -> None:
        api = _Api(fake_clock, lambda s: [NO_RECORD])
        server = FakeServer()

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            conn.deliver({"data": api.answer(task["taskUUID"])})
            if _between(api.polls[-1]):
                # The socket dies unnoticed, so the next poll's write fails and the transport holds it.
                conn.dead = True

        server.handler = handle
        client = Runware(
            api_key="sk-test",
            transport="websocket",
            retry_delay=10,
            dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
        )
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await asyncio.wait_for(client.result("typo"), 20)
            assert (caught.value.code, caught.value.task_uuid) == ("notFound", "typo")
            assert len(server.sockets) > 1
            assert 30 <= api.elapsed() < 40
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_result_starts_the_count_over_on_a_reply_a_later_frame_replaces(
        self, fake_clock: dict[str, float],
    ) -> None:
        api = _Api(fake_clock, lambda s: [NO_RECORD])
        server = FakeServer()

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            rows = api.answer(task["taskUUID"])
            if _between(api.polls[-1]):
                # A reply that lists the task, then another without, as two waits on the task would get.
                conn.deliver({"data": [{**row, "taskUUID": task["taskUUID"]} for row in (NO_RECORD, RUNNING)]})
            conn.deliver({"data": rows})

        server.handler = handle
        client = Runware(
            api_key="sk-test",
            transport="websocket",
            retry_delay=10,
            dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
        )
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await asyncio.wait_for(client.result("typo"), 20)
            assert (caught.value.code, caught.value.task_uuid) == ("notFound", "typo")
            assert 50 <= api.elapsed() < 60
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_result_starts_the_count_over_after_a_poll_left_unanswered(
        self, fake_clock: dict[str, float], monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        api = _Api(fake_clock, lambda s: [NO_RECORD])
        server = FakeServer()
        unanswered: list[float] = []

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            rows = api.answer(task["taskUUID"])
            if _between(api.polls[-1]) and not unanswered:
                unanswered.append(api.polls[-1])
                return
            conn.deliver({"data": rows})

        server.handler = handle
        client = Runware(
            api_key="sk-test",
            transport="websocket",
            dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
        )
        try:
            with _short_poll_waits(monkeypatch), pytest.raises(RunwareError) as caught:
                _ = await asyncio.wait_for(client.result("typo"), 20)
            assert (caught.value.code, caught.value.task_uuid) == ("notFound", "typo")
            assert unanswered
            # The count starts again at the reply after the unanswered poll, at 34.6 s.
            assert api.elapsed() >= 60
        finally:
            await client.close()
