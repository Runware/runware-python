# Changelog

## 2.7.0

### Added

- Parameter and result types for these models. The SDK runs any Runware model, including ones released after the version you have installed, and looks each one up when you call it.
  - Bria RMBG 3.0 (`bria:rmbg@3.0`)
  - Fish Audio Drama 3 (`fishaudio:drama@3`)
  - Gemini 3.8 Flash-Lite TTS (`google:gemini@3.8-flash-lite-tts`)
  - Gemini Transcribe 1 (`google:gemini-transcribe@1`)
  - Hy Image 3.5 (`tencent:hy-image@3.5`)
  - Lyria 4 (`google:lyria@4`)
  - MAI-Voice-2.1 (`microsoft:mai-voice@2.1`)
  - MAI-Voice-2.1-Flash (`microsoft:mai-voice@2.1-flash`)
  - Qwen-Audio-3.1-ASR-Flash-Filetrans (`alibaba:qwen-audio@3.1-asr-flash-filetrans`)
  - Qwen-Audio-3.1-TTS-Flash (`alibaba:qwen-audio@3.1-tts-flash`)
  - Qwen-Audio-3.1-TTS-Next (`alibaba:qwen-audio@3.1-tts-next`)
  - Qwen-Image-3.5 (`alibaba:qwen-image@3.5`)
  - Rodin Gen-2.5 (`hyper3d:rodin@gen-2.5`)
  - Smart Low-Poly (`hyper3d:smart-low-poly@0`)
  - Topaz Labs Hyperion 3 Bit-Depth (`topazlabs:hyperion-bit-depth@3`)
  - Topaz Labs Hyperion 3 HDR (`topazlabs:hyperion-hdr@3`)
  - Tripo P2 (`tripo:p2@0`)
  - Vidu Q4 Preview (`vidu:q4@preview`)
- `contentMarking` in the params of HappyOyster 1.5 Adventure (`alibaba:happyoyster@1.5-adventure`).

### Changed

- `duration` of HappyOyster 1.5 Adventure takes any number of seconds from 60 to 600. It took 60, 90 or 120.

## 2.6.0

### Added

- Parameter and result types for HappyOyster 1.5 Adventure (`alibaba:happyoyster@1.5-adventure`). The SDK runs any Runware model, including ones released after the version you have installed, and looks each one up when you call it.
- `WorldInferenceParams` and `WorldInferenceResult`, the types of the new `worldInference` task.
- `listCost` on every result that has `cost`, and `list_cost` on text streams. It is the price before your organization's discount, and the API returns it when a discount applies.

### Fixed

- `run()` and `result()` wait for the recording of a live world session. They returned while the session was still running, with only its access data. To get that data, send the session with `submit()` and read `outputs.session` with `get_response()`. See [Submit now, collect later](https://github.com/Runware/runware-python#submit-now-collect-later).
- An error for a request that was canceled or timed out no longer fails the other requests on the same WebSocket connection.

## 2.5.0

### Added

- Parameter and result types for these models. The SDK runs any Runware model, including ones released after the version you have installed, and looks each one up when you call it.
  - Fish Audio S3 Pro (`fishaudio:s3@pro`)
  - FLUX 3.1 Video (`bfl:flux@3.1-video`)
  - Hy3D 3.6 (`tencent:hunyuan-3d@3.6`)
  - Ideogram 4.6 Layerize (`ideogram:4.6@layerize`)
  - Kling 4.5 Preview (`klingai:kling-video@4.5-preview`)
  - LTX Reframe (`lightricks:ltx@reframe`)
  - LTX-2.3 Pro (`lightricks:ltx@2.3-pro`)
  - MAI-Transcribe-2.5 (`microsoft:mai-transcribe@2.5`)
  - MiniMax Speech 02 (`minimax:speech@02`)
  - Muse Image 2 (`meta:muse@image-2`)
  - Muse Video 2 (`meta:muse@video-2`)
  - P-Image-2 (`prunaai:p-image@2`)
  - PixVerse V7 (`pixverse:pixverse@7`)
  - Qwen-Audio-3.1-TTS-Plus (`alibaba:qwen-audio@3.1-tts-plus`)
  - Seed Audio 1.5 (`bytedance:seed-audio@1.5`)
  - Seed3D 3.0 (`bytedance:seed3d@3.0`)
  - Seedance 2.6 (`bytedance:seedance@2.6`)
  - Seedance 2.6 Flash (`bytedance:seedance@2.6-flash`)
  - Topaz Labs Aion (`topazlabs:aion@1`)
  - Topaz Labs Apollo (`topazlabs:apollo@8`)
  - Topaz Labs Apollo Fast (`topazlabs:apollo-fast@2`)
  - Topaz Labs Chronos (`topazlabs:chronos@2`)
  - Topaz Labs Chronos Fast (`topazlabs:chronos-fast@3`)
  - Topaz Labs Starlight 2.7 (`topazlabs:starlight@2.7`)
- `contentMarking` in the params of the image, video and audio models that take it. It picks the marks of one task, `none`, `c2pa`, `watermark` or `full`, over the workspace setting. See [Content Marking](https://runware.ai/docs/models-api/content-marking#choosing-marks-per-task).
- `CaptionAudioParams`, the params of a `caption` task on an audio file.
- `4k` in `resolution` for HappyWan Prime (`alibaba:happywan@prime`).
- `outputs` on the results of Gemini Nano Banana 3 (`google:gemini-nano-banana@3`), which holds the layers it returns.
- `includeUsage`, and `usage` on the results, for Gemini Omni Flash 1.2 (`google:gemini@omni-flash-1.2`).

### Removed

- `photoMaker` is gone from the params of the SDXL models (`SdxlArchParams` and `civitai:101055@128078`), and `acePlusPlus` from FLUX.1 Fill [dev] (`runware:102@1`). [Image editing models](https://runware.ai/docs/models#best-image-editing) replace both.
- Types for these models:
  - Dia2 2B (`runware:dia2@2b`), removed on December 22, 2026
  - Gemini 3.1 Flash TTS (`google:gemini@3.1-flash-tts`), removed on December 18, 2026
  - GPT-5 Mini (`openai:gpt@5-mini`), removed on December 11, 2026
  - GPT-5 Nano (`openai:gpt@5-nano`), removed on December 11, 2026
  - Inworld TTS-1.5 Max (`inworld:tts@1.5-max`), removed on December 15, 2026
  - Inworld TTS-1.5 Mini (`inworld:tts@1.5-mini`), removed on December 15, 2026

### Fixed

- The types of these models no longer offer schedulers the API refuses:
  - Juggernaut Z (`rundiffusion:200@100`), Juggernaut Z Fast (`rundiffusion:300@100`) and Z-Image (`runware:z-image@0`), `Euler Exponential`
  - Kandinsky 5.0 Image Lite (`runware:kandinsky-5.0-image-lite@1`), `Euler Trailing`, `DDPM` and `PNDM`

## 2.4.2

### Fixed

- Two `SyncRunware` clients validating the same model at the same time could fail with `Future attached to a different loop`. They now share one schema lookup across event loops.
- Canceling a schema lookup no longer leaves other calls waiting indefinitely.
- If a network or server error interrupts a schema lookup, the next call with `validate=True` retries it. Previously the SDK skipped validation for that model until the cache was cleared.

## 2.4.1

### Fixed

- Calls made at the same time right after creating the client wait for the registry. Only the first one did, and the others looked the model up in the snapshot bundled with the SDK, so a model released after the installed version failed with `unknownModel`.

## 2.4.0

### Added

- Parameter and result types for these models. The SDK runs any Runware model, including ones released after the version you have installed, and looks each one up when you call it.
  - Gemini Nano Banana 3 (`google:gemini-nano-banana@3`)
  - LTX Compositing (`lightricks:ltx@compositing`)
  - LTX Shot Edit (`lightricks:ltx@shot-edit`)
  - Meshy-7.5 (`meshy:meshy@7.5`)
  - Tripo H3.5 (`tripo:v3.5@0`)
- `inputImageUUID` on background removal and upscale results, the UUID of the image the task took as input.

### Removed

- Types for the `krea-2-raw-oss` and `krea-2-turbo-oss` architectures: `Krea2RawOssArchParams` and `Krea2TurboOssArchParams`.

## 2.3.1

### Fixed

- `api_code` and `details` are set only for the codes of the API's error catalog. A model outside the catalog leaves both unset, so read its `message` instead.

## 2.3.0

### Added

- `api_code` holds the code the API answered with, such as `invalidValue`, next to the `code` category. Errors the SDK raises on its own leave it unset.
- `details` holds the fields the API sent next to the code, under the API's names. A model with stable errors sends the rule the request broke, such as `min`, `max` or `allowedValues`. See [Errors](https://runware.ai/docs/models-api/errors#rule-fields).

### Fixed

- `retry_after` was set only on Serverless errors. A Models API error that names a wait, such as `serviceOverloaded`, carries it now, and the SDK's own retry over REST waits that long.

## 2.2.0

### Added

- Parameter and result types for these models. The SDK runs any Runware model, including ones released after the version you have installed, and looks each one up when you call it.
  - FLUX 3.1 Image (`bfl:flux@3.1-image`)
  - HappyWan (`alibaba:happywan@0`)
  - HappyWan Prime (`alibaba:happywan@prime`)
  - Nano Banana (`google:4@1`)
  - PixVerse V6 Max (`pixverse:pixverse@6-max`)
  - Recraft Background Remover (`recraft:remove-background@0`)

### Removed

- Types for these models.
  - Gemini Omni Flash 1.1 (`google:gemini@omni-flash-1.1`), removed on December 3, 2026

### Fixed

- 49 error codes the API sends raised `unknown`. Each raises its category now, such as `validation` for `fetchFailed` and `unreachableMedia`, `serverError` for `modelProcessingError`, `provider` for `serviceBFLUnavailable` and `rateLimit` for `concurrentRequestLimitExceeded`.
- The codes of a failed task on a model with stable errors raise their category: `rejectedContent` raises `safety`, `rejectedRequest` raises `validation`, `unavailableProvider` and `failedGeneration` raise `provider`, and `timedOutTask` raises `timeout`. When the API says such a failure is not retryable, `retryable` is `False`.
- A provider's refusal of the request itself, `providerBadRequest`, `providerRequiredParameter`, `providerUnprocessableEntity` or `providerUnsupportedParameter`, raises `validation`, which is not retryable. It raised `provider`, which is.
- `invalidApiKeys` and `tooManyApiKeys` raise `validation`. They raised `auth`.
- `throttleForAccountsWithLowCreditBalance` raises `rateLimit`. It raised `quota`.

## 2.1.2

### Fixed

- An invalid response from a provider, such as an empty one, raises `provider` and is retryable. It raised `validation`, which is not.
- A model whose queue is full, or a worker that is temporarily unavailable, raises `serverError` and is retryable. Both raised `unknown`.

## 2.1.1

### Fixed

- `run()` no longer fails with `notFound` when `getResponse` has had no record of the task for 30 seconds. The API took the task, which keeps running and is billed whether or not `run()` waits for it. `result()` still fails, since it is given a taskUUID that may be wrong.

## 2.1.0

### Fixed

- An async request the API turned down over REST, such as an invalid parameter or missing credits, said the task "may still be running" and pointed at `getResponse`. It now comes back as the API's own error.

## 2.0.0

### Added

- `SyncRunware`, a blocking client. It takes the same arguments as `Runware` and has every method of it without `await`, keeps the WebSocket open between calls and can be shared between threads. See [Blocking client](https://github.com/Runware/runware-python#blocking-client).
- `submit()` sends a task and returns once the API has accepted it. `result()` waits for its results as `run()` does, with what `submit()` returned or with the taskUUID alone, from the same process or another. `SyncRunware` has both. See [Submit now, collect later](https://github.com/Runware/runware-python#submit-now-collect-later).
- Every error of `run()`, `submit()` and `result()` includes the task's `task_uuid`, so `client.result(error.task_uuid)` collects a task whose wait was cancelled.
- `run()` accepts the per-model TypedDicts, such as `BflFlux2Klein9bParams`, through one union per task type (`ImageInferenceModelParams`).
- When the connection drops before the reply of a sync task, `run()` reads the result back with `getTaskDetails`, for a single inference task with one result.
- `safety.blockContent` moderates the request's text, input images and input videos before generation, and rejects a flagged request with no charge.
- `usage["promptTokensDetails"]` and `usage["completionTokensDetails"]`.
- `includeUsage` and `usage` on GPT-Image-2.5 Flare, GPT-Image-2.5 Sunburst, GPT-Image-2.6 Flare, GPT-Image-2.6 Sunburst, MiniMax H3 Image, MiniMax H3 Image Highspeed, Nano Banana 2 Lite and Nano Banana 2.1.
- Parameter and result types for these models. The SDK runs any Runware model, including ones released after the version you have installed, and looks each one up when you call it.
  - Gemini 3.8 Flash TTS (`google:gemini@3.8-flash-tts`)
  - HeyGen Avatar 6 (`heygen:avatar@6`)
  - HeyGen Avatar 6 Turbo (`heygen:avatar@6-turbo`)
  - Ideogram 4.6 (`ideogram:4.6@0`)
  - Ideogram 4.6 Precise Edit (`ideogram:4.6@precise-edit`)
  - Kling IMAGE 4.0 (`klingai:kling-image@4.0`)
  - Lyria 3 Clip (`google:lyria@3-clip`)
  - Lyria 3 Pro (`google:lyria@3-pro`)
  - P-Video-2-Pro-Lipsync (`prunaai:p-video@2-pro-lipsync`)

### Changed

- **Breaking:** a network failure raises a `RunwareError` with code `connection` and the original error as its `__cause__`, instead of an aiohttp error, so `except aiohttp.ClientError` no longer catches it.
- **Breaking:** a sync task, or an async text or audio task, that times out fails with `retryable=False` instead of being sent again, since it may be running. The SDK sent it again before, and it could run and be billed twice.
- `ViduQ3TurboParams` is one TypedDict that checks its fields. It was two TypedDicts that accepted anything.

### Deprecated

- `usage["thinkingTokens"]`, in favor of `usage["completionTokensDetails"]["reasoningTokens"]`.

### Removed

- **Breaking:** `ViduQ3TurboParamsVariant1` and `ViduQ3TurboParamsVariant2`. Use `ViduQ3TurboParams`.
- Types for these models:
  - GPT Image 1 Mini (`openai:1@2`), deactivated on December 1, 2026
  - GPT Image 1.5 (`openai:4@1`), deactivated on December 1, 2026
  - MiniMax M2.7 (`minimax:m2.7@0`), removed on November 18, 2026
  - MiniMax M2.7 Highspeed (`minimax:m2.7@highspeed`), removed on November 18, 2026

### Fixed

- An error raised after a task may have started has `retryable=False`, the `task_uuid` and the request that reads the result, so code that retries on `retryable` never runs a task twice.
- A request held during a WebSocket reconnect that was never sent fails as retryable, and its message says so.
- A text stream no longer shows `�` where a multi-byte character, such as an accented letter or an emoji, was split between two network reads.
- A text task with `numberResults` above 1 no longer hangs. Its results share one taskUUID, and the SDK counted them as one.
- A `RunwareError` can be unpickled, so an error in a `multiprocessing` worker no longer hangs the pool.
- `close()` after `disconnect()` and a later call closes the reopened connection.
- When the API key is rejected while requests wait for the connection, they fail with `authFailed`.
- An authentication reply that arrives after `disconnect()` no longer makes every later `connect()` fail.

## Earlier versions

Releases before 2.0.0 have no entry here. Their notes, from 1.10.0, are on the GitHub releases.
