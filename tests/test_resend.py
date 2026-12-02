"""Which tasks a transport may send again after they may have reached the server."""

from __future__ import annotations

from typing import Any

import pytest

from runware.transport.resend import can_recover, can_resend
from runware.types.sdk import LoosePayload

# Task types whose handlers in the API refuse a repeated async taskUUID.
DEDUPED = [
    "imageInference",
    "videoInference",
    "3dInference",
    "caption",
    "upscale",
    "removeBackground",
    "imageMasking",
    "controlNetPreprocess",
    "promptEnhance",
    "vectorize",
    "tools",
    "training",
]


@pytest.mark.parametrize("task_type", ["getResponse", "getTaskDetails", "modelSearch", "accountManagement"])
def test_a_read_is_sent_again(task_type: str) -> None:
    assert can_resend({"taskType": task_type, "taskUUID": "t"})


@pytest.mark.parametrize("task_type", DEDUPED)
def test_an_async_submission_the_api_dedupes_is_sent_again(task_type: str) -> None:
    assert can_resend({"taskType": task_type, "taskUUID": "t", "deliveryMethod": "async"})


@pytest.mark.parametrize("task_type", ["textInference", "audioInference"])
def test_an_async_submission_the_api_runs_twice_is_not(task_type: str) -> None:
    assert not can_resend({"taskType": task_type, "taskUUID": "t", "deliveryMethod": "async"})


@pytest.mark.parametrize("task_type", DEDUPED)
def test_a_sync_task_is_not_sent_again(task_type: str) -> None:
    assert not can_resend({"taskType": task_type, "taskUUID": "t", "deliveryMethod": "sync"})
    assert not can_resend({"taskType": task_type, "taskUUID": "t"})


@pytest.mark.parametrize("task_type", ["imageUpload", "mediaStorage", "modelUpload"])
def test_an_upload_is_not_sent_again(task_type: str) -> None:
    assert not can_resend({"taskType": task_type, "taskUUID": "t", "deliveryMethod": "async"})


class TestCanRecover:
    @pytest.mark.parametrize("number_results", [None, 1, "1"])
    def test_a_single_sync_inference_task_can_be_read_back(self, number_results: Any) -> None:
        task: LoosePayload = {"taskType": "imageInference", "deliveryMethod": "sync", "numberResults": number_results}

        assert can_recover(task) is True
