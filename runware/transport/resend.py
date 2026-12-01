"""Which tasks a transport may send again after they may have reached the server."""

from __future__ import annotations

from typing import cast

from ..errors import RunwareError
from ..types.sdk import LoosePayload

_READ_ONLY_TASK_TYPES = frozenset({"getResponse", "getTaskDetails", "modelSearch", "accountManagement"})

# Task types whose async submission the server refuses with `conflictTaskUUID`
# once it has the original. Its handlers for textInference and audioInference
# never check, and run a repeat again (measured on prod 2026-11-30).
_ASYNC_DEDUPED_TASK_TYPES = frozenset({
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
})

# A repeat that arrives within about 20 ms of the original runs twice.
ASYNC_RESEND_MIN_AGE_SECONDS = 1.0


def is_deduped_async_submission(task: LoosePayload) -> bool:
    return task.get("deliveryMethod") == "async" and task.get("taskType") in _ASYNC_DEDUPED_TASK_TYPES


def can_resend(task: LoosePayload) -> bool:
    """
    Whether a task that may have reached the server can be sent again without
    running it twice: a read, or an async submission the server dedupes.
    Anything else, sync inference and uploads included, would run and bill again.
    """
    return task.get("taskType") in _READ_ONLY_TASK_TYPES or is_deduped_async_submission(task)


def _result_reader(tasks: list[LoosePayload]) -> str:
    asynchronous = sum(1 for task in tasks if task.get("deliveryMethod") == "async")
    if asynchronous == len(tasks):
        return "getResponse"
    return "getTaskDetails" if asynchronous == 0 else "getResponse or getTaskDetails"


_MAY_STILL_RUN = "The task may still be running, so sending it again would run and bill it twice."


def may_still_run_note(tasks: list[LoosePayload], reader: str | None = None) -> str:
    """
    Say where to read the result of tasks that may still be running. Sending
    them again would run and bill them twice. `getTaskDetails` can take a few
    seconds to show a finished sync task.
    """
    uuids = ", ".join(str(task.get("taskUUID")) for task in tasks)
    return f"{_MAY_STILL_RUN} Read its result with {reader or _result_reader(tasks)} for {uuids}."


def mark_may_still_run(
    error: RunwareError, tasks: list[LoosePayload], reader: str | None = None,
) -> RunwareError:
    error.retryable = False
    # A frame from the transport may carry the note already.
    if _MAY_STILL_RUN not in error.message:
        error.args = (f"{error.message}. {may_still_run_note(tasks, reader)}",)
    if len(tasks) == 1:
        error.task_uuid = cast(str | None, tasks[0].get("taskUUID"))
        if error.task_type is None:
            error.task_type = cast(str | None, tasks[0].get("taskType"))
    return error
