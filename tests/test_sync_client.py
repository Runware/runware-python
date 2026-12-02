"""
The blocking client: its surface kept in step with the async one, and its own
behavior (one event loop per client, closing, Ctrl-C, callbacks, iterating a
stream) against the same fakes the async tests use.
"""

from __future__ import annotations

import _thread
import asyncio
import gc
import inspect
import os
import signal
import subprocess
import sys
import threading
import time
import types
import typing
import warnings
from collections.abc import AsyncGenerator, Callable, Coroutine, Iterator
from concurrent.futures import ThreadPoolExecutor, wait
from typing import Any, cast

import aiohttp
import pytest

from runware import Runware, RunwareError, SyncContentClient, SyncRunware, SyncTextStream
from runware.constants import CONTENT_BASE_URL
from runware.content import ContentClient
from runware.stream import TextStream
from runware.types.sdk import RunOptions, RuntimeDependencies

from ._mocks import MockResponse, MockSession
from .test_ws_reconnect import (
    FakeConnection,
    FakeServer,
    _success,
)

URL = "https://api.runware.ai/v1"
ORIGIN = "https://serverless.test.com"
TASK_ID = "7c9e6679-7425-40de-944b-e07fc1f90ae7"
STAGING_ASYNC_URL = f"{ORIGIN}/v1/apps/my-app/invoke-async/generate?environment=staging"
STAGING_TASK_URL = f"{ORIGIN}/v1/apps/my-app/tasks/{TASK_ID}?environment=staging"

IMAGE: dict[str, Any] = {
    "taskType": "imageInference",
    "model": "runware:400@2",
    "positivePrompt": "a cat",
    "width": 1024,
    "height": 1024,
    "deliveryMethod": "sync",
}


def _rest(session: object, **overrides: Any) -> SyncRunware:
    return SyncRunware(
        api_key="sk-test",
        transport="rest",
        dependencies=RuntimeDependencies(session=cast(aiohttp.ClientSession, session)),
        **overrides,
    )


def _ws(server: FakeServer) -> SyncRunware:
    return SyncRunware(
        api_key="sk-test",
        transport="websocket",
        retry_delay=10,
        dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
    )


def _answer(task: dict[str, Any], conn: FakeConnection) -> None:
    conn.deliver(_success(task["taskUUID"]))


def _answer_after(seconds: float) -> Callable[[dict[str, Any], FakeConnection], None]:
    def answer(task: dict[str, Any], conn: FakeConnection) -> None:
        _ = asyncio.get_running_loop().call_later(seconds, conn.deliver, _success(task["taskUUID"]))

    return answer


def _loop_thread(client: SyncRunware) -> threading.Thread:
    return client._loop._thread


def _call(client: SyncRunware) -> Callable[[Coroutine[Any, Any, Any]], Any]:
    return client._loop.call


def _sync_threads() -> set[threading.Thread]:
    return {t for t in threading.enumerate() if t.name == "runware-sync" and t.is_alive()}


def _public(cls: type) -> dict[str, Any]:
    return {name: member for name, member in vars(cls).items() if not name.startswith("_")}


def _signature(member: Any) -> str:
    function = cast(Callable[..., Any], member.fget if isinstance(member, property) else member)
    return str(inspect.signature(function))


class TestSurface:
    def test_has_every_method_of_the_async_client_with_its_signature(self) -> None:
        asynchronous, blocking = _public(Runware), _public(SyncRunware)
        assert blocking.keys() == asynchronous.keys()
        for name, member in asynchronous.items():
            expected = _signature(member)
            if name == "stream":
                expected = expected.replace("-> 'TextStream'", "-> 'SyncTextStream'")
            assert _signature(blocking[name]) == expected, name

    @pytest.mark.parametrize("name", ["run", "submit", "result"])
    def test_has_every_overload(self, name: str) -> None:
        asynchronous = [_signature(o) for o in typing.get_overloads(getattr(Runware, name))]
        blocking = [_signature(o) for o in typing.get_overloads(getattr(SyncRunware, name))]
        assert len(asynchronous) > 1
        assert blocking == asynchronous

    def test_content_has_every_catalog_method(self) -> None:
        asynchronous, blocking = _public(ContentClient), _public(SyncContentClient)
        assert blocking.keys() == asynchronous.keys()
        for name, member in asynchronous.items():
            assert _signature(blocking[name]) == _signature(member), name

    def test_every_documented_async_method_is_documented(self) -> None:
        pairs = [(Runware, SyncRunware), (ContentClient, SyncContentClient), (TextStream, SyncTextStream)]
        for asynchronous, blocking in pairs:
            for name, member in _public(asynchronous).items():
                function = member.fget if isinstance(member, property) else member
                if function.__doc__:
                    blocking_member = _public(blocking)[name]
                    blocking_function = (
                        blocking_member.fget if isinstance(blocking_member, property) else blocking_member
                    )
                    assert blocking_function.__doc__, f"{blocking.__name__}.{name}"

    def test_stream_has_every_reader(self) -> None:
        asynchronous, blocking = _public(TextStream), _public(SyncTextStream)
        assert blocking.keys() == asynchronous.keys()
        for name, member in asynchronous.items():
            expected = _signature(member).replace("AsyncIterator[", "Iterator[")
            assert _signature(blocking[name]) == expected, name


class _Recorder:
    """Stands in for the async client and records each call it gets."""

    def __init__(self) -> None:
        self.calls: list[tuple[str, tuple[Any, ...], dict[str, Any]]] = []

    def __getattr__(self, name: str) -> Callable[..., Coroutine[Any, Any, str]]:
        async def method(*args: Any, **kwargs: Any) -> str:
            self.calls.append((name, args, kwargs))
            return name

        return method


def _assert_forwards_every_argument(wrapper: object, recorder: _Recorder, wrapped: type) -> None:
    for name, member in _public(type(wrapper)).items():
        if isinstance(member, property) or name == "close":
            continue
        parameters = list(inspect.signature(member).parameters.values())[1:]
        sentinels = {p.name: types.SimpleNamespace(cancel_event=None) for p in parameters}
        positional = [sentinels[p.name] for p in parameters if p.kind is not p.KEYWORD_ONLY]
        keyword = {p.name: sentinels[p.name] for p in parameters if p.kind is p.KEYWORD_ONLY}
        _ = getattr(wrapper, name)(*positional, **keyword)
        called, args, kwargs = recorder.calls[-1]
        assert called == name
        bound = inspect.signature(getattr(wrapped, name)).bind(None, *args, **kwargs)
        assert {k: v for k, v in bound.arguments.items() if k != "self"} == sentinels, name


class TestForwarding:
    def test_every_method_passes_its_arguments_to_the_async_client(self) -> None:
        with _rest(MockSession()) as client:
            recorder = _Recorder()
            client._client = cast(Runware, cast(object, recorder))
            _assert_forwards_every_argument(client, recorder, Runware)

    def test_every_catalog_method_passes_its_arguments(self) -> None:
        with _rest(MockSession()) as client:
            recorder = _Recorder()
            client.content._content = cast(ContentClient, cast(object, recorder))
            _assert_forwards_every_argument(client.content, recorder, ContentClient)


class TestRefusals:
    def test_every_method_with_options_refuses_a_cancel_event(self) -> None:
        options = types.SimpleNamespace(cancel_event=asyncio.Event())
        checked = []
        with _rest(MockSession()) as client:
            for name, member in _public(SyncRunware).items():
                if isinstance(member, property) or "options" not in inspect.signature(member).parameters:
                    continue
                parameters = list(inspect.signature(member).parameters.values())[1:]
                positional = [
                    options if p.name == "options" else types.SimpleNamespace()
                    for p in parameters if p.kind is not p.KEYWORD_ONLY
                ]
                keyword = {
                    p.name: (options if p.name == "options" else None)
                    for p in parameters if p.kind is p.KEYWORD_ONLY
                }
                with pytest.raises(RunwareError, match="cancel_event") as refused:
                    _ = getattr(client, name)(*positional, **keyword)
                assert refused.value.code == "validation", name
                checked.append(name)
        assert len(checked) == 13

    def test_refuses_an_aiohttp_session(self) -> None:
        async def construct() -> None:
            session = aiohttp.ClientSession()
            try:
                with pytest.raises(RunwareError, match="aiohttp session"):
                    _ = SyncRunware(api_key="sk-test", dependencies=RuntimeDependencies(session=session))
            finally:
                await session.close()

        before = _sync_threads()
        asyncio.run(construct())
        assert _sync_threads() <= before


class TestCalls:
    def test_returns_the_result_over_rest(self) -> None:
        session = MockSession()
        session.add("POST", URL, MockResponse(payload={"data": [
            {"taskUUID": "t-1", "taskType": "imageInference", "imageURL": "https://result.jpg"},
        ]}))
        with _rest(session) as client:
            results = client.run(IMAGE)
        assert results[0]["imageURL"] == "https://result.jpg"
        assert session.count("POST", URL) == 1

    def test_raises_the_api_error_in_the_calling_thread(self) -> None:
        session = MockSession()
        session.add("POST", URL, MockResponse(status=400, payload={"errors": [
            {"code": "invalidPositivePrompt", "message": "Bad prompt", "parameter": "positivePrompt"},
        ]}))
        with _rest(session) as client, pytest.raises(RunwareError) as caught:
            _ = client.run(IMAGE)
        assert caught.value.parameter == "positivePrompt"

    def test_keeps_one_websocket_across_calls(self) -> None:
        server = FakeServer()
        server.handler = _answer
        with _ws(server) as client:
            assert client.is_connected
            first = client.run(IMAGE)
            second = client.run(IMAGE)
        assert first[0]["imageURL"] == second[0]["imageURL"] == "https://example.com/img.jpg"
        assert len(server.sockets) == 1
        assert not _loop_thread(client).is_alive()
        assert server.sockets[0].closed_by_client

    def test_threads_share_the_client(self) -> None:
        server = FakeServer()
        server.handler = _answer
        results: list[str] = []
        with _ws(server) as client:
            threads = [
                threading.Thread(target=lambda: results.append(client.run(IMAGE)[0]["imageURL"]))
                for _ in range(8)
            ]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(10)
        assert results == ["https://example.com/img.jpg"] * 8
        assert len(server.sockets) == 1

    def test_works_inside_a_running_event_loop(self) -> None:
        server = FakeServer()
        server.handler = _answer

        async def notebook_cell() -> list[dict[str, Any]]:
            return client.run(IMAGE)

        with _ws(server) as client:
            results = asyncio.run(notebook_cell())
        assert results[0]["imageURL"] == "https://example.com/img.jpg"

    def test_a_callback_that_calls_the_client_gets_an_error_instead_of_waiting_forever(self) -> None:
        server = FakeServer()
        server.handler = _answer
        raised: list[BaseException] = []

        def on_result(_item: dict[str, Any]) -> None:
            try:
                _ = client.run(IMAGE)
            except RuntimeError as error:
                raised.append(error)

        with warnings.catch_warnings(record=True) as caught, _ws(server) as client:
            warnings.simplefilter("always")
            started = time.monotonic()
            _ = client.run(IMAGE, RunOptions(on_result=on_result))
            _ = gc.collect()
        assert time.monotonic() - started < 5
        assert len(raised) == 1
        assert "callback" in str(raised[0])
        assert not [w for w in caught if "never awaited" in str(w.message)]
        assert [w for w in caught if w.category is RuntimeWarning and "callback" in str(w.message)]

    def test_passes_serverless_arguments_through(self) -> None:
        session = MockSession()
        completed = {"id": TASK_ID, "status": "completed", "output": {"image": "abc"}}
        session.add("POST", STAGING_ASYNC_URL, MockResponse(payload=completed))
        session.add("GET", STAGING_TASK_URL, MockResponse(payload=completed))
        session.add("GET", STAGING_TASK_URL, MockResponse(payload=completed))
        with _rest(session, serverless_base_url=ORIGIN) as client:
            invoked = client.invoke(
                "my-app", "generate", {"prompt": "a cat"}, task_id=TASK_ID, environment="staging",
            )
            read = client.get_task("my-app", TASK_ID, environment="staging")
        assert invoked["output"] == read["output"] == {"image": "abc"}
        body = session.request_log[0].json_body
        assert body["taskId"] == TASK_ID
        assert body["payload"] == {"prompt": "a cat"}

    def test_reads_the_catalog(self) -> None:
        session = MockSession()
        session.add("GET", f"{CONTENT_BASE_URL}/capabilities", MockResponse(payload=[
            {"id": "io:text-to-image"},
        ]))
        with _rest(session) as client:
            capabilities = client.content.list_capabilities()
        assert capabilities == [{"id": "io:text-to-image"}]


class _SseContent:
    def __init__(self, lines: list[str]) -> None:
        self._chunks = [f"{line}\n".encode() for line in lines]

    def iter_any(self) -> _SseContent:
        return self

    def __aiter__(self) -> _SseContent:
        return self

    async def __anext__(self) -> bytes:
        if not self._chunks:
            raise StopAsyncIteration
        return self._chunks.pop(0)


class _SseResponse:
    ok = True
    status = 200

    def __init__(self, lines: list[str]) -> None:
        self.content = _SseContent(lines)

    async def __aenter__(self) -> _SseResponse:
        return self

    async def __aexit__(self, *exc_info: object) -> None:
        return None


class _SseSession:
    closed = False

    def __init__(self, lines: list[str]) -> None:
        self.lines = lines

    def post(self, *_args: object, **_kwargs: object) -> _SseResponse:
        return _SseResponse(list(self.lines))

    async def close(self) -> None:
        return None


class _StalledContent:
    def __init__(self, reading: threading.Event) -> None:
        self._reading = reading

    async def _never(self) -> bytes:
        self._reading.set()
        await asyncio.sleep(60)
        return b""

    def iter_any(self) -> _StalledContent:
        return self

    def __aiter__(self) -> _StalledContent:
        return self

    def __anext__(self) -> Coroutine[Any, Any, bytes]:
        return self._never()


class _StalledSseResponse(_SseResponse):
    def __init__(self, reading: threading.Event) -> None:
        super().__init__([])
        self.content = cast(_SseContent, cast(object, _StalledContent(reading)))


class _StalledSseSession(_SseSession):
    """Answers a stream that never sends anything, and sets ``reading`` once it is read."""

    def __init__(self, reading: threading.Event) -> None:
        super().__init__([])
        self.reading = reading

    def post(self, *_args: object, **_kwargs: object) -> _SseResponse:
        return _StalledSseResponse(self.reading)


@pytest.fixture
def ctrl_c() -> Iterator[None]:
    """
    Lets Ctrl-C reach the test. A process a shell starts in the background
    ignores SIGINT, and then ``_thread.interrupt_main`` does nothing.
    """
    previous = signal.signal(signal.SIGINT, signal.default_int_handler)
    yield
    _ = signal.signal(signal.SIGINT, previous)


def _interrupt_once(waiting: threading.Event) -> dict[str, float]:
    """
    Presses Ctrl-C once ``waiting`` is set, which the call sets from the loop
    thread when it is under way. A fixed delay could fire before the main
    thread has started to wait.
    """
    pressed: dict[str, float] = {}

    def press() -> None:
        if waiting.wait(10):
            time.sleep(0.2)
            pressed["at"] = time.monotonic()
            _thread.interrupt_main()

    threading.Thread(target=press, daemon=True).start()
    return pressed


SSE = [
    'data: {"delta": {"reasoningContent": "Think"}}',
    'data: {"delta": {"text": "Hel"}}',
    'data: {"delta": {"text": "lo"}, "finishReason": "stop"}',
    "data: [DONE]",
]
TEXT: dict[str, Any] = {
    "taskType": "textInference",
    "model": "google:gemini@3-flash",
    "messages": [{"role": "user", "content": "Hi"}],
}


class TestStream:
    def test_iterates_with_a_plain_for(self) -> None:
        with _rest(_SseSession(SSE)) as client:
            stream = client.stream(TEXT)
            deltas = list(stream.text_stream)
            reasoning = list(stream.reasoning_stream)
            result = stream.result()
            text = stream.text()
        assert deltas == ["Hel", "lo"]
        assert reasoning == ["Think"]
        assert result.finish_reason == "stop"
        assert text == "Hello"


    def test_an_error_mid_stream_reaches_the_for_loop(self) -> None:
        lines = [
            'data: {"delta": {"text": "Hel"}}',
            'data: {"errors": [{"code": "providerError", "message": "The provider failed"}]}',
        ]
        received: list[str] = []
        with _rest(_SseSession(lines)) as client:
            stream = client.stream(TEXT)
            with pytest.raises(RunwareError, match="provider failed"):
                received.extend(stream.text_stream)
        assert received == ["Hel"]

    @pytest.mark.usefixtures("ctrl_c")
    def test_ctrl_c_stops_the_stream_request(self) -> None:
        reading = threading.Event()
        with _rest(_StalledSseSession(reading)) as client:
            stream = client.stream(TEXT)
            _ = _interrupt_once(reading)
            with pytest.raises(KeyboardInterrupt):
                _ = stream.text()

            async def outcome() -> str:
                try:
                    _ = await asyncio.wait_for(stream._stream.result(), 2)
                except RunwareError as error:
                    return error.code
                return "finished"

            assert _call(client)(outcome()) == "aborted"


class TestLifetime:
    def test_close_stops_its_thread_and_later_calls_fail(self) -> None:
        server = FakeServer()
        client = _ws(server)
        assert not client.is_connected
        client.connect()
        thread = _loop_thread(client)
        client.close()
        client.close()
        assert not thread.is_alive()
        assert server.sockets[0].closed_by_client
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            with pytest.raises(RunwareError, match="closed") as closed:
                _ = client.run(IMAGE)
            _ = gc.collect()
        assert closed.value.code == "connection"
        assert closed.value.retryable is False
        assert not [w for w in caught if "never awaited" in str(w.message)]

    def test_close_stops_the_thread_when_closing_the_client_fails(
        self, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        async def failing_close(_self: Runware) -> None:
            raise RuntimeError("close failed")

        monkeypatch.setattr(Runware, "close", failing_close)
        client = _rest(MockSession())
        thread = _loop_thread(client)
        with pytest.raises(RuntimeError, match="close failed"):
            client.close()
        assert not thread.is_alive()

    def test_nothing_new_is_sent_once_closing_has_begun(self, monkeypatch: pytest.MonkeyPatch) -> None:
        original = Runware.close

        async def slow_close(self: Runware) -> None:
            await asyncio.sleep(0.5)
            await original(self)

        monkeypatch.setattr(Runware, "close", slow_close)
        server = FakeServer()
        server.handler = _answer
        client = _ws(server)
        client.connect()
        closer = threading.Thread(target=client.close)
        closer.start()
        time.sleep(0.1)
        started = time.monotonic()
        with pytest.raises(RunwareError, match="closed"):
            _ = client.run(IMAGE)
        assert time.monotonic() - started < 0.3
        closer.join(5)
        assert server.received == []

    def test_a_call_does_not_wait_on_a_loop_whose_cleanup_broke(self, caplog: pytest.LogCaptureFixture) -> None:
        client = _rest(MockSession())
        client._loop._finish = lambda: None
        raised: list[BaseException] = []

        def caller(blocking: SyncRunware) -> None:
            try:
                _call(blocking)(asyncio.sleep(60))
            except BaseException as error:
                raised.append(error)

        thread = threading.Thread(target=caller, args=(client,))
        thread.start()
        time.sleep(0.3)
        client._loop.call_soon(client._loop._end)
        thread.join(5)
        assert not thread.is_alive()
        assert isinstance(raised[0], RunwareError)
        assert "exception calling callback" not in caplog.text
        # The sleep left pending on the closed loop is collected here, not in a later test.
        del client
        _ = gc.collect()

    def test_close_finishes_async_generators_left_open_on_its_loop(self) -> None:
        async def numbers() -> AsyncGenerator[int]:
            yield 1
            yield 2

        started: list[AsyncGenerator[int]] = []

        async def take_one() -> int:
            generator = numbers()
            started.append(generator)
            return await anext(generator)

        client = _rest(MockSession())
        assert _call(client)(take_one()) == 1
        client.close()
        assert cast(types.AsyncGeneratorType[int, None], started[0]).ag_frame is None

    def test_disconnect_leaves_the_client_usable(self) -> None:
        server = FakeServer()
        server.handler = _answer
        with _ws(server) as client:
            client.disconnect()
            assert _loop_thread(client).is_alive()
            assert client.run(IMAGE)[0]["imageURL"] == "https://example.com/img.jpg"
        assert len(server.sockets) == 2
        assert server.sockets[1].closed_by_client

    def test_close_from_another_thread_settles_every_call(self) -> None:
        server = FakeServer()
        server.handler = _answer_after(0.05)
        outcomes: list[str] = []
        client = _ws(server)

        def worker() -> None:
            for _ in range(20):
                try:
                    _ = client.run(IMAGE)
                    outcomes.append("ok")
                except RunwareError:
                    outcomes.append("RunwareError")

        thread = threading.Thread(target=worker)
        thread.start()
        time.sleep(0.2)
        client.close()
        thread.join(5)
        assert not thread.is_alive()
        assert set(outcomes) == {"ok", "RunwareError"}

    def test_a_call_in_flight_when_closed_gets_a_runware_error(self) -> None:
        server = FakeServer()
        raised: list[BaseException] = []
        client = _ws(server)

        def caller() -> None:
            try:
                _ = client.run(IMAGE)
            except BaseException as error:
                raised.append(error)

        thread = threading.Thread(target=caller)
        thread.start()
        time.sleep(0.3)
        client.close()
        thread.join(5)
        assert not thread.is_alive()
        assert len(raised) == 1
        assert isinstance(raised[0], RunwareError)

    def test_a_call_that_only_closing_can_end_gets_an_aborted_error(self) -> None:
        client = _rest(MockSession())
        raised: list[BaseException] = []

        def caller(blocking: SyncRunware) -> None:
            try:
                _call(blocking)(asyncio.sleep(60))
            except BaseException as error:
                raised.append(error)

        thread = threading.Thread(target=caller, args=(client,))
        thread.start()
        time.sleep(0.3)
        client.close()
        thread.join(5)
        assert isinstance(raised[0], RunwareError)
        assert raised[0].code == "aborted"

    def test_close_after_disconnect_closes_what_a_later_call_reopened(self) -> None:
        client = SyncRunware(api_key="sk-test", transport="rest")
        client.connect()
        client.disconnect()
        client.connect()
        transport = client._client._rest_transport
        assert transport is not None
        assert transport._session is not None
        client.close()
        assert transport._session is None

    def test_a_pool_that_outlives_the_client_finishes(self) -> None:
        server = FakeServer()
        server.handler = _answer_after(0.01)
        with ThreadPoolExecutor(4) as pool:
            with _ws(server) as client:
                futures = [pool.submit(client.run, IMAGE) for _ in range(60)]
            done, pending = wait(futures, timeout=10)
        assert not pending
        for future in done:
            error = future.exception()
            assert error is None or isinstance(error, RunwareError)

    def test_close_from_a_callback_ends_the_call(self) -> None:
        server = FakeServer()
        server.handler = _answer
        client = _ws(server)
        thread = _loop_thread(client)
        result: list[object] = []

        closing_errors: list[BaseException] = []

        def close_from_callback(_item: dict[str, Any]) -> None:
            try:
                client.close()
            except BaseException as error:
                closing_errors.append(error)

        def caller() -> None:
            try:
                result.append(client.run(IMAGE, RunOptions(on_result=close_from_callback)))
            except RunwareError as error:
                result.append(error)

        worker = threading.Thread(target=caller)
        worker.start()
        worker.join(5)
        thread.join(5)
        assert not worker.is_alive()
        assert not thread.is_alive()
        assert len(result) == 1
        assert closing_errors == []

    def test_a_collection_on_the_loop_thread_closes_without_waiting_for_itself(self) -> None:
        server = FakeServer()
        client = _ws(server)
        client.connect()
        thread = _loop_thread(client)
        client._loop.call_soon(client._finalizer)
        thread.join(5)
        assert not thread.is_alive()
        assert server.sockets[0].closed_by_client

    def test_system_exit_in_a_callback_reaches_the_caller(self, monkeypatch: pytest.MonkeyPatch) -> None:
        escaped: list[threading.ExceptHookArgs] = []
        monkeypatch.setattr(threading, "excepthook", escaped.append)
        server = FakeServer()
        server.handler = _answer
        client = _ws(server)
        thread = _loop_thread(client)

        def leave(_item: dict[str, Any]) -> None:
            raise SystemExit(3)

        with pytest.raises(SystemExit):
            _ = client.run(IMAGE, RunOptions(on_result=leave))
        thread.join(5)
        assert not thread.is_alive()
        with pytest.raises(RunwareError, match="closed"):
            _ = client.run(IMAGE)
        client.close()
        assert escaped == []

    def test_close_right_after_a_callback_exit_lets_the_cleanup_finish(
        self, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        original = Runware.close

        async def slow_close(self: Runware) -> None:
            await asyncio.sleep(0.3)
            await original(self)

        monkeypatch.setattr(Runware, "close", slow_close)
        session = MockSession()
        session.add("POST", URL, MockResponse(payload={"data": [
            {"taskUUID": "t-1", "taskType": "imageInference", "imageURL": "https://result.jpg"},
        ]}))
        client = _rest(session)

        def leave(_item: dict[str, Any]) -> None:
            raise SystemExit(3)

        with pytest.raises(SystemExit):
            _ = client.run(IMAGE, RunOptions(on_result=leave))
        client.close()
        assert not _loop_thread(client).is_alive()

    def test_a_client_from_another_process_refuses_calls(self, monkeypatch: pytest.MonkeyPatch) -> None:
        client = _rest(MockSession())
        thread = _loop_thread(client)
        real = os.getpid()
        monkeypatch.setattr("runware.sync.os.getpid", lambda: real + 1)
        with pytest.raises(RunwareError, match="another process") as refused:
            _ = client.run(IMAGE)
        assert refused.value.retryable is False
        client.close()
        monkeypatch.undo()
        assert thread.is_alive()
        client._loop.call_soon(client._loop._end)
        thread.join(5)

    def test_a_failed_with_block_stops_its_thread(self) -> None:
        server = FakeServer()
        server.reject_key = True
        before = _sync_threads()
        with pytest.raises(RunwareError):
            with _ws(server):
                pass
        assert _sync_threads() <= before

    def test_close_shuts_the_default_executor(self) -> None:
        def executor_threads() -> set[threading.Thread]:
            return {t for t in threading.enumerate() if t.name.startswith("asyncio_")}

        before = executor_threads()

        async def start_a_job() -> None:
            _ = asyncio.get_running_loop().run_in_executor(None, time.sleep, 0.3)

        client = _rest(MockSession())
        _call(client)(start_a_job())
        client.close()
        assert executor_threads() <= before

    def test_one_left_open_is_closed_when_collected(self) -> None:
        server = FakeServer()
        client = _ws(server)
        client.connect()
        thread = _loop_thread(client)
        del client
        _ = gc.collect()
        thread.join(5)
        assert not thread.is_alive()
        assert server.sockets[0].closed_by_client

    def test_close_cancels_what_is_still_running_on_its_loop(self) -> None:
        cancelled = threading.Event()

        async def background() -> None:
            try:
                await asyncio.sleep(60)
            except asyncio.CancelledError:
                await asyncio.sleep(0.05)
                cancelled.set()
                raise

        async def start() -> None:
            _ = asyncio.get_running_loop().create_task(background())

        client = _rest(MockSession())
        _call(client)(start())
        client.close()
        assert cancelled.is_set()

    def test_a_script_that_never_closes_it_exits_cleanly(self) -> None:
        # A handler registered first runs last, after the client's own.
        script = (
            "import atexit, threading\n"
            "from runware import SyncRunware\n"
            "atexit.register(lambda: print('loop running at exit:', any(\n"
            "    t.name == 'runware-sync' for t in threading.enumerate())))\n"
            "client = SyncRunware(api_key='sk-test', transport='rest')\n"
            "client.connect()\n"
            "print('done')\n"
        )
        finished = subprocess.run(
            [sys.executable, "-W", "always", "-c", script],
            capture_output=True, text=True, timeout=30, check=False,
        )
        assert finished.returncode == 0, finished.stderr
        assert finished.stdout == "done\nloop running at exit: False\n"
        assert finished.stderr == ""

    def test_a_failed_construction_leaves_no_thread(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.delenv("RUNWARE_API_KEY", raising=False)
        before = {t for t in threading.enumerate() if t.name == "runware-sync"}
        with pytest.raises(RunwareError):
            _ = SyncRunware()
        assert {t for t in threading.enumerate() if t.name == "runware-sync"} <= before


class TestWaiting:
    @pytest.mark.usefixtures("ctrl_c")
    def test_ctrl_c_cancels_the_call_on_the_loop(self) -> None:
        running = threading.Event()
        cancelled = threading.Event()

        async def slow() -> None:
            running.set()
            try:
                await asyncio.sleep(60)
            except asyncio.CancelledError:
                cancelled.set()
                raise

        with _rest(MockSession()) as client:
            pressed = _interrupt_once(running)
            with pytest.raises(KeyboardInterrupt):
                _call(client)(slow())
            assert time.monotonic() - pressed["at"] < 1
            assert cancelled.wait(5)

    def test_a_timeout_error_from_the_call_is_raised_not_waited_on(self) -> None:
        async def times_out() -> None:
            await asyncio.sleep(0.5)
            raise TimeoutError("from the call")

        with _rest(MockSession()) as client:
            started = time.monotonic()
            with pytest.raises(TimeoutError, match="from the call"):
                _call(client)(times_out())
            assert time.monotonic() - started < 5
