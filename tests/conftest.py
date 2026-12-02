from __future__ import annotations

import asyncio

import pytest

from runware.errors import create_runware_error


@pytest.fixture
def fake_clock(monkeypatch: pytest.MonkeyPatch) -> dict[str, float]:
    """Runs the client's waits on a clock that moves only when it sleeps."""
    clock = {"now": 1000.0}

    class _Time:
        @staticmethod
        def monotonic() -> float:
            return clock["now"]

    async def sleep(seconds: float, cancel_event: asyncio.Event | None) -> None:
        if cancel_event is not None and cancel_event.is_set():
            raise create_runware_error("aborted", "Request aborted during polling")
        clock["now"] += seconds
        await asyncio.sleep(0)

    monkeypatch.setattr("runware.client.time", _Time)
    monkeypatch.setattr("runware.client._interruptible_sleep", sleep)
    return clock
