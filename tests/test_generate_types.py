"""Unit tests for `scripts/generate_types.py`, on hand-written bundle fragments."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType
from typing import Any


def _load_generator() -> ModuleType:
    path = Path(__file__).resolve().parent.parent / "scripts" / "generate_types.py"
    spec = importlib.util.spec_from_file_location("generate_types", path)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


GENERATOR = _load_generator()


def _build(schema_map: dict[str, Any]) -> str:
    output: str = GENERATOR.build(schema_map)
    return output


def _model(slug: str, air: str, task_type: str, **schema: Any) -> dict[str, Any]:
    return {
        "slug": slug,
        "air": air,
        "requestSchema": {
            "type": "object",
            "properties": {
                "model": {"const": air},
                "taskType": {"const": task_type},
                "positivePrompt": {"type": "string"},
                "inputs": {"type": "object"},
            },
            **schema,
        },
    }


def test_branches_that_only_require_fields_keep_the_models_own_properties() -> None:
    required_only = [
        {"required": ["positivePrompt"]},
        {"properties": {"inputs": {"required": ["frameImages"]}}, "required": ["inputs"]},
    ]

    output = _build({"inference": [_model("m-one", "x:1@1", "videoInference", anyOf=required_only)]})

    assert "class MOneParams(TypedDict, total=False):" in output
    assert "    positivePrompt: NotRequired[str]" in output
    assert "MOneParamsVariant" not in output


def test_branches_that_describe_other_shapes_stay_a_union() -> None:
    shapes = [
        {"type": "object", "properties": {"mask": {"type": "string"}}},
        {"type": "object", "properties": {"seed": {"type": "integer"}}},
    ]

    output = _build({"inference": [_model("m-two", "x:2@1", "imageInference", oneOf=shapes)]})

    assert "MTwoParams = MTwoParamsVariant1 | MTwoParamsVariant2" in output


def test_branches_that_add_fields_of_their_own_stay_a_union() -> None:
    shapes = [
        {"properties": {"mask": {"type": "string"}}, "required": ["mask"]},
        {"properties": {"seed": {"type": "integer"}}, "required": ["seed"]},
    ]

    output = _build({"inference": [_model("m-two", "x:2@1", "imageInference", oneOf=shapes)]})

    assert "MTwoParams = MTwoParamsVariant1 | MTwoParamsVariant2" in output


def test_each_task_type_gets_a_union_of_its_models_params() -> None:
    output = _build({
        "inference": [
            _model("m-one", "x:1@1", "videoInference"),
            _model("m-three", "x:3@1", "videoInference"),
            _model("m-four", "x:4@1", "caption"),
        ],
    })

    assert "VideoInferenceModelParams = (\n    MOneParams\n    | MThreeParams\n)" in output
    assert "CaptionModelParams = (\n    MFourParams\n)" in output


def test_never_is_imported_only_when_a_task_type_has_no_models() -> None:
    modality = {"type": "object", "properties": {"taskType": {"const": "videoInference"}}}
    operation = {"type": "object", "properties": {"taskType": {"const": "caption"}}}

    output = _build({
        "modalities": {"video": modality},
        "operations": {"caption-image": operation},
        "inference": [
            _model("m-one", "x:1@1", "videoInference"),
            _model("m-four", "x:4@1", "caption"),
        ],
    })

    assert "from typing import Literal, NotRequired, TypedDict\n" in output


def test_a_task_type_with_no_models_gets_never() -> None:
    modality = {"type": "object", "properties": {"taskType": {"const": "videoInference"}}}

    output = _build({"modalities": {"video": modality}})

    assert "VideoInferenceModelParams = (\n    Never\n)" in output
    assert "from typing import Literal, Never, NotRequired, TypedDict" in output


def test_a_modality_listed_as_an_operation_is_typed_as_a_modality() -> None:
    world = {"type": "object", "properties": {"taskType": {"const": "worldInference"}}}
    caption = {"type": "object", "properties": {"taskType": {"const": "caption"}}}

    output = _build({"operations": {"world": world, "caption-image": caption}})

    assert "class WorldInferenceParams(" in output
    assert "class CaptionImageParams(" in output
    assert 'modality_task_types: dict[str, str] = {\n    "world": "worldInference"\n}' in output
    assert 'operation_task_types: dict[str, str] = {\n    "caption-image": "caption"\n}' in output


def test_a_task_whose_models_use_no_shared_response_gets_the_first_models_own() -> None:
    def response(task_type: str, field: str) -> dict[str, Any]:
        return {
            "type": "object",
            "properties": {"taskType": {"const": task_type}, field: {"type": "string"}},
        }

    output = _build({
        "inference": [
            {**_model("m-one", "x:1@1", "worldInference"), "responseSchema": response("worldInference", "own")},
            {
                **_model("m-two", "x:2@1", "videoInference"),
                "responseSchema": response("videoInference", "own"),
                "responseType": "video",
            },
        ],
        "responseTypes": {
            "world": response("worldInference", "shared"),
            "video": response("videoInference", "shared"),
        },
    })

    world = output.split("class WorldInferenceResult(")[1].split("class ")[0]
    video = output.split("class VideoInferenceResult(")[1].split("class ")[0]
    assert "own: " in world
    assert "shared: " in video
