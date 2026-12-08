# Runware Python SDK

Python SDK for the Runware platform. A unified API for image, video, audio, text, and 3D generation — powered by the [Runware inference platform](https://runware.ai).

[Documentation](https://runware.ai/docs) · [Report a bug](https://github.com/runware/runware-python/issues)

- **One method for everything** — `.run()` handles every model type
- **Schema-driven types** — generated from Runware's canonical JSON schemas
- **WebSocket and REST transports** — persistent connections or stateless HTTP
- **LLM streaming via SSE** — token-by-token text generation with `.stream()`
- **Automatic model resolution** — the SDK resolves task types from AIR identifiers
- **Python 3.11+, async or blocking** — `Runware` for asyncio, `SyncRunware` for scripts and notebooks


## Installation

```bash
pip install runware-sdk
```

## Quick start

Generate an image in five lines:

```python
from runware import SyncRunware

with SyncRunware() as client:
    results = client.run({
        "model": "runware:400@1",
        "positivePrompt": "A serene mountain landscape at sunset",
        "width": 1024,
        "height": 1024,
    })
    print(results[0]["imageURL"])
```

In async code, use `Runware` and `await` the same methods:

```python
import asyncio
import os
from runware import Runware

async def main() -> None:
    async with Runware(api_key=os.environ["RUNWARE_API_KEY"]) as client:
        results = await client.run({
            "model": "runware:400@1",
            "positivePrompt": "A serene mountain landscape at sunset",
            "width": 1024,
            "height": 1024,
        })
        print(results[0]["imageURL"])

asyncio.run(main())
```

The SDK resolves `runware:400@1` to the right task type automatically. `RUNWARE_API_KEY` is read from the environment if you don't pass `api_key=...` explicitly.

More runnable patterns in [`examples/`](./examples/) — curated models, community fine-tunes, streaming, the WebSocket transport.

### Blocking client

`SyncRunware` takes the same arguments as `Runware` and has the same methods and types, without `await`. A stream reads with a plain `for`:

```python
with SyncRunware() as client:
    stream = client.stream({
        "model": "openai:gpt@5.5",
        "messages": [{"role": "user", "content": "Tell me a story about a robot"}],
    })
    for word in stream.text_stream:
        print(word, end="", flush=True)
```

It runs the async client on an event loop of its own in a background thread, so it also works in a notebook or inside async code, where it blocks the calling loop while it waits, and the WebSocket stays open between calls. Calls from several threads share that loop. `on_result` and `on_progress` run on the client's thread, and calling the client from them raises an error. To stop a call, give it a `timeout` or press Ctrl-C, which cancels it, a stream included. `cancel_event` and a session passed in `dependencies` are bound to an event loop, so `SyncRunware` refuses them. Close the client with `with` or `close()`, from any thread: calls still running then fail with a `RunwareError`. One left open is closed when it is garbage collected or the program exits. A client works only in the process that created it, so a forked worker creates its own.

## Core Concepts

### One method for everything

Every inference task goes through `.run()`, or through `.submit()` and `.result()` when you [collect it later](#submit-now-collect-later). The SDK determines the task type from the model's AIR identifier:

```python
# Image generation
images = await client.run({
    "model": "runware:400@1",
    "positivePrompt": "Abstract digital art",
    "width": 1024, "height": 1024,
})

# Video generation
videos = await client.run({
    "model": "google:3@3",
    "positivePrompt": "Ocean waves at sunset",
    "width": 1280,
    "height": 720,
    "duration": 8,
})

# Text inference (LLM)
responses = await client.run({
    "model": "openai:gpt@5.5",
    "messages": [{"role": "user", "content": "Explain quantum computing"}],
})

# Audio generation (designs a voice from the prompt, then speaks the text)
audio = await client.run({
    "model": "alibaba:qwen@3-tts-1.7b-voicedesign",
    "positivePrompt": "A calm, friendly young woman with a soft tone",
    "speech": {"text": "Hello world", "voice": "design"},
})
```

### Typed params per architecture

When you know the architecture, import its `Params` TypedDict from `runware.types.task_map` and annotate your call:

```python
from runware.types.task_map import SdxlArchParams

params: SdxlArchParams = {
    "model": "civitai:133005@782002",
    "taskType": "imageInference",
    "positivePrompt": "A professional headshot portrait",
    "negativePrompt": "blurry, distorted",
    "width": 1024,
    "height": 1024,
    "steps": 30,
    "scheduler": "DPMSolverMultistep",
}
images = await client.run(params)
```

The generated module ships params and result TypedDicts for every architecture and operation, plus three lookup dicts:

- `architecture_task_types` — `sdxl`, `flux-1-dev`, `pony`, `illustrious`, and more
- `modality_task_types` — `image`, `video`, `audio`, `text`, `3d`
- `operation_task_types` — `caption-image`, `upscale-image`, `remove-background-image`, `prompt-enhance`, `vectorize`, and more

### Community and trained models

For models not built into the SDK (community uploads, fine-tunes), the registry won't have them yet — pass `taskType` explicitly:

```python
images = await client.run({
    "model": "runware:exactly-illustrative@my-trained-style",
    "taskType": "imageInference",
    "positivePrompt": "A lighthouse on a rocky cliff at twilight",
    "width": 1024,
    "height": 1024,
})
```

Validation (when enabled) automatically picks the right schema for the AIR — no extra option needed.

### Curated-model slugs

The registry indexes every curated model under both its AIR (`runware:400@1`) and its slug (`bfl-flux-2-dev`). You can pass either:

```python
# Both call the same model.
await client.run({"model": "runware:400@1", "positivePrompt": "..."})
await client.run({"model": "bfl-flux-2-dev", "positivePrompt": "..."})
```

The SDK rewrites slugs to canonical AIRs before sending. Non-curated identifiers (custom fine-tunes, unknown strings) pass through unchanged.

## LLM Streaming

For text models, `.stream()` delivers tokens as they're generated:

```python
stream = await client.stream({
    "model": "openai:gpt@5.5",
    "messages": [{"role": "user", "content": "Tell me a story about a robot"}],
})

async for word in stream.text_stream:
    print(word, end="", flush=True)
```

`stream()` returns a `TextStream` with multiple ways to consume the response:

```python
stream = await client.stream({
    "model": "openai:gpt@5.5",
    "messages": [{"role": "user", "content": "Explain gravity"}],
})

# Iterate text deltas
async for word in stream.text_stream:
    print(word, end="", flush=True)

# Iterate reasoning content (reasoning models)
async for thought in stream.reasoning_stream:
    print(f"[thinking] {thought}")

# Get the full text at once (awaits the entire stream)
full_text = await stream.text()

# Get the final result with metadata
result = await stream.result()
print(result.text)
print(result.finish_reason)  # "stop", "length", etc.
print(result.usage)          # {"promptTokens": ..., "completionTokens": ...}
print(result.cost)           # USD cost
```

> **Note:** `stream()` only supports `numberResults: 1`. For multiple completions use `run()` — `stream()` raises if you pass `numberResults > 1`.

## Transport Options

### WebSocket (default)

Best when you make multiple requests or want real-time feedback:

```python
async with Runware(transport="websocket") as client:
    images = await client.run({"model": "runware:400@1", "positivePrompt": "..."})
    videos = await client.run({"model": "google:3@3", "positivePrompt": "...", "width": 1280, "height": 720})
```

WebSocket connections are automatically recovered on network interruptions. Requests made while the connection is down wait for it to come back. After a reconnect, the SDK sends again any read, and any async request the API refuses to run twice, that had no reply yet. A request that may already have run is never sent twice. A sync inference task with one result is read back with `getTaskDetails` until its timeout. Anything else that may have run (uploads, async text and audio, a sync task with several results) fails with a `connection` error and `retryable=False`.

### REST

Best for serverless functions or one-off requests:

```python
async with Runware(transport="rest") as client:
    images = await client.run({
        "model": "runware:400@1",
        "positivePrompt": "A landscape painting",
        "width": 1024, "height": 1024,
    })
```

## Concurrent Operations

Run multiple tasks in parallel with `asyncio.gather`:

```python
import asyncio

async with Runware() as client:
    images, upscaled, caption = await asyncio.gather(
        client.run({
            "model": "runware:400@1",
            "positivePrompt": "Abstract art",
            "numberResults": 3,
        }),
        client.run({
            "model": "runware:504@1",
            "taskType": "upscale",
            "inputs": {"image": "https://example.com/photo.jpg"},
        }),
        client.run({
            "model": "runware:150@2",
            "taskType": "caption",
            "inputs": {"image": "https://example.com/photo.jpg"},
        }),
    )
```

## Submit now, collect later

`run()` waits for the results. To send a task and collect it later, from the same process or another, split it in two. `submit()` returns once the API has accepted the task, so a refused request fails there, and `result()` waits for its results as `run()` does:

```python
task = await client.submit({
    "model": "google:3@3",
    "positivePrompt": "Ocean waves at sunset",
    "width": 1280,
    "height": 720,
    "duration": 8,
})
print(task.task_uuid)  # keep it to collect the task later

videos = await client.result(task)
```

`task` is a `SubmittedTask` (`task_uuid`, `task_type`, `number_results`), and its type carries the result type. Another process waits for the same task with the taskUUID alone, and gets every result even without `number_results`:

```python
videos = await client.result(task_uuid)
```

A `cancel_event` or `timeout` on `result()` stops the wait, not the task, so a later `result()` picks it up again. A taskUUID the API has no record of fails with a `notFound` error after 30 seconds. To be told when the task finishes instead of waiting, put a `webhookURL` in the params. The task runs, and is billed, whether or not anything waits for it. `SyncRunware` has both methods without `await`.

## Cancellation

Pass an `asyncio.Event` and `.set()` it to cancel mid-flight. Works for `run()` and `stream()`, on both transports.

> **Heads-up:** cancel is client-side only. The server keeps processing the task and **you will be billed for it**. Cancelling just stops the SDK from waiting for the result. The error carries the task's `task_uuid`, so `client.result(error.task_uuid)` can still collect it (see [Submit now, collect later](#submit-now-collect-later)).

```python
import asyncio
from runware import RunOptions, RunwareError

async def main() -> None:
    async with Runware() as client:
        cancel = asyncio.Event()

        async def deadline() -> None:
            await asyncio.sleep(5)
            cancel.set()

        asyncio.create_task(deadline())

        try:
            await client.run(
                {"model": "runware:400@1", "positivePrompt": "A detailed scene"},
                RunOptions(cancel_event=cancel),
            )
        except RunwareError as exc:
            if exc.code == "aborted":
                print("Cancelled")
```

For streams, set the cancel event to end iteration:

```python
from runware import StreamOptions

stream = await client.stream(
    {"model": "openai:gpt@5.5", "messages": [{"role": "user", "content": "..."}]},
    StreamOptions(cancel_event=cancel),
)
async for word in stream.text_stream:
    print(word, end="")
    if some_condition:
        cancel.set()
```

## Result and progress callbacks

Two callbacks let you observe a task as it unfolds:

- **`on_result(item)`** — fires once per item the moment it reaches a terminal state (`success` or `error`). For `numberResults > 1`, fires up to N times. Useful for streaming results into a UI as they appear.
- **`on_progress(item)`** — fires when an item's `progress` field changes (0-100). Currently only a handful of long-running models emit progress (mostly training).

```python
from runware import RunOptions

def watch(item: dict) -> None:
    if item.get("status") == "success":
        print("ready:", item.get("imageURL"))
    else:
        print("failed:", item.get("error"))

def progress(item: dict) -> None:
    print(f"{item.get('progress')}%")

results = await client.run(
    {"model": "google:3@3", "positivePrompt": "Ocean waves", "width": 1280, "height": 720, "numberResults": 3},
    RunOptions(on_result=watch, on_progress=progress),
)
```

Error items fire `on_result` **before** the call raises — so when a per-result failure happens (provider hiccup, one of N results moderated, etc.), you still see the successful items via callback before the call raises. Same behavior on both WebSocket and REST. Request-level failures (`validation`, `auth`, `quota`, `rateLimit`) are the exception: they raise at submit time, before any results exist.

## Error Handling

All SDK errors are `RunwareError` instances:

```python
from runware import Runware, RunwareError

async with Runware() as client:
    try:
        results = await client.run({
            "model": "runware:400@1",
            "positivePrompt": "A detailed rendering",
        })
    except RunwareError as exc:
        print(exc.code)              # 'validation' | 'auth' | 'quota' | ...
        print(exc.retryable)         # True for provider/timeout/connection/rateLimit/serverError, unless the task may already have run
        print(exc.message)           # Human-readable description
        print(exc.parameter)         # Which param caused the error, if any
        print(exc.api_code)          # The catalog code, such as 'invalidValue', on models that use it
        print(exc.details)           # The rule fields of that code, such as {'min': 2, 'max': 45}
        print(exc.documentation)     # Link to model / utility / errors docs
        print(exc.task_uuid)         # Request UUID
        print(exc.status_code)       # HTTP status, when applicable
        print(exc.validation_errors) # Per-field errors when validate=True
```

For cross-realm setups (different asyncio loops, subprocess boundaries) use `is_runware_error(exc)` instead of `isinstance`:

```python
from runware import is_runware_error

if is_runware_error(exc):
    ...
```

`code` is a small, stable enum: `validation`, `auth`, `quota`, `rateLimit`, `safety`, `provider`, `timeout`, `notFound`, `serverError`, `connection`, `aborted`, `unknown`. Switch on it for high-level handling. A model with [stable errors](https://runware.ai/docs/models-api/errors#error-codes) answers with a fixed set of codes and sends the rule the request broke. `api_code` holds that code and `details` the rule, such as `min` and `max`, so you can read the limit instead of parsing the message. Other models leave both unset, and their `message` says what went wrong.

```python
if exc.code == "validation":
    # Show form error, use exc.parameter to highlight the field
    ...
elif exc.code == "quota":
    # Redirect to billing
    ...
elif exc.retryable:
    # Backoff and retry
    ...
```

### Raising your own RunwareError

If you're wrapping the SDK behind another layer and want to surface errors with the same shape, build one with `create_runware_error`:

```python
from runware import create_runware_error

raise create_runware_error(
    "invalidParameter",
    "Width must be a multiple of 64",
    parameter="width",
    task_type="imageInference",
)
```

The constructor derives `code` and `documentation` URL from the raw code + model/parameter context — same logic the SDK uses internally.

## Configuration

`Runware(...)` accepts keyword arguments matching the `SDKConfig` dataclass:

| Field | Default | Notes |
|---|---|---|
| `api_key` | from `RUNWARE_API_KEY` | required |
| `transport` | `"websocket"` | or `"rest"` |
| `http_base_url` | `https://api.runware.ai/v1` | include the version path |
| `ws_base_url` | `wss://ws-api.runware.ai/v1` | include the version path |
| `timeout` | `1_200_000` (ms) | per-HTTP-call (one POST, one `getResponse` poll) |
| `poll_timeout` | `1_200_000` (ms) | end-to-end polling budget on either transport |
| `auth_timeout` | `15_000` (ms) | WebSocket auth handshake |
| `max_retries` | `3` | REST retries after a timeout, a network error, a 5xx, a 408 or a 429. A request that could run twice (sync tasks, uploads, async text and audio) is resent only when it never reached the API (408, 429, or a connection that never opened). When its outcome is unknown, a sync inference task with one result is read back with `getTaskDetails`, and anything else fails with `retryable=False` and the `task_uuid` to read its result |
| `retry_delay` | `1_000` (ms) | base backoff |
| `retry_strategy` | `"exponential"` | or `"linear"` |
| `max_reconnect_attempts` | `inf` | WebSocket reconnect cap |
| `debug` | `False` | enable structured debug logs |
| `validate` | `False` | enable client-side schema validation |
| `dependencies` | `None` | inject a custom `aiohttp.ClientSession` and/or `ws_connect` |
| `log_sink` | `None` | pluggable destination for log entries |

### Custom log sink

By default, logs go through Python's stdlib `logging` under the `runware` logger. To send them elsewhere (Datadog, Sentry, a file, an aggregator), pass a `log_sink`:

```python
from runware import LogEntry, Runware

def sink(entry: LogEntry) -> None:
    # entry: { category, message, data, timestamp }
    print(entry.category, entry.message, entry.data)

async with Runware(debug=True, log_sink=sink) as client:
    ...
```

Categories: `connection`, `auth`, `heartbeat`, `send`, `receive`, `request`, `retry`, `error`, `warn`, `info`. With `debug=False`, the logger is a noop — every call drops, no I/O.

### Picking up newly-launched models

New Runware models become usable automatically — no SDK update needed. To force a refresh immediately (instead of waiting for the next 5-minute background cycle):

```python
await client.refresh_registry()
results = await client.run({"model": "newprovider:1@1", "positivePrompt": "..."})
```

The registry caches the model map for 5 minutes. A bundled snapshot ships with the package and is used as a fallback when the network is unreachable.

### Async delivery

The SDK sends `deliveryMethod: "async"` by default for all inference tasks. On both transports, the server stores the result and the SDK polls `getResponse` until the task completes — that's why the same `poll_timeout` controls behavior on REST and WebSocket alike (default: 20 minutes).

For long tasks (video, training, large upscale), raise `poll_timeout`:

```python
client = Runware(poll_timeout=1_800_000)  # 30 minutes
```

Or per-call via `RunOptions`:

```python
videos = await client.run(
    {"model": "google:3@3", "positivePrompt": "Ocean waves", "width": 1280, "height": 720},
    RunOptions(timeout=600_000),
)
```

#### Opting into sync delivery

For fast tasks (text inference, fast image gen, captioning) you can skip the polling round-trips by setting `deliveryMethod: "sync"`. The server holds the response open and pushes back the result in one round trip:

```python
responses = await client.run({
    "model": "openai:gpt@5.5",
    "messages": [{"role": "user", "content": "Hello"}],
    "deliveryMethod": "sync",
})
```

On **WebSocket** this is where the persistent connection pays off — one frame in, one frame back, no polling.
On **REST** it's a single HTTP request with the full result in the response body.

Pick sync when the task finishes inside the server's 120s wait. Over **REST**, a task still running at that point comes back with `"status": "processing"`, and the SDK polls `getResponse` for it, so the call still returns the result. Over **WebSocket**, sync has no such fallback. For anything longer — video, 3D, large upscale, multi-result batches — stick with the async default.

### Per-call options

The second argument to `client.run()` and `client.stream()` is a `RunOptions` / `StreamOptions` instance — per-call overrides that don't belong on the client:

```python
from runware import RunOptions

await client.run(
    {"model": "runware:400@1", "positivePrompt": "A landscape"},
    RunOptions(
        timeout=600_000,         # ms — override config.poll_timeout, and config.timeout for each REST request, for this call
        cancel_event=cancel,     # asyncio.Event — cancel this call
        on_result=watch,         # fires per item as it completes
        on_progress=progress,    # fires when an item's progress % changes
        validate=True,           # override config.validate for this call
    ),
)
```

`stream()` accepts `StreamOptions` with `timeout`, `cancel_event`, and `validate` (no polling means no per-item callbacks).

## Validation

Enable client-side validation to catch invalid parameters before they reach the API:

```python
async with Runware(validate=True) as client:
    await client.run({"model": "...", ...})  # raises RunwareError(code='validation') on bad params
```

The schema for each model is fetched on first use and cached per-process. Works the same for curated models and community fine-tunes — pass nothing beyond `validate=True`.

If the schema can't be fetched (network failure, model unknown to the registry), validation is silently skipped and the server still validates as the source of truth.

Validation errors come back as a `RunwareError` with `code="validation"` and structured details on `validation_errors`:

```python
from runware import RunwareError

try:
    await client.run({...})
except RunwareError as exc:
    if exc.code == "validation":
        print(exc.task_type)          # "imageInference"
        print(exc.validation_errors)  # [{message, path, rule, rule_definition}]
```

Validation can also be toggled **per call** via `RunOptions.validate`, which overrides `config.validate`:

```python
# Force on for one call even if config.validate is False
await client.run({...}, RunOptions(validate=True))

# Skip for one call even if config.validate is True
await client.run({...}, RunOptions(validate=False))
```

To clear the in-process validator cache (e.g., after a server-side schema change without restarting):

```python
from runware import clear_validator_cache
clear_validator_cache()
```

## Utility Methods

```python
# Search for available models
models = await client.model_search({
    "search": "portrait",
    "category": "checkpoint",
    "architecture": "sdxl",
    "limit": 10,
})

# Store media (images, video, audio, 3D models) for reuse as input. Returns a mediaUUID.
# Supersedes the deprecated, image-only image_upload.
uploaded = await client.media_storage({
    "operation": "upload",
    "media": "https://example.com/photo.jpg",  # URL, Data URI, or Base64
})

# Delete stored media by its mediaUUID
await client.media_storage({"operation": "delete", "media": uploaded[0]["mediaUUID"]})

# Get account details
account = await client.account_management({"operation": "getDetails"})

# Retrieve a previously executed task
archived = await client.get_task_details({"taskUUID": "abc-123"})

# Read where an async task stands right now: one row per result, with its status
rows = await client.get_response({"taskUUID": "abc-123"})

# Upload a custom model
await client.model_upload({
    "category": "checkpoint",
    "architecture": "sdxl",
    "format": "safetensors",
    # ... plus model file details
})
```

`get_task_details` vs `get_response`: use `get_task_details` for "look up something I ran before" — it queries the task archive. `get_response` reads where an async task stands right now, one row per result with its `status`. To wait for the results, use `result()` (see [Submit now, collect later](#submit-now-collect-later)).

## Serverless apps

`client.invoke()` calls an endpoint on one of your own Serverless apps and returns the finished task. A separate API from inference, reached through the same client and raising the same error type.

```python
task = await client.invoke("image-tools", "generate", {"prompt": "a red bicycle"})

task["status"]   # "completed" or "failed"
task["output"]   # whatever your handler returned
```

`delivery_method` decides how the wait happens, not whether you get a result. `async` is the default and polls without holding a connection, which is what a long job wants. `sync` holds one request open and is the fast path for work that finishes in seconds.

```python
from runware import InvokeOptions

task = await client.invoke(
    "image-tools",
    "generate",
    {"prompt": "a red bicycle"},
    options=InvokeOptions(delivery_method="sync"),
)
```

Every invocation carries a task id, generated unless you pass one. Sending the same id again returns the task it already names instead of starting a second, so a call whose response was lost is safe to repeat.

`wait=False` returns as soon as the task is accepted and leaves it running. Read the id off it and pick the task up later with `get_task`.

```python
accepted = await client.invoke(
    "image-tools", "train", {"epochs": 10}, options=InvokeOptions(wait=False),
)

task = await client.get_task("image-tools", accepted["id"])
```

A task that runs and fails comes back with `status` set to `"failed"` and its `error` set. Only a failure to start raises.

An app id names one copy of the app per environment. Calls go to `production` unless you name another environment, for the whole client or for one call. Waiting polls the task in the environment it was invoked in; when you call `get_task` yourself, pass that same environment. An environment paused at its monthly budget refuses an invocation with a `quota` error, which is not retried: it holds until the budget is raised or the UTC month turns.

```python
client = Runware(serverless_environment="staging")

task = await client.invoke("image-tools", "generate", {"prompt": "a red bicycle"})

task = await client.invoke(
    "image-tools", "generate", {"prompt": "a red bicycle"}, environment="production",
)
accepted = await client.invoke(
    "image-tools", "train", {"epochs": 10}, environment="dev", options=InvokeOptions(wait=False),
)
task = await client.get_task("image-tools", accepted["id"], environment="dev")
```

## Content metadata

`client.content.*` exposes Runware's curated model catalog as read-only metadata — names, AIRs, headlines, capabilities, pricing, examples. Public information, no extra cost.

```python
# List curated models, optionally filtered
models = await client.content.list_models({
    "capability": "io:text-to-image",
    "category": "image",
    "creator": "black-forest-labs",
    "search": "flux",
})

# Single curated model by id
model = await client.content.get_model("alibaba-z-image-turbo")

# Sample input/output pairs the model can produce
examples = await client.content.get_model_examples("flux-1-dev")

# Pricing summary and per-configuration examples
pricing = await client.content.get_model_pricing("flux-1-dev")

# Discover the capability taxonomy (io:*, op:*, form:*)
capabilities = await client.content.list_capabilities()

# Collections (Runware-defined model groupings) with full model objects inlined
collections = await client.content.list_collections({"category": "image"})

# Creators with their curated models inlined
creators = await client.content.list_creators()
google = await client.content.get_creator("google")

# Pagination — pass paginate=True to get {"total", "limit", "offset", "items"}
page = await client.content.list_models({"paginate": True, "limit": 25, "offset": 0})
```

The per-model methods (`get_model`, `get_model_examples`, `get_model_pricing`) accept either the model's AIR or its catalog slug (the `model` field returned by `list_models`).

`creator`, `capabilities`, and `architecture` on each model are returned as id strings — resolve them against `list_creators`, `list_capabilities`, and the architecture id respectively when you need the human-readable label. Collections and creators are the only endpoints that resolve their inner `models` array to full objects.

## File helpers

**The SDK never reads the filesystem on its own.** A string you pass as a parameter is sent as that string, prompts and media parameters alike. When you want a file's contents on the wire, you say so:

```python
from runware import file_to_base64, file_to_data_uri

await client.run({"model": "...", "seedImage": file_to_base64("photo.jpg")})
await client.media_storage({"operation": "upload", "media": file_to_data_uri("photo.jpg")})
```

`file_to_base64` returns raw base64, with no `data:` prefix and no MIME type, which is what a media parameter takes most directly: the server reads the real format from the bytes. `file_to_data_uri` returns a `data:<mime>;base64,...` URI, taking the MIME from the file's extension.

Both accept a `str`, a `Path`, `bytes`, or a file-like object, so a blob you already hold in memory needs no round trip through disk.

> Before 1.7.1 the SDK replaced any string that happened to name a readable file with that file's contents, in every parameter. Passing a path straight to `seedImage` no longer works: wrap it in `file_to_base64`.

## Custom dependencies

For testing, proxies, or custom auth flows, pass a `RuntimeDependencies`:

```python
import aiohttp
from runware import Runware, RuntimeDependencies

session = aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=60))

async with Runware(
    api_key="...",
    dependencies=RuntimeDependencies(session=session),
) as client:
    ...
```

Pass `ws_connect=...` similarly to override the WebSocket connect path (defaults to `websockets.connect`). Injected sessions are not closed on `client.close()` — you own the lifecycle.

## License

MIT
