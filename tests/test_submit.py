"""
Sending a task now and collecting its results later: ``submit()`` returns on
the ACK, ``result()`` waits as ``run()`` does, on both transports and on the
blocking client.
"""

from __future__ import annotations

import asyncio
from typing import Any, cast

import aiohttp
import pytest

from runware import Runware, RunwareError, SubmittedTask, SyncRunware
from runware.types.sdk import RunOptions, RuntimeDependencies

from ._mocks import MockResponse, MockSession
from .test_ws_reconnect import FakeConnection, FakeServer

URL = "https://api.runware.ai/v1"

IMAGE: dict[str, Any] = {
    "taskType": "imageInference",
    "model": "civitai:1@1",
    "positivePrompt": "a cat",
    "width": 512,
    "height": 512,
}


def _row(status: str, image_uuid: str = "") -> dict[str, Any]:
    row: dict[str, Any] = {"taskType": "imageInference", "status": status}
    if image_uuid:
        row |= {"imageUUID": image_uuid, "imageURL": f"https://im/{image_uuid}.jpg"}
    return row


# What getResponse answers for a taskUUID it has no record of.
_UNKNOWN: dict[str, Any] = {"taskType": "getResponse", "status": "processing"}


def _text(status: str, text: str = "") -> dict[str, Any]:
    # A text result carries no id of its own, only the taskUUID every row shares.
    row: dict[str, Any] = {"taskType": "textInference", "taskUUID": "t", "status": status}
    return row | {"text": text} if text else row


def _rest(session: MockSession) -> Runware:
    return Runware(
        api_key="sk-test",
        transport="rest",
        max_retries=0,
        dependencies=RuntimeDependencies(session=cast(aiohttp.ClientSession, cast(object, session))),
    )


def _queue(session: MockSession, *responses: MockResponse) -> None:
    for response in responses:
        session.add("POST", URL, response)


def _ack() -> MockResponse:
    return MockResponse(payload={"data": [{"taskType": "imageInference", "taskUUID": "t"}]})


def _poll(*rows: dict[str, Any]) -> MockResponse:
    return MockResponse(payload={"data": list(rows)})


def _sent(session: MockSession) -> list[dict[str, Any]]:
    return [
        cast(dict[str, Any], task)
        for log in session.request_log
        for task in cast(list[object], log.json_body)
    ]


SESSION: dict[str, Any] = {
    "taskType": "worldInference",
    "model": "alibaba:happyoyster@1.5-adventure",
    "inputs": {"worldId": "w"},
    "duration": 60,
}

# A live session answers twice: the access data while it runs, then the recording.
_ACCESS: dict[str, Any] = {
    "taskType": "worldInference",
    "status": "processing",
    "outputs": {"session": {"token": "t", "ticket": "k"}},
}
_RECORDING: dict[str, Any] = {
    "taskType": "worldInference",
    "status": "success",
    "videoUUID": "v1",
    "videoURL": "https://vm/v1.mp4",
}


class TestOverRest:
    @pytest.mark.asyncio
    async def test_run_waits_for_the_recording_of_a_live_session(self) -> None:
        session = MockSession()
        _queue(session, _ack(), _poll(_ACCESS), _poll(_ACCESS), _poll(_RECORDING))
        client = _rest(session)
        try:
            seen: list[dict[str, Any]] = []
            results = await client.run(SESSION, RunOptions(on_result=seen.append))
            assert results == [_RECORDING]
            assert seen == [_RECORDING]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_reads_the_access_of_a_live_session_and_collects_its_recording(self) -> None:
        session = MockSession()
        _queue(session, _ack(), _poll(_ACCESS), _poll(_ACCESS), _poll(_RECORDING))
        client = _rest(session)
        try:
            task = await client.submit(SESSION)
            rows = await client.get_response({"taskUUID": task.task_uuid})
            assert rows[0].get("outputs") == _ACCESS["outputs"]
            assert await client.result(task) == [_RECORDING]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_returns_once_accepted_and_result_waits_for_every_result(self) -> None:
        session = MockSession()
        _queue(
            session,
            _ack(),
            _poll(_row("processing"), _row("processing")),
            _poll(_row("success", "i1"), _row("success", "i2")),
        )
        client = _rest(session)
        try:
            task = await client.submit({**IMAGE, "numberResults": 2})
            sent = _sent(session)
            assert task == SubmittedTask(
                task_uuid=sent[0]["taskUUID"], task_type="imageInference", number_results=2,
            )
            assert len(sent) == 1
            assert sent[0]["deliveryMethod"] == "async"

            seen: list[dict[str, Any]] = []
            results = await client.result(task, RunOptions(on_result=seen.append))
            assert [item["imageUUID"] for item in results] == ["i1", "i2"]
            assert len(seen) == 2
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_raises_a_refused_task_at_submit_and_polls_nothing(self) -> None:
        session = MockSession()
        _queue(session, MockResponse(status=400, payload={"errors": [
            {"code": "invalidPositivePrompt", "message": "Bad prompt", "parameter": "positivePrompt"},
        ]}))
        client = _rest(session)
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await client.submit(IMAGE)
            assert caught.value.parameter == "positivePrompt"
            assert [task["taskType"] for task in _sent(session)] == ["imageInference"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_refuses_another_delivery_method_before_sending(self) -> None:
        session = MockSession()
        client = _rest(session)
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await client.submit({**IMAGE, "deliveryMethod": "sync"})
            assert caught.value.code == "validation"
            assert session.request_log == []
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_validates_before_sending_when_asked(self) -> None:
        session = MockSession()
        session.add("GET", "https://schemas.runware.ai/resolve/civitai:1@1", MockResponse(payload={
            "requestSchema": {"type": "object", "required": ["positivePrompt"]},
            "responseSchema": None,
        }))
        client = _rest(session)
        without_prompt = {key: value for key, value in IMAGE.items() if key != "positivePrompt"}
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await client.submit(without_prompt, RunOptions(validate=True))
            assert caught.value.code == "validation"
            assert session.count("POST", URL) == 0
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_names_the_task_type_of_a_failed_row_read_by_task_uuid_alone(self) -> None:
        session = MockSession()
        _queue(session, _poll({
            "taskType": "imageInference", "status": "error",
            "error": {"code": "providerError", "message": "Provider failed"},
        }))
        client = _rest(session)
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await client.result("elsewhere")
            assert caught.value.task_type == "imageInference"
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_waits_for_every_row_when_only_the_task_uuid_is_known(self) -> None:
        session = MockSession()
        _queue(
            session,
            _poll(_row("processing"), _row("processing"), _row("processing")),
            _poll(_row("success", "i1"), _row("processing"), _row("processing")),
            _poll(_row("success", "i1"), _row("success", "i2"), _row("success", "i3")),
        )
        client = _rest(session)
        seen: list[dict[str, Any]] = []
        try:
            results = await client.result("elsewhere", RunOptions(on_result=seen.append))
            assert [item["imageUUID"] for item in results] == ["i1", "i2", "i3"]
            assert [item["imageUUID"] for item in seen] == ["i1", "i2", "i3"]
            assert all(
                task == {"taskType": "getResponse", "taskUUID": "elsewhere"} for task in _sent(session)
            )
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_stops_waiting_on_cancel_and_waits_again_later(self) -> None:
        session = MockSession()
        _queue(session, _ack(), _poll(_row("processing")), _poll(_row("success", "i1")))
        client = _rest(session)
        try:
            task = await client.submit(IMAGE)
            cancel = asyncio.Event()
            _ = asyncio.get_running_loop().call_later(0.2, cancel.set)
            with pytest.raises(RunwareError) as caught:
                _ = await client.result(task, RunOptions(cancel_event=cancel))
            assert caught.value.code == "aborted"
            assert caught.value.task_uuid == task.task_uuid

            results = await client.result(task)
            assert [item["imageUUID"] for item in results] == ["i1"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_names_the_task_of_a_cancelled_run_so_result_can_wait_for_it(self) -> None:
        session = MockSession()
        _queue(session, _ack(), _poll(_row("processing")), _poll(_row("success", "i1")))
        client = _rest(session)
        try:
            cancel = asyncio.Event()
            _ = asyncio.get_running_loop().call_later(0.2, cancel.set)
            with pytest.raises(RunwareError) as caught:
                _ = await client.run(IMAGE, RunOptions(cancel_event=cancel))
            assert caught.value.task_uuid == _sent(session)[0]["taskUUID"]

            results = await client.result(cast(str, caught.value.task_uuid))
            assert [item["imageUUID"] for item in results] == ["i1"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_refuses_to_start_waiting_with_a_cancel_already_set(self) -> None:
        session = MockSession()
        client = _rest(session)
        cancel = asyncio.Event()
        cancel.set()
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await client.result("t", RunOptions(cancel_event=cancel))
            assert caught.value.code == "aborted"
            assert session.request_log == []
        finally:
            await client.close()


    @pytest.mark.asyncio
    async def test_fails_as_not_found_once_get_response_has_had_no_record_of_it_for_30_s(
        self, fake_clock: dict[str, float],
    ) -> None:
        session = MockSession()
        _queue(session, _poll(_UNKNOWN))
        client = _rest(session)
        started = fake_clock["now"]
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await client.result("typo")
            assert (caught.value.code, caught.value.task_uuid) == ("notFound", "typo")
            assert 30 <= fake_clock["now"] - started < 40
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_run_keeps_waiting_past_30_s_for_a_task_get_response_has_no_record_of(
        self, fake_clock: dict[str, float],
    ) -> None:
        # The API took the task, so run() waits for it rather than failing
        # while it runs and is billed.
        session = MockSession()
        _queue(session, _ack(), *[_poll(_UNKNOWN)] * 15, _poll(_row("success", "i1")))
        client = _rest(session)
        started = fake_clock["now"]
        try:
            results = await client.run({**IMAGE, "deliveryMethod": "async"})
            assert [item["imageUUID"] for item in results] == ["i1"]
            assert fake_clock["now"] - started > 30
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_run_keeps_waiting_past_30_s_for_a_sync_task_handed_off_still_processing(
        self, fake_clock: dict[str, float],
    ) -> None:
        session = MockSession()
        handed_off = MockResponse(payload={"data": [{**_row("processing"), "taskUUID": "t"}]})
        _queue(session, handed_off, *[_poll(_UNKNOWN)] * 15, _poll(_row("success", "i1")))
        client = _rest(session)
        started = fake_clock["now"]
        try:
            results = await client.run({**IMAGE, "taskUUID": "t", "deliveryMethod": "sync"})
            assert [item["imageUUID"] for item in results] == ["i1"]
            assert fake_clock["now"] - started > 30
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_keeps_waiting_past_30_s_for_a_task_it_knows_that_is_still_processing(
        self, fake_clock: dict[str, float],
    ) -> None:
        session = MockSession()
        _queue(session, *[_poll(_row("processing"))] * 10, _poll(_row("success", "i1")))
        client = _rest(session)
        started = fake_clock["now"]
        try:
            results = await client.result("slow")
            assert [item["imageUUID"] for item in results] == ["i1"]
            assert fake_clock["now"] - started > 40
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_returns_every_text_row_although_text_rows_carry_no_id(self) -> None:
        session = MockSession()
        _queue(
            session,
            _poll(_text("processing"), _text("processing")),
            _poll(_text("success", "a"), _text("processing")),
            _poll(_text("success", "a"), _text("success", "b")),
        )
        client = _rest(session)
        try:
            results = await client.result("t")
            assert [item["text"] for item in results] == ["a", "b"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_waits_for_a_result_although_the_task_says_it_asked_for_none(self) -> None:
        session = MockSession()
        _queue(session, _poll(_row("processing")), _poll(_row("success", "i1")))
        client = _rest(session)
        try:
            task = SubmittedTask[dict[str, Any]](task_uuid="t", task_type="imageInference", number_results=0)
            results = await client.result(task)
            assert [item["imageUUID"] for item in results] == ["i1"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_keeps_counting_every_row_after_a_reply_that_came_back_empty(self) -> None:
        session = MockSession()
        _queue(
            session,
            _poll(_row("success", "i1"), _row("processing")),
            _poll(),
            _poll(_row("success", "i1"), _row("success", "i2")),
        )
        client = _rest(session)
        try:
            results = await client.result("t")
            assert [item["imageUUID"] for item in results] == ["i1", "i2"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_reports_the_progress_of_each_row_once_although_rows_carry_no_id(self) -> None:
        def video(progress: int) -> dict[str, Any]:
            return {"taskType": "videoInference", "taskUUID": "t", "status": "processing", "progress": progress}

        def done(video_uuid: str) -> dict[str, Any]:
            return {"taskType": "videoInference", "taskUUID": "t", "status": "success",
                    "videoUUID": video_uuid, "videoURL": f"https://vm/{video_uuid}.mp4"}

        session = MockSession()
        _queue(session, _poll(video(10), video(20)), _poll(video(10), video(20)), _poll(done("v1"), done("v2")))
        client = _rest(session)
        progress: list[Any] = []
        try:
            _ = await client.result("t", RunOptions(on_progress=lambda item: progress.append(item["progress"])))
            assert progress == [10, 20]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_counts_a_result_the_ack_carried_once(self) -> None:
        session = MockSession()
        _queue(
            session,
            _poll(_row("success", "i1")),
            _poll(_row("success", "i1"), _row("success", "i2")),
        )
        client = _rest(session)
        try:
            results = await client.run({**IMAGE, "numberResults": 2})
            assert [item["imageUUID"] for item in results] == ["i1", "i2"]
        finally:
            await client.close()

def _ws(server: FakeServer) -> Runware:
    return Runware(
        api_key="sk-test",
        transport="websocket",
        retry_delay=10,
        dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
    )


class TestOverWebSocket:
    @pytest.mark.asyncio
    async def test_returns_on_the_ack_and_result_polls_on_the_same_socket(self) -> None:
        server = FakeServer()
        polls: list[int] = []

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "getResponse":
                polls.append(1)
                row = _row("processing") if len(polls) == 1 else _row("success", "i1")
                conn.deliver({"data": [{**row, "taskUUID": task["taskUUID"]}]})
                return
            conn.deliver({"data": [{"taskType": task["taskType"], "taskUUID": task["taskUUID"]}]})

        server.handler = handle
        client = _ws(server)
        try:
            task = await client.submit(IMAGE)
            assert server.sent_on("getResponse") == []
            results = await client.result(task)
            assert results[0]["imageURL"] == "https://im/i1.jpg"
            assert len(server.sockets) == 1
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_waits_on_a_fresh_client_for_every_row_of_a_task_submitted_elsewhere(self) -> None:
        server = FakeServer()
        polls: list[int] = []

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            polls.append(1)
            done = len(polls) > 1
            rows = [_row("success", "i1"), _row("success", "i2")] if done else [_row("processing")] * 2
            conn.deliver({"data": [{**row, "taskUUID": task["taskUUID"]} for row in rows]})

        server.handler = handle
        client = _ws(server)
        try:
            results = await client.result("elsewhere")
            assert [item["imageUUID"] for item in results] == ["i1", "i2"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_serves_two_waits_on_the_same_task_and_a_get_response_read_between_them(self) -> None:
        server = FakeServer()
        polls: list[int] = []

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "getResponse":
                polls.append(1)
                row = _row("processing") if len(polls) <= 3 else _row("success", "i1")
                conn.deliver({"data": [{**row, "taskUUID": task["taskUUID"]}]})
                return
            conn.deliver({"data": [{"taskType": task["taskType"], "taskUUID": task["taskUUID"]}]})

        server.handler = handle
        client = _ws(server)
        try:
            task = await client.submit(IMAGE)
            first = asyncio.create_task(client.result(task))
            second = asyncio.create_task(client.result(task))
            await asyncio.sleep(0)
            read = await client.get_response({"taskUUID": task.task_uuid})
            assert [row.get("status") for row in read] == ["processing"]

            one, two = await asyncio.wait_for(asyncio.gather(first, second), 10)
            assert [item["imageUUID"] for item in one] == ["i1"]
            assert [item["imageUUID"] for item in two] == ["i1"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_fails_as_not_found_over_websocket_too(self, fake_clock: dict[str, float]) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: conn.deliver({"data": [{**_UNKNOWN, "taskUUID": task["taskUUID"]}]})
        client = _ws(server)
        started = fake_clock["now"]
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await client.result("typo")
            assert (caught.value.code, caught.value.task_uuid) == ("notFound", "typo")
            assert 30 <= fake_clock["now"] - started < 40
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_run_keeps_waiting_past_30_s_for_a_task_get_response_has_no_record_of(
        self, fake_clock: dict[str, float],
    ) -> None:
        server = FakeServer()
        polls: list[int] = []

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "getResponse":
                polls.append(1)
                row = _UNKNOWN if len(polls) <= 15 else _row("success", "i1")
                conn.deliver({"data": [{**row, "taskUUID": task["taskUUID"]}]})
                return
            conn.deliver({"data": [{"taskType": task["taskType"], "taskUUID": task["taskUUID"]}]})

        server.handler = handle
        client = _ws(server)
        started = fake_clock["now"]
        try:
            results = await client.run({**IMAGE, "deliveryMethod": "async"})
            assert [item["imageUUID"] for item in results] == ["i1"]
            assert fake_clock["now"] - started > 30
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_returns_every_text_row_of_a_sync_run(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: conn.deliver({"data": [
            {**_text("success", "a"), "taskUUID": task["taskUUID"]},
            {**_text("success", "b"), "taskUUID": task["taskUUID"]},
        ]})
        client = _ws(server)
        try:
            results = await asyncio.wait_for(client.run({
                "taskType": "textInference", "model": "google:gemini@3.1-flash-lite",
                "messages": [{"role": "user", "content": "hi"}],
                "numberResults": 2, "deliveryMethod": "sync",
            }), 5)
            assert [item["text"] for item in results] == ["a", "b"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_live_session_ends_with_its_recording(self) -> None:
        server = FakeServer()
        polls: dict[str, int] = {}

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            uuid = task["taskUUID"]
            if task["taskType"] != "getResponse":
                conn.deliver({"data": [{"taskType": task["taskType"], "taskUUID": uuid}]})
                return
            polls[uuid] = polls.get(uuid, 0) + 1
            conn.deliver({"data": [{**(_ACCESS if polls[uuid] < 3 else _RECORDING), "taskUUID": uuid}]})

        server.handler = handle
        client = _ws(server)
        try:
            ran = await asyncio.wait_for(client.run(SESSION), 10)
            assert [row.get("videoURL") for row in ran] == [_RECORDING["videoURL"]]

            task = await client.submit(SESSION)
            rows = await client.get_response({"taskUUID": task.task_uuid})
            assert rows[0].get("outputs") == _ACCESS["outputs"]
            collected = await asyncio.wait_for(client.result(task), 10)
            assert [row.get("videoURL") for row in collected] == [_RECORDING["videoURL"]]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_get_response_returns_every_row(self) -> None:
        server = FakeServer()
        server.handler = lambda task, conn: conn.deliver(
            {"data": [{**_row("processing"), "taskUUID": task["taskUUID"]}] * 3},
        )
        client = _ws(server)
        try:
            rows = await client.get_response({"taskUUID": "t"})
            assert [row.get("status") for row in rows] == ["processing"] * 3
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_counts_a_result_the_ack_carried_once(self) -> None:
        server = FakeServer()

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            rows = [_row("success", "i1")]
            if task["taskType"] == "getResponse":
                rows.append(_row("success", "i2"))
            conn.deliver({"data": [{**row, "taskUUID": task["taskUUID"]} for row in rows]})

        server.handler = handle
        client = _ws(server)
        try:
            results = await client.run({**IMAGE, "numberResults": 2})
            assert [item["imageUUID"] for item in results] == ["i1", "i2"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_names_the_task_of_a_submit_cancelled_before_its_ack(self) -> None:
        server = FakeServer()
        client = _ws(server)
        try:
            cancel = asyncio.Event()
            _ = asyncio.get_running_loop().call_later(0.1, cancel.set)
            with pytest.raises(RunwareError) as caught:
                _ = await client.submit(IMAGE, RunOptions(cancel_event=cancel))
            assert caught.value.code == "aborted"
            assert caught.value.task_uuid == server.received[0][1]["taskUUID"]
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_raises_a_refused_task_at_submit(self) -> None:
        server = FakeServer()

        def refuse(task: dict[str, Any], conn: FakeConnection) -> None:
            conn.deliver({"errors": [{
                "code": "invalidWidth", "message": "Bad width", "parameter": "width",
                "taskUUID": task["taskUUID"],
            }]})

        server.handler = refuse
        client = _ws(server)
        try:
            with pytest.raises(RunwareError) as caught:
                _ = await client.submit(IMAGE)
            assert caught.value.parameter == "width"
        finally:
            await client.close()


class TestBlocking:
    def test_submits_and_collects_without_await(self) -> None:
        server = FakeServer()

        def handle(task: dict[str, Any], conn: FakeConnection) -> None:
            if task["taskType"] == "getResponse":
                conn.deliver({"data": [{**_row("success", "i1"), "taskUUID": task["taskUUID"]}]})
                return
            conn.deliver({"data": [{"taskType": task["taskType"], "taskUUID": task["taskUUID"]}]})

        server.handler = handle
        with SyncRunware(
            api_key="sk-test",
            transport="websocket",
            retry_delay=10,
            dependencies=RuntimeDependencies(ws_connect=server.connect),  # pyright: ignore[reportArgumentType]
        ) as client:
            task = client.submit(IMAGE)
            assert client.result(task)[0]["imageUUID"] == "i1"
            assert client.result(task.task_uuid)[0]["imageUUID"] == "i1"
