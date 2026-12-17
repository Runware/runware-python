"""
Client-side request validation against fetched schemas.

Opt-in via `validate=True` on the SDK config or `RunOptions.validate=True` per
call. Schemas are fetched from `https://schemas.runware.ai/resolve/:id`,
compiled by fastjsonschema, and cached per model.
"""

from __future__ import annotations

import asyncio
from collections.abc import Callable
from concurrent.futures import Future
from threading import Lock
from typing import cast

import aiohttp
import fastjsonschema  # pyright: ignore[reportMissingTypeStubs]

from ._docs_cache import clear_docs_url_cache, set_docs_url_for_model
from .constants import SCHEMAS_BASE_URL
from .errors import create_runware_error
from .logger import Logger

Validator = Callable[[dict[str, object]], object]
_JsonSchemaException: type[Exception] = fastjsonschema.JsonSchemaException

# Each SyncRunware has its own loop. Share a thread-safe future only during the lookup.
_validator_cache: dict[str, Future[Validator | None] | Validator | None] = {}
_cache_lock = Lock()


def clear_validator_cache() -> None:
    """Reset the in-process compiled-validator cache."""
    with _cache_lock:
        _validator_cache.clear()
        clear_docs_url_cache()


async def validate_tasks(
    tasks: list[dict[str, object]],
    *,
    log: Logger,
    session: aiohttp.ClientSession,
) -> None:
    """
    Validate each task in the batch. Raises RunwareError(code='validation')
    on the first failure. Tasks without a `model` field are skipped (utility
    tasks like getResponse, accountManagement).
    """
    for task in tasks:
        model = task.get("model")
        if not isinstance(model, str):
            continue

        validator = await _get_validator(model, log=log, session=session)
        if validator is None:
            continue

        try:
            validator(task)
        except _JsonSchemaException as exc:
            raise _build_validation_error(task, exc) from exc


async def _get_validator(
    model: str,
    *,
    log: Logger,
    session: aiohttp.ClientSession,
) -> Validator | None:
    while True:
        with _cache_lock:
            if model not in _validator_cache:
                future = Future[Validator | None]()
                _validator_cache[model] = future
                break
            cached = _validator_cache[model]
        if cached is None or callable(cached):
            return cached
        # Canceling a waiter must leave the lookup running. If its owner cancels,
        # another caller takes over with its own session.
        waiter = asyncio.wrap_future(cached)
        await asyncio.wait({waiter})
        if not waiter.cancelled():
            return waiter.result()

    cacheable = False
    validator: Validator | None = None
    try:
        schema = await _fetch_model_schema(model, log=log, session=session)
        if schema is not None:
            validator = cast(
                Validator,
                fastjsonschema.compile(schema),  # pyright: ignore[reportUnknownMemberType]
            )
        cacheable = True
    except aiohttp.ClientError:
        # Skip local validation for callers sharing this lookup and retry on the next call.
        pass
    except asyncio.CancelledError:
        future.cancel()
        raise
    except BaseException as exc:
        future.set_exception(exc)
        raise
    finally:
        with _cache_lock:
            if _validator_cache.get(model) is future:
                if cacheable:
                    _validator_cache[model] = validator
                else:
                    del _validator_cache[model]
    future.set_result(validator)
    return validator


async def _fetch_model_schema(
    model: str,
    *,
    log: Logger,
    session: aiohttp.ClientSession,
) -> dict[str, object] | None:
    url = f"{SCHEMAS_BASE_URL}/resolve/{model}"
    try:
        async with session.get(url) as response:
            if response.status == 404:
                return None
            if not response.ok:
                raise aiohttp.ClientError(f"HTTP {response.status}")
            payload = cast(dict[str, object], await response.json())
    except aiohttp.ClientError as exc:
        log.warn(f"Schema resolve error for {model}: {exc}", {"url": url})
        raise

    documentation = payload.get("documentation")
    if isinstance(documentation, str):
        set_docs_url_for_model(model, documentation)

    request_schema = payload.get("requestSchema")
    if isinstance(request_schema, dict):
        return cast(dict[str, object], request_schema)
    return None


def _build_validation_error(task: dict[str, object], exc: Exception) -> Exception:
    # fastjsonschema's JsonSchemaException carries `message`, `path`, `rule`,
    # and `rule_definition` attributes but the library is untyped, so we
    # access them defensively via getattr.
    message = cast(str, getattr(exc, "message", str(exc)))
    raw_path_any = cast(object, getattr(exc, "path", None))
    raw_path: list[object] = (
        cast(list[object], raw_path_any) if isinstance(raw_path_any, list) else []
    )
    parameter: str | None = None
    if len(raw_path) > 1:
        # path[0] is usually "data" (the root). Skip it for the user-facing param name.
        parts = [str(p) for p in raw_path[1:]]
        parameter = ".".join(parts) or None

    task_type = task.get("taskType")
    task_uuid = task.get("taskUUID")
    model = task.get("model")
    return create_runware_error(
        "validationFailed",
        f"Validation failed for {task_type}: {message}",
        parameter=parameter,
        task_type=task_type if isinstance(task_type, str) else None,
        task_uuid=task_uuid if isinstance(task_uuid, str) else None,
        model=model if isinstance(model, str) else None,
        validation_errors=[
            {
                "message": message,
                "path": list(raw_path),
                "rule": cast(object, getattr(exc, "rule", None)),
                "rule_definition": cast(object, getattr(exc, "rule_definition", None)),
            }
        ],
    )
