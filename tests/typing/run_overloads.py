"""
Static checks of `Runware.run()`'s overloads, run by `test_run_overloads.py`
through pyright. Never executed: it only has to type-check.
"""

from __future__ import annotations

from typing import Any, assert_type

from runware import Runware, SubmittedTask, SyncRunware
from runware.types.task_map import (
    AudioInferenceModelParams,
    AudioInferenceResult,
    BflFlux2Klein9bParams,
    CaptionModelParams,
    CaptionResult,
    ControlNetPreprocessModelParams,
    ControlNetPreprocessResult,
    ImageInferenceModelParams,
    ImageInferenceResult,
    ImageMaskingModelParams,
    ImageMaskingResult,
    PromptEnhanceModelParams,
    PromptEnhanceResult,
    RemoveBackgroundModelParams,
    RemoveBackgroundResult,
    SdxlArchParams,
    TextInferenceModelParams,
    TextInferenceResult,
    ThreeDInferenceModelParams,
    ThreeDInferenceResult,
    ToolsModelParams,
    ToolsResult,
    TrainingModelParams,
    TrainingResult,
    UpscaleModelParams,
    UpscaleResult,
    VectorizeModelParams,
    VectorizeResult,
    VideoInferenceModelParams,
    VideoInferenceResult,
    WorldInferenceModelParams,
    WorldInferenceResult,
)


async def every_curated_model_reaches_its_task_types_overload(
    client: Runware,
    image_inference: ImageInferenceModelParams,
    video_inference: VideoInferenceModelParams,
    audio_inference: AudioInferenceModelParams,
    text_inference: TextInferenceModelParams,
    three_d_inference: ThreeDInferenceModelParams,
    world_inference: WorldInferenceModelParams,
    caption: CaptionModelParams,
    upscale: UpscaleModelParams,
    remove_background: RemoveBackgroundModelParams,
    image_masking: ImageMaskingModelParams,
    control_net_preprocess: ControlNetPreprocessModelParams,
    prompt_enhance: PromptEnhanceModelParams,
    vectorize: VectorizeModelParams,
    training: TrainingModelParams,
    tools: ToolsModelParams,
) -> None:
    _ = assert_type(await client.run(image_inference), list[ImageInferenceResult])
    _ = assert_type(await client.run(video_inference), list[VideoInferenceResult])
    _ = assert_type(await client.run(audio_inference), list[AudioInferenceResult])
    _ = assert_type(await client.run(text_inference), list[TextInferenceResult])
    _ = assert_type(await client.run(three_d_inference), list[ThreeDInferenceResult])
    _ = assert_type(await client.run(world_inference), list[WorldInferenceResult])
    _ = assert_type(await client.run(caption), list[CaptionResult])
    _ = assert_type(await client.run(upscale), list[UpscaleResult])
    _ = assert_type(await client.run(remove_background), list[RemoveBackgroundResult])
    _ = assert_type(await client.run(image_masking), list[ImageMaskingResult])
    _ = assert_type(await client.run(control_net_preprocess), list[ControlNetPreprocessResult])
    _ = assert_type(await client.run(prompt_enhance), list[PromptEnhanceResult])
    _ = assert_type(await client.run(vectorize), list[VectorizeResult])
    _ = assert_type(await client.run(training), list[TrainingResult])
    _ = assert_type(await client.run(tools), list[ToolsResult])


async def a_curated_model_type_narrows_the_result(client: Runware) -> None:
    params: BflFlux2Klein9bParams = {
        "model": "runware:400@2",
        "positivePrompt": "a cat",
        "width": 1024,
        "height": 1024,
    }
    _ = assert_type(await client.run(params), list[ImageInferenceResult])


async def an_architecture_type_narrows_the_result(client: Runware) -> None:
    params: SdxlArchParams = {"model": "civitai:101055@128078"}
    _ = assert_type(await client.run(params), list[ImageInferenceResult])


async def a_literal_stays_loose_so_its_result_can_be_indexed(client: Runware) -> None:
    results = await client.run({
        "model": "runware:400@2",
        "positivePrompt": "a cat",
        "width": 1024,
        "height": 1024,
    })
    _ = assert_type(results, list[dict[str, Any]])


async def an_untyped_dict_still_runs(client: Runware, params: dict[str, Any]) -> None:
    _ = assert_type(await client.run(params), list[dict[str, Any]])


async def submit_carries_the_result_type_to_result(client: Runware) -> None:
    params: BflFlux2Klein9bParams = {
        "model": "runware:400@2", "positivePrompt": "a cat", "width": 1024, "height": 1024,
    }
    task = await client.submit(params)
    _ = assert_type(task, SubmittedTask[ImageInferenceResult])
    _ = assert_type(await client.result(task), list[ImageInferenceResult])
    _ = assert_type(await client.result("a-task-uuid"), list[dict[str, Any]])


async def a_bare_submitted_task_gives_plain_dicts(client: Runware, task: SubmittedTask) -> None:
    _ = assert_type(task, SubmittedTask[dict[str, Any]])
    _ = assert_type(await client.result(task), list[dict[str, Any]])


def the_blocking_client_types_submit_alike(client: SyncRunware) -> None:
    params: BflFlux2Klein9bParams = {
        "model": "runware:400@2", "positivePrompt": "a cat", "width": 1024, "height": 1024,
    }
    task = client.submit(params)
    _ = assert_type(task, SubmittedTask[ImageInferenceResult])
    _ = assert_type(client.result(task), list[ImageInferenceResult])
