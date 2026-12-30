"""
AUTO-GENERATED from runware schemas v20261230160324 — do not edit manually.

Re-run `uv run python scripts/generate_types.py` after bumping
`runware/_schemas_version.py` to refresh.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, NotRequired, TypedDict

SCHEMAS_VERSION = "20261230160324"

TaskType = Literal["3dInference", "audioInference", "caption", "controlNetPreprocess", "imageInference", "imageMasking", "promptEnhance", "removeBackground", "textInference", "tools", "training", "upscale", "vectorize", "videoInference", "worldInference"]


@dataclass(frozen=True)
class ModelEntry:
    task_type: str
    id: str

UtilitySlug = Literal["account-management", "authentication", "get-response", "get-task-details", "image-upload", "media-storage", "model-search", "model-upload", "ping"]

class SkyworkSkyreelsV4Params(TypedDict, total=False):
    """Inference params for curated model `skywork:skyreels@v4` (slug: skywork-skyreels-v4)."""

    model: Literal['skywork:skyreels@v4']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p']]
    duration: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class SkyworkSkyreelsV4Result(TypedDict, total=False):
    """Inference result for curated model `skywork:skyreels@v4` (slug: skywork-skyreels-v4)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class LumaRay32Params(TypedDict, total=False):
    """Inference params for curated model `luma:ray@3.2` (slug: luma-ray3-2)."""

    model: Literal['luma:ray@3.2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[Literal[5, 10]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class LumaRay32Result(TypedDict, total=False):
    """Inference result for curated model `luma:ray@3.2` (slug: luma-ray3-2)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class LumaUni1Params(TypedDict, total=False):
    """Inference params for curated model `luma:uni@1` (slug: luma-uni-1)."""

    model: Literal['luma:uni@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class LumaUni1Result(TypedDict, total=False):
    """Inference result for curated model `luma:uni@1` (slug: luma-uni-1)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class LumaUni1MaxParams(TypedDict, total=False):
    """Inference params for curated model `luma:uni@1-max` (slug: luma-uni-1-max)."""

    model: Literal['luma:uni@1-max']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class LumaUni1MaxResult(TypedDict, total=False):
    """Inference result for curated model `luma:uni@1-max` (slug: luma-uni-1-max)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BooguImage01EditTurboParams(TypedDict, total=False):
    """Inference params for curated model `boogu:image@0.1-edit-turbo` (slug: boogu-image-0-1-edit-turbo)."""

    model: Literal['boogu:image@0.1-edit-turbo']
    inputs: dict[str, object]
    positivePrompt: str
    seed: NotRequired[int]
    steps: NotRequired[int]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BooguImage01EditTurboResult(TypedDict, total=False):
    """Inference result for curated model `boogu:image@0.1-edit-turbo` (slug: boogu-image-0-1-edit-turbo)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BooguImage01EditParams(TypedDict, total=False):
    """Inference params for curated model `boogu:image@0.1-edit` (slug: boogu-image-0-1-edit)."""

    model: Literal['boogu:image@0.1-edit']
    inputs: dict[str, object]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BooguImage01EditResult(TypedDict, total=False):
    """Inference result for curated model `boogu:image@0.1-edit` (slug: boogu-image-0-1-edit)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class ViduQ2ProParams(TypedDict, total=False):
    """Inference params for curated model `vidu:3@1` (slug: vidu-q2-pro)."""

    model: Literal['vidu:3@1']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class ViduQ2ProResult(TypedDict, total=False):
    """Inference result for curated model `vidu:3@1` (slug: vidu-q2-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class ViduQ1ImageParams(TypedDict, total=False):
    """Inference params for curated model `vidu:q1@image` (slug: vidu-q1-image)."""

    model: Literal['vidu:q1@image']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class ViduQ1ImageResult(TypedDict, total=False):
    """Inference result for curated model `vidu:q1@image` (slug: vidu-q1-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class ViduQ3Params(TypedDict, total=False):
    """Inference params for curated model `vidu:4@1` (slug: vidu-q3)."""

    model: Literal['vidu:4@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class ViduQ3Result(TypedDict, total=False):
    """Inference result for curated model `vidu:4@1` (slug: vidu-q3)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class ViduQ3TurboParams(TypedDict, total=False):
    """Inference params for curated model `vidu:4@2` (slug: vidu-q3-turbo)."""

    model: Literal['vidu:4@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class ViduQ3TurboResult(TypedDict, total=False):
    """Inference result for curated model `vidu:4@2` (slug: vidu-q3-turbo)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Vidu20Params(TypedDict, total=False):
    """Inference params for curated model `vidu:2@0` (slug: vidu-2-0)."""

    model: Literal['vidu:2@0']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[Literal[4, 8]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class Vidu20Result(TypedDict, total=False):
    """Inference result for curated model `vidu:2@0` (slug: vidu-2-0)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class ViduQ1ClassicParams(TypedDict, total=False):
    """Inference params for curated model `vidu:1@0` (slug: vidu-q1-classic)."""

    model: Literal['vidu:1@0']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1080p']]
    duration: NotRequired[Literal[5]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class ViduQ1ClassicResult(TypedDict, total=False):
    """Inference result for curated model `vidu:1@0` (slug: vidu-q1-classic)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class ViduQ4PreviewParams(TypedDict, total=False):
    """Inference params for curated model `vidu:q4@preview` (slug: vidu-q4-preview)."""

    model: Literal['vidu:q4@preview']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['540p', '720p', '1080p', '2K', '4K']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class ViduQ4PreviewResult(TypedDict, total=False):
    """Inference result for curated model `vidu:q4@preview` (slug: vidu-q4-preview)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class ViduQ1Params(TypedDict, total=False):
    """Inference params for curated model `vidu:1@1` (slug: vidu-q1)."""

    model: Literal['vidu:1@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[Literal[5]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class ViduQ1Result(TypedDict, total=False):
    """Inference result for curated model `vidu:1@1` (slug: vidu-q1)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class ViduQ2TurboParams(TypedDict, total=False):
    """Inference params for curated model `vidu:3@2` (slug: vidu-q2-turbo)."""

    model: Literal['vidu:3@2']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class ViduQ2TurboResult(TypedDict, total=False):
    """Inference result for curated model `vidu:3@2` (slug: vidu-q2-turbo)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaWan26FlashParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:wan@2.6-flash` (slug: alibaba-wan2-6-flash)."""

    model: Literal['alibaba:wan@2.6-flash']
    inputs: dict[str, object]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class AlibabaWan26FlashResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:wan@2.6-flash` (slug: alibaba-wan2-6-flash)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImage21TurboParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-image@2.1-turbo` (slug: alibaba-qwen-image-2-1-turbo)."""

    model: Literal['alibaba:qwen-image@2.1-turbo']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImage21TurboResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-image@2.1-turbo` (slug: alibaba-qwen-image-2-1-turbo)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwen3Tts17bCustomvoiceParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen@3-tts-1.7b-customvoice` (slug: alibaba-qwen3-tts-1-7b-customvoice)."""

    model: Literal['alibaba:qwen@3-tts-1.7b-customvoice']
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    positivePrompt: NotRequired[str]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AlibabaQwen3Tts17bCustomvoiceResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen@3-tts-1.7b-customvoice` (slug: alibaba-qwen3-tts-1-7b-customvoice)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class AlibabaHappywanPrimeParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:happywan@prime` (slug: alibaba-happywan-prime)."""

    model: Literal['alibaba:happywan@prime']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p', '4k']]
    duration: NotRequired[int | str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class AlibabaHappywanPrimeResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:happywan@prime` (slug: alibaba-happywan-prime)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class AlibabaWan30PrimeParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:wan@3.0-prime` (slug: alibaba-wan3-0-prime)."""

    model: Literal['alibaba:wan@3.0-prime']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p']]
    duration: NotRequired[int | str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class AlibabaWan30PrimeResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:wan@3.0-prime` (slug: alibaba-wan3-0-prime)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImage21ProParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-image@2.1-pro` (slug: alibaba-qwen-image-2-1-pro)."""

    model: Literal['alibaba:qwen-image@2.1-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImage21ProResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-image@2.1-pro` (slug: alibaba-qwen-image-2-1-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaWan25PreviewParams(TypedDict, total=False):
    """Inference params for curated model `runware:201@1` (slug: alibaba-wan2-5-preview)."""

    model: Literal['runware:201@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p']]
    duration: NotRequired[Literal[5, 10]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class AlibabaWan25PreviewResult(TypedDict, total=False):
    """Inference result for curated model `runware:201@1` (slug: alibaba-wan2-5-preview)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaHappyoyster15AdventureParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:happyoyster@1.5-adventure` (slug: alibaba-happyoyster-1-5-adventure)."""

    model: Literal['alibaba:happyoyster@1.5-adventure']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    resolution: NotRequired[Literal['480p', '720p']]
    duration: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['worldInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    ttl: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    contentMarking: NotRequired[str]

class AlibabaHappyoyster15AdventureResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:happyoyster@1.5-adventure` (slug: alibaba-happyoyster-1-5-adventure)."""

    taskType: Literal['worldInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: NotRequired[str]
    videoURL: NotRequired[str]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class AlibabaWan27ImageProParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:wan@2.7-image-pro` (slug: alibaba-wan2-7-image-pro)."""

    model: Literal['alibaba:wan@2.7-image-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaWan27ImageProResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:wan@2.7-image-pro` (slug: alibaba-wan2-7-image-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImage30Params(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-image@3.0` (slug: alibaba-qwen-image-3-0)."""

    model: Literal['alibaba:qwen-image@3.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImage30Result(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-image@3.0` (slug: alibaba-qwen-image-3-0)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImageEdit2511Params(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-image-edit@2511` (slug: alibaba-qwen-image-edit-2511)."""

    model: Literal['alibaba:qwen-image-edit@2511']
    inputs: dict[str, object]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    settings: NotRequired[dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImageEdit2511Result(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-image-edit@2511` (slug: alibaba-qwen-image-edit-2511)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImageEditPlusParams(TypedDict, total=False):
    """Inference params for curated model `runware:108@22` (slug: alibaba-qwen-image-edit-plus)."""

    model: Literal['runware:108@22']
    inputs: dict[str, object]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    settings: NotRequired[dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImageEditPlusResult(TypedDict, total=False):
    """Inference result for curated model `runware:108@22` (slug: alibaba-qwen-image-edit-plus)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImage35Params(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-image@3.5` (slug: alibaba-qwen-image-3-5)."""

    model: Literal['alibaba:qwen-image@3.5']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImage35Result(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-image@3.5` (slug: alibaba-qwen-image-3-5)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaWan25PreviewImageParams(TypedDict, total=False):
    """Inference params for curated model `runware:201@10` (slug: alibaba-wan2-5-preview-image)."""

    model: Literal['runware:201@10']
    positivePrompt: str
    width: int
    height: int
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaWan25PreviewImageResult(TypedDict, total=False):
    """Inference result for curated model `runware:201@10` (slug: alibaba-wan2-5-preview-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImageLayeredParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-image@layered` (slug: alibaba-qwen-image-layered)."""

    model: Literal['alibaba:qwen-image@layered']
    outputFormat: NotRequired[Literal['TIFF']]
    inputs: dict[str, object]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImageLayeredResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-image@layered` (slug: alibaba-qwen-image-layered)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImage20ProParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-image@2.0-pro` (slug: alibaba-qwen-image-2-0-pro)."""

    model: Literal['alibaba:qwen-image@2.0-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImage20ProResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-image@2.0-pro` (slug: alibaba-qwen-image-2-0-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class AlibabaQwen3Tts17bVoicedesignParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen@3-tts-1.7b-voicedesign` (slug: alibaba-qwen3-tts-1-7b-voicedesign)."""

    model: Literal['alibaba:qwen@3-tts-1.7b-voicedesign']
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    positivePrompt: str
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AlibabaQwen3Tts17bVoicedesignResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen@3-tts-1.7b-voicedesign` (slug: alibaba-qwen3-tts-1-7b-voicedesign)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class AlibabaWan27ImageParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:wan@2.7-image` (slug: alibaba-wan2-7-image)."""

    model: Literal['alibaba:wan@2.7-image']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaWan27ImageResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:wan@2.7-image` (slug: alibaba-wan2-7-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImage2512Params(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-image@2512` (slug: alibaba-qwen-image-2512)."""

    model: Literal['alibaba:qwen-image@2512']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    settings: NotRequired[dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImage2512Result(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-image@2512` (slug: alibaba-qwen-image-2512)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaWan30Params(TypedDict, total=False):
    """Inference params for curated model `alibaba:wan@3.0` (slug: alibaba-wan3-0)."""

    model: Literal['alibaba:wan@3.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p']]
    duration: NotRequired[int | str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class AlibabaWan30Result(TypedDict, total=False):
    """Inference result for curated model `alibaba:wan@3.0` (slug: alibaba-wan3-0)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenAudio31TtsFlashParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-audio@3.1-tts-flash` (slug: alibaba-qwen-audio-3-1-tts-flash)."""

    model: Literal['alibaba:qwen-audio@3.1-tts-flash']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    speech: dict[str, object]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AlibabaQwenAudio31TtsFlashResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-audio@3.1-tts-flash` (slug: alibaba-qwen-audio-3-1-tts-flash)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class AlibabaZImageParams(TypedDict, total=False):
    """Inference params for curated model `runware:z-image@0` (slug: alibaba-z-image)."""

    model: Literal['runware:z-image@0']
    steps: NotRequired[int]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaZImageResult(TypedDict, total=False):
    """Inference result for curated model `runware:z-image@0` (slug: alibaba-z-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImageParams(TypedDict, total=False):
    """Inference params for curated model `runware:108@1` (slug: alibaba-qwen-image)."""

    model: Literal['runware:108@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    settings: NotRequired[dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImageResult(TypedDict, total=False):
    """Inference result for curated model `runware:108@1` (slug: alibaba-qwen-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenAudio31TtsPlusParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-audio@3.1-tts-plus` (slug: alibaba-qwen-audio-3-1-tts-plus)."""

    model: Literal['alibaba:qwen-audio@3.1-tts-plus']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    speech: dict[str, object]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AlibabaQwenAudio31TtsPlusResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-audio@3.1-tts-plus` (slug: alibaba-qwen-audio-3-1-tts-plus)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class AlibabaQwenAudio31TtsNextParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-audio@3.1-tts-next` (slug: alibaba-qwen-audio-3-1-tts-next)."""

    model: Literal['alibaba:qwen-audio@3.1-tts-next']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    speech: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AlibabaQwenAudio31TtsNextResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-audio@3.1-tts-next` (slug: alibaba-qwen-audio-3-1-tts-next)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    outputs: NotRequired[dict[str, object]]

class AlibabaHappywanParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:happywan@0` (slug: alibaba-happywan)."""

    model: Literal['alibaba:happywan@0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p']]
    duration: NotRequired[int | str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class AlibabaHappywanResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:happywan@0` (slug: alibaba-happywan)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class AlibabaWan26Params(TypedDict, total=False):
    """Inference params for curated model `alibaba:wan@2.6` (slug: alibaba-wan2-6)."""

    model: Literal['alibaba:wan@2.6']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p']]
    duration: NotRequired[Literal[5, 10, 15]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class AlibabaWan26Result(TypedDict, total=False):
    """Inference result for curated model `alibaba:wan@2.6` (slug: alibaba-wan2-6)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImageEditParams(TypedDict, total=False):
    """Inference params for curated model `runware:108@20` (slug: alibaba-qwen-image-edit)."""

    model: Literal['runware:108@20']
    inputs: dict[str, object]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    settings: NotRequired[dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImageEditResult(TypedDict, total=False):
    """Inference result for curated model `runware:108@20` (slug: alibaba-qwen-image-edit)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaHappyhorse11Params(TypedDict, total=False):
    """Inference params for curated model `alibaba:happyhorse@1.1` (slug: alibaba-happyhorse-1-1)."""

    model: Literal['alibaba:happyhorse@1.1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class AlibabaHappyhorse11Result(TypedDict, total=False):
    """Inference result for curated model `alibaba:happyhorse@1.1` (slug: alibaba-happyhorse-1-1)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaWan27Params(TypedDict, total=False):
    """Inference params for curated model `alibaba:wan@2.7` (slug: alibaba-wan2-7)."""

    model: Literal['alibaba:wan@2.7']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class AlibabaWan27Result(TypedDict, total=False):
    """Inference result for curated model `alibaba:wan@2.7` (slug: alibaba-wan2-7)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaWan26ImageParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:wan@2.6-image` (slug: alibaba-wan2-6-image)."""

    model: Literal['alibaba:wan@2.6-image']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaWan26ImageResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:wan@2.6-image` (slug: alibaba-wan2-6-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class AlibabaQwen3Tts17bBaseParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen@3-tts-1.7b-base` (slug: alibaba-qwen3-tts-1-7b-base)."""

    model: Literal['alibaba:qwen@3-tts-1.7b-base']
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    inputs: dict[str, object]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AlibabaQwen3Tts17bBaseResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen@3-tts-1.7b-base` (slug: alibaba-qwen3-tts-1-7b-base)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class AlibabaQwen25Vl7bInstructParams(TypedDict, total=False):
    """Inference params for curated model `runware:152@2` (slug: alibaba-qwen2-5-vl-7b-instruct)."""

    model: Literal['runware:152@2']
    prompt: NotRequired[str]
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class AlibabaQwen25Vl7bInstructResult(TypedDict, total=False):
    """Inference result for curated model `runware:152@2` (slug: alibaba-qwen2-5-vl-7b-instruct)."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str

class AlibabaHappyhorse10Params(TypedDict, total=False):
    """Inference params for curated model `alibaba:happyhorse@1.0` (slug: alibaba-happyhorse-1-0)."""

    model: Literal['alibaba:happyhorse@1.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class AlibabaHappyhorse10Result(TypedDict, total=False):
    """Inference result for curated model `alibaba:happyhorse@1.0` (slug: alibaba-happyhorse-1-0)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwen25Vl3bInstructParams(TypedDict, total=False):
    """Inference params for curated model `runware:152@1` (slug: alibaba-qwen2-5-vl-3b-instruct)."""

    model: Literal['runware:152@1']
    prompt: NotRequired[str]
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class AlibabaQwen25Vl3bInstructResult(TypedDict, total=False):
    """Inference result for curated model `runware:152@1` (slug: alibaba-qwen2-5-vl-3b-instruct)."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str

class AlibabaQwenImage20Params(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-image@2.0` (slug: alibaba-qwen-image-2-0)."""

    model: Literal['alibaba:qwen-image@2.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImage20Result(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-image@2.0` (slug: alibaba-qwen-image-2-0)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class AlibabaQwenAudio31AsrFlashFiletransParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-audio@3.1-asr-flash-filetrans` (slug: alibaba-qwen-audio-3-1-asr-flash-filetrans)."""

    model: Literal['alibaba:qwen-audio@3.1-asr-flash-filetrans']
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    deliveryMethod: NotRequired[str]

class AlibabaQwenAudio31AsrFlashFiletransResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-audio@3.1-asr-flash-filetrans` (slug: alibaba-qwen-audio-3-1-asr-flash-filetrans)."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    structuredData: NotRequired[dict[str, object]]

class AlibabaZImageTurboParams(TypedDict, total=False):
    """Inference params for curated model `runware:z-image@turbo` (slug: alibaba-z-image-turbo)."""

    model: Literal['runware:z-image@turbo']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaZImageTurboResult(TypedDict, total=False):
    """Inference result for curated model `runware:z-image@turbo` (slug: alibaba-z-image-turbo)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class AlibabaQwenImage30ProParams(TypedDict, total=False):
    """Inference params for curated model `alibaba:qwen-image@3.0-pro` (slug: alibaba-qwen-image-3-0-pro)."""

    model: Literal['alibaba:qwen-image@3.0-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class AlibabaQwenImage30ProResult(TypedDict, total=False):
    """Inference result for curated model `alibaba:qwen-image@3.0-pro` (slug: alibaba-qwen-image-3-0-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class ZaiGlm51Params(TypedDict, total=False):
    """Inference params for curated model `zai:glm@5.1` (slug: zai-glm-5-1)."""

    model: Literal['zai:glm@5.1']
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class ZaiGlm51Result(TypedDict, total=False):
    """Inference result for curated model `zai:glm@5.1` (slug: zai-glm-5-1)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class FishAudioS21ProParams(TypedDict, total=False):
    """Inference params for curated model `fishaudio:s2.1@pro` (slug: fish-audio-s2-1-pro)."""

    model: Literal['fishaudio:s2.1@pro']
    inputs: NotRequired[dict[str, object]]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class FishAudioS21ProResult(TypedDict, total=False):
    """Inference result for curated model `fishaudio:s2.1@pro` (slug: fish-audio-s2-1-pro)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class FishAudioS3ProParams(TypedDict, total=False):
    """Inference params for curated model `fishaudio:s3@pro` (slug: fish-audio-s3-pro)."""

    model: Literal['fishaudio:s3@pro']
    inputs: NotRequired[dict[str, object]]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class FishAudioS3ProResult(TypedDict, total=False):
    """Inference result for curated model `fishaudio:s3@pro` (slug: fish-audio-s3-pro)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class FishAudioDrama3Params(TypedDict, total=False):
    """Inference params for curated model `fishaudio:drama@3` (slug: fish-audio-drama-3)."""

    model: Literal['fishaudio:drama@3']
    inputs: NotRequired[dict[str, object]]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class FishAudioDrama3Result(TypedDict, total=False):
    """Inference result for curated model `fishaudio:drama@3` (slug: fish-audio-drama-3)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class MicrosoftTrellis2Params(TypedDict, total=False):
    """Inference params for curated model `microsoft:trellis-2@4b` (slug: microsoft-trellis-2)."""

    model: Literal['microsoft:trellis-2@4b']
    inputs: dict[str, object]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['GLB']]
    deliveryMethod: NotRequired[str]

class MicrosoftTrellis2Result(TypedDict, total=False):
    """Inference result for curated model `microsoft:trellis-2@4b` (slug: microsoft-trellis-2)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]
    seed: NotRequired[int]

class MicrosoftMaiTranscribe25Params(TypedDict, total=False):
    """Inference params for curated model `microsoft:mai-transcribe@2.5` (slug: microsoft-mai-transcribe-2-5)."""

    model: Literal['microsoft:mai-transcribe@2.5']
    settings: NotRequired[dict[str, object]]
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class MicrosoftMaiTranscribe25Result(TypedDict, total=False):
    """Inference result for curated model `microsoft:mai-transcribe@2.5` (slug: microsoft-mai-transcribe-2-5)."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    structuredData: NotRequired[dict[str, object]]

class MicrosoftMaiVoice21FlashParams(TypedDict, total=False):
    """Inference params for curated model `microsoft:mai-voice@2.1-flash` (slug: microsoft-mai-voice-2-1-flash)."""

    model: Literal['microsoft:mai-voice@2.1-flash']
    speech: dict[str, object]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class MicrosoftMaiVoice21FlashResult(TypedDict, total=False):
    """Inference result for curated model `microsoft:mai-voice@2.1-flash` (slug: microsoft-mai-voice-2-1-flash)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class MicrosoftMaiVoice21Params(TypedDict, total=False):
    """Inference params for curated model `microsoft:mai-voice@2.1` (slug: microsoft-mai-voice-2-1)."""

    model: Literal['microsoft:mai-voice@2.1']
    speech: dict[str, object]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class MicrosoftMaiVoice21Result(TypedDict, total=False):
    """Inference result for curated model `microsoft:mai-voice@2.1` (slug: microsoft-mai-voice-2-1)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class ExactlyPhotoBrightPulseParams(TypedDict, total=False):
    """Inference params for curated model `exactly:photo@bright-pulse` (slug: exactly-photo-bright-pulse)."""

    model: Literal['exactly:photo@bright-pulse']
    inputs: dict[str, object]
    width: int
    height: int
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class ExactlyPhotoBrightPulseResult(TypedDict, total=False):
    """Inference result for curated model `exactly:photo@bright-pulse` (slug: exactly-photo-bright-pulse)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class ExactlyPhotoWarmLightParams(TypedDict, total=False):
    """Inference params for curated model `exactly:photo@warm-light` (slug: exactly-photo-warm-light)."""

    model: Literal['exactly:photo@warm-light']
    inputs: dict[str, object]
    width: int
    height: int
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class ExactlyPhotoWarmLightResult(TypedDict, total=False):
    """Inference result for curated model `exactly:photo@warm-light` (slug: exactly-photo-warm-light)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class ExactlyPhotoJourneyParams(TypedDict, total=False):
    """Inference params for curated model `exactly:photo@journey` (slug: exactly-photo-journey)."""

    model: Literal['exactly:photo@journey']
    inputs: dict[str, object]
    width: int
    height: int
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class ExactlyPhotoJourneyResult(TypedDict, total=False):
    """Inference result for curated model `exactly:photo@journey` (slug: exactly-photo-journey)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class ExactlyIllustrativeTrainingParams(TypedDict, total=False):
    """Inference params for curated model `exactly:illustrative@training` (slug: exactly-illustrative-training)."""

    model: Literal['exactly:illustrative@training']
    inputs: dict[str, object]
    importModel: dict[str, object]
    taskType: Literal['training']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]

class ExactlyIllustrativeTrainingResult(TypedDict, total=False):
    """Inference result for curated model `exactly:illustrative@training` (slug: exactly-illustrative-training)."""

    taskType: Literal['training']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    air: str
    outputs: dict[str, object]

class ExactlyPhotoGrainFilmLookParams(TypedDict, total=False):
    """Inference params for curated model `exactly:photo@grain-film-look` (slug: exactly-photo-grain-film-look)."""

    model: Literal['exactly:photo@grain-film-look']
    inputs: dict[str, object]
    width: int
    height: int
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class ExactlyPhotoGrainFilmLookResult(TypedDict, total=False):
    """Inference result for curated model `exactly:photo@grain-film-look` (slug: exactly-photo-grain-film-look)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class ExactlyPhotoDistantRealityParams(TypedDict, total=False):
    """Inference params for curated model `exactly:photo@distant-reality` (slug: exactly-photo-distant-reality)."""

    model: Literal['exactly:photo@distant-reality']
    inputs: dict[str, object]
    width: int
    height: int
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class ExactlyPhotoDistantRealityResult(TypedDict, total=False):
    """Inference result for curated model `exactly:photo@distant-reality` (slug: exactly-photo-distant-reality)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class ExactlyPhotoExtremeContrastParams(TypedDict, total=False):
    """Inference params for curated model `exactly:photo@extreme-contrast` (slug: exactly-photo-extreme-contrast)."""

    model: Literal['exactly:photo@extreme-contrast']
    inputs: dict[str, object]
    width: int
    height: int
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class ExactlyPhotoExtremeContrastResult(TypedDict, total=False):
    """Inference result for curated model `exactly:photo@extreme-contrast` (slug: exactly-photo-extreme-contrast)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class CreatifyAuroraV1FastParams(TypedDict, total=False):
    """Inference params for curated model `creatify:aurora@fast` (slug: creatify-aurora-v1-fast)."""

    model: Literal['creatify:aurora@fast']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    CFGScale: NotRequired[float]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class CreatifyAuroraV1FastResult(TypedDict, total=False):
    """Inference result for curated model `creatify:aurora@fast` (slug: creatify-aurora-v1-fast)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class CreatifyAuroraV1Params(TypedDict, total=False):
    """Inference params for curated model `creatify:aurora@0` (slug: creatify-aurora-v1)."""

    model: Literal['creatify:aurora@0']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    CFGScale: NotRequired[float]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class CreatifyAuroraV1Result(TypedDict, total=False):
    """Inference result for curated model `creatify:aurora@0` (slug: creatify-aurora-v1)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class IdeogramObjectRemoverParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:object-remover@0` (slug: ideogram-object-remover)."""

    model: Literal['ideogram:object-remover@0']
    inputs: dict[str, object]
    seed: NotRequired[int]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class IdeogramObjectRemoverResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:object-remover@0` (slug: ideogram-object-remover)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Ideogram20RemixParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:3@2` (slug: ideogram-2-0-remix)."""

    model: Literal['ideogram:3@2']
    inputs: dict[str, object]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram20RemixResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:3@2` (slug: ideogram-2-0-remix)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class IdeogramRemoveBackgroundParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:remove-background@0` (slug: ideogram-remove-background)."""

    model: Literal['ideogram:remove-background@0']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class IdeogramRemoveBackgroundResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:remove-background@0` (slug: ideogram-remove-background)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class Ideogram45PreciseEditParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:4.5@precise-edit` (slug: ideogram-4-5-precise-edit)."""

    model: Literal['ideogram:4.5@precise-edit']
    inputs: dict[str, object]
    positivePrompt: str
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram45PreciseEditResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:4.5@precise-edit` (slug: ideogram-4-5-precise-edit)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Ideogram20Params(TypedDict, total=False):
    """Inference params for curated model `ideogram:3@1` (slug: ideogram-2-0)."""

    model: Literal['ideogram:3@1']
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram20Result(TypedDict, total=False):
    """Inference result for curated model `ideogram:3@1` (slug: ideogram-2-0)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Ideogram40Params(TypedDict, total=False):
    """Inference params for curated model `ideogram:4@0` (slug: ideogram-4-0)."""

    model: Literal['ideogram:4@0']
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram40Result(TypedDict, total=False):
    """Inference result for curated model `ideogram:4@0` (slug: ideogram-4-0)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    structuredPrompt: NotRequired[dict[str, object]]

class IdeogramLayerizeTextParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:layerize-text@0` (slug: ideogram-layerize-text)."""

    model: Literal['ideogram:layerize-text@0']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    seed: NotRequired[int]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class IdeogramLayerizeTextResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:layerize-text@0` (slug: ideogram-layerize-text)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class Ideogram30RemixParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:4@2` (slug: ideogram-3-0-remix)."""

    model: Literal['ideogram:4@2']
    inputs: dict[str, object]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram30RemixResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:4@2` (slug: ideogram-3-0-remix)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Ideogram30ReplaceBackgroundParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:4@5` (slug: ideogram-3-0-replace-background)."""

    model: Literal['ideogram:4@5']
    inputs: dict[str, object]
    positivePrompt: str
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram30ReplaceBackgroundResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:4@5` (slug: ideogram-3-0-replace-background)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Ideogram45Params(TypedDict, total=False):
    """Inference params for curated model `ideogram:4.5@0` (slug: ideogram-4-5)."""

    model: Literal['ideogram:4.5@0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram45Result(TypedDict, total=False):
    """Inference result for curated model `ideogram:4.5@0` (slug: ideogram-4-5)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Ideogram30ReframeParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:4@4` (slug: ideogram-3-0-reframe)."""

    model: Literal['ideogram:4@4']
    inputs: dict[str, object]
    width: int
    height: int
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram30ReframeResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:4@4` (slug: ideogram-3-0-reframe)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Ideogram2aParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:2@1` (slug: ideogram-2a)."""

    model: Literal['ideogram:2@1']
    positivePrompt: str
    width: int
    height: int
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram2aResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:2@1` (slug: ideogram-2a)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Ideogram40RemixParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:4@remix` (slug: ideogram-4-0-remix)."""

    model: Literal['ideogram:4@remix']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    strength: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram40RemixResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:4@remix` (slug: ideogram-4-0-remix)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    structuredPrompt: NotRequired[dict[str, object]]

class Ideogram30Params(TypedDict, total=False):
    """Inference params for curated model `ideogram:4@1` (slug: ideogram-3-0)."""

    model: Literal['ideogram:4@1']
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    upscaleFactor: NotRequired[Literal[1, 2, 4]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram30Result(TypedDict, total=False):
    """Inference result for curated model `ideogram:4@1` (slug: ideogram-3-0)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Ideogram46PreciseEditParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:4.6@precise-edit` (slug: ideogram-4-6-precise-edit)."""

    model: Literal['ideogram:4.6@precise-edit']
    inputs: dict[str, object]
    positivePrompt: str
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram46PreciseEditResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:4.6@precise-edit` (slug: ideogram-4-6-precise-edit)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class IdeogramVector10Params(TypedDict, total=False):
    """Inference params for curated model `ideogram:vector@1.0` (slug: ideogram-vector-1-0)."""

    model: Literal['ideogram:vector@1.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['vectorize']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    contentMarking: NotRequired[str]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['SVG']]
    deliveryMethod: NotRequired[str]

class IdeogramVector10Result(TypedDict, total=False):
    """Inference result for curated model `ideogram:vector@1.0` (slug: ideogram-vector-1-0)."""

    taskType: Literal['vectorize']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]

class Ideogram2aRemixParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:2@2` (slug: ideogram-2a-remix)."""

    model: Literal['ideogram:2@2']
    inputs: dict[str, object]
    positivePrompt: str
    width: int
    height: int
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram2aRemixResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:2@2` (slug: ideogram-2a-remix)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Ideogram30EditParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:4@3` (slug: ideogram-3-0-edit)."""

    model: Literal['ideogram:4@3']
    inputs: dict[str, object]
    positivePrompt: str
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram30EditResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:4@3` (slug: ideogram-3-0-edit)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Ideogram46LayerizeParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:4.6@layerize` (slug: ideogram-4-6-layerize)."""

    model: Literal['ideogram:4.6@layerize']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    resolution: NotRequired[Literal['1K', '2K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram46LayerizeResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:4.6@layerize` (slug: ideogram-4-6-layerize)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class Ideogram46Params(TypedDict, total=False):
    """Inference params for curated model `ideogram:4.6@0` (slug: ideogram-4-6)."""

    model: Literal['ideogram:4.6@0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram46Result(TypedDict, total=False):
    """Inference result for curated model `ideogram:4.6@0` (slug: ideogram-4-6)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Ideogram40qParams(TypedDict, total=False):
    """Inference params for curated model `ideogram:4@q` (slug: ideogram-4-0q)."""

    model: Literal['ideogram:4@q']
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    CFGScale: NotRequired[float]
    lora: NotRequired[list[dict[str, object]]]
    settings: NotRequired[dict[str, object]]
    structuredPrompt: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Ideogram40qResult(TypedDict, total=False):
    """Inference result for curated model `ideogram:4@q` (slug: ideogram-4-0q)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class RunwayGen4ImageTurboParams(TypedDict, total=False):
    """Inference params for curated model `runway:4@2` (slug: runway-gen-4-image-turbo)."""

    model: Literal['runway:4@2']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RunwayGen4ImageTurboResult(TypedDict, total=False):
    """Inference result for curated model `runway:4@2` (slug: runway-gen-4-image-turbo)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RunwayGen45Params(TypedDict, total=False):
    """Inference params for curated model `runway:1@2` (slug: runway-gen-4-5)."""

    model: Literal['runway:1@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: int
    height: int
    duration: NotRequired[Literal[5, 8, 10]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class RunwayGen45Result(TypedDict, total=False):
    """Inference result for curated model `runway:1@2` (slug: runway-gen-4-5)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class RunwayAleph20Params(TypedDict, total=False):
    """Inference params for curated model `runway:aleph@2.0` (slug: runway-aleph-2-0)."""

    model: Literal['runway:aleph@2.0']
    inputs: dict[str, object]
    positivePrompt: str
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class RunwayAleph20Result(TypedDict, total=False):
    """Inference result for curated model `runway:aleph@2.0` (slug: runway-aleph-2-0)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RunwayGen4ImageParams(TypedDict, total=False):
    """Inference params for curated model `runway:4@1` (slug: runway-gen-4-image)."""

    model: Literal['runway:4@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RunwayGen4ImageResult(TypedDict, total=False):
    """Inference result for curated model `runway:4@1` (slug: runway-gen-4-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RunwayGen4TurboParams(TypedDict, total=False):
    """Inference params for curated model `runway:1@1` (slug: runway-gen-4-turbo)."""

    model: Literal['runway:1@1']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class RunwayGen4TurboResult(TypedDict, total=False):
    """Inference result for curated model `runway:1@1` (slug: runway-gen-4-turbo)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux11ProParams(TypedDict, total=False):
    """Inference params for curated model `bfl:2@1` (slug: bfl-flux-1-1-pro)."""

    model: Literal['bfl:2@1']
    positivePrompt: str
    width: int
    height: int
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux11ProResult(TypedDict, total=False):
    """Inference result for curated model `bfl:2@1` (slug: bfl-flux-1-1-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux2Klein9bBaseParams(TypedDict, total=False):
    """Inference params for curated model `runware:400@3` (slug: bfl-flux-2-klein-9b-base)."""

    model: Literal['runware:400@3']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux2Klein9bBaseResult(TypedDict, total=False):
    """Inference result for curated model `runware:400@3` (slug: bfl-flux-2-klein-9b-base)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux2FlexParams(TypedDict, total=False):
    """Inference params for curated model `bfl:6@1` (slug: bfl-flux-2-flex)."""

    model: Literal['bfl:6@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux2FlexResult(TypedDict, total=False):
    """Inference result for curated model `bfl:6@1` (slug: bfl-flux-2-flex)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFluxEraseParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@erase` (slug: bfl-flux-erase)."""

    model: Literal['bfl:flux@erase']
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFluxEraseResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@erase` (slug: bfl-flux-erase)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BflFlux31VideoParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@3.1-video` (slug: bfl-flux-3-1-video)."""

    model: Literal['bfl:flux@3.1-video']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p', '2k', '4k']]
    duration: NotRequired[int | str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BflFlux31VideoResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@3.1-video` (slug: bfl-flux-3-1-video)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BflFlux3UpscalerParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@video-upscale` (slug: bfl-flux-3-upscaler)."""

    model: Literal['bfl:flux@video-upscale']
    positivePrompt: NotRequired[str]
    upscaleFactor: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BflFlux3UpscalerResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@video-upscale` (slug: bfl-flux-3-upscaler)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class BflFlux3VideoParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@3-video` (slug: bfl-flux-3-video)."""

    model: Literal['bfl:flux@3-video']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p', '2k', '4k']]
    duration: NotRequired[int | str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BflFlux3VideoResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@3-video` (slug: bfl-flux-3-video)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class BflFluxVirtualTryOnParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@vto` (slug: bfl-flux-virtual-try-on)."""

    model: Literal['bfl:flux@vto']
    inputs: dict[str, object]
    positivePrompt: str
    seed: NotRequired[int]
    steps: NotRequired[int]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFluxVirtualTryOnResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@vto` (slug: bfl-flux-virtual-try-on)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux1KontextMaxParams(TypedDict, total=False):
    """Inference params for curated model `bfl:4@1` (slug: bfl-flux-1-kontext-max)."""

    model: Literal['bfl:4@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: int
    height: int
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux1KontextMaxResult(TypedDict, total=False):
    """Inference result for curated model `bfl:4@1` (slug: bfl-flux-1-kontext-max)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux2MaxParams(TypedDict, total=False):
    """Inference params for curated model `bfl:7@1` (slug: bfl-flux-2-max)."""

    model: Literal['bfl:7@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux2MaxResult(TypedDict, total=False):
    """Inference result for curated model `bfl:7@1` (slug: bfl-flux-2-max)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux3ImageKleinParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@3-image-klein` (slug: bfl-flux-3-image-klein)."""

    model: Literal['bfl:flux@3-image-klein']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux3ImageKleinResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@3-image-klein` (slug: bfl-flux-3-image-klein)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux2Klein9bParams(TypedDict, total=False):
    """Inference params for curated model `runware:400@2` (slug: bfl-flux-2-klein-9b)."""

    model: Literal['runware:400@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux2Klein9bResult(TypedDict, total=False):
    """Inference result for curated model `runware:400@2` (slug: bfl-flux-2-klein-9b)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFluxOutpaintingParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@outpainting` (slug: bfl-flux-outpainting)."""

    model: Literal['bfl:flux@outpainting']
    inputs: dict[str, object]
    outpaint: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFluxOutpaintingResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@outpainting` (slug: bfl-flux-outpainting)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BflFlux2Klein4bParams(TypedDict, total=False):
    """Inference params for curated model `runware:400@4` (slug: bfl-flux-2-klein-4b)."""

    model: Literal['runware:400@4']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux2Klein4bResult(TypedDict, total=False):
    """Inference result for curated model `runware:400@4` (slug: bfl-flux-2-klein-4b)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux1FillProParams(TypedDict, total=False):
    """Inference params for curated model `bfl:1@2` (slug: bfl-flux-1-fill-pro)."""

    model: Literal['bfl:1@2']
    inputs: dict[str, object]
    positivePrompt: str
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux1FillProResult(TypedDict, total=False):
    """Inference result for curated model `bfl:1@2` (slug: bfl-flux-1-fill-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux1ExpandProParams(TypedDict, total=False):
    """Inference params for curated model `bfl:1@3` (slug: bfl-flux-1-expand-pro)."""

    model: Literal['bfl:1@3']
    inputs: dict[str, object]
    positivePrompt: str
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    outpaint: dict[str, object]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux1ExpandProResult(TypedDict, total=False):
    """Inference result for curated model `bfl:1@3` (slug: bfl-flux-1-expand-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BflFluxVideoEditFastParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@video-edit-fast` (slug: bfl-flux-video-edit-fast)."""

    model: Literal['bfl:flux@video-edit-fast']
    inputs: dict[str, object]
    positivePrompt: str
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BflFluxVideoEditFastResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@video-edit-fast` (slug: bfl-flux-video-edit-fast)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BflFlux2Klein9bKvParams(TypedDict, total=False):
    """Inference params for curated model `runware:400@6` (slug: bfl-flux-2-klein-9b-kv)."""

    model: Literal['runware:400@6']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux2Klein9bKvResult(TypedDict, total=False):
    """Inference result for curated model `runware:400@6` (slug: bfl-flux-2-klein-9b-kv)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux2DevParams(TypedDict, total=False):
    """Inference params for curated model `runware:400@1` (slug: bfl-flux-2-dev)."""

    model: Literal['runware:400@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux2DevResult(TypedDict, total=False):
    """Inference result for curated model `runware:400@1` (slug: bfl-flux-2-dev)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux1DevParams(TypedDict, total=False):
    """Inference params for curated model `runware:101@1` (slug: bfl-flux-1-dev)."""

    model: Literal['runware:101@1']
    steps: NotRequired[int]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    promptWeighting: NotRequired[Literal['sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    advancedFeatures: NotRequired[dict[str, object]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    pulid: NotRequired[dict[str, object]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BflFlux1DevResult(TypedDict, total=False):
    """Inference result for curated model `runware:101@1` (slug: bfl-flux-1-dev)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux31ImageParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@3.1-image` (slug: bfl-flux-3-1-image)."""

    model: Literal['bfl:flux@3.1-image']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux31ImageResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@3.1-image` (slug: bfl-flux-3-1-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BflFlux11ProUltraParams(TypedDict, total=False):
    """Inference params for curated model `bfl:2@2` (slug: bfl-flux-1-1-pro-ultra)."""

    model: Literal['bfl:2@2']
    positivePrompt: str
    width: int
    height: int
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux11ProUltraResult(TypedDict, total=False):
    """Inference result for curated model `bfl:2@2` (slug: bfl-flux-1-1-pro-ultra)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux3ImageParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@3-image` (slug: bfl-flux-3-image)."""

    model: Literal['bfl:flux@3-image']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['0.75K', '1K', '2K', '4K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux3ImageResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@3-image` (slug: bfl-flux-3-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BflFlux1SchnellParams(TypedDict, total=False):
    """Inference params for curated model `runware:100@1` (slug: bfl-flux-1-schnell)."""

    model: Literal['runware:100@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    promptWeighting: NotRequired[Literal['sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux1SchnellResult(TypedDict, total=False):
    """Inference result for curated model `runware:100@1` (slug: bfl-flux-1-schnell)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux1FillDevParams(TypedDict, total=False):
    """Inference params for curated model `runware:102@1` (slug: bfl-flux-1-fill-dev)."""

    model: Literal['runware:102@1']
    inputs: dict[str, object]
    steps: NotRequired[int]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    promptWeighting: NotRequired[Literal['sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    advancedFeatures: NotRequired[dict[str, object]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    pulid: NotRequired[dict[str, object]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BflFlux1FillDevResult(TypedDict, total=False):
    """Inference result for curated model `runware:102@1` (slug: bfl-flux-1-fill-dev)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux2ProParams(TypedDict, total=False):
    """Inference params for curated model `bfl:5@1` (slug: bfl-flux-2-pro)."""

    model: Literal['bfl:5@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux2ProResult(TypedDict, total=False):
    """Inference result for curated model `bfl:5@1` (slug: bfl-flux-2-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux1KontextProParams(TypedDict, total=False):
    """Inference params for curated model `bfl:3@1` (slug: bfl-flux-1-kontext-pro)."""

    model: Literal['bfl:3@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: int
    height: int
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux1KontextProResult(TypedDict, total=False):
    """Inference result for curated model `bfl:3@1` (slug: bfl-flux-1-kontext-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux3ImageKleinBaseParams(TypedDict, total=False):
    """Inference params for curated model `bfl:flux@3-image-klein-base` (slug: bfl-flux-3-image-klein-base)."""

    model: Literal['bfl:flux@3-image-klein-base']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux3ImageKleinBaseResult(TypedDict, total=False):
    """Inference result for curated model `bfl:flux@3-image-klein-base` (slug: bfl-flux-3-image-klein-base)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux1KontextDevParams(TypedDict, total=False):
    """Inference params for curated model `runware:106@1` (slug: bfl-flux-1-kontext-dev)."""

    model: Literal['runware:106@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux1KontextDevResult(TypedDict, total=False):
    """Inference result for curated model `runware:106@1` (slug: bfl-flux-1-kontext-dev)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BflFlux2Klein4bBaseParams(TypedDict, total=False):
    """Inference params for curated model `runware:400@5` (slug: bfl-flux-2-klein-4b-base)."""

    model: Literal['runware:400@5']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BflFlux2Klein4bBaseResult(TypedDict, total=False):
    """Inference result for curated model `runware:400@5` (slug: bfl-flux-2-klein-4b-base)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class TopazlabsChronos2Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:chronos@2` (slug: topazlabs-chronos-2)."""

    model: Literal['topazlabs:chronos@2']
    inputs: dict[str, object]
    fps: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class TopazlabsChronos2Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:chronos@2` (slug: topazlabs-chronos-2)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class TopazlabsApollo8Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:apollo@8` (slug: topazlabs-apollo-8)."""

    model: Literal['topazlabs:apollo@8']
    inputs: dict[str, object]
    fps: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class TopazlabsApollo8Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:apollo@8` (slug: topazlabs-apollo-8)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class TopazlabsChronosFast3Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:chronos-fast@3` (slug: topazlabs-chronos-fast-3)."""

    model: Literal['topazlabs:chronos-fast@3']
    inputs: dict[str, object]
    fps: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class TopazlabsChronosFast3Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:chronos-fast@3` (slug: topazlabs-chronos-fast-3)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class TopazlabsHyperionBitDepth3Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:hyperion-bit-depth@3` (slug: topazlabs-hyperion-bit-depth-3)."""

    model: Literal['topazlabs:hyperion-bit-depth@3']
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class TopazlabsHyperionBitDepth3Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:hyperion-bit-depth@3` (slug: topazlabs-hyperion-bit-depth-3)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class TopazlabsProteus4Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:proteus@4` (slug: topazlabs-proteus-4)."""

    model: Literal['topazlabs:proteus@4']
    width: int
    height: int
    fps: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class TopazlabsProteus4Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:proteus@4` (slug: topazlabs-proteus-4)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class TopazlabsStarlight27Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:starlight@2.7` (slug: topazlabs-starlight-2-7)."""

    model: Literal['topazlabs:starlight@2.7']
    width: int
    height: int
    fps: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class TopazlabsStarlight27Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:starlight@2.7` (slug: topazlabs-starlight-2-7)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class TopazlabsApolloFast2Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:apollo-fast@2` (slug: topazlabs-apollo-fast-2)."""

    model: Literal['topazlabs:apollo-fast@2']
    inputs: dict[str, object]
    fps: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class TopazlabsApolloFast2Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:apollo-fast@2` (slug: topazlabs-apollo-fast-2)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class TopazlabsAion1Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:aion@1` (slug: topazlabs-aion-1)."""

    model: Literal['topazlabs:aion@1']
    inputs: dict[str, object]
    fps: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class TopazlabsAion1Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:aion@1` (slug: topazlabs-aion-1)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class TopazlabsStarlightPrecise25Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:starlight-precise@2.5` (slug: topazlabs-starlight-precise-2-5)."""

    model: Literal['topazlabs:starlight-precise@2.5']
    width: int
    height: int
    fps: NotRequired[float]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class TopazlabsStarlightPrecise25Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:starlight-precise@2.5` (slug: topazlabs-starlight-precise-2-5)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class TopazlabsWonder35Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:wonder@3.5` (slug: topazlabs-wonder-3-5)."""

    model: Literal['topazlabs:wonder@3.5']
    upscaleFactor: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class TopazlabsWonder35Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:wonder@3.5` (slug: topazlabs-wonder-3-5)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class TopazlabsHyperionHdr3Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:hyperion-hdr@3` (slug: topazlabs-hyperion-hdr-3)."""

    model: Literal['topazlabs:hyperion-hdr@3']
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class TopazlabsHyperionHdr3Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:hyperion-hdr@3` (slug: topazlabs-hyperion-hdr-3)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class TopazlabsFaceRecovery3Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:face-recovery@3` (slug: topazlabs-face-recovery-3)."""

    model: Literal['topazlabs:face-recovery@3']
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class TopazlabsFaceRecovery3Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:face-recovery@3` (slug: topazlabs-face-recovery-3)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class TopazlabsWonder4Params(TypedDict, total=False):
    """Inference params for curated model `topazlabs:wonder@4` (slug: topazlabs-wonder-4)."""

    model: Literal['topazlabs:wonder@4']
    width: NotRequired[int]
    height: NotRequired[int]
    upscaleFactor: NotRequired[int]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class TopazlabsWonder4Result(TypedDict, total=False):
    """Inference result for curated model `topazlabs:wonder@4` (slug: topazlabs-wonder-4)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class PrunaaiPVideoEditParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@edit` (slug: prunaai-p-video-edit)."""

    model: Literal['prunaai:p-video@edit']
    inputs: dict[str, object]
    positivePrompt: str
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PrunaaiPVideoEditResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@edit` (slug: prunaai-p-video-edit)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPImageIdeogramParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-image@ideogram` (slug: prunaai-p-image-ideogram)."""

    model: Literal['prunaai:p-image@ideogram']
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class PrunaaiPImageIdeogramResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-image@ideogram` (slug: prunaai-p-image-ideogram)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPVideoUpscaleParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@upscale` (slug: prunaai-p-video-upscale)."""

    model: Literal['prunaai:p-video@upscale']
    inputs: dict[str, object]
    resolution: NotRequired[Literal['720p', '1080p', '2k', '4k']]
    fps: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]

class PrunaaiPVideoUpscaleResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@upscale` (slug: prunaai-p-video-upscale)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class PrunaaiPVideoParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@0` (slug: prunaai-p-video)."""

    model: Literal['prunaai:p-video@0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p']]
    duration: NotRequired[int]
    fps: NotRequired[Literal[24, 48]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PrunaaiPVideoResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@0` (slug: prunaai-p-video)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPVideo2ProLipsyncParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@2-pro-lipsync` (slug: prunaai-p-video-2-pro-lipsync)."""

    model: Literal['prunaai:p-video@2-pro-lipsync']
    inputs: dict[str, object]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PrunaaiPVideo2ProLipsyncResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@2-pro-lipsync` (slug: prunaai-p-video-2-pro-lipsync)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPImageParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:1@1` (slug: prunaai-p-image)."""

    model: Literal['prunaai:1@1']
    positivePrompt: str
    width: int
    height: int
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class PrunaaiPImageResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:1@1` (slug: prunaai-p-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class PrunaaiPVideo2Params(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@2` (slug: prunaai-p-video-2)."""

    model: Literal['prunaai:p-video@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p']]
    duration: NotRequired[int]
    fps: NotRequired[Literal[24, 48]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PrunaaiPVideo2Result(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@2` (slug: prunaai-p-video-2)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPImageUpscaleParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-image@upscale` (slug: prunaai-p-image-upscale)."""

    model: Literal['prunaai:p-image@upscale']
    upscaleFactor: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    targetMegapixels: NotRequired[int]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class PrunaaiPImageUpscaleResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-image@upscale` (slug: prunaai-p-image-upscale)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class PrunaaiPVideoAvatarParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@avatar` (slug: prunaai-p-video-avatar)."""

    model: Literal['prunaai:p-video@avatar']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    resolution: NotRequired[Literal['720p', '1080p']]
    seed: NotRequired[int]
    speech: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PrunaaiPVideoAvatarResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@avatar` (slug: prunaai-p-video-avatar)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPImageEditParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:2@1` (slug: prunaai-p-image-edit)."""

    model: Literal['prunaai:2@1']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class PrunaaiPImageEditResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:2@1` (slug: prunaai-p-image-edit)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class PrunaaiPVideoReplaceParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@replace` (slug: prunaai-p-video-replace)."""

    model: Literal['prunaai:p-video@replace']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    resolution: NotRequired[Literal['720p', '1080p']]
    fps: NotRequired[Literal[24, 48]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PrunaaiPVideoReplaceResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@replace` (slug: prunaai-p-video-replace)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPImage2Params(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-image@2` (slug: prunaai-p-image-2)."""

    model: Literal['prunaai:p-image@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class PrunaaiPImage2Result(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-image@2` (slug: prunaai-p-image-2)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPVideo2ProParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@2-pro` (slug: prunaai-p-video-2-pro)."""

    model: Literal['prunaai:p-video@2-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '768p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PrunaaiPVideo2ProResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@2-pro` (slug: prunaai-p-video-2-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPVideo2ProReplaceParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@2-pro-replace` (slug: prunaai-p-video-2-pro-replace)."""

    model: Literal['prunaai:p-video@2-pro-replace']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    resolution: NotRequired[Literal['480p', '768p', '1080p', '2k', '4k']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PrunaaiPVideo2ProReplaceResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@2-pro-replace` (slug: prunaai-p-video-2-pro-replace)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class PrunaaiPVideoAnimateParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@animate` (slug: prunaai-p-video-animate)."""

    model: Literal['prunaai:p-video@animate']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    resolution: NotRequired[Literal['720p', '1080p']]
    fps: NotRequired[Literal[24, 48]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PrunaaiPVideoAnimateResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@animate` (slug: prunaai-p-video-animate)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPVideo2ProAvatarParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-video@2-pro-avatar` (slug: prunaai-p-video-2-pro-avatar)."""

    model: Literal['prunaai:p-video@2-pro-avatar']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    resolution: NotRequired[Literal['480p', '768p', '1080p', '2k', '4k']]
    seed: NotRequired[int]
    speech: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PrunaaiPVideo2ProAvatarResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-video@2-pro-avatar` (slug: prunaai-p-video-2-pro-avatar)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PrunaaiPImageTryOnParams(TypedDict, total=False):
    """Inference params for curated model `prunaai:p-image@try-on` (slug: prunaai-p-image-try-on)."""

    model: Literal['prunaai:p-image@try-on']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class PrunaaiPImageTryOnResult(TypedDict, total=False):
    """Inference result for curated model `prunaai:p-image@try-on` (slug: prunaai-p-image-try-on)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Meshy6Params(TypedDict, total=False):
    """Inference params for curated model `meshy:meshy@6` (slug: meshy-6)."""

    model: Literal['meshy:meshy@6']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['GLB']]
    deliveryMethod: NotRequired[str]

class Meshy6Result(TypedDict, total=False):
    """Inference result for curated model `meshy:meshy@6` (slug: meshy-6)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]

class Meshy75Params(TypedDict, total=False):
    """Inference params for curated model `meshy:meshy@7.5` (slug: meshy-7-5)."""

    model: Literal['meshy:meshy@7.5']
    outputFormat: NotRequired[Literal['GLB', 'FBX']]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    deliveryMethod: NotRequired[str]

class Meshy75Result(TypedDict, total=False):
    """Inference result for curated model `meshy:meshy@7.5` (slug: meshy-7-5)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]

class StabilityaiStableDiffusion3Params(TypedDict, total=False):
    """Inference params for curated model `runware:5@1` (slug: stabilityai-stable-diffusion-3)."""

    model: Literal['runware:5@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    clipSkip: NotRequired[int]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class StabilityaiStableDiffusion3Result(TypedDict, total=False):
    """Inference result for curated model `runware:5@1` (slug: stabilityai-stable-diffusion-3)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class StabilityaiStableDiffusionXlV10VaeFixParams(TypedDict, total=False):
    """Inference params for curated model `civitai:101055@128078` (slug: stabilityai-stable-diffusion-xl-v1-0-vae-fix)."""

    model: Literal['civitai:101055@128078']
    width: int
    height: int
    steps: NotRequired[int]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    seed: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    clipSkip: NotRequired[int]
    vae: NotRequired[str]
    promptWeighting: NotRequired[Literal['compel', 'sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    refiner: NotRequired[dict[str, object]]
    embeddings: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class StabilityaiStableDiffusionXlV10VaeFixResult(TypedDict, total=False):
    """Inference result for curated model `civitai:101055@128078` (slug: stabilityai-stable-diffusion-xl-v1-0-vae-fix)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class InworldTts2Params(TypedDict, total=False):
    """Inference params for curated model `inworld:tts@2` (slug: inworld-tts-2)."""

    model: Literal['inworld:tts@2']
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class InworldTts2Result(TypedDict, total=False):
    """Inference result for curated model `inworld:tts@2` (slug: inworld-tts-2)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class PixverseV7Params(TypedDict, total=False):
    """Inference params for curated model `pixverse:pixverse@7` (slug: pixverse-v7)."""

    model: Literal['pixverse:pixverse@7']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p', '2K']]
    duration: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseV7Result(TypedDict, total=False):
    """Inference result for curated model `pixverse:pixverse@7` (slug: pixverse-v7)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class PixverseV4Params(TypedDict, total=False):
    """Inference params for curated model `pixverse:1@2` (slug: pixverse-v4)."""

    model: Literal['pixverse:1@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[Literal[5, 8]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseV4Result(TypedDict, total=False):
    """Inference result for curated model `pixverse:1@2` (slug: pixverse-v4)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PixverseV45Params(TypedDict, total=False):
    """Inference params for curated model `pixverse:1@3` (slug: pixverse-v4-5)."""

    model: Literal['pixverse:1@3']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[Literal[5, 8]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseV45Result(TypedDict, total=False):
    """Inference result for curated model `pixverse:1@3` (slug: pixverse-v4-5)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PixverseV55Params(TypedDict, total=False):
    """Inference params for curated model `pixverse:1@6` (slug: pixverse-v5-5)."""

    model: Literal['pixverse:1@6']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseV55Result(TypedDict, total=False):
    """Inference result for curated model `pixverse:1@6` (slug: pixverse-v5-5)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PixverseV56Params(TypedDict, total=False):
    """Inference params for curated model `pixverse:1@7` (slug: pixverse-v5-6)."""

    model: Literal['pixverse:1@7']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseV56Result(TypedDict, total=False):
    """Inference result for curated model `pixverse:1@7` (slug: pixverse-v5-6)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PixverseV6Params(TypedDict, total=False):
    """Inference params for curated model `pixverse:1@8` (slug: pixverse-v6)."""

    model: Literal['pixverse:1@8']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseV6Result(TypedDict, total=False):
    """Inference result for curated model `pixverse:1@8` (slug: pixverse-v6)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PixverseV5Params(TypedDict, total=False):
    """Inference params for curated model `pixverse:1@5` (slug: pixverse-v5)."""

    model: Literal['pixverse:1@5']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[Literal[5, 8]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseV5Result(TypedDict, total=False):
    """Inference result for curated model `pixverse:1@5` (slug: pixverse-v5)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PixverseV35Params(TypedDict, total=False):
    """Inference params for curated model `pixverse:1@1` (slug: pixverse-v3-5)."""

    model: Literal['pixverse:1@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[Literal[5, 8]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseV35Result(TypedDict, total=False):
    """Inference result for curated model `pixverse:1@1` (slug: pixverse-v3-5)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PixverseLipsyncParams(TypedDict, total=False):
    """Inference params for curated model `pixverse:lipsync@1` (slug: pixverse-lipsync)."""

    model: Literal['pixverse:lipsync@1']
    inputs: dict[str, object]
    speech: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseLipsyncResult(TypedDict, total=False):
    """Inference result for curated model `pixverse:lipsync@1` (slug: pixverse-lipsync)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class PixverseV5FastParams(TypedDict, total=False):
    """Inference params for curated model `pixverse:1@5-fast` (slug: pixverse-v5-fast)."""

    model: Literal['pixverse:1@5-fast']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[Literal[5, 8]]
    seed: NotRequired[int]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseV5FastResult(TypedDict, total=False):
    """Inference result for curated model `pixverse:1@5-fast` (slug: pixverse-v5-fast)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PixverseModifyParams(TypedDict, total=False):
    """Inference params for curated model `pixverse:modify@0` (slug: pixverse-modify)."""

    model: Literal['pixverse:modify@0']
    inputs: dict[str, object]
    positivePrompt: str
    resolution: NotRequired[Literal['360p', '540p', '720p']]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseModifyResult(TypedDict, total=False):
    """Inference result for curated model `pixverse:modify@0` (slug: pixverse-modify)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PixverseV6MaxParams(TypedDict, total=False):
    """Inference params for curated model `pixverse:pixverse@6-max` (slug: pixverse-v6-max)."""

    model: Literal['pixverse:pixverse@6-max']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '540p', '720p', '1080p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class PixverseV6MaxResult(TypedDict, total=False):
    """Inference result for curated model `pixverse:pixverse@6-max` (slug: pixverse-v6-max)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class MireloSfx15Params(TypedDict, total=False):
    """Inference params for curated model `mirelo:1@1` (slug: mirelo-sfx-1-5)."""

    model: Literal['mirelo:1@1']
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG', 'MP4', 'MOV', 'WEBM']]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    duration: NotRequired[float]
    seed: NotRequired[int]
    steps: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class MireloSfx15Result(TypedDict, total=False):
    """Inference result for curated model `mirelo:1@1` (slug: mirelo-sfx-1-5)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    seed: NotRequired[int]

class TripoP2Params(TypedDict, total=False):
    """Inference params for curated model `tripo:p2@0` (slug: tripo-p2)."""

    model: Literal['tripo:p2@0']
    outputFormat: NotRequired[Literal['GLB', 'FBX']]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    deliveryMethod: NotRequired[str]

class TripoP2Result(TypedDict, total=False):
    """Inference result for curated model `tripo:p2@0` (slug: tripo-p2)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]
    seed: NotRequired[int]

class TripoV31Params(TypedDict, total=False):
    """Inference params for curated model `tripo:v3.1@0` (slug: tripo-v3-1)."""

    model: Literal['tripo:v3.1@0']
    outputFormat: NotRequired[Literal['GLB', 'FBX']]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    deliveryMethod: NotRequired[str]

class TripoV31Result(TypedDict, total=False):
    """Inference result for curated model `tripo:v3.1@0` (slug: tripo-v3-1)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]
    seed: NotRequired[int]

class TripoV35Params(TypedDict, total=False):
    """Inference params for curated model `tripo:v3.5@0` (slug: tripo-v3-5)."""

    model: Literal['tripo:v3.5@0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['GLB']]
    deliveryMethod: NotRequired[str]

class TripoV35Result(TypedDict, total=False):
    """Inference result for curated model `tripo:v3.5@0` (slug: tripo-v3-5)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]
    seed: NotRequired[int]

class OpenaiGptImage25SunburstParams(TypedDict, total=False):
    """Inference params for curated model `openai:gpt-image@2.5-sunburst` (slug: openai-gpt-image-2-5-sunburst)."""

    model: Literal['openai:gpt-image@2.5-sunburst']
    includeUsage: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class OpenaiGptImage25SunburstResult(TypedDict, total=False):
    """Inference result for curated model `openai:gpt-image@2.5-sunburst` (slug: openai-gpt-image-2-5-sunburst)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]

class OpenaiGpt54ProParams(TypedDict, total=False):
    """Inference params for curated model `openai:gpt@5.4-pro` (slug: openai-gpt-5-4-pro)."""

    model: Literal['openai:gpt@5.4-pro']
    deliveryMethod: NotRequired[Literal['async']]
    includeCost: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class OpenaiGpt54ProResult(TypedDict, total=False):
    """Inference result for curated model `openai:gpt@5.4-pro` (slug: openai-gpt-5-4-pro)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class OpenaiGptImage2Params(TypedDict, total=False):
    """Inference params for curated model `openai:gpt-image@2` (slug: openai-gpt-image-2)."""

    model: Literal['openai:gpt-image@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class OpenaiGptImage2Result(TypedDict, total=False):
    """Inference result for curated model `openai:gpt-image@2` (slug: openai-gpt-image-2)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class OpenaiGpt54MiniParams(TypedDict, total=False):
    """Inference params for curated model `openai:gpt@5.4-mini` (slug: openai-gpt-5-4-mini)."""

    model: Literal['openai:gpt@5.4-mini']
    includeCost: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class OpenaiGpt54MiniResult(TypedDict, total=False):
    """Inference result for curated model `openai:gpt@5.4-mini` (slug: openai-gpt-5-4-mini)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class OpenaiClipVitL14Params(TypedDict, total=False):
    """Inference params for curated model `runware:151@1` (slug: openai-clip-vit-l-14)."""

    model: Literal['runware:151@1']
    prompt: NotRequired[str]
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class OpenaiClipVitL14Result(TypedDict, total=False):
    """Inference result for curated model `runware:151@1` (slug: openai-clip-vit-l-14)."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str

class OpenaiGptImage25FlareParams(TypedDict, total=False):
    """Inference params for curated model `openai:gpt-image@2.5-flare` (slug: openai-gpt-image-2-5-flare)."""

    model: Literal['openai:gpt-image@2.5-flare']
    includeUsage: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class OpenaiGptImage25FlareResult(TypedDict, total=False):
    """Inference result for curated model `openai:gpt-image@2.5-flare` (slug: openai-gpt-image-2-5-flare)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]

class OpenaiGpt54NanoParams(TypedDict, total=False):
    """Inference params for curated model `openai:gpt@5.4-nano` (slug: openai-gpt-5-4-nano)."""

    model: Literal['openai:gpt@5.4-nano']
    includeCost: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class OpenaiGpt54NanoResult(TypedDict, total=False):
    """Inference result for curated model `openai:gpt@5.4-nano` (slug: openai-gpt-5-4-nano)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class OpenaiGpt55Params(TypedDict, total=False):
    """Inference params for curated model `openai:gpt@5.5` (slug: openai-gpt-5-5)."""

    model: Literal['openai:gpt@5.5']
    outputFormat: NotRequired[Literal['TEXT', 'JSON']]
    inputs: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    jsonSchema: NotRequired[dict[str, object] | str]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class OpenaiGpt55Result(TypedDict, total=False):
    """Inference result for curated model `openai:gpt@5.5` (slug: openai-gpt-5-5)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class OpenaiGptImage26SunburstParams(TypedDict, total=False):
    """Inference params for curated model `openai:gpt-image@2.6-sunburst` (slug: openai-gpt-image-2-6-sunburst)."""

    model: Literal['openai:gpt-image@2.6-sunburst']
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP', 'SVG', 'GIF']]
    includeUsage: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class OpenaiGptImage26SunburstResult(TypedDict, total=False):
    """Inference result for curated model `openai:gpt-image@2.6-sunburst` (slug: openai-gpt-image-2-6-sunburst)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]

class OpenaiGptImage26FlareParams(TypedDict, total=False):
    """Inference params for curated model `openai:gpt-image@2.6-flare` (slug: openai-gpt-image-2-6-flare)."""

    model: Literal['openai:gpt-image@2.6-flare']
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP', 'SVG', 'GIF']]
    includeUsage: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class OpenaiGptImage26FlareResult(TypedDict, total=False):
    """Inference result for curated model `openai:gpt-image@2.6-flare` (slug: openai-gpt-image-2-6-flare)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]

class OpenaiGpt54Params(TypedDict, total=False):
    """Inference params for curated model `openai:gpt@5.4` (slug: openai-gpt-5-4)."""

    model: Literal['openai:gpt@5.4']
    includeCost: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class OpenaiGpt54Result(TypedDict, total=False):
    """Inference result for curated model `openai:gpt@5.4` (slug: openai-gpt-5-4)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class XaiTtsParams(TypedDict, total=False):
    """Inference params for curated model `xai:tts@0` (slug: xai-tts)."""

    model: Literal['xai:tts@0']
    speech: dict[str, object]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class XaiTtsResult(TypedDict, total=False):
    """Inference result for curated model `xai:tts@0` (slug: xai-tts)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class XaiGrokImagineImageParams(TypedDict, total=False):
    """Inference params for curated model `xai:grok-imagine@image` (slug: xai-grok-imagine-image)."""

    model: Literal['xai:grok-imagine@image']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K']]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class XaiGrokImagineImageResult(TypedDict, total=False):
    """Inference result for curated model `xai:grok-imagine@image` (slug: xai-grok-imagine-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class XaiGrokImagineImage20Params(TypedDict, total=False):
    """Inference params for curated model `xai:grok-imagine@image-2.0` (slug: xai-grok-imagine-image-2-0)."""

    model: Literal['xai:grok-imagine@image-2.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class XaiGrokImagineImage20Result(TypedDict, total=False):
    """Inference result for curated model `xai:grok-imagine@image-2.0` (slug: xai-grok-imagine-image-2-0)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class XaiGrokImagineVideo15Params(TypedDict, total=False):
    """Inference params for curated model `xai:grok-imagine@video-1.5` (slug: xai-grok-imagine-video-1-5)."""

    model: Literal['xai:grok-imagine@video-1.5']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p']]
    duration: NotRequired[int]
    speech: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class XaiGrokImagineVideo15Result(TypedDict, total=False):
    """Inference result for curated model `xai:grok-imagine@video-1.5` (slug: xai-grok-imagine-video-1-5)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class XaiGrokImagineVideo15LiteParams(TypedDict, total=False):
    """Inference params for curated model `xai:grok-imagine@video-1.5-lite` (slug: xai-grok-imagine-video-1-5-lite)."""

    model: Literal['xai:grok-imagine@video-1.5-lite']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p']]
    duration: NotRequired[int]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class XaiGrokImagineVideo15LiteResult(TypedDict, total=False):
    """Inference result for curated model `xai:grok-imagine@video-1.5-lite` (slug: xai-grok-imagine-video-1-5-lite)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class XaiGrokImagineVideoParams(TypedDict, total=False):
    """Inference params for curated model `xai:grok-imagine@video` (slug: xai-grok-imagine-video)."""

    model: Literal['xai:grok-imagine@video']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p']]
    duration: NotRequired[int]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class XaiGrokImagineVideoResult(TypedDict, total=False):
    """Inference result for curated model `xai:grok-imagine@video` (slug: xai-grok-imagine-video)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class XaiGrok43Params(TypedDict, total=False):
    """Inference params for curated model `xai:grok@4.3` (slug: xai-grok-4-3)."""

    model: Literal['xai:grok@4.3']
    inputs: NotRequired[dict[str, object]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class XaiGrok43Result(TypedDict, total=False):
    """Inference result for curated model `xai:grok@4.3` (slug: xai-grok-4-3)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class BaiduErnieImageParams(TypedDict, total=False):
    """Inference params for curated model `baidu:ernie-image@0` (slug: baidu-ernie-image)."""

    model: Literal['baidu:ernie-image@0']
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    acceleratorOptions: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BaiduErnieImageResult(TypedDict, total=False):
    """Inference result for curated model `baidu:ernie-image@0` (slug: baidu-ernie-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BaiduErnieImageTurboParams(TypedDict, total=False):
    """Inference params for curated model `baidu:ernie-image@turbo` (slug: baidu-ernie-image-turbo)."""

    model: Literal['baidu:ernie-image@turbo']
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    acceleratorOptions: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BaiduErnieImageTurboResult(TypedDict, total=False):
    """Inference result for curated model `baidu:ernie-image@turbo` (slug: baidu-ernie-image-turbo)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class LightricksLtxReframeParams(TypedDict, total=False):
    """Inference params for curated model `lightricks:ltx@reframe` (slug: lightricks-ltx-reframe)."""

    model: Literal['lightricks:ltx@reframe']
    inputs: dict[str, object]
    width: int
    height: int
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class LightricksLtxReframeResult(TypedDict, total=False):
    """Inference result for curated model `lightricks:ltx@reframe` (slug: lightricks-ltx-reframe)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class LightricksLtx25FastParams(TypedDict, total=False):
    """Inference params for curated model `lightricks:ltx@2.5-fast` (slug: lightricks-ltx-2-5-fast)."""

    model: Literal['lightricks:ltx@2.5-fast']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int | str]
    fps: NotRequired[Literal[24, 25, 48, 50]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class LightricksLtx25FastResult(TypedDict, total=False):
    """Inference result for curated model `lightricks:ltx@2.5-fast` (slug: lightricks-ltx-2-5-fast)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class LightricksLtx2Params(TypedDict, total=False):
    """Inference params for curated model `lightricks:ltx@2` (slug: lightricks-ltx-2)."""

    model: Literal['lightricks:ltx@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: int
    fps: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class LightricksLtx2Result(TypedDict, total=False):
    """Inference result for curated model `lightricks:ltx@2` (slug: lightricks-ltx-2)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class LightricksLtxCompositingParams(TypedDict, total=False):
    """Inference params for curated model `lightricks:ltx@compositing` (slug: lightricks-ltx-compositing)."""

    model: Literal['lightricks:ltx@compositing']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class LightricksLtxCompositingResult(TypedDict, total=False):
    """Inference result for curated model `lightricks:ltx@compositing` (slug: lightricks-ltx-compositing)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class LightricksLtx23Params(TypedDict, total=False):
    """Inference params for curated model `lightricks:ltx@2.3` (slug: lightricks-ltx-2-3)."""

    model: Literal['lightricks:ltx@2.3']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[float]
    fps: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    lora: NotRequired[list[dict[str, object]]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class LightricksLtx23Result(TypedDict, total=False):
    """Inference result for curated model `lightricks:ltx@2.3` (slug: lightricks-ltx-2-3)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class LightricksLtx25ProParams(TypedDict, total=False):
    """Inference params for curated model `lightricks:ltx@2.5-pro` (slug: lightricks-ltx-2-5-pro)."""

    model: Literal['lightricks:ltx@2.5-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int | str]
    fps: NotRequired[Literal[24, 25, 50]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class LightricksLtx25ProResult(TypedDict, total=False):
    """Inference result for curated model `lightricks:ltx@2.5-pro` (slug: lightricks-ltx-2-5-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class LightricksLtx23ProParams(TypedDict, total=False):
    """Inference params for curated model `lightricks:ltx@2.3-pro` (slug: lightricks-ltx-2-3-pro)."""

    model: Literal['lightricks:ltx@2.3-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    fps: NotRequired[Literal[24, 25, 48, 50]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class LightricksLtx23ProResult(TypedDict, total=False):
    """Inference result for curated model `lightricks:ltx@2.3-pro` (slug: lightricks-ltx-2-3-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class LightricksLtx23FastParams(TypedDict, total=False):
    """Inference params for curated model `lightricks:ltx@2.3-fast` (slug: lightricks-ltx-2-3-fast)."""

    model: Literal['lightricks:ltx@2.3-fast']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: int
    height: int
    duration: float
    fps: NotRequired[int]
    seed: NotRequired[int]
    lora: NotRequired[list[dict[str, object]]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class LightricksLtx23FastResult(TypedDict, total=False):
    """Inference result for curated model `lightricks:ltx@2.3-fast` (slug: lightricks-ltx-2-3-fast)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class LightricksLtxShotEditParams(TypedDict, total=False):
    """Inference params for curated model `lightricks:ltx@shot-edit` (slug: lightricks-ltx-shot-edit)."""

    model: Literal['lightricks:ltx@shot-edit']
    inputs: dict[str, object]
    positivePrompt: str
    strength: NotRequired[float]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class LightricksLtxShotEditResult(TypedDict, total=False):
    """Inference result for curated model `lightricks:ltx@shot-edit` (slug: lightricks-ltx-shot-edit)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RundiffusionJuggernautProFluxParams(TypedDict, total=False):
    """Inference params for curated model `rundiffusion:130@100` (slug: rundiffusion-juggernaut-pro-flux)."""

    model: Literal['rundiffusion:130@100']
    steps: NotRequired[int]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    promptWeighting: NotRequired[Literal['sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    advancedFeatures: NotRequired[dict[str, object]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    pulid: NotRequired[dict[str, object]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class RundiffusionJuggernautProFluxResult(TypedDict, total=False):
    """Inference result for curated model `rundiffusion:130@100` (slug: rundiffusion-juggernaut-pro-flux)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class RundiffusionJuggernautZFastParams(TypedDict, total=False):
    """Inference params for curated model `rundiffusion:300@100` (slug: rundiffusion-juggernaut-z-fast)."""

    model: Literal['rundiffusion:300@100']
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RundiffusionJuggernautZFastResult(TypedDict, total=False):
    """Inference result for curated model `rundiffusion:300@100` (slug: rundiffusion-juggernaut-z-fast)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class RundiffusionJuggernautZParams(TypedDict, total=False):
    """Inference params for curated model `rundiffusion:200@100` (slug: rundiffusion-juggernaut-z)."""

    model: Literal['rundiffusion:200@100']
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RundiffusionJuggernautZResult(TypedDict, total=False):
    """Inference result for curated model `rundiffusion:200@100` (slug: rundiffusion-juggernaut-z)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class RundiffusionJuggernautBaseFluxParams(TypedDict, total=False):
    """Inference params for curated model `rundiffusion:120@100` (slug: rundiffusion-juggernaut-base-flux)."""

    model: Literal['rundiffusion:120@100']
    steps: NotRequired[int]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    promptWeighting: NotRequired[Literal['sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    advancedFeatures: NotRequired[dict[str, object]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    pulid: NotRequired[dict[str, object]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class RundiffusionJuggernautBaseFluxResult(TypedDict, total=False):
    """Inference result for curated model `rundiffusion:120@100` (slug: rundiffusion-juggernaut-base-flux)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class RundiffusionJuggernautLightningFluxParams(TypedDict, total=False):
    """Inference params for curated model `rundiffusion:110@101` (slug: rundiffusion-juggernaut-lightning-flux)."""

    model: Literal['rundiffusion:110@101']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    promptWeighting: NotRequired[Literal['sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RundiffusionJuggernautLightningFluxResult(TypedDict, total=False):
    """Inference result for curated model `rundiffusion:110@101` (slug: rundiffusion-juggernaut-lightning-flux)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class MetaSam3dObjectsParams(TypedDict, total=False):
    """Inference params for curated model `meta:sam@3d` (slug: meta-sam-3d-objects)."""

    model: Literal['meta:sam@3d']
    inputs: dict[str, object]
    positivePrompt: str
    seed: NotRequired[int]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['GLB']]
    deliveryMethod: NotRequired[str]

class MetaSam3dObjectsResult(TypedDict, total=False):
    """Inference result for curated model `meta:sam@3d` (slug: meta-sam-3d-objects)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]
    seed: NotRequired[int]

class MetaMuseImageParams(TypedDict, total=False):
    """Inference params for curated model `meta:muse@image` (slug: meta-muse-image)."""

    model: Literal['meta:muse@image']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['2K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class MetaMuseImageResult(TypedDict, total=False):
    """Inference result for curated model `meta:muse@image` (slug: meta-muse-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class MetaMuseImage2Params(TypedDict, total=False):
    """Inference params for curated model `meta:muse@image-2` (slug: meta-muse-image-2)."""

    model: Literal['meta:muse@image-2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class MetaMuseImage2Result(TypedDict, total=False):
    """Inference result for curated model `meta:muse@image-2` (slug: meta-muse-image-2)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class MetaLlava16Mistral7bParams(TypedDict, total=False):
    """Inference params for curated model `runware:150@2` (slug: meta-llava-1-6-mistral-7b)."""

    model: Literal['runware:150@2']
    prompt: NotRequired[str]
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class MetaLlava16Mistral7bResult(TypedDict, total=False):
    """Inference result for curated model `runware:150@2` (slug: meta-llava-1-6-mistral-7b)."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str

class MetaMuseVideo2Params(TypedDict, total=False):
    """Inference params for curated model `meta:muse@video-2` (slug: meta-muse-video-2)."""

    model: Literal['meta:muse@video-2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class MetaMuseVideo2Result(TypedDict, total=False):
    """Inference result for curated model `meta:muse@video-2` (slug: meta-muse-video-2)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Sync3Params(TypedDict, total=False):
    """Inference params for curated model `sync:3@0` (slug: sync-3)."""

    model: Literal['sync:3@0']
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class Sync3Result(TypedDict, total=False):
    """Inference result for curated model `sync:3@0` (slug: sync-3)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class SyncLipsync2Params(TypedDict, total=False):
    """Inference params for curated model `sync:lipsync-2@1` (slug: sync-lipsync-2)."""

    model: Literal['sync:lipsync-2@1']
    inputs: dict[str, object]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class SyncLipsync2Result(TypedDict, total=False):
    """Inference result for curated model `sync:lipsync-2@1` (slug: sync-lipsync-2)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class SyncLipsync2ProParams(TypedDict, total=False):
    """Inference params for curated model `sync:lipsync-2-pro@1` (slug: sync-lipsync-2-pro)."""

    model: Literal['sync:lipsync-2-pro@1']
    inputs: dict[str, object]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class SyncLipsync2ProResult(TypedDict, total=False):
    """Inference result for curated model `sync:lipsync-2-pro@1` (slug: sync-lipsync-2-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class SyncReact1Params(TypedDict, total=False):
    """Inference params for curated model `sync:react-1@1` (slug: sync-react-1)."""

    model: Literal['sync:react-1@1']
    inputs: dict[str, object]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class SyncReact1Result(TypedDict, total=False):
    """Inference result for curated model `sync:react-1@1` (slug: sync-react-1)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class HeygenVoice10Params(TypedDict, total=False):
    """Inference params for curated model `heygen:voice@1.0` (slug: heygen-voice-1-0)."""

    model: Literal['heygen:voice@1.0']
    inputs: NotRequired[dict[str, object]]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class HeygenVoice10Result(TypedDict, total=False):
    """Inference result for curated model `heygen:voice@1.0` (slug: heygen-voice-1-0)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    outputs: NotRequired[dict[str, object]]

class HeygenAvatarIvParams(TypedDict, total=False):
    """Inference params for curated model `heygen:avatar@4` (slug: heygen-avatar-iv)."""

    model: Literal['heygen:avatar@4']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '480p', '540p', '720p', '1080p']]
    speech: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class HeygenAvatarIvResult(TypedDict, total=False):
    """Inference result for curated model `heygen:avatar@4` (slug: heygen-avatar-iv)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class HeygenVideoTranslate10Params(TypedDict, total=False):
    """Inference params for curated model `heygen:video-translate@1.0` (slug: heygen-video-translate-1-0)."""

    model: Literal['heygen:video-translate@1.0']
    inputs: dict[str, object]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class HeygenVideoTranslate10Result(TypedDict, total=False):
    """Inference result for curated model `heygen:video-translate@1.0` (slug: heygen-video-translate-1-0)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class HeygenVideo10Params(TypedDict, total=False):
    """Inference params for curated model `heygen:video@1.0` (slug: heygen-video-1-0)."""

    model: Literal['heygen:video@1.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '768p', '1080p', '2k']]
    duration: NotRequired[int | str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class HeygenVideo10Result(TypedDict, total=False):
    """Inference result for curated model `heygen:video@1.0` (slug: heygen-video-1-0)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class HeygenVideoAgentParams(TypedDict, total=False):
    """Inference params for curated model `heygen:video-agent@0` (slug: heygen-video-agent)."""

    model: Literal['heygen:video-agent@0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class HeygenVideoAgentResult(TypedDict, total=False):
    """Inference result for curated model `heygen:video-agent@0` (slug: heygen-video-agent)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class HeygenVoice10TurboFreeParams(TypedDict, total=False):
    """Inference params for curated model `heygen:voice@1.0-turbo-free` (slug: heygen-voice-1-0-turbo-free)."""

    model: Literal['heygen:voice@1.0-turbo-free']
    inputs: NotRequired[dict[str, object]]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class HeygenVoice10TurboFreeResult(TypedDict, total=False):
    """Inference result for curated model `heygen:voice@1.0-turbo-free` (slug: heygen-voice-1-0-turbo-free)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    outputs: NotRequired[dict[str, object]]

class HeygenVoice10TurboParams(TypedDict, total=False):
    """Inference params for curated model `heygen:voice@1.0-turbo` (slug: heygen-voice-1-0-turbo)."""

    model: Literal['heygen:voice@1.0-turbo']
    inputs: NotRequired[dict[str, object]]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class HeygenVoice10TurboResult(TypedDict, total=False):
    """Inference result for curated model `heygen:voice@1.0-turbo` (slug: heygen-voice-1-0-turbo)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    outputs: NotRequired[dict[str, object]]

class HeygenAvatar6Params(TypedDict, total=False):
    """Inference params for curated model `heygen:avatar@6` (slug: heygen-avatar-6)."""

    model: Literal['heygen:avatar@6']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1080p', '2k']]
    speech: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class HeygenAvatar6Result(TypedDict, total=False):
    """Inference result for curated model `heygen:avatar@6` (slug: heygen-avatar-6)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class HeygenAvatarVParams(TypedDict, total=False):
    """Inference params for curated model `heygen:avatar@5` (slug: heygen-avatar-v)."""

    model: Literal['heygen:avatar@5']
    inputs: dict[str, object]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p', '4K']]
    speech: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class HeygenAvatarVResult(TypedDict, total=False):
    """Inference result for curated model `heygen:avatar@5` (slug: heygen-avatar-v)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class HeygenAvatar6TurboParams(TypedDict, total=False):
    """Inference params for curated model `heygen:avatar@6-turbo` (slug: heygen-avatar-6-turbo)."""

    model: Literal['heygen:avatar@6-turbo']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1080p', '2k']]
    speech: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class HeygenAvatar6TurboResult(TypedDict, total=False):
    """Inference result for curated model `heygen:avatar@6-turbo` (slug: heygen-avatar-6-turbo)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Krea2MediumTurboParams(TypedDict, total=False):
    """Inference params for curated model `krea:krea@2-medium-turbo` (slug: krea-2-medium-turbo)."""

    model: Literal['krea:krea@2-medium-turbo']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: int
    height: int
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Krea2MediumTurboResult(TypedDict, total=False):
    """Inference result for curated model `krea:krea@2-medium-turbo` (slug: krea-2-medium-turbo)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Krea2MediumParams(TypedDict, total=False):
    """Inference params for curated model `krea:krea@2-medium` (slug: krea-2-medium)."""

    model: Literal['krea:krea@2-medium']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: int
    height: int
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Krea2MediumResult(TypedDict, total=False):
    """Inference result for curated model `krea:krea@2-medium` (slug: krea-2-medium)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Krea3Params(TypedDict, total=False):
    """Inference params for curated model `krea:krea@3` (slug: krea-3)."""

    model: Literal['krea:krea@3']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K', '4K']]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Krea3Result(TypedDict, total=False):
    """Inference result for curated model `krea:krea@3` (slug: krea-3)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class KreaFlux1KreaDevParams(TypedDict, total=False):
    """Inference params for curated model `runware:107@1` (slug: krea-flux-1-krea-dev)."""

    model: Literal['runware:107@1']
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    promptWeighting: NotRequired[Literal['sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    advancedFeatures: NotRequired[dict[str, object]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    pulid: NotRequired[dict[str, object]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KreaFlux1KreaDevResult(TypedDict, total=False):
    """Inference result for curated model `runware:107@1` (slug: krea-flux-1-krea-dev)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Krea2RawParams(TypedDict, total=False):
    """Inference params for curated model `krea:krea@2-raw` (slug: krea-2-raw)."""

    model: Literal['krea:krea@2-raw']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Krea2RawResult(TypedDict, total=False):
    """Inference result for curated model `krea:krea@2-raw` (slug: krea-2-raw)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Krea2LargeParams(TypedDict, total=False):
    """Inference params for curated model `krea:krea@2-large` (slug: krea-2-large)."""

    model: Literal['krea:krea@2-large']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: int
    height: int
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Krea2LargeResult(TypedDict, total=False):
    """Inference result for curated model `krea:krea@2-large` (slug: krea-2-large)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Krea2TurboParams(TypedDict, total=False):
    """Inference params for curated model `krea:krea@2-turbo` (slug: krea-2-turbo)."""

    model: Literal['krea:krea@2-turbo']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Krea2TurboResult(TypedDict, total=False):
    """Inference result for curated model `krea:krea@2-turbo` (slug: krea-2-turbo)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class GoogleVeo31LiteParams(TypedDict, total=False):
    """Inference params for curated model `google:veo@3.1-lite` (slug: google-veo-3-1-lite)."""

    model: Literal['google:veo@3.1-lite']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p']]
    duration: NotRequired[Literal[4, 6, 8]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class GoogleVeo31LiteResult(TypedDict, total=False):
    """Inference result for curated model `google:veo@3.1-lite` (slug: google-veo-3-1-lite)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class GoogleGemini35FlashParams(TypedDict, total=False):
    """Inference params for curated model `google:gemini@3.5-flash` (slug: google-gemini-3-5-flash)."""

    model: Literal['google:gemini@3.5-flash']
    outputFormat: NotRequired[Literal['TEXT', 'JSON']]
    inputs: NotRequired[dict[str, object]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    providerSettings: NotRequired[dict[str, object]]
    jsonSchema: NotRequired[dict[str, object] | str]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class GoogleGemini35FlashResult(TypedDict, total=False):
    """Inference result for curated model `google:gemini@3.5-flash` (slug: google-gemini-3-5-flash)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]
    thoughtSignature: NotRequired[str]

class GoogleGemini38FlashTtsParams(TypedDict, total=False):
    """Inference params for curated model `google:gemini@3.8-flash-tts` (slug: google-gemini-3-8-flash-tts)."""

    model: Literal['google:gemini@3.8-flash-tts']
    includeUsage: NotRequired[bool]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class GoogleGemini38FlashTtsResult(TypedDict, total=False):
    """Inference result for curated model `google:gemini@3.8-flash-tts` (slug: google-gemini-3-8-flash-tts)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    usage: NotRequired[dict[str, object]]

class GoogleNanoBanana2LiteParams(TypedDict, total=False):
    """Inference params for curated model `google:nano-banana@2-lite` (slug: google-nano-banana-2-lite)."""

    model: Literal['google:nano-banana@2-lite']
    includeUsage: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K']]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class GoogleNanoBanana2LiteResult(TypedDict, total=False):
    """Inference result for curated model `google:nano-banana@2-lite` (slug: google-nano-banana-2-lite)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]

class GoogleLyria3ClipParams(TypedDict, total=False):
    """Inference params for curated model `google:lyria@3-clip` (slug: google-lyria-3-clip)."""

    model: Literal['google:lyria@3-clip']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class GoogleLyria3ClipResult(TypedDict, total=False):
    """Inference result for curated model `google:lyria@3-clip` (slug: google-lyria-3-clip)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    outputs: NotRequired[dict[str, object]]

class GoogleNanoBanana2Params(TypedDict, total=False):
    """Inference params for curated model `google:4@3` (slug: google-nano-banana-2)."""

    model: Literal['google:4@3']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['0.5K', '1K', '2K', '4K']]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class GoogleNanoBanana2Result(TypedDict, total=False):
    """Inference result for curated model `google:4@3` (slug: google-nano-banana-2)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class GoogleVeo31Params(TypedDict, total=False):
    """Inference params for curated model `google:3@2` (slug: google-veo-3-1)."""

    model: Literal['google:3@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p', '4K']]
    duration: NotRequired[Literal[4, 6, 7, 8]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class GoogleVeo31Result(TypedDict, total=False):
    """Inference result for curated model `google:3@2` (slug: google-veo-3-1)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class GoogleGeminiOmniFlash12Params(TypedDict, total=False):
    """Inference params for curated model `google:gemini@omni-flash-1.2` (slug: google-gemini-omni-flash-1-2)."""

    model: Literal['google:gemini@omni-flash-1.2']
    includeUsage: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['360p', '720p', '1080p', '4K']]
    duration: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class GoogleGeminiOmniFlash12Result(TypedDict, total=False):
    """Inference result for curated model `google:gemini@omni-flash-1.2` (slug: google-gemini-omni-flash-1-2)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]
    outputs: NotRequired[dict[str, object]]

class GoogleGemini38FlashLiteTtsParams(TypedDict, total=False):
    """Inference params for curated model `google:gemini@3.8-flash-lite-tts` (slug: google-gemini-3-8-flash-lite-tts)."""

    model: Literal['google:gemini@3.8-flash-lite-tts']
    includeUsage: NotRequired[bool]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class GoogleGemini38FlashLiteTtsResult(TypedDict, total=False):
    """Inference result for curated model `google:gemini@3.8-flash-lite-tts` (slug: google-gemini-3-8-flash-lite-tts)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    usage: NotRequired[dict[str, object]]

class GoogleGeminiNanoBanana3Params(TypedDict, total=False):
    """Inference params for curated model `google:gemini-nano-banana@3` (slug: google-gemini-nano-banana-3)."""

    model: Literal['google:gemini-nano-banana@3']
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP', 'SVG']]
    includeUsage: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K', '4K', '8K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class GoogleGeminiNanoBanana3Result(TypedDict, total=False):
    """Inference result for curated model `google:gemini-nano-banana@3` (slug: google-gemini-nano-banana-3)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]
    outputs: NotRequired[dict[str, object]]

class GoogleNanoBananaParams(TypedDict, total=False):
    """Inference params for curated model `google:4@1` (slug: google-nano-banana)."""

    model: Literal['google:4@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class GoogleNanoBananaResult(TypedDict, total=False):
    """Inference result for curated model `google:4@1` (slug: google-nano-banana)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class GoogleVeo31FastParams(TypedDict, total=False):
    """Inference params for curated model `google:3@3` (slug: google-veo-3-1-fast)."""

    model: Literal['google:3@3']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p', '4K']]
    duration: NotRequired[Literal[4, 6, 7, 8]]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class GoogleVeo31FastResult(TypedDict, total=False):
    """Inference result for curated model `google:3@3` (slug: google-veo-3-1-fast)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class GoogleLyria4Params(TypedDict, total=False):
    """Inference params for curated model `google:lyria@4` (slug: google-lyria-4)."""

    model: Literal['google:lyria@4']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    seed: NotRequired[int]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class GoogleLyria4Result(TypedDict, total=False):
    """Inference result for curated model `google:lyria@4` (slug: google-lyria-4)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    seed: NotRequired[int]
    outputs: NotRequired[dict[str, object]]

class GoogleGemini31FlashLiteParams(TypedDict, total=False):
    """Inference params for curated model `google:gemini@3.1-flash-lite` (slug: google-gemini-3-1-flash-lite)."""

    model: Literal['google:gemini@3.1-flash-lite']
    outputFormat: NotRequired[Literal['TEXT', 'JSON']]
    inputs: NotRequired[dict[str, object]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    jsonSchema: NotRequired[dict[str, object] | str]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class GoogleGemini31FlashLiteResult(TypedDict, total=False):
    """Inference result for curated model `google:gemini@3.1-flash-lite` (slug: google-gemini-3-1-flash-lite)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class GoogleGemini31ProParams(TypedDict, total=False):
    """Inference params for curated model `google:gemini@3.1-pro` (slug: google-gemini-3-1-pro)."""

    model: Literal['google:gemini@3.1-pro']
    inputs: NotRequired[dict[str, object]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class GoogleGemini31ProResult(TypedDict, total=False):
    """Inference result for curated model `google:gemini@3.1-pro` (slug: google-gemini-3-1-pro)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class GoogleLyria3ProParams(TypedDict, total=False):
    """Inference params for curated model `google:lyria@3-pro` (slug: google-lyria-3-pro)."""

    model: Literal['google:lyria@3-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class GoogleLyria3ProResult(TypedDict, total=False):
    """Inference result for curated model `google:lyria@3-pro` (slug: google-lyria-3-pro)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    outputs: NotRequired[dict[str, object]]

class GoogleGemini3FlashParams(TypedDict, total=False):
    """Inference params for curated model `google:gemini@3-flash` (slug: google-gemini-3-flash)."""

    model: Literal['google:gemini@3-flash']
    inputs: NotRequired[dict[str, object]]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class GoogleGemini3FlashResult(TypedDict, total=False):
    """Inference result for curated model `google:gemini@3-flash` (slug: google-gemini-3-flash)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class GoogleNanoBananaProParams(TypedDict, total=False):
    """Inference params for curated model `google:4@2` (slug: google-nano-banana-pro)."""

    model: Literal['google:4@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K', '4K']]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class GoogleNanoBananaProResult(TypedDict, total=False):
    """Inference result for curated model `google:4@2` (slug: google-nano-banana-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class GoogleNanoBanana21Params(TypedDict, total=False):
    """Inference params for curated model `google:nano-banana@2.1` (slug: google-nano-banana-2-1)."""

    model: Literal['google:nano-banana@2.1']
    includeUsage: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K', '4K']]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class GoogleNanoBanana21Result(TypedDict, total=False):
    """Inference result for curated model `google:nano-banana@2.1` (slug: google-nano-banana-2-1)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]

class GoogleGeminiTranscribe1Params(TypedDict, total=False):
    """Inference params for curated model `google:gemini-transcribe@1` (slug: google-gemini-transcribe-1)."""

    model: Literal['google:gemini-transcribe@1']
    settings: NotRequired[dict[str, object]]
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class GoogleGeminiTranscribe1Result(TypedDict, total=False):
    """Inference result for curated model `google:gemini-transcribe@1` (slug: google-gemini-transcribe-1)."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    structuredData: NotRequired[dict[str, object]]

class AnthropicClaudeHaiku45Params(TypedDict, total=False):
    """Inference params for curated model `anthropic:claude@haiku-4.5` (slug: anthropic-claude-haiku-4-5)."""

    model: Literal['anthropic:claude@haiku-4.5']
    inputs: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class AnthropicClaudeHaiku45Result(TypedDict, total=False):
    """Inference result for curated model `anthropic:claude@haiku-4.5` (slug: anthropic-claude-haiku-4-5)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class AnthropicClaudeOpus48Params(TypedDict, total=False):
    """Inference params for curated model `anthropic:claude@opus-4.8` (slug: anthropic-claude-opus-4-8)."""

    model: Literal['anthropic:claude@opus-4.8']
    inputs: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class AnthropicClaudeOpus48Result(TypedDict, total=False):
    """Inference result for curated model `anthropic:claude@opus-4.8` (slug: anthropic-claude-opus-4-8)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class AnthropicClaudeOpus47Params(TypedDict, total=False):
    """Inference params for curated model `anthropic:claude@opus-4.7` (slug: anthropic-claude-opus-4-7)."""

    model: Literal['anthropic:claude@opus-4.7']
    inputs: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class AnthropicClaudeOpus47Result(TypedDict, total=False):
    """Inference result for curated model `anthropic:claude@opus-4.7` (slug: anthropic-claude-opus-4-7)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class AnthropicClaudeFable5Params(TypedDict, total=False):
    """Inference params for curated model `anthropic:claude@fable-5` (slug: anthropic-claude-fable-5)."""

    model: Literal['anthropic:claude@fable-5']
    outputFormat: NotRequired[Literal['TEXT', 'JSON']]
    inputs: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    jsonSchema: NotRequired[dict[str, object] | str]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class AnthropicClaudeFable5Result(TypedDict, total=False):
    """Inference result for curated model `anthropic:claude@fable-5` (slug: anthropic-claude-fable-5)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]
    reasoningContent: NotRequired[str]

class AnthropicClaudeSonnet46Params(TypedDict, total=False):
    """Inference params for curated model `anthropic:claude@sonnet-4.6` (slug: anthropic-claude-sonnet-4-6)."""

    model: Literal['anthropic:claude@sonnet-4.6']
    inputs: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class AnthropicClaudeSonnet46Result(TypedDict, total=False):
    """Inference result for curated model `anthropic:claude@sonnet-4.6` (slug: anthropic-claude-sonnet-4-6)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class BytedanceSeedream50ProParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedream@5.0-pro` (slug: bytedance-seedream-5-0-pro)."""

    model: Literal['bytedance:seedream@5.0-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BytedanceSeedream50ProResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedream@5.0-pro` (slug: bytedance-seedream-5-0-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class BytedanceSeedance25FlashParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedance@2.5-flash` (slug: bytedance-seedance-2-5-flash)."""

    model: Literal['bytedance:seedance@2.5-flash']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p']]
    duration: NotRequired[int | str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceSeedance25FlashResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedance@2.5-flash` (slug: bytedance-seedance-2-5-flash)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BytedanceSeedance26FlashParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedance@2.6-flash` (slug: bytedance-seedance-2-6-flash)."""

    model: Literal['bytedance:seedance@2.6-flash']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p']]
    duration: NotRequired[int | str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceSeedance26FlashResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedance@2.6-flash` (slug: bytedance-seedance-2-6-flash)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BytedanceVideoEnhancementProParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:video-enhancement@pro` (slug: bytedance-video-enhancement-pro)."""

    model: Literal['bytedance:video-enhancement@pro']
    resolution: NotRequired[Literal['240p', '360p', '480p', '540p', '720p', '1080p', '2k', '4k']]
    fps: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BytedanceVideoEnhancementProResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:video-enhancement@pro` (slug: bytedance-video-enhancement-pro)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class BytedanceVideoUpscalerParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:50@1` (slug: bytedance-video-upscaler)."""

    model: Literal['bytedance:50@1']
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BytedanceVideoUpscalerResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:50@1` (slug: bytedance-video-upscaler)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class BytedanceSeedance20MiniParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedance@2.0-mini` (slug: bytedance-seedance-2-0-mini)."""

    model: Literal['bytedance:seedance@2.0-mini']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p']]
    duration: NotRequired[int | str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceSeedance20MiniResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedance@2.0-mini` (slug: bytedance-seedance-2-0-mini)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BytedanceSeed3d30Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:seed3d@3.0` (slug: bytedance-seed3d-3-0)."""

    model: Literal['bytedance:seed3d@3.0']
    outputFormat: NotRequired[Literal['GLB', 'FBX', 'OBJ', 'USDZ', 'USD', '3MF', 'STL']]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    deliveryMethod: NotRequired[str]

class BytedanceSeed3d30Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:seed3d@3.0` (slug: bytedance-seed3d-3-0)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]

class BytedanceSeedAudio15Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:seed-audio@1.5` (slug: bytedance-seed-audio-1-5)."""

    model: Literal['bytedance:seed-audio@1.5']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    speech: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class BytedanceSeedAudio15Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:seed-audio@1.5` (slug: bytedance-seed-audio-1-5)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    outputs: NotRequired[dict[str, object]]

class BytedanceSeedance20Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedance@2.0` (slug: bytedance-seedance-2-0)."""

    model: Literal['bytedance:seedance@2.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p', '4k']]
    duration: NotRequired[int | str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceSeedance20Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedance@2.0` (slug: bytedance-seedance-2-0)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BytedanceSeedream40Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:5@0` (slug: bytedance-seedream-4-0)."""

    model: Literal['bytedance:5@0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BytedanceSeedream40Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:5@0` (slug: bytedance-seedream-4-0)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BytedanceSeedance10ProFastParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:2@2` (slug: bytedance-seedance-1-0-pro-fast)."""

    model: Literal['bytedance:2@2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p']]
    duration: NotRequired[float]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceSeedance10ProFastResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:2@2` (slug: bytedance-seedance-1-0-pro-fast)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BytedanceSeedAudio10Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:seed-audio@1.0` (slug: bytedance-seed-audio-1-0)."""

    model: Literal['bytedance:seed-audio@1.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    speech: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class BytedanceSeedAudio10Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:seed-audio@1.0` (slug: bytedance-seed-audio-1-0)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class BytedanceVideoEnhancementStandardParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:video-enhancement@standard` (slug: bytedance-video-enhancement-standard)."""

    model: Literal['bytedance:video-enhancement@standard']
    resolution: NotRequired[Literal['240p', '360p', '480p', '540p', '720p', '1080p', '2k', '4k']]
    fps: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BytedanceVideoEnhancementStandardResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:video-enhancement@standard` (slug: bytedance-video-enhancement-standard)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class BytedanceSeedance26Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedance@2.6` (slug: bytedance-seedance-2-6)."""

    model: Literal['bytedance:seedance@2.6']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p', '4k']]
    duration: NotRequired[int | str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceSeedance26Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedance@2.6` (slug: bytedance-seedance-2-6)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BytedanceSeedream45Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedream@4.5` (slug: bytedance-seedream-4-5)."""

    model: Literal['bytedance:seedream@4.5']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['2K', '4K']]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BytedanceSeedream45Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedream@4.5` (slug: bytedance-seedream-4-5)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BytedanceSeedream55Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedream@5.5` (slug: bytedance-seedream-5-5)."""

    model: Literal['bytedance:seedream@5.5']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '1.5K', '2K', '3K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BytedanceSeedream55Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedream@5.5` (slug: bytedance-seedream-5-5)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class BytedanceSeedream50FlashParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedream@5.0-flash` (slug: bytedance-seedream-5-0-flash)."""

    model: Literal['bytedance:seedream@5.0-flash']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '1.5K', '2K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BytedanceSeedream50FlashResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedream@5.0-flash` (slug: bytedance-seedream-5-0-flash)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class BytedanceSeedance25Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedance@2.5` (slug: bytedance-seedance-2-5)."""

    model: Literal['bytedance:seedance@2.5']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p', '1080p', '4k']]
    duration: NotRequired[int | str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceSeedance25Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedance@2.5` (slug: bytedance-seedance-2-5)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class BytedanceOmnihuman1Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:5@1` (slug: bytedance-omnihuman-1)."""

    model: Literal['bytedance:5@1']
    inputs: dict[str, object]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceOmnihuman1Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:5@1` (slug: bytedance-omnihuman-1)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BytedanceSeedream50LiteParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedream@5.0-lite` (slug: bytedance-seedream-5-0-lite)."""

    model: Literal['bytedance:seedream@5.0-lite']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BytedanceSeedream50LiteResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedream@5.0-lite` (slug: bytedance-seedream-5-0-lite)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BytedanceSeedance10ProParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:2@1` (slug: bytedance-seedance-1-0-pro)."""

    model: Literal['bytedance:2@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '1080p']]
    duration: NotRequired[float]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceSeedance10ProResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:2@1` (slug: bytedance-seedance-1-0-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BytedanceOmnihuman15Params(TypedDict, total=False):
    """Inference params for curated model `bytedance:5@2` (slug: bytedance-omnihuman-1-5)."""

    model: Literal['bytedance:5@2']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceOmnihuman15Result(TypedDict, total=False):
    """Inference result for curated model `bytedance:5@2` (slug: bytedance-omnihuman-1-5)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BytedanceSeedance20FastParams(TypedDict, total=False):
    """Inference params for curated model `bytedance:seedance@2.0-fast` (slug: bytedance-seedance-2-0-fast)."""

    model: Literal['bytedance:seedance@2.0-fast']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '720p']]
    duration: NotRequired[int | str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BytedanceSeedance20FastResult(TypedDict, total=False):
    """Inference result for curated model `bytedance:seedance@2.0-fast` (slug: bytedance-seedance-2-0-fast)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RecraftV41FlashParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4.1@flash` (slug: recraft-v4-1-flash)."""

    model: Literal['recraft:v4.1@flash']
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RecraftV41FlashResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4.1@flash` (slug: recraft-v4-1-flash)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RecraftV4ProParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4-pro@0` (slug: recraft-v4-pro)."""

    model: Literal['recraft:v4-pro@0']
    positivePrompt: str
    width: int
    height: int
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RecraftV4ProResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4-pro@0` (slug: recraft-v4-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RecraftVectorizeParams(TypedDict, total=False):
    """Inference params for curated model `recraft:1@1` (slug: recraft-vectorize)."""

    model: Literal['recraft:1@1']
    inputs: dict[str, object]
    taskType: Literal['vectorize']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    contentMarking: NotRequired[str]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['SVG']]
    deliveryMethod: NotRequired[str]

class RecraftVectorizeResult(TypedDict, total=False):
    """Inference result for curated model `recraft:1@1` (slug: recraft-vectorize)."""

    taskType: Literal['vectorize']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]

class RecraftV4StylesProParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4@styles-pro` (slug: recraft-v4-styles-pro)."""

    model: Literal['recraft:v4@styles-pro']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RecraftV4StylesProResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4@styles-pro` (slug: recraft-v4-styles-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class RecraftV41ProParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4.1-pro@0` (slug: recraft-v4-1-pro)."""

    model: Literal['recraft:v4.1-pro@0']
    positivePrompt: str
    width: int
    height: int
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RecraftV41ProResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4.1-pro@0` (slug: recraft-v4-1-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RecraftV4VectorParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4@vector` (slug: recraft-v4-vector)."""

    model: Literal['recraft:v4@vector']
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['vectorize']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    contentMarking: NotRequired[str]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['SVG']]
    deliveryMethod: NotRequired[str]

class RecraftV4VectorResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4@vector` (slug: recraft-v4-vector)."""

    taskType: Literal['vectorize']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]

class RecraftV41Params(TypedDict, total=False):
    """Inference params for curated model `recraft:v4.1@0` (slug: recraft-v4-1)."""

    model: Literal['recraft:v4.1@0']
    positivePrompt: str
    width: int
    height: int
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RecraftV41Result(TypedDict, total=False):
    """Inference result for curated model `recraft:v4.1@0` (slug: recraft-v4-1)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RecraftV4StylesProVectorParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4@styles-pro-vector` (slug: recraft-v4-styles-pro-vector)."""

    model: Literal['recraft:v4@styles-pro-vector']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['vectorize']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    contentMarking: NotRequired[str]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['SVG']]
    deliveryMethod: NotRequired[str]

class RecraftV4StylesProVectorResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4@styles-pro-vector` (slug: recraft-v4-styles-pro-vector)."""

    taskType: Literal['vectorize']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    outputs: NotRequired[dict[str, object]]

class RecraftV4Params(TypedDict, total=False):
    """Inference params for curated model `recraft:v4@0` (slug: recraft-v4)."""

    model: Literal['recraft:v4@0']
    positivePrompt: str
    width: int
    height: int
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RecraftV4Result(TypedDict, total=False):
    """Inference result for curated model `recraft:v4@0` (slug: recraft-v4)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RecraftV4StylesVectorParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4@styles-vector` (slug: recraft-v4-styles-vector)."""

    model: Literal['recraft:v4@styles-vector']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['vectorize']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    contentMarking: NotRequired[str]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['SVG']]
    deliveryMethod: NotRequired[str]

class RecraftV4StylesVectorResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4@styles-vector` (slug: recraft-v4-styles-vector)."""

    taskType: Literal['vectorize']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    outputs: NotRequired[dict[str, object]]

class RecraftRemoveBackgroundParams(TypedDict, total=False):
    """Inference params for curated model `recraft:remove-background@0` (slug: recraft-remove-background)."""

    model: Literal['recraft:remove-background@0']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class RecraftRemoveBackgroundResult(TypedDict, total=False):
    """Inference result for curated model `recraft:remove-background@0` (slug: recraft-remove-background)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class RecraftV41UtilityParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4.1-utility@0` (slug: recraft-v4-1-utility)."""

    model: Literal['recraft:v4.1-utility@0']
    positivePrompt: str
    width: int
    height: int
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RecraftV41UtilityResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4.1-utility@0` (slug: recraft-v4-1-utility)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RecraftV41UtilityProParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4.1-utility-pro@0` (slug: recraft-v4-1-utility-pro)."""

    model: Literal['recraft:v4.1-utility-pro@0']
    positivePrompt: str
    width: int
    height: int
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RecraftV41UtilityProResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4.1-utility-pro@0` (slug: recraft-v4-1-utility-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class RecraftV4StylesParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4@styles` (slug: recraft-v4-styles)."""

    model: Literal['recraft:v4@styles']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RecraftV4StylesResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4@styles` (slug: recraft-v4-styles)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class RecraftV4ProVectorParams(TypedDict, total=False):
    """Inference params for curated model `recraft:v4-pro@vector` (slug: recraft-v4-pro-vector)."""

    model: Literal['recraft:v4-pro@vector']
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['vectorize']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    contentMarking: NotRequired[str]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['SVG']]
    deliveryMethod: NotRequired[str]

class RecraftV4ProVectorResult(TypedDict, total=False):
    """Inference result for curated model `recraft:v4-pro@vector` (slug: recraft-v4-pro-vector)."""

    taskType: Literal['vectorize']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]

class MinimaxHailuo23Params(TypedDict, total=False):
    """Inference params for curated model `minimax:4@1` (slug: minimax-hailuo-2-3)."""

    model: Literal['minimax:4@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    fps: NotRequired[Literal[25]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class MinimaxHailuo23Result(TypedDict, total=False):
    """Inference result for curated model `minimax:4@1` (slug: minimax-hailuo-2-3)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class MinimaxH3Params(TypedDict, total=False):
    """Inference params for curated model `minimax:h3@0` (slug: minimax-h3)."""

    model: Literal['minimax:h3@0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['768p', '1440p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class MinimaxH3Result(TypedDict, total=False):
    """Inference result for curated model `minimax:h3@0` (slug: minimax-h3)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class MinimaxH3ImageParams(TypedDict, total=False):
    """Inference params for curated model `minimax:h3@image` (slug: minimax-h3-image)."""

    model: Literal['minimax:h3@image']
    includeUsage: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K', '4K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class MinimaxH3ImageResult(TypedDict, total=False):
    """Inference result for curated model `minimax:h3@image` (slug: minimax-h3-image)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]

class MinimaxH3MaxTurboParams(TypedDict, total=False):
    """Inference params for curated model `minimax:h3@max-turbo` (slug: minimax-h3-max-turbo)."""

    model: Literal['minimax:h3@max-turbo']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '768p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class MinimaxH3MaxTurboResult(TypedDict, total=False):
    """Inference result for curated model `minimax:h3@max-turbo` (slug: minimax-h3-max-turbo)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class MinimaxH3ImageHighspeedParams(TypedDict, total=False):
    """Inference params for curated model `minimax:h3@image-highspeed` (slug: minimax-h3-image-highspeed)."""

    model: Literal['minimax:h3@image-highspeed']
    includeUsage: NotRequired[bool]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K', '4K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class MinimaxH3ImageHighspeedResult(TypedDict, total=False):
    """Inference result for curated model `minimax:h3@image-highspeed` (slug: minimax-h3-image-highspeed)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]

class Minimax01DirectorParams(TypedDict, total=False):
    """Inference params for curated model `minimax:2@1` (slug: minimax-01-director)."""

    model: Literal['minimax:2@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[Literal[6]]
    fps: NotRequired[Literal[25]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class Minimax01DirectorResult(TypedDict, total=False):
    """Inference result for curated model `minimax:2@1` (slug: minimax-01-director)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class MinimaxSpeech28Params(TypedDict, total=False):
    """Inference params for curated model `minimax:speech@2.8` (slug: minimax-speech-2-8)."""

    model: Literal['minimax:speech@2.8']
    audioSettings: NotRequired[dict[str, object]]
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]

class MinimaxSpeech28Result(TypedDict, total=False):
    """Inference result for curated model `minimax:speech@2.8` (slug: minimax-speech-2-8)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class MinimaxH3HighspeedParams(TypedDict, total=False):
    """Inference params for curated model `minimax:h3@highspeed` (slug: minimax-h3-highspeed)."""

    model: Literal['minimax:h3@highspeed']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '768p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class MinimaxH3HighspeedResult(TypedDict, total=False):
    """Inference result for curated model `minimax:h3@highspeed` (slug: minimax-h3-highspeed)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class MinimaxHailuo02Params(TypedDict, total=False):
    """Inference params for curated model `minimax:3@1` (slug: minimax-hailuo-02)."""

    model: Literal['minimax:3@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    fps: NotRequired[Literal[25]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class MinimaxHailuo02Result(TypedDict, total=False):
    """Inference result for curated model `minimax:3@1` (slug: minimax-hailuo-02)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Minimax01Params(TypedDict, total=False):
    """Inference params for curated model `minimax:1@1` (slug: minimax-01)."""

    model: Literal['minimax:1@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[Literal[6]]
    fps: NotRequired[Literal[25]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class Minimax01Result(TypedDict, total=False):
    """Inference result for curated model `minimax:1@1` (slug: minimax-01)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class MinimaxH3MaxParams(TypedDict, total=False):
    """Inference params for curated model `minimax:h3@max` (slug: minimax-h3-max)."""

    model: Literal['minimax:h3@max']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '768p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class MinimaxH3MaxResult(TypedDict, total=False):
    """Inference result for curated model `minimax:h3@max` (slug: minimax-h3-max)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class MinimaxMusicCoverParams(TypedDict, total=False):
    """Inference params for curated model `minimax:music@cover` (slug: minimax-music-cover)."""

    model: Literal['minimax:music@cover']
    inputs: dict[str, object]
    positivePrompt: str
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class MinimaxMusicCoverResult(TypedDict, total=False):
    """Inference result for curated model `minimax:music@cover` (slug: minimax-music-cover)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    seed: NotRequired[int]

class MinimaxH3FastParams(TypedDict, total=False):
    """Inference params for curated model `minimax:h3@fast` (slug: minimax-h3-fast)."""

    model: Literal['minimax:h3@fast']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '768p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class MinimaxH3FastResult(TypedDict, total=False):
    """Inference result for curated model `minimax:h3@fast` (slug: minimax-h3-fast)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class MinimaxH3LiteParams(TypedDict, total=False):
    """Inference params for curated model `minimax:h3@lite` (slug: minimax-h3-lite)."""

    model: Literal['minimax:h3@lite']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['480p', '768p']]
    duration: NotRequired[int]
    seed: NotRequired[int]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class MinimaxH3LiteResult(TypedDict, total=False):
    """Inference result for curated model `minimax:h3@lite` (slug: minimax-h3-lite)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class MinimaxM3Params(TypedDict, total=False):
    """Inference params for curated model `minimax:m3@0` (slug: minimax-m3)."""

    model: Literal['minimax:m3@0']
    inputs: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    toolChoice: NotRequired[dict[str, object]]
    tools: NotRequired[list[dict[str, object]]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    includeUsage: NotRequired[bool]

class MinimaxM3Result(TypedDict, total=False):
    """Inference result for curated model `minimax:m3@0` (slug: minimax-m3)."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]
    reasoningContent: NotRequired[str]

class MinimaxHailuo23FastParams(TypedDict, total=False):
    """Inference params for curated model `minimax:4@2` (slug: minimax-hailuo-2-3-fast)."""

    model: Literal['minimax:4@2']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    fps: NotRequired[Literal[25]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class MinimaxHailuo23FastResult(TypedDict, total=False):
    """Inference result for curated model `minimax:4@2` (slug: minimax-hailuo-2-3-fast)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Minimax01LiveParams(TypedDict, total=False):
    """Inference params for curated model `minimax:2@3` (slug: minimax-01-live)."""

    model: Literal['minimax:2@3']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[Literal[6]]
    fps: NotRequired[Literal[25]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class Minimax01LiveResult(TypedDict, total=False):
    """Inference result for curated model `minimax:2@3` (slug: minimax-01-live)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class MinimaxMusic26Params(TypedDict, total=False):
    """Inference params for curated model `minimax:music@2.6` (slug: minimax-music-2-6)."""

    model: Literal['minimax:music@2.6']
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class MinimaxMusic26Result(TypedDict, total=False):
    """Inference result for curated model `minimax:music@2.6` (slug: minimax-music-2-6)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    seed: NotRequired[int]

class MinimaxSpeech02Params(TypedDict, total=False):
    """Inference params for curated model `minimax:speech@02` (slug: minimax-speech-02)."""

    model: Literal['minimax:speech@02']
    speech: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class MinimaxSpeech02Result(TypedDict, total=False):
    """Inference result for curated model `minimax:speech@02` (slug: minimax-speech-02)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]

class BriaRmbgV20Params(TypedDict, total=False):
    """Inference params for curated model `bria:2@1` (slug: bria-rmbg-v2-0)."""

    model: Literal['bria:2@1']
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BriaRmbgV20Result(TypedDict, total=False):
    """Inference result for curated model `bria:2@1` (slug: bria-rmbg-v2-0)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class BriaFibo20EditParams(TypedDict, total=False):
    """Inference params for curated model `bria:21@1` (slug: bria-fibo-2-0-edit)."""

    model: Literal['bria:21@1']
    inputs: dict[str, object]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BriaFibo20EditResult(TypedDict, total=False):
    """Inference result for curated model `bria:21@1` (slug: bria-fibo-2-0-edit)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BriaVideoBackgroundRemovalParams(TypedDict, total=False):
    """Inference params for curated model `bria:51@1` (slug: bria-video-background-removal)."""

    model: Literal['bria:51@1']
    settings: NotRequired[dict[str, object]]
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BriaVideoBackgroundRemovalResult(TypedDict, total=False):
    """Inference result for curated model `bria:51@1` (slug: bria-video-background-removal)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class BriaFiboLiteParams(TypedDict, total=False):
    """Inference params for curated model `bria:20@3` (slug: bria-fibo-lite)."""

    model: Literal['bria:20@3']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    CFGScale: NotRequired[Literal[3, 4, 5]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BriaFiboLiteResult(TypedDict, total=False):
    """Inference result for curated model `bria:20@3` (slug: bria-fibo-lite)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BriaVideoIncreaseResolutionParams(TypedDict, total=False):
    """Inference params for curated model `bria:50@1` (slug: bria-video-increase-resolution)."""

    model: Literal['bria:50@1']
    upscaleFactor: NotRequired[Literal[2, 4]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BriaVideoIncreaseResolutionResult(TypedDict, total=False):
    """Inference result for curated model `bria:50@1` (slug: bria-video-increase-resolution)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class BriaFiboEditToolsParams(TypedDict, total=False):
    """Inference params for curated model `bria:21@2` (slug: bria-fibo-edit-tools)."""

    model: Literal['bria:21@2']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    outpaint: NotRequired[dict[str, object]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BriaFiboEditToolsResult(TypedDict, total=False):
    """Inference result for curated model `bria:21@2` (slug: bria-fibo-edit-tools)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class BriaImageIncreaseResolutionParams(TypedDict, total=False):
    """Inference params for curated model `bria:52@1` (slug: bria-image-increase-resolution)."""

    model: Literal['bria:52@1']
    upscaleFactor: NotRequired[Literal[2, 4]]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BriaImageIncreaseResolutionResult(TypedDict, total=False):
    """Inference result for curated model `bria:52@1` (slug: bria-image-increase-resolution)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class BriaImageReplaceBackgroundParams(TypedDict, total=False):
    """Inference params for curated model `bria:11@1` (slug: bria-image-replace-background)."""

    model: Literal['bria:11@1']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BriaImageReplaceBackgroundResult(TypedDict, total=False):
    """Inference result for curated model `bria:11@1` (slug: bria-image-replace-background)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BriaVideoEraserParams(TypedDict, total=False):
    """Inference params for curated model `bria:60@1` (slug: bria-video-eraser)."""

    model: Literal['bria:60@1']
    inputs: dict[str, object]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class BriaVideoEraserResult(TypedDict, total=False):
    """Inference result for curated model `bria:60@1` (slug: bria-video-eraser)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Bria32Params(TypedDict, total=False):
    """Inference params for curated model `bria:10@1` (slug: bria-3-2)."""

    model: Literal['bria:10@1']
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Bria32Result(TypedDict, total=False):
    """Inference result for curated model `bria:10@1` (slug: bria-3-2)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BriaFibo20Params(TypedDict, total=False):
    """Inference params for curated model `bria:20@1` (slug: bria-fibo-2-0)."""

    model: Literal['bria:20@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: int
    height: int
    seed: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class BriaFibo20Result(TypedDict, total=False):
    """Inference result for curated model `bria:20@1` (slug: bria-fibo-2-0)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class BriaRmbg30Params(TypedDict, total=False):
    """Inference params for curated model `bria:rmbg@3.0` (slug: bria-rmbg-3-0)."""

    model: Literal['bria:rmbg@3.0']
    settings: NotRequired[dict[str, object]]
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BriaRmbg30Result(TypedDict, total=False):
    """Inference result for curated model `bria:rmbg@3.0` (slug: bria-rmbg-3-0)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class KlingaiVideo30Omni4kParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@o3-4k` (slug: klingai-video-3-0-omni-4k)."""

    model: Literal['klingai:kling-video@o3-4k']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['4k']]
    duration: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo30Omni4kResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@o3-4k` (slug: klingai-video-3-0-omni-4k)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiAvatar20StandardParams(TypedDict, total=False):
    """Inference params for curated model `klingai:avatar@2.0-standard` (slug: klingai-avatar-2-0-standard)."""

    model: Literal['klingai:avatar@2.0-standard']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiAvatar20StandardResult(TypedDict, total=False):
    """Inference result for curated model `klingai:avatar@2.0-standard` (slug: klingai-avatar-2-0-standard)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo30TurboParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@3.0-turbo` (slug: klingai-video-3-0-turbo)."""

    model: Literal['klingai:kling-video@3.0-turbo']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p']]
    duration: NotRequired[int]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo30TurboResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@3.0-turbo` (slug: klingai-video-3-0-turbo)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiLipSyncParams(TypedDict, total=False):
    """Inference params for curated model `klingai:7@1` (slug: klingai-lip-sync)."""

    model: Literal['klingai:7@1']
    inputs: dict[str, object]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiLipSyncResult(TypedDict, total=False):
    """Inference result for curated model `klingai:7@1` (slug: klingai-lip-sync)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiImage30Params(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-image@3` (slug: klingai-image-3-0)."""

    model: Literal['klingai:kling-image@3']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K']]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class KlingaiImage30Result(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-image@3` (slug: klingai-image-3-0)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideoO1ProParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling@o1` (slug: klingai-video-o1-pro)."""

    model: Literal['klingai:kling@o1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideoO1ProResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling@o1` (slug: klingai-video-o1-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo26StandardParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@2.6-standard` (slug: klingai-video-2-6-standard)."""

    model: Literal['klingai:kling-video@2.6-standard']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo26StandardResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@2.6-standard` (slug: klingai-video-2-6-standard)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo40FlashParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@4.0-flash` (slug: klingai-video-4-0-flash)."""

    model: Literal['klingai:kling-video@4.0-flash']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo40FlashResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@4.0-flash` (slug: klingai-video-4-0-flash)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo304kParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@3-4k` (slug: klingai-video-3-0-4k)."""

    model: Literal['klingai:kling-video@3-4k']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo304kResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@3-4k` (slug: klingai-video-3-0-4k)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideoO1StandardParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling@o1-standard` (slug: klingai-video-o1-standard)."""

    model: Literal['klingai:kling@o1-standard']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideoO1StandardResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling@o1-standard` (slug: klingai-video-o1-standard)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo30OmniStandardParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@o3-standard` (slug: klingai-video-3-0-omni-standard)."""

    model: Literal['klingai:kling-video@o3-standard']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p']]
    duration: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo30OmniStandardResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@o3-standard` (slug: klingai-video-3-0-omni-standard)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Klingai25TurboProParams(TypedDict, total=False):
    """Inference params for curated model `klingai:6@1` (slug: klingai-2-5-turbo-pro)."""

    model: Literal['klingai:6@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[Literal[5, 10]]
    CFGScale: NotRequired[float]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class Klingai25TurboProResult(TypedDict, total=False):
    """Inference result for curated model `klingai:6@1` (slug: klingai-2-5-turbo-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo30StandardParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@3-standard` (slug: klingai-video-3-0-standard)."""

    model: Literal['klingai:kling-video@3-standard']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo30StandardResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@3-standard` (slug: klingai-video-3-0-standard)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo30OmniProParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@o3-pro` (slug: klingai-video-3-0-omni-pro)."""

    model: Literal['klingai:kling-video@o3-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1080p']]
    duration: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo30OmniProResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@o3-pro` (slug: klingai-video-3-0-omni-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo30ProParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@3-pro` (slug: klingai-video-3-0-pro)."""

    model: Literal['klingai:kling-video@3-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[int]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo30ProResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@3-pro` (slug: klingai-video-3-0-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo40Params(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@4.0` (slug: klingai-video-4-0)."""

    model: Literal['klingai:kling-video@4.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['720p', '1080p', '4k']]
    duration: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo40Result(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@4.0` (slug: klingai-video-4-0)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class Klingai25TurboStandardParams(TypedDict, total=False):
    """Inference params for curated model `klingai:6@0` (slug: klingai-2-5-turbo-standard)."""

    model: Literal['klingai:6@0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    duration: NotRequired[Literal[5, 10]]
    CFGScale: NotRequired[float]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class Klingai25TurboStandardResult(TypedDict, total=False):
    """Inference result for curated model `klingai:6@0` (slug: klingai-2-5-turbo-standard)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiImageO1Params(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-image@o1` (slug: klingai-image-o1)."""

    model: Literal['klingai:kling-image@o1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K']]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class KlingaiImageO1Result(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-image@o1` (slug: klingai-image-o1)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiAvatar20ProParams(TypedDict, total=False):
    """Inference params for curated model `klingai:avatar@2.0-pro` (slug: klingai-avatar-2-0-pro)."""

    model: Literal['klingai:avatar@2.0-pro']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiAvatar20ProResult(TypedDict, total=False):
    """Inference result for curated model `klingai:avatar@2.0-pro` (slug: klingai-avatar-2-0-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo26ProParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@2.6-pro` (slug: klingai-video-2-6-pro)."""

    model: Literal['klingai:kling-video@2.6-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    duration: NotRequired[Literal[5, 10]]
    CFGScale: NotRequired[float]
    providerSettings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo26ProResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@2.6-pro` (slug: klingai-video-2-6-pro)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiVideo45PreviewParams(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-video@4.5-preview` (slug: klingai-video-4-5-preview)."""

    model: Literal['klingai:kling-video@4.5-preview']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[str]
    duration: NotRequired[int | str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class KlingaiVideo45PreviewResult(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-video@4.5-preview` (slug: klingai-video-4-5-preview)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class KlingaiImage40Params(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-image@4.0` (slug: klingai-image-4-0)."""

    model: Literal['klingai:kling-image@4.0']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K', '4K', '8K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class KlingaiImage40Result(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-image@4.0` (slug: klingai-image-4-0)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class KlingaiImageO3Params(TypedDict, total=False):
    """Inference params for curated model `klingai:kling-image@o3` (slug: klingai-image-o3)."""

    model: Literal['klingai:kling-image@o3']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: int
    height: int
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class KlingaiImageO3Result(TypedDict, total=False):
    """Inference result for curated model `klingai:kling-image@o3` (slug: klingai-image-o3)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class SourcefulRiverflow25ProParams(TypedDict, total=False):
    """Inference params for curated model `sourceful:riverflow-2.5@pro` (slug: sourceful-riverflow-2-5-pro)."""

    model: Literal['sourceful:riverflow-2.5@pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K', '4K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class SourcefulRiverflow25ProResult(TypedDict, total=False):
    """Inference result for curated model `sourceful:riverflow-2.5@pro` (slug: sourceful-riverflow-2-5-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class SourcefulRiverflow20FastParams(TypedDict, total=False):
    """Inference params for curated model `sourceful:riverflow-2.0@fast` (slug: sourceful-riverflow-2-0-fast)."""

    model: Literal['sourceful:riverflow-2.0@fast']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K']]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class SourcefulRiverflow20FastResult(TypedDict, total=False):
    """Inference result for curated model `sourceful:riverflow-2.0@fast` (slug: sourceful-riverflow-2-0-fast)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class SourcefulRiverflow25FastParams(TypedDict, total=False):
    """Inference params for curated model `sourceful:riverflow-2.5@fast` (slug: sourceful-riverflow-2-5-fast)."""

    model: Literal['sourceful:riverflow-2.5@fast']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class SourcefulRiverflow25FastResult(TypedDict, total=False):
    """Inference result for curated model `sourceful:riverflow-2.5@fast` (slug: sourceful-riverflow-2-5-fast)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class SourcefulRiverflow20ProParams(TypedDict, total=False):
    """Inference params for curated model `sourceful:riverflow-2.0@pro` (slug: sourceful-riverflow-2-0-pro)."""

    model: Literal['sourceful:riverflow-2.0@pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K', '4K']]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class SourcefulRiverflow20ProResult(TypedDict, total=False):
    """Inference result for curated model `sourceful:riverflow-2.0@pro` (slug: sourceful-riverflow-2-0-pro)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class ControlnetPreprocessLineartParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@lineart` (slug: controlnet-preprocess-lineart)."""

    model: Literal['runware:controlnet-preprocess@lineart']
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessLineartResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@lineart` (slug: controlnet-preprocess-lineart)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class BirefnetMassiveTrDis5kTrTesParams(TypedDict, total=False):
    """Inference params for curated model `runware:112@8` (slug: birefnet-massive-tr-dis5k-tr-tes)."""

    model: Literal['runware:112@8']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BirefnetMassiveTrDis5kTrTesResult(TypedDict, total=False):
    """Inference result for curated model `runware:112@8` (slug: birefnet-massive-tr-dis5k-tr-tes)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class BirefnetV1BaseParams(TypedDict, total=False):
    """Inference params for curated model `runware:112@1` (slug: birefnet-v1-base)."""

    model: Literal['runware:112@1']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BirefnetV1BaseResult(TypedDict, total=False):
    """Inference result for curated model `runware:112@1` (slug: birefnet-v1-base)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class OpenAgeDetectionParams(TypedDict, total=False):
    """Inference params for curated model `runware:154@1` (slug: open-age-detection)."""

    model: Literal['runware:154@1']
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class OpenAgeDetectionResult(TypedDict, total=False):
    """Inference result for curated model `runware:154@1` (slug: open-age-detection)."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    structuredData: dict[str, object]

class Kandinsky50ImageLiteParams(TypedDict, total=False):
    """Inference params for curated model `runware:kandinsky-5.0-image-lite@1` (slug: kandinsky-5-0-image-lite)."""

    model: Literal['runware:kandinsky-5.0-image-lite@1']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DPM++ 2M Karras', 'DPM++ SDE Karras', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'Euler', 'Euler a', 'LCM', 'DDIM', 'UniPC']]
    CFGScale: NotRequired[float]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Kandinsky50ImageLiteResult(TypedDict, total=False):
    """Inference result for curated model `runware:kandinsky-5.0-image-lite@1` (slug: kandinsky-5-0-image-lite)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class ControlnetPreprocessTileParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@tile` (slug: controlnet-preprocess-tile)."""

    model: Literal['runware:controlnet-preprocess@tile']
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessTileResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@tile` (slug: controlnet-preprocess-tile)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class Qwen25Vl7bAgeDetectorParams(TypedDict, total=False):
    """Inference params for curated model `runware:152@50` (slug: qwen2-5-vl-7b-age-detector)."""

    model: Literal['runware:152@50']
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class Qwen25Vl7bAgeDetectorResult(TypedDict, total=False):
    """Inference result for curated model `runware:152@50` (slug: qwen2-5-vl-7b-age-detector)."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    structuredData: dict[str, object]

class ControlnetPreprocessNormalbaeParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@normalbae` (slug: controlnet-preprocess-normalbae)."""

    model: Literal['runware:controlnet-preprocess@normalbae']
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessNormalbaeResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@normalbae` (slug: controlnet-preprocess-normalbae)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class ClarityParams(TypedDict, total=False):
    """Inference params for curated model `runware:500@1` (slug: clarity)."""

    model: Literal['runware:500@1']
    upscaleFactor: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class ClarityResult(TypedDict, total=False):
    """Inference result for curated model `runware:500@1` (slug: clarity)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class MediapipeFaceMeshParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@8` (slug: mediapipe-face-mesh)."""

    model: Literal['runware:35@8']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class MediapipeFaceMeshResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@8` (slug: mediapipe-face-mesh)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class Flux1DevSrpoParams(TypedDict, total=False):
    """Inference params for curated model `runware:111@1` (slug: flux-1-dev-srpo)."""

    model: Literal['runware:111@1']
    steps: NotRequired[int]
    acceleratorOptions: NotRequired[dict[str, object]]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    promptWeighting: NotRequired[Literal['sdEmbeds']]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    advancedFeatures: NotRequired[dict[str, object]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    pulid: NotRequired[dict[str, object]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class Flux1DevSrpoResult(TypedDict, total=False):
    """Inference result for curated model `runware:111@1` (slug: flux-1-dev-srpo)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Yolov8nFaceParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@1` (slug: yolov8n-face)."""

    model: Literal['runware:35@1']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class Yolov8nFaceResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@1` (slug: yolov8n-face)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class AceStepV15TurboParams(TypedDict, total=False):
    """Inference params for curated model `runware:ace-step@v1.5-turbo` (slug: ace-step-v1-5-turbo)."""

    model: Literal['runware:ace-step@v1.5-turbo']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    duration: NotRequired[float]
    seed: NotRequired[int]
    steps: NotRequired[int]
    strength: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AceStepV15TurboResult(TypedDict, total=False):
    """Inference result for curated model `runware:ace-step@v1.5-turbo` (slug: ace-step-v1-5-turbo)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    seed: NotRequired[int]

class Llama318bPromptEnhancerParams(TypedDict, total=False):
    """Inference params for curated model `runware:llama-3.1-8b@prompt-enhancer` (slug: llama-3-1-8b-prompt-enhancer)."""

    model: Literal['runware:llama-3.1-8b@prompt-enhancer']
    taskType: Literal['promptEnhance']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    deliveryMethod: NotRequired[str]
    includeCost: NotRequired[bool]
    prompt: str
    promptMaxLength: NotRequired[int]
    promptVersions: NotRequired[int]

class Llama318bPromptEnhancerResult(TypedDict, total=False):
    """Inference result for curated model `runware:llama-3.1-8b@prompt-enhancer` (slug: llama-3-1-8b-prompt-enhancer)."""

    taskType: Literal['promptEnhance']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str

class Yolov8nHandParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@3` (slug: yolov8n-hand)."""

    model: Literal['runware:35@3']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class Yolov8nHandResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@3` (slug: yolov8n-hand)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class BirefnetV1BaseCodParams(TypedDict, total=False):
    """Inference params for curated model `runware:112@2` (slug: birefnet-v1-base-cod)."""

    model: Literal['runware:112@2']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BirefnetV1BaseCodResult(TypedDict, total=False):
    """Inference result for curated model `runware:112@2` (slug: birefnet-v1-base-cod)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class MediapipeNoseMeshParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@13` (slug: mediapipe-nose-mesh)."""

    model: Literal['runware:35@13']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class MediapipeNoseMeshResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@13` (slug: mediapipe-nose-mesh)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class MediapipeNoseLipsMeshParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@12` (slug: mediapipe-nose-lips-mesh)."""

    model: Literal['runware:35@12']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class MediapipeNoseLipsMeshResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@12` (slug: mediapipe-nose-lips-mesh)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class BirefnetDisParams(TypedDict, total=False):
    """Inference params for curated model `runware:112@3` (slug: birefnet-dis)."""

    model: Literal['runware:112@3']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BirefnetDisResult(TypedDict, total=False):
    """Inference result for curated model `runware:112@3` (slug: birefnet-dis)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class AceStepV15XlTurboParams(TypedDict, total=False):
    """Inference params for curated model `runware:ace-step@v1.5-xl-turbo` (slug: ace-step-v1-5-xl-turbo)."""

    model: Literal['runware:ace-step@v1.5-xl-turbo']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    duration: NotRequired[float]
    seed: NotRequired[int]
    steps: NotRequired[int]
    strength: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AceStepV15XlTurboResult(TypedDict, total=False):
    """Inference result for curated model `runware:ace-step@v1.5-xl-turbo` (slug: ace-step-v1-5-xl-turbo)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    seed: NotRequired[int]

class Yolov8sFaceParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@2` (slug: yolov8s-face)."""

    model: Literal['runware:35@2']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class Yolov8sFaceResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@2` (slug: yolov8s-face)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class ControlnetPreprocessLineartAnimeParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@lineart-anime` (slug: controlnet-preprocess-lineart-anime)."""

    model: Literal['runware:controlnet-preprocess@lineart-anime']
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessLineartAnimeResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@lineart-anime` (slug: controlnet-preprocess-lineart-anime)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class RunwareZImageStyleLoraTrainingParams(TypedDict, total=False):
    """Inference params for curated model `runware:z-image@style-lora-training` (slug: runware-z-image-style-lora-training)."""

    model: Literal['runware:z-image@style-lora-training']
    inputs: dict[str, object]
    importModel: dict[str, object]
    learningRate: NotRequired[float]
    trainingSteps: NotRequired[int]
    triggerWord: NotRequired[str]
    taskType: Literal['training']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]

class RunwareZImageStyleLoraTrainingResult(TypedDict, total=False):
    """Inference result for curated model `runware:z-image@style-lora-training` (slug: runware-z-image-style-lora-training)."""

    taskType: Literal['training']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    air: str
    outputs: dict[str, object]

class RunwareQwenImageStyleLoraTrainingParams(TypedDict, total=False):
    """Inference params for curated model `runware:qwen-image@style-lora-training` (slug: runware-qwen-image-style-lora-training)."""

    model: Literal['runware:qwen-image@style-lora-training']
    inputs: dict[str, object]
    importModel: dict[str, object]
    learningRate: NotRequired[float]
    trainingSteps: NotRequired[int]
    triggerWord: NotRequired[str]
    taskType: Literal['training']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]

class RunwareQwenImageStyleLoraTrainingResult(TypedDict, total=False):
    """Inference result for curated model `runware:qwen-image@style-lora-training` (slug: runware-qwen-image-style-lora-training)."""

    taskType: Literal['training']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    air: str
    outputs: dict[str, object]

class TwinflowZImageTurboParams(TypedDict, total=False):
    """Inference params for curated model `runware:twinflow-z-image-turbo@0` (slug: twinflow-z-image-turbo)."""

    model: Literal['runware:twinflow-z-image-turbo@0']
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class TwinflowZImageTurboResult(TypedDict, total=False):
    """Inference result for curated model `runware:twinflow-z-image-turbo@0` (slug: twinflow-z-image-turbo)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class SwinirParams(TypedDict, total=False):
    """Inference params for curated model `runware:503@1` (slug: swinir)."""

    model: Literal['runware:503@1']
    upscaleFactor: NotRequired[Literal[2, 4]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class SwinirResult(TypedDict, total=False):
    """Inference result for curated model `runware:503@1` (slug: swinir)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class ControlnetPreprocessMlsdParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@mlsd` (slug: controlnet-preprocess-mlsd)."""

    model: Literal['runware:controlnet-preprocess@mlsd']
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessMlsdResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@mlsd` (slug: controlnet-preprocess-mlsd)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class AceStepV15BaseParams(TypedDict, total=False):
    """Inference params for curated model `runware:ace-step@v1.5-base` (slug: ace-step-v1-5-base)."""

    model: Literal['runware:ace-step@v1.5-base']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    duration: NotRequired[float]
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AceStepV15BaseResult(TypedDict, total=False):
    """Inference result for curated model `runware:ace-step@v1.5-base` (slug: ace-step-v1-5-base)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    seed: NotRequired[int]

class ObjectEraserParams(TypedDict, total=False):
    """Inference params for curated model `runware:300@1` (slug: object-eraser)."""

    model: Literal['runware:300@1']
    inputs: dict[str, object]
    positivePrompt: NotRequired[str]
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class ObjectEraserResult(TypedDict, total=False):
    """Inference result for curated model `runware:300@1` (slug: object-eraser)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class RunwareFlux2Klein9bStyleLoraTrainingParams(TypedDict, total=False):
    """Inference params for curated model `runware:flux-2-klein-9b@style-lora-training` (slug: runware-flux-2-klein-9b-style-lora-training)."""

    model: Literal['runware:flux-2-klein-9b@style-lora-training']
    inputs: dict[str, object]
    importModel: dict[str, object]
    learningRate: NotRequired[float]
    trainingSteps: NotRequired[int]
    triggerWord: NotRequired[str]
    taskType: Literal['training']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]

class RunwareFlux2Klein9bStyleLoraTrainingResult(TypedDict, total=False):
    """Inference result for curated model `runware:flux-2-klein-9b@style-lora-training` (slug: runware-flux-2-klein-9b-style-lora-training)."""

    taskType: Literal['training']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    air: str
    outputs: dict[str, object]

class ControlnetPreprocessCannyParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@canny` (slug: controlnet-preprocess-canny)."""

    model: Literal['runware:controlnet-preprocess@canny']
    settings: NotRequired[dict[str, object]]
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessCannyResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@canny` (slug: controlnet-preprocess-canny)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class ControlnetPreprocessDepthParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@depth` (slug: controlnet-preprocess-depth)."""

    model: Literal['runware:controlnet-preprocess@depth']
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessDepthResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@depth` (slug: controlnet-preprocess-depth)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class BirefnetGeneralResolution512x512Fp16Params(TypedDict, total=False):
    """Inference params for curated model `runware:112@6` (slug: birefnet-general-resolution-512x512-fp16)."""

    model: Literal['runware:112@6']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BirefnetGeneralResolution512x512Fp16Result(TypedDict, total=False):
    """Inference result for curated model `runware:112@6` (slug: birefnet-general-resolution-512x512-fp16)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class BirefnetMattingParams(TypedDict, total=False):
    """Inference params for curated model `runware:112@9` (slug: birefnet-matting)."""

    model: Literal['runware:112@9']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BirefnetMattingResult(TypedDict, total=False):
    """Inference result for curated model `runware:112@9` (slug: birefnet-matting)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class FfmpegParams(TypedDict, total=False):
    """Inference params for curated model `runware:ffmpeg@0` (slug: ffmpeg)."""

    model: Literal['runware:ffmpeg@0']
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV', 'MKV', 'MP3', 'WAV', 'AAC', 'FLAC', 'OGG', 'PNG', 'JPG', 'WEBP']]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['tools']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    ttl: NotRequired[int]
    deliveryMethod: NotRequired[str]

class FfmpegResult(TypedDict, total=False):
    """Inference result for curated model `runware:ffmpeg@0` (slug: ffmpeg)."""

    taskType: Literal['tools']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]

class RembgV14Params(TypedDict, total=False):
    """Inference params for curated model `runware:109@1` (slug: rembg-v1-4)."""

    model: Literal['runware:109@1']
    settings: NotRequired[dict[str, object]]
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class RembgV14Result(TypedDict, total=False):
    """Inference result for curated model `runware:109@1` (slug: rembg-v1-4)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class CcsrParams(TypedDict, total=False):
    """Inference params for curated model `runware:501@1` (slug: ccsr)."""

    model: Literal['runware:501@1']
    upscaleFactor: NotRequired[Literal[2]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class CcsrResult(TypedDict, total=False):
    """Inference result for curated model `runware:501@1` (slug: ccsr)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class BirefnetGeneralParams(TypedDict, total=False):
    """Inference params for curated model `runware:112@5` (slug: birefnet-general)."""

    model: Literal['runware:112@5']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BirefnetGeneralResult(TypedDict, total=False):
    """Inference result for curated model `runware:112@5` (slug: birefnet-general)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class HidreamI1FastParams(TypedDict, total=False):
    """Inference params for curated model `runware:97@3` (slug: hidream-i1-fast)."""

    model: Literal['runware:97@3']
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class HidreamI1FastResult(TypedDict, total=False):
    """Inference result for curated model `runware:97@3` (slug: hidream-i1-fast)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class Yolov8sPersonSegParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@5` (slug: yolov8s-person-seg)."""

    model: Literal['runware:35@5']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class Yolov8sPersonSegResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@5` (slug: yolov8s-person-seg)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class MediapipeEyesMeshParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@15` (slug: mediapipe-eyes-mesh)."""

    model: Literal['runware:35@15']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class MediapipeEyesMeshResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@15` (slug: mediapipe-eyes-mesh)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class MediapipeFaceMeshEyesOnlyParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@9` (slug: mediapipe-face-mesh-eyes-only)."""

    model: Literal['runware:35@9']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class MediapipeFaceMeshEyesOnlyResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@9` (slug: mediapipe-face-mesh-eyes-only)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class MediapipeFaceShortParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@7` (slug: mediapipe-face-short)."""

    model: Literal['runware:35@7']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class MediapipeFaceShortResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@7` (slug: mediapipe-face-short)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class ControlnetPreprocessScribbleParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@scribble` (slug: controlnet-preprocess-scribble)."""

    model: Literal['runware:controlnet-preprocess@scribble']
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessScribbleResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@scribble` (slug: controlnet-preprocess-scribble)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class RunwareFlux1DevStyleLoraTrainingParams(TypedDict, total=False):
    """Inference params for curated model `runware:flux-1-dev@style-lora-training` (slug: runware-flux-1-dev-style-lora-training)."""

    model: Literal['runware:flux-1-dev@style-lora-training']
    inputs: dict[str, object]
    importModel: dict[str, object]
    learningRate: NotRequired[float]
    trainingSteps: NotRequired[int]
    triggerWord: NotRequired[str]
    taskType: Literal['training']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]

class RunwareFlux1DevStyleLoraTrainingResult(TypedDict, total=False):
    """Inference result for curated model `runware:flux-1-dev@style-lora-training` (slug: runware-flux-1-dev-style-lora-training)."""

    taskType: Literal['training']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    air: str
    outputs: dict[str, object]

class BirefnetPortraitParams(TypedDict, total=False):
    """Inference params for curated model `runware:112@10` (slug: birefnet-portrait)."""

    model: Literal['runware:112@10']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BirefnetPortraitResult(TypedDict, total=False):
    """Inference result for curated model `runware:112@10` (slug: birefnet-portrait)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class BirefnetHrsodDhuParams(TypedDict, total=False):
    """Inference params for curated model `runware:112@7` (slug: birefnet-hrsod-dhu)."""

    model: Literal['runware:112@7']
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class BirefnetHrsodDhuResult(TypedDict, total=False):
    """Inference result for curated model `runware:112@7` (slug: birefnet-hrsod-dhu)."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class MediapipeNoseEyesMeshParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@11` (slug: mediapipe-nose-eyes-mesh)."""

    model: Literal['runware:35@11']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class MediapipeNoseEyesMeshResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@11` (slug: mediapipe-nose-eyes-mesh)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class MediapipeEyesLipsMeshParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@10` (slug: mediapipe-eyes-lips-mesh)."""

    model: Literal['runware:35@10']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class MediapipeEyesLipsMeshResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@10` (slug: mediapipe-eyes-lips-mesh)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class VitAgeClassifierParams(TypedDict, total=False):
    """Inference params for curated model `runware:153@1` (slug: vit-age-classifier)."""

    model: Literal['runware:153@1']
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class VitAgeClassifierResult(TypedDict, total=False):
    """Inference result for curated model `runware:153@1` (slug: vit-age-classifier)."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    structuredData: dict[str, object]

class HidreamI1FullParams(TypedDict, total=False):
    """Inference params for curated model `runware:97@1` (slug: hidream-i1-full)."""

    model: Literal['runware:97@1']
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class HidreamI1FullResult(TypedDict, total=False):
    """Inference result for curated model `runware:97@1` (slug: hidream-i1-full)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class MediapipeLipsMeshParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@14` (slug: mediapipe-lips-mesh)."""

    model: Literal['runware:35@14']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class MediapipeLipsMeshResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@14` (slug: mediapipe-lips-mesh)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class ControlnetPreprocessSoftedgeParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@softedge` (slug: controlnet-preprocess-softedge)."""

    model: Literal['runware:controlnet-preprocess@softedge']
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessSoftedgeResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@softedge` (slug: controlnet-preprocess-softedge)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class ControlnetPreprocessShuffleParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@shuffle` (slug: controlnet-preprocess-shuffle)."""

    model: Literal['runware:controlnet-preprocess@shuffle']
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessShuffleResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@shuffle` (slug: controlnet-preprocess-shuffle)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class RunwareFlux2Klein4bStyleLoraTrainingParams(TypedDict, total=False):
    """Inference params for curated model `runware:flux-2-klein-4b@style-lora-training` (slug: runware-flux-2-klein-4b-style-lora-training)."""

    model: Literal['runware:flux-2-klein-4b@style-lora-training']
    inputs: dict[str, object]
    importModel: dict[str, object]
    learningRate: NotRequired[float]
    trainingSteps: NotRequired[int]
    triggerWord: NotRequired[str]
    taskType: Literal['training']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]

class RunwareFlux2Klein4bStyleLoraTrainingResult(TypedDict, total=False):
    """Inference result for curated model `runware:flux-2-klein-4b@style-lora-training` (slug: runware-flux-2-klein-4b-style-lora-training)."""

    taskType: Literal['training']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    air: str
    outputs: dict[str, object]

class ControlnetPreprocessOpenposeParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@openpose` (slug: controlnet-preprocess-openpose)."""

    model: Literal['runware:controlnet-preprocess@openpose']
    settings: NotRequired[dict[str, object]]
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessOpenposeResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@openpose` (slug: controlnet-preprocess-openpose)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class HidreamI1DevParams(TypedDict, total=False):
    """Inference params for curated model `runware:97@2` (slug: hidream-i1-dev)."""

    model: Literal['runware:97@2']
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class HidreamI1DevResult(TypedDict, total=False):
    """Inference result for curated model `runware:97@2` (slug: hidream-i1-dev)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class ControlnetPreprocessSegParams(TypedDict, total=False):
    """Inference params for curated model `runware:controlnet-preprocess@seg` (slug: controlnet-preprocess-seg)."""

    model: Literal['runware:controlnet-preprocess@seg']
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class ControlnetPreprocessSegResult(TypedDict, total=False):
    """Inference result for curated model `runware:controlnet-preprocess@seg` (slug: controlnet-preprocess-seg)."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class RealEsrganParams(TypedDict, total=False):
    """Inference params for curated model `runware:504@1` (slug: real-esrgan)."""

    model: Literal['runware:504@1']
    upscaleFactor: NotRequired[Literal[2, 4]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class RealEsrganResult(TypedDict, total=False):
    """Inference result for curated model `runware:504@1` (slug: real-esrgan)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class Yolov8nPersonSegParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@4` (slug: yolov8n-person-seg)."""

    model: Literal['runware:35@4']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class Yolov8nPersonSegResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@4` (slug: yolov8n-person-seg)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class StableDiffusionLatentUpscalerParams(TypedDict, total=False):
    """Inference params for curated model `runware:502@1` (slug: stable-diffusion-latent-upscaler)."""

    model: Literal['runware:502@1']
    upscaleFactor: NotRequired[Literal[2]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class StableDiffusionLatentUpscalerResult(TypedDict, total=False):
    """Inference result for curated model `runware:502@1` (slug: stable-diffusion-latent-upscaler)."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]

class AceStepV15XlBaseParams(TypedDict, total=False):
    """Inference params for curated model `runware:ace-step@v1.5-xl-base` (slug: ace-step-v1-5-xl-base)."""

    model: Literal['runware:ace-step@v1.5-xl-base']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    duration: NotRequired[float]
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AceStepV15XlBaseResult(TypedDict, total=False):
    """Inference result for curated model `runware:ace-step@v1.5-xl-base` (slug: ace-step-v1-5-xl-base)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    seed: NotRequired[int]

class MediapipeFaceFullParams(TypedDict, total=False):
    """Inference params for curated model `runware:35@6` (slug: mediapipe-face-full)."""

    model: Literal['runware:35@6']
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class MediapipeFaceFullResult(TypedDict, total=False):
    """Inference result for curated model `runware:35@6` (slug: mediapipe-face-full)."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class AceStepV15XlSftParams(TypedDict, total=False):
    """Inference params for curated model `runware:ace-step@v1.5-xl-sft` (slug: ace-step-v1-5-xl-sft)."""

    model: Literal['runware:ace-step@v1.5-xl-sft']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    duration: NotRequired[float]
    seed: NotRequired[int]
    steps: NotRequired[int]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    settings: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class AceStepV15XlSftResult(TypedDict, total=False):
    """Inference result for curated model `runware:ace-step@v1.5-xl-sft` (slug: ace-step-v1-5-xl-sft)."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    seed: NotRequired[int]

class Hyper3dSmartLowPolyParams(TypedDict, total=False):
    """Inference params for curated model `hyper3d:smart-low-poly@0` (slug: hyper3d-smart-low-poly)."""

    model: Literal['hyper3d:smart-low-poly@0']
    outputFormat: NotRequired[Literal['GLB', 'FBX', 'OBJ', 'USDZ', 'STL']]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    deliveryMethod: NotRequired[str]

class Hyper3dSmartLowPolyResult(TypedDict, total=False):
    """Inference result for curated model `hyper3d:smart-low-poly@0` (slug: hyper3d-smart-low-poly)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]

class Hyper3dRodinGen25Params(TypedDict, total=False):
    """Inference params for curated model `hyper3d:rodin@gen-2.5` (slug: hyper3d-rodin-gen-2-5)."""

    model: Literal['hyper3d:rodin@gen-2.5']
    outputFormat: NotRequired[Literal['GLB', 'FBX', 'OBJ', 'USDZ', 'STL']]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    deliveryMethod: NotRequired[str]

class Hyper3dRodinGen25Result(TypedDict, total=False):
    """Inference result for curated model `hyper3d:rodin@gen-2.5` (slug: hyper3d-rodin-gen-2-5)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]
    seed: NotRequired[int]

class Hyper3dRodinGen2Params(TypedDict, total=False):
    """Inference params for curated model `hyper3d:rodin@gen-2` (slug: hyper3d-rodin-gen-2)."""

    model: Literal['hyper3d:rodin@gen-2']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    seed: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['GLB']]
    deliveryMethod: NotRequired[str]

class Hyper3dRodinGen2Result(TypedDict, total=False):
    """Inference result for curated model `hyper3d:rodin@gen-2` (slug: hyper3d-rodin-gen-2)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]
    seed: NotRequired[int]

class VeedFabric10HostedParams(TypedDict, total=False):
    """Inference params for curated model `veed:fabric@1.0-hosted` (slug: veed-fabric-1-0-hosted)."""

    model: Literal['veed:fabric@1.0-hosted']
    inputs: dict[str, object]
    resolution: NotRequired[Literal['480p', '720p']]
    seed: NotRequired[int]
    acceleration: NotRequired[Literal['none', 'low', 'medium', 'high']]
    acceleratorOptions: NotRequired[dict[str, object]]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class VeedFabric10HostedResult(TypedDict, total=False):
    """Inference result for curated model `veed:fabric@1.0-hosted` (slug: veed-fabric-1-0-hosted)."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]

class PicsartImageVectorizerParams(TypedDict, total=False):
    """Inference params for curated model `picsart:1@1` (slug: picsart-image-vectorizer)."""

    model: Literal['picsart:1@1']
    inputs: dict[str, object]
    taskType: Literal['vectorize']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    contentMarking: NotRequired[str]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['SVG']]
    deliveryMethod: NotRequired[str]

class PicsartImageVectorizerResult(TypedDict, total=False):
    """Inference result for curated model `picsart:1@1` (slug: picsart-image-vectorizer)."""

    taskType: Literal['vectorize']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]

class TencentHunyuan3d31ProParams(TypedDict, total=False):
    """Inference params for curated model `tencent:hunyuan-3d@3.1-pro` (slug: tencent-hunyuan-3d-3-1-pro)."""

    model: Literal['tencent:hunyuan-3d@3.1-pro']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['GLB']]
    deliveryMethod: NotRequired[str]

class TencentHunyuan3d31ProResult(TypedDict, total=False):
    """Inference result for curated model `tencent:hunyuan-3d@3.1-pro` (slug: tencent-hunyuan-3d-3-1-pro)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]

class TencentHyImage35Params(TypedDict, total=False):
    """Inference params for curated model `tencent:hy-image@3.5` (slug: tencent-hy-image-3-5)."""

    model: Literal['tencent:hy-image@3.5']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: NotRequired[int]
    height: NotRequired[int]
    resolution: NotRequired[Literal['1K', '2K']]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class TencentHyImage35Result(TypedDict, total=False):
    """Inference result for curated model `tencent:hy-image@3.5` (slug: tencent-hy-image-3-5)."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    NSFWContent: NotRequired[bool]

class TencentHunyuan3d36Params(TypedDict, total=False):
    """Inference params for curated model `tencent:hunyuan-3d@3.6` (slug: tencent-hunyuan-3d-3-6)."""

    model: Literal['tencent:hunyuan-3d@3.6']
    outputFormat: NotRequired[Literal['GLB', 'OBJ']]
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    deliveryMethod: NotRequired[str]

class TencentHunyuan3d36Result(TypedDict, total=False):
    """Inference result for curated model `tencent:hunyuan-3d@3.6` (slug: tencent-hunyuan-3d-3-6)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]

class TencentHunyuan3d31RapidParams(TypedDict, total=False):
    """Inference params for curated model `tencent:hunyuan-3d@3.1-rapid` (slug: tencent-hunyuan-3d-3-1-rapid)."""

    model: Literal['tencent:hunyuan-3d@3.1-rapid']
    inputs: NotRequired[dict[str, object]]
    positivePrompt: NotRequired[str]
    settings: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['GLB']]
    deliveryMethod: NotRequired[str]

class TencentHunyuan3d31RapidResult(TypedDict, total=False):
    """Inference result for curated model `tencent:hunyuan-3d@3.1-rapid` (slug: tencent-hunyuan-3d-3-1-rapid)."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]

class SdxlLightningArchParams(TypedDict, total=False):
    """Inference params for architecture `sdxl-lightning`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    clipSkip: NotRequired[int]
    vae: NotRequired[str]
    promptWeighting: NotRequired[Literal['compel', 'sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    refiner: NotRequired[dict[str, object]]
    embeddings: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Flux1DevArchParams(TypedDict, total=False):
    """Inference params for architecture `flux-1-dev`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    promptWeighting: NotRequired[Literal['sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    advancedFeatures: NotRequired[dict[str, object]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    pulid: NotRequired[dict[str, object]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class ExactlyIllustrativeArchParams(TypedDict, total=False):
    """Inference params for architecture `exactly-illustrative`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    width: int
    height: int
    settings: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class ZImageArchParams(TypedDict, total=False):
    """Inference params for architecture `z-image`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class PonyArchParams(TypedDict, total=False):
    """Inference params for architecture `pony`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    clipSkip: NotRequired[int]
    vae: NotRequired[str]
    promptWeighting: NotRequired[Literal['compel', 'sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    refiner: NotRequired[dict[str, object]]
    embeddings: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Flux1SchnellArchParams(TypedDict, total=False):
    """Inference params for architecture `flux-1-schnell`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    promptWeighting: NotRequired[Literal['sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class SdxlArchParams(TypedDict, total=False):
    """Inference params for architecture `sdxl`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    clipSkip: NotRequired[int]
    vae: NotRequired[str]
    promptWeighting: NotRequired[Literal['compel', 'sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    refiner: NotRequired[dict[str, object]]
    embeddings: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class IllustriousArchParams(TypedDict, total=False):
    """Inference params for architecture `illustrious`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    clipSkip: NotRequired[int]
    vae: NotRequired[str]
    promptWeighting: NotRequired[Literal['compel', 'sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    refiner: NotRequired[dict[str, object]]
    embeddings: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class ZImageTurboArchParams(TypedDict, total=False):
    """Inference params for architecture `z-image-turbo`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class NoobaiArchParams(TypedDict, total=False):
    """Inference params for architecture `noobai`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    clipSkip: NotRequired[int]
    vae: NotRequired[str]
    promptWeighting: NotRequired[Literal['compel', 'sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    refiner: NotRequired[dict[str, object]]
    embeddings: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Flux1KontextDevArchParams(TypedDict, total=False):
    """Inference params for architecture `flux-1-kontext-dev`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    acceleratorOptions: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    trueCFGScale: NotRequired[float]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class SdxlTurboArchParams(TypedDict, total=False):
    """Inference params for architecture `sdxl-turbo`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    clipSkip: NotRequired[int]
    vae: NotRequired[str]
    promptWeighting: NotRequired[Literal['compel', 'sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    refiner: NotRequired[dict[str, object]]
    embeddings: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class Sd15ArchParams(TypedDict, total=False):
    """Inference params for architecture `sd-1-5`."""

    inputs: NotRequired[dict[str, object]]
    positivePrompt: str
    negativePrompt: NotRequired[str]
    width: int
    height: int
    seed: NotRequired[int]
    steps: NotRequired[int]
    scheduler: NotRequired[Literal['DDIM', 'DDIMScheduler', 'DDPMScheduler', 'DEISMultistepScheduler', 'Default', 'DPM++', 'DPM++ 2M', 'DPM++ 2M Beta', 'DPM++ 2M Exponential', 'DPM++ 2M Karras', 'DPM++ 2M SDE', 'DPM++ 2M SDE Beta', 'DPM++ 2M SDE Exponential', 'DPM++ 2M SDE Karras', 'DPM++ 2M SDE Uniform', 'DPM++ 2M Uniform', 'DPM++ 3M', 'DPM++ 3M Beta', 'DPM++ 3M Exponential', 'DPM++ 3M Karras', 'DPM++ 3M SDE Uniform', 'DPM++ 3M Uniform', 'DPM++ Beta', 'DPM++ Exponential', 'DPM++ Karras', 'DPM++ SDE', 'DPM++ SDE Beta', 'DPM++ SDE Exponential', 'DPM++ SDE Karras', 'DPM++ Uniform', 'DPM++ Uniform Beta', 'DPM++ Uniform Exponential', 'DPM++ Uniform Karras', 'DPMSolverMultistepInverse', 'DPMSolverMultistepScheduler', 'DPMSolverSinglestepScheduler', 'EDMDPMSolverMultistepScheduler', 'EDMEulerScheduler', 'Euler', 'Euler a', 'Euler Beta', 'Euler Exponential', 'Euler Karras', 'EulerAncestralDiscreteScheduler', 'EulerDiscreteScheduler', 'FlowMatchEulerDiscreteScheduler', 'Heun', 'HeunDiscreteScheduler', 'Heun Karras', 'IPNDMScheduler', 'IPNDM Uniform', 'IPNDM Uniform Beta', 'IPNDM Uniform Exponential', 'IPNDM Uniform Karras', 'KDPM2AncestralDiscreteScheduler', 'KDPM2DiscreteScheduler', 'LCM', 'LCMScheduler', 'LMS', 'LMSDiscreteScheduler', 'LMS Karras', 'PNDMScheduler', 'TCDScheduler', 'UniPC', 'UniPC 2M', 'UniPC 2M Karras', 'UniPC 2M Uniform', 'UniPC 3M', 'UniPC 3M Karras', 'UniPC 3M Uniform', 'UniPC Karras', 'UniPC Uniform', 'UniPC Uniform Beta', 'UniPC Uniform Exponential', 'UniPC Uniform Karras']]
    CFGScale: NotRequired[float]
    strength: NotRequired[float]
    maskMargin: NotRequired[int]
    clipSkip: NotRequired[int]
    vae: NotRequired[str]
    promptWeighting: NotRequired[Literal['compel', 'sdEmbeds']]
    acceleratorOptions: NotRequired[dict[str, object]]
    outpaint: NotRequired[dict[str, object]]
    lora: NotRequired[list[dict[str, object]]]
    controlNet: NotRequired[list[dict[str, object]]]
    ipAdapters: NotRequired[list[dict[str, object]]]
    embeddings: NotRequired[list[dict[str, object]]]
    hiresFix: NotRequired[Literal[True] | dict[str, object]]
    ultralytics: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class TextInferenceParams(TypedDict, total=False):
    """Loose params for the `textInference` modality (slug: text)."""

    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    includeUsage: NotRequired[bool]

class ThreeDInferenceParams(TypedDict, total=False):
    """Loose params for the `3dInference` modality (slug: 3d)."""

    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['GLB']]
    deliveryMethod: NotRequired[str]

class AudioInferenceParams(TypedDict, total=False):
    """Loose params for the `audioInference` modality (slug: audio)."""

    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class VideoInferenceParams(TypedDict, total=False):
    """Loose params for the `videoInference` modality (slug: video)."""

    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class ImageInferenceParams(TypedDict, total=False):
    """Loose params for the `imageInference` modality (slug: image)."""

    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class WorldInferenceParams(TypedDict, total=False):
    """Loose params for the `worldInference` modality (slug: world)."""

    taskType: Literal['worldInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    ttl: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    contentMarking: NotRequired[str]

class UpscaleParams(TypedDict, total=False):
    """Params for the `upscale` operation."""

    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]

class RemoveBackgroundImageParams(TypedDict, total=False):
    """Params for the `remove-background-image` operation."""

    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class ToolsParams(TypedDict, total=False):
    """Params for the `tools` operation."""

    taskType: Literal['tools']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    ttl: NotRequired[int]
    deliveryMethod: NotRequired[str]

class TrainingParams(TypedDict, total=False):
    """Params for the `training` operation."""

    taskType: Literal['training']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str

class RemoveBackgroundParams(TypedDict, total=False):
    """Params for the `remove-background` operation."""

    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]

class MaskingParams(TypedDict, total=False):
    """Params for the `masking` operation."""

    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class CaptionParams(TypedDict, total=False):
    """Params for the `caption` operation."""

    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str

class PromptEnhanceParams(TypedDict, total=False):
    """Params for the `prompt-enhance` operation."""

    taskType: Literal['promptEnhance']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    deliveryMethod: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    prompt: str
    promptMaxLength: NotRequired[int]
    promptVersions: NotRequired[int]

class RemoveBackgroundVideoParams(TypedDict, total=False):
    """Params for the `remove-background-video` operation."""

    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class ControlnetPreprocessParams(TypedDict, total=False):
    """Params for the `controlnet-preprocess` operation."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class UpscaleImageParams(TypedDict, total=False):
    """Params for the `upscale-image` operation."""

    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class UpscaleVideoParams(TypedDict, total=False):
    """Params for the `upscale-video` operation."""

    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    model: str
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class CaptionAudioParams(TypedDict, total=False):
    """Params for the `caption-audio` operation."""

    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class CaptionImageParams(TypedDict, total=False):
    """Params for the `caption-image` operation."""

    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class VectorizeParams(TypedDict, total=False):
    """Params for the `vectorize` operation."""

    taskType: Literal['vectorize']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    contentMarking: NotRequired[str]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['SVG']]
    deliveryMethod: NotRequired[str]

class CaptionVideoParams(TypedDict, total=False):
    """Params for the `caption-video` operation."""

    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    model: str
    deliveryMethod: NotRequired[str]
    inputs: dict[str, object]

class RoutedThreeDInferenceParams(TypedDict, total=False):
    """Params for `3dInference` with `model: "auto"` (slug: 3d)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['3dInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['GLB']]
    deliveryMethod: NotRequired[str]

class RoutedAudioInferenceParams(TypedDict, total=False):
    """Params for `audioInference` with `model: "auto"` (slug: audio)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['audioInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['MP3', 'WAV', 'FLAC', 'OGG']]
    deliveryMethod: NotRequired[str]
    audioSettings: NotRequired[dict[str, object]]

class RoutedCaptionParams(TypedDict, total=False):
    """Params for `caption` with `model: "auto"` (slug: caption)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['caption']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]

class RoutedControlNetPreprocessParams(TypedDict, total=False):
    """Params for `controlNetPreprocess` with `model: "auto"` (slug: controlnet-preprocess)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['controlNetPreprocess']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]

class RoutedImageInferenceParams(TypedDict, total=False):
    """Params for `imageInference` with `model: "auto"` (slug: image)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['imageInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]
    advancedFeatures: NotRequired[dict[str, object]]

class RoutedImageMaskingParams(TypedDict, total=False):
    """Params for `imageMasking` with `model: "auto"` (slug: masking)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['imageMasking']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['JPG', 'PNG', 'WEBP']]
    deliveryMethod: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    inputs: dict[str, object]
    settings: NotRequired[dict[str, object]]

class RoutedPromptEnhanceParams(TypedDict, total=False):
    """Params for `promptEnhance` with `model: "auto"` (slug: prompt-enhance)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['promptEnhance']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    deliveryMethod: NotRequired[str]
    includeCost: NotRequired[bool]
    prompt: str
    promptMaxLength: NotRequired[int]
    promptVersions: NotRequired[int]

class RoutedRemoveBackgroundParams(TypedDict, total=False):
    """Params for `removeBackground` with `model: "auto"` (slug: remove-background)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['removeBackground']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]

class RoutedTextInferenceParams(TypedDict, total=False):
    """Params for `textInference` with `model: "auto"` (slug: text)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['textInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    messages: list[dict[str, object]]
    outputFormat: NotRequired[Literal['TEXT']]
    deliveryMethod: NotRequired[str]
    numberResults: NotRequired[int]
    settings: NotRequired[dict[str, object]]
    includeUsage: NotRequired[bool]

class RoutedUpscaleParams(TypedDict, total=False):
    """Params for `upscale` with `model: "auto"` (slug: upscale)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['upscale']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputQuality: NotRequired[int]

class RoutedVectorizeParams(TypedDict, total=False):
    """Params for `vectorize` with `model: "auto"` (slug: vectorize)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['vectorize']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    contentMarking: NotRequired[str]
    outputType: NotRequired[Literal['URL', 'base64Data', 'dataURI']]
    outputFormat: NotRequired[Literal['SVG']]
    deliveryMethod: NotRequired[str]

class RoutedVideoInferenceParams(TypedDict, total=False):
    """Params for `videoInference` with `model: "auto"` (slug: video)."""

    model: Literal['auto']
    routing: NotRequired[dict[str, object]]
    taskType: Literal['videoInference']
    taskUUID: NotRequired[str]
    webhookURL: NotRequired[str]
    includeCost: NotRequired[bool]
    contentMarking: NotRequired[str]
    numberResults: NotRequired[int]
    uploadEndpoint: NotRequired[str]
    ttl: NotRequired[int]
    outputType: NotRequired[Literal['URL']]
    outputFormat: NotRequired[Literal['MP4', 'WEBM', 'MOV']]
    outputQuality: NotRequired[int]
    deliveryMethod: NotRequired[str]
    safety: NotRequired[dict[str, object]]

class GetResponseParams(TypedDict, total=False):
    """Params for the `get-response` utility task."""

    taskType: Literal['getResponse']
    taskUUID: str

class GetResponseResult(TypedDict, total=False):
    """Result for the `get-response` utility task."""

    taskType: Literal['authentication', 'imageInference', 'videoInference', 'audioInference', 'textInference', '3dInference', 'worldInference', 'modelSearch', 'modelUpload', 'accountManagement', 'imageUpload', 'mediaStorage', 'getResponse', 'caption', 'controlNetPreprocess', 'imageMasking', 'promptEnhance', 'removeBackground', 'upscale', 'vectorize', 'training', 'tools', 'ping']
    taskUUID: str
    status: Literal['processing', 'success', 'error']
    progress: NotRequired[int]
    error: NotRequired[dict[str, object]]

class MediaStorageParams(TypedDict, total=False):
    """Params for the `media-storage` utility task."""

    taskType: Literal['mediaStorage']
    taskUUID: NotRequired[str]
    operation: str
    media: str

class MediaStorageResultUpload(TypedDict, total=False):
    taskType: Literal['mediaStorage']
    taskUUID: str
    operation: Literal['upload']
    mediaUUID: str
    mediaURL: str

class MediaStorageResultDelete(TypedDict, total=False):
    taskType: Literal['mediaStorage']
    taskUUID: str
    operation: Literal['delete']
    mediaUUID: str

# Result for the `media-storage` utility task.
MediaStorageResult = MediaStorageResultUpload | MediaStorageResultDelete

class ModelUploadParams(TypedDict, total=False):
    """Params for the `model-upload` utility task."""

    taskType: Literal['modelUpload']
    taskUUID: NotRequired[str]
    category: Literal['checkpoint', 'lora', 'lycoris', 'vae', 'embeddings']
    type: NotRequired[Literal['base', 'inpainting', 'positive', 'negative']]
    architecture: str
    format: Literal['safetensors']
    air: NotRequired[str]
    uniqueIdentifier: NotRequired[str]
    name: str
    version: str
    downloadURL: str
    defaultScheduler: NotRequired[str]
    defaultSteps: NotRequired[int]
    defaultCFG: NotRequired[float]
    defaultStrength: NotRequired[float]
    defaultWeight: NotRequired[float]
    private: NotRequired[bool]
    heroImageURL: NotRequired[str]
    tags: NotRequired[list[str]]
    positiveTriggerWords: NotRequired[str]
    negativeTriggerWords: NotRequired[str]
    shortDescription: NotRequired[str]
    comment: NotRequired[str]

class ModelUploadResult(TypedDict, total=False):
    """Result for the `model-upload` utility task."""

    taskType: NotRequired[Literal['modelUpload']]
    taskUUID: str
    status: Literal['validated', 'downloaded', 'optimized', 'stored', 'ready', 'failed']
    message: str
    air: NotRequired[str]

class PingParams(TypedDict, total=False):
    """Params for the `ping` utility task."""

    taskType: Literal['ping']
    ping: Literal[True]

class PingResult(TypedDict, total=False):
    """Result for the `ping` utility task."""

    pong: Literal[True]

class AccountManagementParams(TypedDict, total=False):
    """Params for the `account-management` utility task."""

    taskType: Literal['accountManagement']
    taskUUID: NotRequired[str]
    operation: Literal['getDetails', 'getUsageActivity', 'getUsagePerformance', 'getUsageErrors']
    startDate: NotRequired[str]
    endDate: NotRequired[str]
    models: NotRequired[list[str]]
    apiKeys: NotRequired[list[str]]
    groupBy: NotRequired[list[str]]
    timezone: NotRequired[str]

class AccountManagementResultGetDetails(TypedDict, total=False):
    taskType: Literal['accountManagement']
    taskUUID: str
    operation: Literal['getDetails']
    organizationName: str
    organizationUUID: str
    AIRSource: NotRequired[str]
    balance: float
    team: list[dict[str, object]]
    apiKeys: list[dict[str, object]]
    usage: dict[str, object]

class AccountManagementResultGetUsageActivity(TypedDict, total=False):
    taskType: Literal['accountManagement']
    taskUUID: str
    operation: Literal['getUsageActivity']
    startDate: str
    endDate: str
    usage: dict[str, object]

class AccountManagementResultGetUsagePerformance(TypedDict, total=False):
    taskType: Literal['accountManagement']
    taskUUID: str
    operation: Literal['getUsagePerformance']
    startDate: str
    endDate: str
    usage: dict[str, object]

class AccountManagementResultGetUsageErrors(TypedDict, total=False):
    taskType: Literal['accountManagement']
    taskUUID: str
    operation: Literal['getUsageErrors']
    startDate: str
    endDate: str
    usage: dict[str, object]

# Result for the `account-management` utility task.
AccountManagementResult = AccountManagementResultGetDetails | AccountManagementResultGetUsageActivity | AccountManagementResultGetUsagePerformance | AccountManagementResultGetUsageErrors

class GetTaskDetailsParams(TypedDict, total=False):
    """Params for the `get-task-details` utility task."""

    taskType: Literal['getTaskDetails']
    taskUUID: str

class GetTaskDetailsResult(TypedDict, total=False):
    """Result for the `get-task-details` utility task."""

    taskType: Literal['getTaskDetails']
    taskUUID: str
    request: list[dict[str, object]]
    response: dict[str, object]

class ImageUploadParams(TypedDict, total=False):
    """Params for the `image-upload` utility task."""

    taskType: Literal['imageUpload']
    taskUUID: NotRequired[str]
    image: str

class ImageUploadResult(TypedDict, total=False):
    """Result for the `image-upload` utility task."""

    taskType: Literal['imageUpload']
    taskUUID: str
    imageUUID: str
    imageURL: str

class AuthenticationParams(TypedDict, total=False):
    """Params for the `authentication` utility task."""

    taskType: Literal['authentication']
    apiKey: str
    connectionSessionUUID: NotRequired[str]

class AuthenticationResult(TypedDict, total=False):
    """Result for the `authentication` utility task."""

    taskType: Literal['authentication']
    connectionSessionUUID: str

class ModelSearchParams(TypedDict, total=False):
    """Params for the `model-search` utility task."""

    taskType: Literal['modelSearch']
    taskUUID: NotRequired[str]
    search: NotRequired[str]
    source: NotRequired[Literal['official', 'community']]
    category: NotRequired[Literal['checkpoint', 'lora', 'lycoris', 'vae', 'embeddings']]
    architecture: NotRequired[str]
    capabilities: NotRequired[list[str]]
    visibility: NotRequired[Literal['public', 'private', 'favorite', 'owned']]
    limit: NotRequired[int]
    offset: NotRequired[int]
    sort: NotRequired[Literal['_score', 'popularity', '-popularity', 'name', '-name', 'addedUnixTimestamp', '-addedUnixTimestamp', 'updatedDateUnixTimestamp', '-updatedDateUnixTimestamp']]

class ModelSearchResult(TypedDict, total=False):
    """Result for the `model-search` utility task."""

    taskType: Literal['modelSearch']
    taskUUID: str
    totalResults: int
    results: list[dict[str, object]]

class ThreeDInferenceResult(TypedDict, total=False):
    """Canonical result shape for `3dInference` tasks."""

    taskType: Literal['3dInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]
    seed: NotRequired[int]

class AudioInferenceResult(TypedDict, total=False):
    """Canonical result shape for `audioInference` tasks."""

    taskType: Literal['audioInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    audioUUID: str
    audioURL: NotRequired[str]
    audioBase64Data: NotRequired[str]
    audioDataURI: NotRequired[str]
    seed: NotRequired[int]
    usage: NotRequired[dict[str, object]]

class CaptionResult(TypedDict, total=False):
    """Canonical result shape for `caption` tasks."""

    taskType: Literal['caption']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    structuredData: NotRequired[dict[str, object]]
    text: NotRequired[str]

class ControlNetPreprocessResult(TypedDict, total=False):
    """Canonical result shape for `controlNetPreprocess` tasks."""

    taskType: Literal['controlNetPreprocess']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    guideImageUUID: str
    guideImageURL: NotRequired[str]
    guideImageBase64Data: NotRequired[str]
    guideImageDataURI: NotRequired[str]
    inputImageUUID: str

class ImageInferenceResult(TypedDict, total=False):
    """Canonical result shape for `imageInference` tasks."""

    taskType: Literal['imageInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]

class ImageMaskingResult(TypedDict, total=False):
    """Canonical result shape for `imageMasking` tasks."""

    taskType: Literal['imageMasking']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    maskImageUUID: str
    maskImageURL: NotRequired[str]
    maskImageBase64Data: NotRequired[str]
    maskImageDataURI: NotRequired[str]
    detections: list[dict[str, object]]
    inputImageUUID: str

class PromptEnhanceResult(TypedDict, total=False):
    """Canonical result shape for `promptEnhance` tasks."""

    taskType: Literal['promptEnhance']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str

class RemoveBackgroundResult(TypedDict, total=False):
    """Canonical result shape for `removeBackground` tasks."""

    taskType: Literal['removeBackground']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: NotRequired[str]
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]
    videoUUID: NotRequired[str]
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class TextInferenceResult(TypedDict, total=False):
    """Canonical result shape for `textInference` tasks."""

    taskType: Literal['textInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    text: str
    finishReason: Literal['stop', 'length', 'content_filter', 'unknown']
    usage: NotRequired[dict[str, object]]

class ToolsResult(TypedDict, total=False):
    """Canonical result shape for `tools` tasks."""

    taskType: Literal['tools']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    outputs: dict[str, object]

class TrainingResult(TypedDict, total=False):
    """Canonical result shape for `training` tasks."""

    taskType: Literal['training']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    air: str
    outputs: dict[str, object]

class UpscaleResult(TypedDict, total=False):
    """Canonical result shape for `upscale` tasks."""

    taskType: Literal['upscale']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: NotRequired[str]
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]
    inputImageUUID: NotRequired[str]
    videoUUID: NotRequired[str]
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]

class VectorizeResult(TypedDict, total=False):
    """Canonical result shape for `vectorize` tasks."""

    taskType: Literal['vectorize']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    imageUUID: str
    imageURL: NotRequired[str]
    imageBase64Data: NotRequired[str]
    imageDataURI: NotRequired[str]

class VideoInferenceResult(TypedDict, total=False):
    """Canonical result shape for `videoInference` tasks."""

    taskType: Literal['videoInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: str
    videoURL: NotRequired[str]
    videoBase64Data: NotRequired[str]
    videoDataURI: NotRequired[str]
    seed: NotRequired[int]
    NSFWContent: NotRequired[bool]
    usage: NotRequired[dict[str, object]]

class WorldInferenceResult(TypedDict, total=False):
    """Canonical result shape for `worldInference` tasks."""

    taskType: Literal['worldInference']
    taskUUID: str
    cost: NotRequired[float]
    listCost: NotRequired[float]
    videoUUID: NotRequired[str]
    videoURL: NotRequired[str]
    NSFWContent: NotRequired[bool]
    outputs: NotRequired[dict[str, object]]

class GetResponseResult2(TypedDict, total=False):
    """Canonical result shape for `getResponse` tasks."""

    taskType: Literal['authentication', 'imageInference', 'videoInference', 'audioInference', 'textInference', '3dInference', 'worldInference', 'modelSearch', 'modelUpload', 'accountManagement', 'imageUpload', 'mediaStorage', 'getResponse', 'caption', 'controlNetPreprocess', 'imageMasking', 'promptEnhance', 'removeBackground', 'upscale', 'vectorize', 'training', 'tools', 'ping']
    taskUUID: str
    status: Literal['processing', 'success', 'error']
    progress: NotRequired[int]
    error: NotRequired[dict[str, object]]

class MediaStorageResult2Upload(TypedDict, total=False):
    taskType: Literal['mediaStorage']
    taskUUID: str
    operation: Literal['upload']
    mediaUUID: str
    mediaURL: str

class MediaStorageResult2Delete(TypedDict, total=False):
    taskType: Literal['mediaStorage']
    taskUUID: str
    operation: Literal['delete']
    mediaUUID: str

# Canonical result shape for `mediaStorage` tasks.
MediaStorageResult2 = MediaStorageResult2Upload | MediaStorageResult2Delete

class ModelUploadResult2(TypedDict, total=False):
    """Canonical result shape for `modelUpload` tasks."""

    taskType: NotRequired[Literal['modelUpload']]
    taskUUID: str
    status: Literal['validated', 'downloaded', 'optimized', 'stored', 'ready', 'failed']
    message: str
    air: NotRequired[str]

class AccountManagementResult2GetDetails(TypedDict, total=False):
    taskType: Literal['accountManagement']
    taskUUID: str
    operation: Literal['getDetails']
    organizationName: str
    organizationUUID: str
    AIRSource: NotRequired[str]
    balance: float
    team: list[dict[str, object]]
    apiKeys: list[dict[str, object]]
    usage: dict[str, object]

class AccountManagementResult2GetUsageActivity(TypedDict, total=False):
    taskType: Literal['accountManagement']
    taskUUID: str
    operation: Literal['getUsageActivity']
    startDate: str
    endDate: str
    usage: dict[str, object]

class AccountManagementResult2GetUsagePerformance(TypedDict, total=False):
    taskType: Literal['accountManagement']
    taskUUID: str
    operation: Literal['getUsagePerformance']
    startDate: str
    endDate: str
    usage: dict[str, object]

class AccountManagementResult2GetUsageErrors(TypedDict, total=False):
    taskType: Literal['accountManagement']
    taskUUID: str
    operation: Literal['getUsageErrors']
    startDate: str
    endDate: str
    usage: dict[str, object]

# Canonical result shape for `accountManagement` tasks.
AccountManagementResult2 = AccountManagementResult2GetDetails | AccountManagementResult2GetUsageActivity | AccountManagementResult2GetUsagePerformance | AccountManagementResult2GetUsageErrors

class GetTaskDetailsResult2(TypedDict, total=False):
    """Canonical result shape for `getTaskDetails` tasks."""

    taskType: Literal['getTaskDetails']
    taskUUID: str
    request: list[dict[str, object]]
    response: dict[str, object]

class ImageUploadResult2(TypedDict, total=False):
    """Canonical result shape for `imageUpload` tasks."""

    taskType: Literal['imageUpload']
    taskUUID: str
    imageUUID: str
    imageURL: str

class ModelSearchResult2(TypedDict, total=False):
    """Canonical result shape for `modelSearch` tasks."""

    taskType: Literal['modelSearch']
    taskUUID: str
    totalResults: int
    results: list[dict[str, object]]

# Every curated model's params for `3dInference`.
ThreeDInferenceModelParams = (
    MicrosoftTrellis2Params
    | Meshy6Params
    | Meshy75Params
    | TripoP2Params
    | TripoV31Params
    | TripoV35Params
    | MetaSam3dObjectsParams
    | BytedanceSeed3d30Params
    | Hyper3dSmartLowPolyParams
    | Hyper3dRodinGen25Params
    | Hyper3dRodinGen2Params
    | TencentHunyuan3d31ProParams
    | TencentHunyuan3d36Params
    | TencentHunyuan3d31RapidParams
)

# Every curated model's params for `audioInference`.
AudioInferenceModelParams = (
    AlibabaQwen3Tts17bCustomvoiceParams
    | AlibabaQwen3Tts17bVoicedesignParams
    | AlibabaQwenAudio31TtsFlashParams
    | AlibabaQwenAudio31TtsPlusParams
    | AlibabaQwenAudio31TtsNextParams
    | AlibabaQwen3Tts17bBaseParams
    | FishAudioS21ProParams
    | FishAudioS3ProParams
    | FishAudioDrama3Params
    | MicrosoftMaiVoice21FlashParams
    | MicrosoftMaiVoice21Params
    | InworldTts2Params
    | MireloSfx15Params
    | XaiTtsParams
    | HeygenVoice10Params
    | HeygenVoice10TurboFreeParams
    | HeygenVoice10TurboParams
    | GoogleGemini38FlashTtsParams
    | GoogleLyria3ClipParams
    | GoogleGemini38FlashLiteTtsParams
    | GoogleLyria4Params
    | GoogleLyria3ProParams
    | BytedanceSeedAudio15Params
    | BytedanceSeedAudio10Params
    | MinimaxSpeech28Params
    | MinimaxMusicCoverParams
    | MinimaxMusic26Params
    | MinimaxSpeech02Params
    | AceStepV15TurboParams
    | AceStepV15XlTurboParams
    | AceStepV15BaseParams
    | AceStepV15XlBaseParams
    | AceStepV15XlSftParams
)

# Every curated model's params for `caption`.
CaptionModelParams = (
    AlibabaQwen25Vl7bInstructParams
    | AlibabaQwen25Vl3bInstructParams
    | AlibabaQwenAudio31AsrFlashFiletransParams
    | MicrosoftMaiTranscribe25Params
    | OpenaiClipVitL14Params
    | MetaLlava16Mistral7bParams
    | GoogleGeminiTranscribe1Params
    | OpenAgeDetectionParams
    | Qwen25Vl7bAgeDetectorParams
    | VitAgeClassifierParams
)

# Every curated model's params for `controlNetPreprocess`.
ControlNetPreprocessModelParams = (
    ControlnetPreprocessLineartParams
    | ControlnetPreprocessTileParams
    | ControlnetPreprocessNormalbaeParams
    | ControlnetPreprocessLineartAnimeParams
    | ControlnetPreprocessMlsdParams
    | ControlnetPreprocessCannyParams
    | ControlnetPreprocessDepthParams
    | ControlnetPreprocessScribbleParams
    | ControlnetPreprocessSoftedgeParams
    | ControlnetPreprocessShuffleParams
    | ControlnetPreprocessOpenposeParams
    | ControlnetPreprocessSegParams
)

# Every curated model's params for `imageInference`.
ImageInferenceModelParams = (
    LumaUni1Params
    | LumaUni1MaxParams
    | BooguImage01EditTurboParams
    | BooguImage01EditParams
    | ViduQ1ImageParams
    | AlibabaQwenImage21TurboParams
    | AlibabaQwenImage21ProParams
    | AlibabaWan27ImageProParams
    | AlibabaQwenImage30Params
    | AlibabaQwenImageEdit2511Params
    | AlibabaQwenImageEditPlusParams
    | AlibabaQwenImage35Params
    | AlibabaWan25PreviewImageParams
    | AlibabaQwenImageLayeredParams
    | AlibabaQwenImage20ProParams
    | AlibabaWan27ImageParams
    | AlibabaQwenImage2512Params
    | AlibabaZImageParams
    | AlibabaQwenImageParams
    | AlibabaQwenImageEditParams
    | AlibabaWan26ImageParams
    | AlibabaQwenImage20Params
    | AlibabaZImageTurboParams
    | AlibabaQwenImage30ProParams
    | ExactlyPhotoBrightPulseParams
    | ExactlyPhotoWarmLightParams
    | ExactlyPhotoJourneyParams
    | ExactlyPhotoGrainFilmLookParams
    | ExactlyPhotoDistantRealityParams
    | ExactlyPhotoExtremeContrastParams
    | IdeogramObjectRemoverParams
    | Ideogram20RemixParams
    | Ideogram45PreciseEditParams
    | Ideogram20Params
    | Ideogram40Params
    | IdeogramLayerizeTextParams
    | Ideogram30RemixParams
    | Ideogram30ReplaceBackgroundParams
    | Ideogram45Params
    | Ideogram30ReframeParams
    | Ideogram2aParams
    | Ideogram40RemixParams
    | Ideogram30Params
    | Ideogram46PreciseEditParams
    | Ideogram2aRemixParams
    | Ideogram30EditParams
    | Ideogram46LayerizeParams
    | Ideogram46Params
    | Ideogram40qParams
    | RunwayGen4ImageTurboParams
    | RunwayGen4ImageParams
    | BflFlux11ProParams
    | BflFlux2Klein9bBaseParams
    | BflFlux2FlexParams
    | BflFluxEraseParams
    | BflFluxVirtualTryOnParams
    | BflFlux1KontextMaxParams
    | BflFlux2MaxParams
    | BflFlux3ImageKleinParams
    | BflFlux2Klein9bParams
    | BflFluxOutpaintingParams
    | BflFlux2Klein4bParams
    | BflFlux1FillProParams
    | BflFlux1ExpandProParams
    | BflFlux2Klein9bKvParams
    | BflFlux2DevParams
    | BflFlux1DevParams
    | BflFlux31ImageParams
    | BflFlux11ProUltraParams
    | BflFlux3ImageParams
    | BflFlux1SchnellParams
    | BflFlux1FillDevParams
    | BflFlux2ProParams
    | BflFlux1KontextProParams
    | BflFlux3ImageKleinBaseParams
    | BflFlux1KontextDevParams
    | BflFlux2Klein4bBaseParams
    | PrunaaiPImageIdeogramParams
    | PrunaaiPImageParams
    | PrunaaiPImageEditParams
    | PrunaaiPImage2Params
    | PrunaaiPImageTryOnParams
    | StabilityaiStableDiffusion3Params
    | StabilityaiStableDiffusionXlV10VaeFixParams
    | OpenaiGptImage25SunburstParams
    | OpenaiGptImage2Params
    | OpenaiGptImage25FlareParams
    | OpenaiGptImage26SunburstParams
    | OpenaiGptImage26FlareParams
    | XaiGrokImagineImageParams
    | XaiGrokImagineImage20Params
    | BaiduErnieImageParams
    | BaiduErnieImageTurboParams
    | RundiffusionJuggernautProFluxParams
    | RundiffusionJuggernautZFastParams
    | RundiffusionJuggernautZParams
    | RundiffusionJuggernautBaseFluxParams
    | RundiffusionJuggernautLightningFluxParams
    | MetaMuseImageParams
    | MetaMuseImage2Params
    | Krea2MediumTurboParams
    | Krea2MediumParams
    | Krea3Params
    | KreaFlux1KreaDevParams
    | Krea2RawParams
    | Krea2LargeParams
    | Krea2TurboParams
    | GoogleNanoBanana2LiteParams
    | GoogleNanoBanana2Params
    | GoogleGeminiNanoBanana3Params
    | GoogleNanoBananaParams
    | GoogleNanoBananaProParams
    | GoogleNanoBanana21Params
    | BytedanceSeedream50ProParams
    | BytedanceSeedream40Params
    | BytedanceSeedream45Params
    | BytedanceSeedream55Params
    | BytedanceSeedream50FlashParams
    | BytedanceSeedream50LiteParams
    | RecraftV41FlashParams
    | RecraftV4ProParams
    | RecraftV4StylesProParams
    | RecraftV41ProParams
    | RecraftV41Params
    | RecraftV4Params
    | RecraftV41UtilityParams
    | RecraftV41UtilityProParams
    | RecraftV4StylesParams
    | MinimaxH3ImageParams
    | MinimaxH3ImageHighspeedParams
    | BriaFibo20EditParams
    | BriaFiboLiteParams
    | BriaFiboEditToolsParams
    | BriaImageReplaceBackgroundParams
    | Bria32Params
    | BriaFibo20Params
    | KlingaiImage30Params
    | KlingaiImageO1Params
    | KlingaiImage40Params
    | KlingaiImageO3Params
    | SourcefulRiverflow25ProParams
    | SourcefulRiverflow20FastParams
    | SourcefulRiverflow25FastParams
    | SourcefulRiverflow20ProParams
    | Kandinsky50ImageLiteParams
    | Flux1DevSrpoParams
    | TwinflowZImageTurboParams
    | ObjectEraserParams
    | HidreamI1FastParams
    | HidreamI1FullParams
    | HidreamI1DevParams
    | TencentHyImage35Params
)

# Every curated model's params for `imageMasking`.
ImageMaskingModelParams = (
    MediapipeFaceMeshParams
    | Yolov8nFaceParams
    | Yolov8nHandParams
    | MediapipeNoseMeshParams
    | MediapipeNoseLipsMeshParams
    | Yolov8sFaceParams
    | Yolov8sPersonSegParams
    | MediapipeEyesMeshParams
    | MediapipeFaceMeshEyesOnlyParams
    | MediapipeFaceShortParams
    | MediapipeNoseEyesMeshParams
    | MediapipeEyesLipsMeshParams
    | MediapipeLipsMeshParams
    | Yolov8nPersonSegParams
    | MediapipeFaceFullParams
)

# Every curated model's params for `promptEnhance`.
PromptEnhanceModelParams = (
    Llama318bPromptEnhancerParams
)

# Every curated model's params for `removeBackground`.
RemoveBackgroundModelParams = (
    IdeogramRemoveBackgroundParams
    | RecraftRemoveBackgroundParams
    | BriaRmbgV20Params
    | BriaVideoBackgroundRemovalParams
    | BriaRmbg30Params
    | BirefnetMassiveTrDis5kTrTesParams
    | BirefnetV1BaseParams
    | BirefnetV1BaseCodParams
    | BirefnetDisParams
    | BirefnetGeneralResolution512x512Fp16Params
    | BirefnetMattingParams
    | RembgV14Params
    | BirefnetGeneralParams
    | BirefnetPortraitParams
    | BirefnetHrsodDhuParams
)

# Every curated model's params for `textInference`.
TextInferenceModelParams = (
    ZaiGlm51Params
    | OpenaiGpt54ProParams
    | OpenaiGpt54MiniParams
    | OpenaiGpt54NanoParams
    | OpenaiGpt55Params
    | OpenaiGpt54Params
    | XaiGrok43Params
    | GoogleGemini35FlashParams
    | GoogleGemini31FlashLiteParams
    | GoogleGemini31ProParams
    | GoogleGemini3FlashParams
    | AnthropicClaudeHaiku45Params
    | AnthropicClaudeOpus48Params
    | AnthropicClaudeOpus47Params
    | AnthropicClaudeFable5Params
    | AnthropicClaudeSonnet46Params
    | MinimaxM3Params
)

# Every curated model's params for `tools`.
ToolsModelParams = (
    FfmpegParams
)

# Every curated model's params for `training`.
TrainingModelParams = (
    ExactlyIllustrativeTrainingParams
    | RunwareZImageStyleLoraTrainingParams
    | RunwareQwenImageStyleLoraTrainingParams
    | RunwareFlux2Klein9bStyleLoraTrainingParams
    | RunwareFlux1DevStyleLoraTrainingParams
    | RunwareFlux2Klein4bStyleLoraTrainingParams
)

# Every curated model's params for `upscale`.
UpscaleModelParams = (
    BflFlux3UpscalerParams
    | TopazlabsProteus4Params
    | TopazlabsStarlight27Params
    | TopazlabsStarlightPrecise25Params
    | TopazlabsWonder35Params
    | TopazlabsFaceRecovery3Params
    | TopazlabsWonder4Params
    | PrunaaiPVideoUpscaleParams
    | PrunaaiPImageUpscaleParams
    | BytedanceVideoEnhancementProParams
    | BytedanceVideoUpscalerParams
    | BytedanceVideoEnhancementStandardParams
    | BriaVideoIncreaseResolutionParams
    | BriaImageIncreaseResolutionParams
    | ClarityParams
    | SwinirParams
    | CcsrParams
    | RealEsrganParams
    | StableDiffusionLatentUpscalerParams
)

# Every curated model's params for `vectorize`.
VectorizeModelParams = (
    IdeogramVector10Params
    | RecraftVectorizeParams
    | RecraftV4VectorParams
    | RecraftV4StylesProVectorParams
    | RecraftV4StylesVectorParams
    | RecraftV4ProVectorParams
    | PicsartImageVectorizerParams
)

# Every curated model's params for `videoInference`.
VideoInferenceModelParams = (
    SkyworkSkyreelsV4Params
    | LumaRay32Params
    | ViduQ2ProParams
    | ViduQ3Params
    | ViduQ3TurboParams
    | Vidu20Params
    | ViduQ1ClassicParams
    | ViduQ4PreviewParams
    | ViduQ1Params
    | ViduQ2TurboParams
    | AlibabaWan26FlashParams
    | AlibabaHappywanPrimeParams
    | AlibabaWan30PrimeParams
    | AlibabaWan25PreviewParams
    | AlibabaWan30Params
    | AlibabaHappywanParams
    | AlibabaWan26Params
    | AlibabaHappyhorse11Params
    | AlibabaWan27Params
    | AlibabaHappyhorse10Params
    | CreatifyAuroraV1FastParams
    | CreatifyAuroraV1Params
    | RunwayGen45Params
    | RunwayAleph20Params
    | RunwayGen4TurboParams
    | BflFlux31VideoParams
    | BflFlux3VideoParams
    | BflFluxVideoEditFastParams
    | TopazlabsChronos2Params
    | TopazlabsApollo8Params
    | TopazlabsChronosFast3Params
    | TopazlabsHyperionBitDepth3Params
    | TopazlabsApolloFast2Params
    | TopazlabsAion1Params
    | TopazlabsHyperionHdr3Params
    | PrunaaiPVideoEditParams
    | PrunaaiPVideoParams
    | PrunaaiPVideo2ProLipsyncParams
    | PrunaaiPVideo2Params
    | PrunaaiPVideoAvatarParams
    | PrunaaiPVideoReplaceParams
    | PrunaaiPVideo2ProParams
    | PrunaaiPVideo2ProReplaceParams
    | PrunaaiPVideoAnimateParams
    | PrunaaiPVideo2ProAvatarParams
    | PixverseV7Params
    | PixverseV4Params
    | PixverseV45Params
    | PixverseV55Params
    | PixverseV56Params
    | PixverseV6Params
    | PixverseV5Params
    | PixverseV35Params
    | PixverseLipsyncParams
    | PixverseV5FastParams
    | PixverseModifyParams
    | PixverseV6MaxParams
    | XaiGrokImagineVideo15Params
    | XaiGrokImagineVideo15LiteParams
    | XaiGrokImagineVideoParams
    | LightricksLtxReframeParams
    | LightricksLtx25FastParams
    | LightricksLtx2Params
    | LightricksLtxCompositingParams
    | LightricksLtx23Params
    | LightricksLtx25ProParams
    | LightricksLtx23ProParams
    | LightricksLtx23FastParams
    | LightricksLtxShotEditParams
    | MetaMuseVideo2Params
    | Sync3Params
    | SyncLipsync2Params
    | SyncLipsync2ProParams
    | SyncReact1Params
    | HeygenAvatarIvParams
    | HeygenVideoTranslate10Params
    | HeygenVideo10Params
    | HeygenVideoAgentParams
    | HeygenAvatar6Params
    | HeygenAvatarVParams
    | HeygenAvatar6TurboParams
    | GoogleVeo31LiteParams
    | GoogleVeo31Params
    | GoogleGeminiOmniFlash12Params
    | GoogleVeo31FastParams
    | BytedanceSeedance25FlashParams
    | BytedanceSeedance26FlashParams
    | BytedanceSeedance20MiniParams
    | BytedanceSeedance20Params
    | BytedanceSeedance10ProFastParams
    | BytedanceSeedance26Params
    | BytedanceSeedance25Params
    | BytedanceOmnihuman1Params
    | BytedanceSeedance10ProParams
    | BytedanceOmnihuman15Params
    | BytedanceSeedance20FastParams
    | MinimaxHailuo23Params
    | MinimaxH3Params
    | MinimaxH3MaxTurboParams
    | Minimax01DirectorParams
    | MinimaxH3HighspeedParams
    | MinimaxHailuo02Params
    | Minimax01Params
    | MinimaxH3MaxParams
    | MinimaxH3FastParams
    | MinimaxH3LiteParams
    | MinimaxHailuo23FastParams
    | Minimax01LiveParams
    | BriaVideoEraserParams
    | KlingaiVideo30Omni4kParams
    | KlingaiAvatar20StandardParams
    | KlingaiVideo30TurboParams
    | KlingaiLipSyncParams
    | KlingaiVideoO1ProParams
    | KlingaiVideo26StandardParams
    | KlingaiVideo40FlashParams
    | KlingaiVideo304kParams
    | KlingaiVideoO1StandardParams
    | KlingaiVideo30OmniStandardParams
    | Klingai25TurboProParams
    | KlingaiVideo30StandardParams
    | KlingaiVideo30OmniProParams
    | KlingaiVideo30ProParams
    | KlingaiVideo40Params
    | Klingai25TurboStandardParams
    | KlingaiAvatar20ProParams
    | KlingaiVideo26ProParams
    | KlingaiVideo45PreviewParams
    | VeedFabric10HostedParams
)

# Every curated model's params for `worldInference`.
WorldInferenceModelParams = (
    AlibabaHappyoyster15AdventureParams
)


# ----------------------------------------------------------- registry data

models: dict[str, ModelEntry] = {
    "alibaba:happyhorse@1.0": ModelEntry(task_type="videoInference", id="alibaba-happyhorse-1-0"),
    "alibaba:happyhorse@1.1": ModelEntry(task_type="videoInference", id="alibaba-happyhorse-1-1"),
    "alibaba:happyoyster@1.5-adventure": ModelEntry(task_type="worldInference", id="alibaba-happyoyster-1-5-adventure"),
    "alibaba:happywan@0": ModelEntry(task_type="videoInference", id="alibaba-happywan"),
    "alibaba:happywan@prime": ModelEntry(task_type="videoInference", id="alibaba-happywan-prime"),
    "alibaba:qwen-audio@3.1-asr-flash-filetrans": ModelEntry(task_type="caption", id="alibaba-qwen-audio-3-1-asr-flash-filetrans"),
    "alibaba:qwen-audio@3.1-tts-flash": ModelEntry(task_type="audioInference", id="alibaba-qwen-audio-3-1-tts-flash"),
    "alibaba:qwen-audio@3.1-tts-next": ModelEntry(task_type="audioInference", id="alibaba-qwen-audio-3-1-tts-next"),
    "alibaba:qwen-audio@3.1-tts-plus": ModelEntry(task_type="audioInference", id="alibaba-qwen-audio-3-1-tts-plus"),
    "alibaba:qwen-image-edit@2511": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-edit-2511"),
    "alibaba:qwen-image@2.0": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-2-0"),
    "alibaba:qwen-image@2.0-pro": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-2-0-pro"),
    "alibaba:qwen-image@2.1-pro": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-2-1-pro"),
    "alibaba:qwen-image@2.1-turbo": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-2-1-turbo"),
    "alibaba:qwen-image@2512": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-2512"),
    "alibaba:qwen-image@3.0": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-3-0"),
    "alibaba:qwen-image@3.0-pro": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-3-0-pro"),
    "alibaba:qwen-image@3.5": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-3-5"),
    "alibaba:qwen-image@layered": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-layered"),
    "alibaba:qwen@3-tts-1.7b-base": ModelEntry(task_type="audioInference", id="alibaba-qwen3-tts-1-7b-base"),
    "alibaba:qwen@3-tts-1.7b-customvoice": ModelEntry(task_type="audioInference", id="alibaba-qwen3-tts-1-7b-customvoice"),
    "alibaba:qwen@3-tts-1.7b-voicedesign": ModelEntry(task_type="audioInference", id="alibaba-qwen3-tts-1-7b-voicedesign"),
    "alibaba:wan@2.6": ModelEntry(task_type="videoInference", id="alibaba-wan2-6"),
    "alibaba:wan@2.6-flash": ModelEntry(task_type="videoInference", id="alibaba-wan2-6-flash"),
    "alibaba:wan@2.6-image": ModelEntry(task_type="imageInference", id="alibaba-wan2-6-image"),
    "alibaba:wan@2.7": ModelEntry(task_type="videoInference", id="alibaba-wan2-7"),
    "alibaba:wan@2.7-image": ModelEntry(task_type="imageInference", id="alibaba-wan2-7-image"),
    "alibaba:wan@2.7-image-pro": ModelEntry(task_type="imageInference", id="alibaba-wan2-7-image-pro"),
    "alibaba:wan@3.0": ModelEntry(task_type="videoInference", id="alibaba-wan3-0"),
    "alibaba:wan@3.0-prime": ModelEntry(task_type="videoInference", id="alibaba-wan3-0-prime"),
    "anthropic:claude@fable-5": ModelEntry(task_type="textInference", id="anthropic-claude-fable-5"),
    "anthropic:claude@haiku-4.5": ModelEntry(task_type="textInference", id="anthropic-claude-haiku-4-5"),
    "anthropic:claude@opus-4.7": ModelEntry(task_type="textInference", id="anthropic-claude-opus-4-7"),
    "anthropic:claude@opus-4.8": ModelEntry(task_type="textInference", id="anthropic-claude-opus-4-8"),
    "anthropic:claude@sonnet-4.6": ModelEntry(task_type="textInference", id="anthropic-claude-sonnet-4-6"),
    "baidu:ernie-image@0": ModelEntry(task_type="imageInference", id="baidu-ernie-image"),
    "baidu:ernie-image@turbo": ModelEntry(task_type="imageInference", id="baidu-ernie-image-turbo"),
    "bfl:1@2": ModelEntry(task_type="imageInference", id="bfl-flux-1-fill-pro"),
    "bfl:1@3": ModelEntry(task_type="imageInference", id="bfl-flux-1-expand-pro"),
    "bfl:2@1": ModelEntry(task_type="imageInference", id="bfl-flux-1-1-pro"),
    "bfl:2@2": ModelEntry(task_type="imageInference", id="bfl-flux-1-1-pro-ultra"),
    "bfl:3@1": ModelEntry(task_type="imageInference", id="bfl-flux-1-kontext-pro"),
    "bfl:4@1": ModelEntry(task_type="imageInference", id="bfl-flux-1-kontext-max"),
    "bfl:5@1": ModelEntry(task_type="imageInference", id="bfl-flux-2-pro"),
    "bfl:6@1": ModelEntry(task_type="imageInference", id="bfl-flux-2-flex"),
    "bfl:7@1": ModelEntry(task_type="imageInference", id="bfl-flux-2-max"),
    "bfl:flux@3-image": ModelEntry(task_type="imageInference", id="bfl-flux-3-image"),
    "bfl:flux@3-image-klein": ModelEntry(task_type="imageInference", id="bfl-flux-3-image-klein"),
    "bfl:flux@3-image-klein-base": ModelEntry(task_type="imageInference", id="bfl-flux-3-image-klein-base"),
    "bfl:flux@3-video": ModelEntry(task_type="videoInference", id="bfl-flux-3-video"),
    "bfl:flux@3.1-image": ModelEntry(task_type="imageInference", id="bfl-flux-3-1-image"),
    "bfl:flux@3.1-video": ModelEntry(task_type="videoInference", id="bfl-flux-3-1-video"),
    "bfl:flux@erase": ModelEntry(task_type="imageInference", id="bfl-flux-erase"),
    "bfl:flux@outpainting": ModelEntry(task_type="imageInference", id="bfl-flux-outpainting"),
    "bfl:flux@video-edit-fast": ModelEntry(task_type="videoInference", id="bfl-flux-video-edit-fast"),
    "bfl:flux@video-upscale": ModelEntry(task_type="upscale", id="bfl-flux-3-upscaler"),
    "bfl:flux@vto": ModelEntry(task_type="imageInference", id="bfl-flux-virtual-try-on"),
    "boogu:image@0.1-edit": ModelEntry(task_type="imageInference", id="boogu-image-0-1-edit"),
    "boogu:image@0.1-edit-turbo": ModelEntry(task_type="imageInference", id="boogu-image-0-1-edit-turbo"),
    "bria:10@1": ModelEntry(task_type="imageInference", id="bria-3-2"),
    "bria:11@1": ModelEntry(task_type="imageInference", id="bria-image-replace-background"),
    "bria:20@1": ModelEntry(task_type="imageInference", id="bria-fibo-2-0"),
    "bria:20@3": ModelEntry(task_type="imageInference", id="bria-fibo-lite"),
    "bria:21@1": ModelEntry(task_type="imageInference", id="bria-fibo-2-0-edit"),
    "bria:21@2": ModelEntry(task_type="imageInference", id="bria-fibo-edit-tools"),
    "bria:2@1": ModelEntry(task_type="removeBackground", id="bria-rmbg-v2-0"),
    "bria:50@1": ModelEntry(task_type="upscale", id="bria-video-increase-resolution"),
    "bria:51@1": ModelEntry(task_type="removeBackground", id="bria-video-background-removal"),
    "bria:52@1": ModelEntry(task_type="upscale", id="bria-image-increase-resolution"),
    "bria:60@1": ModelEntry(task_type="videoInference", id="bria-video-eraser"),
    "bria:rmbg@3.0": ModelEntry(task_type="removeBackground", id="bria-rmbg-3-0"),
    "bytedance:2@1": ModelEntry(task_type="videoInference", id="bytedance-seedance-1-0-pro"),
    "bytedance:2@2": ModelEntry(task_type="videoInference", id="bytedance-seedance-1-0-pro-fast"),
    "bytedance:50@1": ModelEntry(task_type="upscale", id="bytedance-video-upscaler"),
    "bytedance:5@0": ModelEntry(task_type="imageInference", id="bytedance-seedream-4-0"),
    "bytedance:5@1": ModelEntry(task_type="videoInference", id="bytedance-omnihuman-1"),
    "bytedance:5@2": ModelEntry(task_type="videoInference", id="bytedance-omnihuman-1-5"),
    "bytedance:seed-audio@1.0": ModelEntry(task_type="audioInference", id="bytedance-seed-audio-1-0"),
    "bytedance:seed-audio@1.5": ModelEntry(task_type="audioInference", id="bytedance-seed-audio-1-5"),
    "bytedance:seed3d@3.0": ModelEntry(task_type="3dInference", id="bytedance-seed3d-3-0"),
    "bytedance:seedance@2.0": ModelEntry(task_type="videoInference", id="bytedance-seedance-2-0"),
    "bytedance:seedance@2.0-fast": ModelEntry(task_type="videoInference", id="bytedance-seedance-2-0-fast"),
    "bytedance:seedance@2.0-mini": ModelEntry(task_type="videoInference", id="bytedance-seedance-2-0-mini"),
    "bytedance:seedance@2.5": ModelEntry(task_type="videoInference", id="bytedance-seedance-2-5"),
    "bytedance:seedance@2.5-flash": ModelEntry(task_type="videoInference", id="bytedance-seedance-2-5-flash"),
    "bytedance:seedance@2.6": ModelEntry(task_type="videoInference", id="bytedance-seedance-2-6"),
    "bytedance:seedance@2.6-flash": ModelEntry(task_type="videoInference", id="bytedance-seedance-2-6-flash"),
    "bytedance:seedream@4.5": ModelEntry(task_type="imageInference", id="bytedance-seedream-4-5"),
    "bytedance:seedream@5.0-flash": ModelEntry(task_type="imageInference", id="bytedance-seedream-5-0-flash"),
    "bytedance:seedream@5.0-lite": ModelEntry(task_type="imageInference", id="bytedance-seedream-5-0-lite"),
    "bytedance:seedream@5.0-pro": ModelEntry(task_type="imageInference", id="bytedance-seedream-5-0-pro"),
    "bytedance:seedream@5.5": ModelEntry(task_type="imageInference", id="bytedance-seedream-5-5"),
    "bytedance:video-enhancement@pro": ModelEntry(task_type="upscale", id="bytedance-video-enhancement-pro"),
    "bytedance:video-enhancement@standard": ModelEntry(task_type="upscale", id="bytedance-video-enhancement-standard"),
    "civitai:101055@128078": ModelEntry(task_type="imageInference", id="stabilityai-stable-diffusion-xl-v1-0-vae-fix"),
    "creatify:aurora@0": ModelEntry(task_type="videoInference", id="creatify-aurora-v1"),
    "creatify:aurora@fast": ModelEntry(task_type="videoInference", id="creatify-aurora-v1-fast"),
    "exactly:illustrative@training": ModelEntry(task_type="training", id="exactly-illustrative-training"),
    "exactly:photo@bright-pulse": ModelEntry(task_type="imageInference", id="exactly-photo-bright-pulse"),
    "exactly:photo@distant-reality": ModelEntry(task_type="imageInference", id="exactly-photo-distant-reality"),
    "exactly:photo@extreme-contrast": ModelEntry(task_type="imageInference", id="exactly-photo-extreme-contrast"),
    "exactly:photo@grain-film-look": ModelEntry(task_type="imageInference", id="exactly-photo-grain-film-look"),
    "exactly:photo@journey": ModelEntry(task_type="imageInference", id="exactly-photo-journey"),
    "exactly:photo@warm-light": ModelEntry(task_type="imageInference", id="exactly-photo-warm-light"),
    "fishaudio:drama@3": ModelEntry(task_type="audioInference", id="fish-audio-drama-3"),
    "fishaudio:s2.1@pro": ModelEntry(task_type="audioInference", id="fish-audio-s2-1-pro"),
    "fishaudio:s3@pro": ModelEntry(task_type="audioInference", id="fish-audio-s3-pro"),
    "google:3@2": ModelEntry(task_type="videoInference", id="google-veo-3-1"),
    "google:3@3": ModelEntry(task_type="videoInference", id="google-veo-3-1-fast"),
    "google:4@1": ModelEntry(task_type="imageInference", id="google-nano-banana"),
    "google:4@2": ModelEntry(task_type="imageInference", id="google-nano-banana-pro"),
    "google:4@3": ModelEntry(task_type="imageInference", id="google-nano-banana-2"),
    "google:gemini-nano-banana@3": ModelEntry(task_type="imageInference", id="google-gemini-nano-banana-3"),
    "google:gemini-transcribe@1": ModelEntry(task_type="caption", id="google-gemini-transcribe-1"),
    "google:gemini@3-flash": ModelEntry(task_type="textInference", id="google-gemini-3-flash"),
    "google:gemini@3.1-flash-lite": ModelEntry(task_type="textInference", id="google-gemini-3-1-flash-lite"),
    "google:gemini@3.1-pro": ModelEntry(task_type="textInference", id="google-gemini-3-1-pro"),
    "google:gemini@3.5-flash": ModelEntry(task_type="textInference", id="google-gemini-3-5-flash"),
    "google:gemini@3.8-flash-lite-tts": ModelEntry(task_type="audioInference", id="google-gemini-3-8-flash-lite-tts"),
    "google:gemini@3.8-flash-tts": ModelEntry(task_type="audioInference", id="google-gemini-3-8-flash-tts"),
    "google:gemini@omni-flash-1.2": ModelEntry(task_type="videoInference", id="google-gemini-omni-flash-1-2"),
    "google:lyria@3-clip": ModelEntry(task_type="audioInference", id="google-lyria-3-clip"),
    "google:lyria@3-pro": ModelEntry(task_type="audioInference", id="google-lyria-3-pro"),
    "google:lyria@4": ModelEntry(task_type="audioInference", id="google-lyria-4"),
    "google:nano-banana@2-lite": ModelEntry(task_type="imageInference", id="google-nano-banana-2-lite"),
    "google:nano-banana@2.1": ModelEntry(task_type="imageInference", id="google-nano-banana-2-1"),
    "google:veo@3.1-lite": ModelEntry(task_type="videoInference", id="google-veo-3-1-lite"),
    "heygen:avatar@4": ModelEntry(task_type="videoInference", id="heygen-avatar-iv"),
    "heygen:avatar@5": ModelEntry(task_type="videoInference", id="heygen-avatar-v"),
    "heygen:avatar@6": ModelEntry(task_type="videoInference", id="heygen-avatar-6"),
    "heygen:avatar@6-turbo": ModelEntry(task_type="videoInference", id="heygen-avatar-6-turbo"),
    "heygen:video-agent@0": ModelEntry(task_type="videoInference", id="heygen-video-agent"),
    "heygen:video-translate@1.0": ModelEntry(task_type="videoInference", id="heygen-video-translate-1-0"),
    "heygen:video@1.0": ModelEntry(task_type="videoInference", id="heygen-video-1-0"),
    "heygen:voice@1.0": ModelEntry(task_type="audioInference", id="heygen-voice-1-0"),
    "heygen:voice@1.0-turbo": ModelEntry(task_type="audioInference", id="heygen-voice-1-0-turbo"),
    "heygen:voice@1.0-turbo-free": ModelEntry(task_type="audioInference", id="heygen-voice-1-0-turbo-free"),
    "hyper3d:rodin@gen-2": ModelEntry(task_type="3dInference", id="hyper3d-rodin-gen-2"),
    "hyper3d:rodin@gen-2.5": ModelEntry(task_type="3dInference", id="hyper3d-rodin-gen-2-5"),
    "hyper3d:smart-low-poly@0": ModelEntry(task_type="3dInference", id="hyper3d-smart-low-poly"),
    "ideogram:2@1": ModelEntry(task_type="imageInference", id="ideogram-2a"),
    "ideogram:2@2": ModelEntry(task_type="imageInference", id="ideogram-2a-remix"),
    "ideogram:3@1": ModelEntry(task_type="imageInference", id="ideogram-2-0"),
    "ideogram:3@2": ModelEntry(task_type="imageInference", id="ideogram-2-0-remix"),
    "ideogram:4.5@0": ModelEntry(task_type="imageInference", id="ideogram-4-5"),
    "ideogram:4.5@precise-edit": ModelEntry(task_type="imageInference", id="ideogram-4-5-precise-edit"),
    "ideogram:4.6@0": ModelEntry(task_type="imageInference", id="ideogram-4-6"),
    "ideogram:4.6@layerize": ModelEntry(task_type="imageInference", id="ideogram-4-6-layerize"),
    "ideogram:4.6@precise-edit": ModelEntry(task_type="imageInference", id="ideogram-4-6-precise-edit"),
    "ideogram:4@0": ModelEntry(task_type="imageInference", id="ideogram-4-0"),
    "ideogram:4@1": ModelEntry(task_type="imageInference", id="ideogram-3-0"),
    "ideogram:4@2": ModelEntry(task_type="imageInference", id="ideogram-3-0-remix"),
    "ideogram:4@3": ModelEntry(task_type="imageInference", id="ideogram-3-0-edit"),
    "ideogram:4@4": ModelEntry(task_type="imageInference", id="ideogram-3-0-reframe"),
    "ideogram:4@5": ModelEntry(task_type="imageInference", id="ideogram-3-0-replace-background"),
    "ideogram:4@q": ModelEntry(task_type="imageInference", id="ideogram-4-0q"),
    "ideogram:4@remix": ModelEntry(task_type="imageInference", id="ideogram-4-0-remix"),
    "ideogram:layerize-text@0": ModelEntry(task_type="imageInference", id="ideogram-layerize-text"),
    "ideogram:object-remover@0": ModelEntry(task_type="imageInference", id="ideogram-object-remover"),
    "ideogram:remove-background@0": ModelEntry(task_type="removeBackground", id="ideogram-remove-background"),
    "ideogram:vector@1.0": ModelEntry(task_type="vectorize", id="ideogram-vector-1-0"),
    "inworld:tts@2": ModelEntry(task_type="audioInference", id="inworld-tts-2"),
    "klingai:6@0": ModelEntry(task_type="videoInference", id="klingai-2-5-turbo-standard"),
    "klingai:6@1": ModelEntry(task_type="videoInference", id="klingai-2-5-turbo-pro"),
    "klingai:7@1": ModelEntry(task_type="videoInference", id="klingai-lip-sync"),
    "klingai:avatar@2.0-pro": ModelEntry(task_type="videoInference", id="klingai-avatar-2-0-pro"),
    "klingai:avatar@2.0-standard": ModelEntry(task_type="videoInference", id="klingai-avatar-2-0-standard"),
    "klingai:kling-image@3": ModelEntry(task_type="imageInference", id="klingai-image-3-0"),
    "klingai:kling-image@4.0": ModelEntry(task_type="imageInference", id="klingai-image-4-0"),
    "klingai:kling-image@o1": ModelEntry(task_type="imageInference", id="klingai-image-o1"),
    "klingai:kling-image@o3": ModelEntry(task_type="imageInference", id="klingai-image-o3"),
    "klingai:kling-video@2.6-pro": ModelEntry(task_type="videoInference", id="klingai-video-2-6-pro"),
    "klingai:kling-video@2.6-standard": ModelEntry(task_type="videoInference", id="klingai-video-2-6-standard"),
    "klingai:kling-video@3-4k": ModelEntry(task_type="videoInference", id="klingai-video-3-0-4k"),
    "klingai:kling-video@3-pro": ModelEntry(task_type="videoInference", id="klingai-video-3-0-pro"),
    "klingai:kling-video@3-standard": ModelEntry(task_type="videoInference", id="klingai-video-3-0-standard"),
    "klingai:kling-video@3.0-turbo": ModelEntry(task_type="videoInference", id="klingai-video-3-0-turbo"),
    "klingai:kling-video@4.0": ModelEntry(task_type="videoInference", id="klingai-video-4-0"),
    "klingai:kling-video@4.0-flash": ModelEntry(task_type="videoInference", id="klingai-video-4-0-flash"),
    "klingai:kling-video@4.5-preview": ModelEntry(task_type="videoInference", id="klingai-video-4-5-preview"),
    "klingai:kling-video@o3-4k": ModelEntry(task_type="videoInference", id="klingai-video-3-0-omni-4k"),
    "klingai:kling-video@o3-pro": ModelEntry(task_type="videoInference", id="klingai-video-3-0-omni-pro"),
    "klingai:kling-video@o3-standard": ModelEntry(task_type="videoInference", id="klingai-video-3-0-omni-standard"),
    "klingai:kling@o1": ModelEntry(task_type="videoInference", id="klingai-video-o1-pro"),
    "klingai:kling@o1-standard": ModelEntry(task_type="videoInference", id="klingai-video-o1-standard"),
    "krea:krea@2-large": ModelEntry(task_type="imageInference", id="krea-2-large"),
    "krea:krea@2-medium": ModelEntry(task_type="imageInference", id="krea-2-medium"),
    "krea:krea@2-medium-turbo": ModelEntry(task_type="imageInference", id="krea-2-medium-turbo"),
    "krea:krea@2-raw": ModelEntry(task_type="imageInference", id="krea-2-raw"),
    "krea:krea@2-turbo": ModelEntry(task_type="imageInference", id="krea-2-turbo"),
    "krea:krea@3": ModelEntry(task_type="imageInference", id="krea-3"),
    "lightricks:ltx@2": ModelEntry(task_type="videoInference", id="lightricks-ltx-2"),
    "lightricks:ltx@2.3": ModelEntry(task_type="videoInference", id="lightricks-ltx-2-3"),
    "lightricks:ltx@2.3-fast": ModelEntry(task_type="videoInference", id="lightricks-ltx-2-3-fast"),
    "lightricks:ltx@2.3-pro": ModelEntry(task_type="videoInference", id="lightricks-ltx-2-3-pro"),
    "lightricks:ltx@2.5-fast": ModelEntry(task_type="videoInference", id="lightricks-ltx-2-5-fast"),
    "lightricks:ltx@2.5-pro": ModelEntry(task_type="videoInference", id="lightricks-ltx-2-5-pro"),
    "lightricks:ltx@compositing": ModelEntry(task_type="videoInference", id="lightricks-ltx-compositing"),
    "lightricks:ltx@reframe": ModelEntry(task_type="videoInference", id="lightricks-ltx-reframe"),
    "lightricks:ltx@shot-edit": ModelEntry(task_type="videoInference", id="lightricks-ltx-shot-edit"),
    "luma:ray@3.2": ModelEntry(task_type="videoInference", id="luma-ray3-2"),
    "luma:uni@1": ModelEntry(task_type="imageInference", id="luma-uni-1"),
    "luma:uni@1-max": ModelEntry(task_type="imageInference", id="luma-uni-1-max"),
    "meshy:meshy@6": ModelEntry(task_type="3dInference", id="meshy-6"),
    "meshy:meshy@7.5": ModelEntry(task_type="3dInference", id="meshy-7-5"),
    "meta:muse@image": ModelEntry(task_type="imageInference", id="meta-muse-image"),
    "meta:muse@image-2": ModelEntry(task_type="imageInference", id="meta-muse-image-2"),
    "meta:muse@video-2": ModelEntry(task_type="videoInference", id="meta-muse-video-2"),
    "meta:sam@3d": ModelEntry(task_type="3dInference", id="meta-sam-3d-objects"),
    "microsoft:mai-transcribe@2.5": ModelEntry(task_type="caption", id="microsoft-mai-transcribe-2-5"),
    "microsoft:mai-voice@2.1": ModelEntry(task_type="audioInference", id="microsoft-mai-voice-2-1"),
    "microsoft:mai-voice@2.1-flash": ModelEntry(task_type="audioInference", id="microsoft-mai-voice-2-1-flash"),
    "microsoft:trellis-2@4b": ModelEntry(task_type="3dInference", id="microsoft-trellis-2"),
    "minimax:1@1": ModelEntry(task_type="videoInference", id="minimax-01"),
    "minimax:2@1": ModelEntry(task_type="videoInference", id="minimax-01-director"),
    "minimax:2@3": ModelEntry(task_type="videoInference", id="minimax-01-live"),
    "minimax:3@1": ModelEntry(task_type="videoInference", id="minimax-hailuo-02"),
    "minimax:4@1": ModelEntry(task_type="videoInference", id="minimax-hailuo-2-3"),
    "minimax:4@2": ModelEntry(task_type="videoInference", id="minimax-hailuo-2-3-fast"),
    "minimax:h3@0": ModelEntry(task_type="videoInference", id="minimax-h3"),
    "minimax:h3@fast": ModelEntry(task_type="videoInference", id="minimax-h3-fast"),
    "minimax:h3@highspeed": ModelEntry(task_type="videoInference", id="minimax-h3-highspeed"),
    "minimax:h3@image": ModelEntry(task_type="imageInference", id="minimax-h3-image"),
    "minimax:h3@image-highspeed": ModelEntry(task_type="imageInference", id="minimax-h3-image-highspeed"),
    "minimax:h3@lite": ModelEntry(task_type="videoInference", id="minimax-h3-lite"),
    "minimax:h3@max": ModelEntry(task_type="videoInference", id="minimax-h3-max"),
    "minimax:h3@max-turbo": ModelEntry(task_type="videoInference", id="minimax-h3-max-turbo"),
    "minimax:m3@0": ModelEntry(task_type="textInference", id="minimax-m3"),
    "minimax:music@2.6": ModelEntry(task_type="audioInference", id="minimax-music-2-6"),
    "minimax:music@cover": ModelEntry(task_type="audioInference", id="minimax-music-cover"),
    "minimax:speech@02": ModelEntry(task_type="audioInference", id="minimax-speech-02"),
    "minimax:speech@2.8": ModelEntry(task_type="audioInference", id="minimax-speech-2-8"),
    "mirelo:1@1": ModelEntry(task_type="audioInference", id="mirelo-sfx-1-5"),
    "openai:gpt-image@2": ModelEntry(task_type="imageInference", id="openai-gpt-image-2"),
    "openai:gpt-image@2.5-flare": ModelEntry(task_type="imageInference", id="openai-gpt-image-2-5-flare"),
    "openai:gpt-image@2.5-sunburst": ModelEntry(task_type="imageInference", id="openai-gpt-image-2-5-sunburst"),
    "openai:gpt-image@2.6-flare": ModelEntry(task_type="imageInference", id="openai-gpt-image-2-6-flare"),
    "openai:gpt-image@2.6-sunburst": ModelEntry(task_type="imageInference", id="openai-gpt-image-2-6-sunburst"),
    "openai:gpt@5.4": ModelEntry(task_type="textInference", id="openai-gpt-5-4"),
    "openai:gpt@5.4-mini": ModelEntry(task_type="textInference", id="openai-gpt-5-4-mini"),
    "openai:gpt@5.4-nano": ModelEntry(task_type="textInference", id="openai-gpt-5-4-nano"),
    "openai:gpt@5.4-pro": ModelEntry(task_type="textInference", id="openai-gpt-5-4-pro"),
    "openai:gpt@5.5": ModelEntry(task_type="textInference", id="openai-gpt-5-5"),
    "picsart:1@1": ModelEntry(task_type="vectorize", id="picsart-image-vectorizer"),
    "pixverse:1@1": ModelEntry(task_type="videoInference", id="pixverse-v3-5"),
    "pixverse:1@2": ModelEntry(task_type="videoInference", id="pixverse-v4"),
    "pixverse:1@3": ModelEntry(task_type="videoInference", id="pixverse-v4-5"),
    "pixverse:1@5": ModelEntry(task_type="videoInference", id="pixverse-v5"),
    "pixverse:1@5-fast": ModelEntry(task_type="videoInference", id="pixverse-v5-fast"),
    "pixverse:1@6": ModelEntry(task_type="videoInference", id="pixverse-v5-5"),
    "pixverse:1@7": ModelEntry(task_type="videoInference", id="pixverse-v5-6"),
    "pixverse:1@8": ModelEntry(task_type="videoInference", id="pixverse-v6"),
    "pixverse:lipsync@1": ModelEntry(task_type="videoInference", id="pixverse-lipsync"),
    "pixverse:modify@0": ModelEntry(task_type="videoInference", id="pixverse-modify"),
    "pixverse:pixverse@6-max": ModelEntry(task_type="videoInference", id="pixverse-v6-max"),
    "pixverse:pixverse@7": ModelEntry(task_type="videoInference", id="pixverse-v7"),
    "prunaai:1@1": ModelEntry(task_type="imageInference", id="prunaai-p-image"),
    "prunaai:2@1": ModelEntry(task_type="imageInference", id="prunaai-p-image-edit"),
    "prunaai:p-image@2": ModelEntry(task_type="imageInference", id="prunaai-p-image-2"),
    "prunaai:p-image@ideogram": ModelEntry(task_type="imageInference", id="prunaai-p-image-ideogram"),
    "prunaai:p-image@try-on": ModelEntry(task_type="imageInference", id="prunaai-p-image-try-on"),
    "prunaai:p-image@upscale": ModelEntry(task_type="upscale", id="prunaai-p-image-upscale"),
    "prunaai:p-video@0": ModelEntry(task_type="videoInference", id="prunaai-p-video"),
    "prunaai:p-video@2": ModelEntry(task_type="videoInference", id="prunaai-p-video-2"),
    "prunaai:p-video@2-pro": ModelEntry(task_type="videoInference", id="prunaai-p-video-2-pro"),
    "prunaai:p-video@2-pro-avatar": ModelEntry(task_type="videoInference", id="prunaai-p-video-2-pro-avatar"),
    "prunaai:p-video@2-pro-lipsync": ModelEntry(task_type="videoInference", id="prunaai-p-video-2-pro-lipsync"),
    "prunaai:p-video@2-pro-replace": ModelEntry(task_type="videoInference", id="prunaai-p-video-2-pro-replace"),
    "prunaai:p-video@animate": ModelEntry(task_type="videoInference", id="prunaai-p-video-animate"),
    "prunaai:p-video@avatar": ModelEntry(task_type="videoInference", id="prunaai-p-video-avatar"),
    "prunaai:p-video@edit": ModelEntry(task_type="videoInference", id="prunaai-p-video-edit"),
    "prunaai:p-video@replace": ModelEntry(task_type="videoInference", id="prunaai-p-video-replace"),
    "prunaai:p-video@upscale": ModelEntry(task_type="upscale", id="prunaai-p-video-upscale"),
    "recraft:1@1": ModelEntry(task_type="vectorize", id="recraft-vectorize"),
    "recraft:remove-background@0": ModelEntry(task_type="removeBackground", id="recraft-remove-background"),
    "recraft:v4-pro@0": ModelEntry(task_type="imageInference", id="recraft-v4-pro"),
    "recraft:v4-pro@vector": ModelEntry(task_type="vectorize", id="recraft-v4-pro-vector"),
    "recraft:v4.1-pro@0": ModelEntry(task_type="imageInference", id="recraft-v4-1-pro"),
    "recraft:v4.1-utility-pro@0": ModelEntry(task_type="imageInference", id="recraft-v4-1-utility-pro"),
    "recraft:v4.1-utility@0": ModelEntry(task_type="imageInference", id="recraft-v4-1-utility"),
    "recraft:v4.1@0": ModelEntry(task_type="imageInference", id="recraft-v4-1"),
    "recraft:v4.1@flash": ModelEntry(task_type="imageInference", id="recraft-v4-1-flash"),
    "recraft:v4@0": ModelEntry(task_type="imageInference", id="recraft-v4"),
    "recraft:v4@styles": ModelEntry(task_type="imageInference", id="recraft-v4-styles"),
    "recraft:v4@styles-pro": ModelEntry(task_type="imageInference", id="recraft-v4-styles-pro"),
    "recraft:v4@styles-pro-vector": ModelEntry(task_type="vectorize", id="recraft-v4-styles-pro-vector"),
    "recraft:v4@styles-vector": ModelEntry(task_type="vectorize", id="recraft-v4-styles-vector"),
    "recraft:v4@vector": ModelEntry(task_type="vectorize", id="recraft-v4-vector"),
    "rundiffusion:110@101": ModelEntry(task_type="imageInference", id="rundiffusion-juggernaut-lightning-flux"),
    "rundiffusion:120@100": ModelEntry(task_type="imageInference", id="rundiffusion-juggernaut-base-flux"),
    "rundiffusion:130@100": ModelEntry(task_type="imageInference", id="rundiffusion-juggernaut-pro-flux"),
    "rundiffusion:200@100": ModelEntry(task_type="imageInference", id="rundiffusion-juggernaut-z"),
    "rundiffusion:300@100": ModelEntry(task_type="imageInference", id="rundiffusion-juggernaut-z-fast"),
    "runware:100@1": ModelEntry(task_type="imageInference", id="bfl-flux-1-schnell"),
    "runware:101@1": ModelEntry(task_type="imageInference", id="bfl-flux-1-dev"),
    "runware:102@1": ModelEntry(task_type="imageInference", id="bfl-flux-1-fill-dev"),
    "runware:106@1": ModelEntry(task_type="imageInference", id="bfl-flux-1-kontext-dev"),
    "runware:107@1": ModelEntry(task_type="imageInference", id="krea-flux-1-krea-dev"),
    "runware:108@1": ModelEntry(task_type="imageInference", id="alibaba-qwen-image"),
    "runware:108@20": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-edit"),
    "runware:108@22": ModelEntry(task_type="imageInference", id="alibaba-qwen-image-edit-plus"),
    "runware:109@1": ModelEntry(task_type="removeBackground", id="rembg-v1-4"),
    "runware:111@1": ModelEntry(task_type="imageInference", id="flux-1-dev-srpo"),
    "runware:112@1": ModelEntry(task_type="removeBackground", id="birefnet-v1-base"),
    "runware:112@10": ModelEntry(task_type="removeBackground", id="birefnet-portrait"),
    "runware:112@2": ModelEntry(task_type="removeBackground", id="birefnet-v1-base-cod"),
    "runware:112@3": ModelEntry(task_type="removeBackground", id="birefnet-dis"),
    "runware:112@5": ModelEntry(task_type="removeBackground", id="birefnet-general"),
    "runware:112@6": ModelEntry(task_type="removeBackground", id="birefnet-general-resolution-512x512-fp16"),
    "runware:112@7": ModelEntry(task_type="removeBackground", id="birefnet-hrsod-dhu"),
    "runware:112@8": ModelEntry(task_type="removeBackground", id="birefnet-massive-tr-dis5k-tr-tes"),
    "runware:112@9": ModelEntry(task_type="removeBackground", id="birefnet-matting"),
    "runware:150@2": ModelEntry(task_type="caption", id="meta-llava-1-6-mistral-7b"),
    "runware:151@1": ModelEntry(task_type="caption", id="openai-clip-vit-l-14"),
    "runware:152@1": ModelEntry(task_type="caption", id="alibaba-qwen2-5-vl-3b-instruct"),
    "runware:152@2": ModelEntry(task_type="caption", id="alibaba-qwen2-5-vl-7b-instruct"),
    "runware:152@50": ModelEntry(task_type="caption", id="qwen2-5-vl-7b-age-detector"),
    "runware:153@1": ModelEntry(task_type="caption", id="vit-age-classifier"),
    "runware:154@1": ModelEntry(task_type="caption", id="open-age-detection"),
    "runware:201@1": ModelEntry(task_type="videoInference", id="alibaba-wan2-5-preview"),
    "runware:201@10": ModelEntry(task_type="imageInference", id="alibaba-wan2-5-preview-image"),
    "runware:300@1": ModelEntry(task_type="imageInference", id="object-eraser"),
    "runware:35@1": ModelEntry(task_type="imageMasking", id="yolov8n-face"),
    "runware:35@10": ModelEntry(task_type="imageMasking", id="mediapipe-eyes-lips-mesh"),
    "runware:35@11": ModelEntry(task_type="imageMasking", id="mediapipe-nose-eyes-mesh"),
    "runware:35@12": ModelEntry(task_type="imageMasking", id="mediapipe-nose-lips-mesh"),
    "runware:35@13": ModelEntry(task_type="imageMasking", id="mediapipe-nose-mesh"),
    "runware:35@14": ModelEntry(task_type="imageMasking", id="mediapipe-lips-mesh"),
    "runware:35@15": ModelEntry(task_type="imageMasking", id="mediapipe-eyes-mesh"),
    "runware:35@2": ModelEntry(task_type="imageMasking", id="yolov8s-face"),
    "runware:35@3": ModelEntry(task_type="imageMasking", id="yolov8n-hand"),
    "runware:35@4": ModelEntry(task_type="imageMasking", id="yolov8n-person-seg"),
    "runware:35@5": ModelEntry(task_type="imageMasking", id="yolov8s-person-seg"),
    "runware:35@6": ModelEntry(task_type="imageMasking", id="mediapipe-face-full"),
    "runware:35@7": ModelEntry(task_type="imageMasking", id="mediapipe-face-short"),
    "runware:35@8": ModelEntry(task_type="imageMasking", id="mediapipe-face-mesh"),
    "runware:35@9": ModelEntry(task_type="imageMasking", id="mediapipe-face-mesh-eyes-only"),
    "runware:400@1": ModelEntry(task_type="imageInference", id="bfl-flux-2-dev"),
    "runware:400@2": ModelEntry(task_type="imageInference", id="bfl-flux-2-klein-9b"),
    "runware:400@3": ModelEntry(task_type="imageInference", id="bfl-flux-2-klein-9b-base"),
    "runware:400@4": ModelEntry(task_type="imageInference", id="bfl-flux-2-klein-4b"),
    "runware:400@5": ModelEntry(task_type="imageInference", id="bfl-flux-2-klein-4b-base"),
    "runware:400@6": ModelEntry(task_type="imageInference", id="bfl-flux-2-klein-9b-kv"),
    "runware:500@1": ModelEntry(task_type="upscale", id="clarity"),
    "runware:501@1": ModelEntry(task_type="upscale", id="ccsr"),
    "runware:502@1": ModelEntry(task_type="upscale", id="stable-diffusion-latent-upscaler"),
    "runware:503@1": ModelEntry(task_type="upscale", id="swinir"),
    "runware:504@1": ModelEntry(task_type="upscale", id="real-esrgan"),
    "runware:5@1": ModelEntry(task_type="imageInference", id="stabilityai-stable-diffusion-3"),
    "runware:97@1": ModelEntry(task_type="imageInference", id="hidream-i1-full"),
    "runware:97@2": ModelEntry(task_type="imageInference", id="hidream-i1-dev"),
    "runware:97@3": ModelEntry(task_type="imageInference", id="hidream-i1-fast"),
    "runware:ace-step@v1.5-base": ModelEntry(task_type="audioInference", id="ace-step-v1-5-base"),
    "runware:ace-step@v1.5-turbo": ModelEntry(task_type="audioInference", id="ace-step-v1-5-turbo"),
    "runware:ace-step@v1.5-xl-base": ModelEntry(task_type="audioInference", id="ace-step-v1-5-xl-base"),
    "runware:ace-step@v1.5-xl-sft": ModelEntry(task_type="audioInference", id="ace-step-v1-5-xl-sft"),
    "runware:ace-step@v1.5-xl-turbo": ModelEntry(task_type="audioInference", id="ace-step-v1-5-xl-turbo"),
    "runware:controlnet-preprocess@canny": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-canny"),
    "runware:controlnet-preprocess@depth": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-depth"),
    "runware:controlnet-preprocess@lineart": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-lineart"),
    "runware:controlnet-preprocess@lineart-anime": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-lineart-anime"),
    "runware:controlnet-preprocess@mlsd": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-mlsd"),
    "runware:controlnet-preprocess@normalbae": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-normalbae"),
    "runware:controlnet-preprocess@openpose": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-openpose"),
    "runware:controlnet-preprocess@scribble": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-scribble"),
    "runware:controlnet-preprocess@seg": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-seg"),
    "runware:controlnet-preprocess@shuffle": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-shuffle"),
    "runware:controlnet-preprocess@softedge": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-softedge"),
    "runware:controlnet-preprocess@tile": ModelEntry(task_type="controlNetPreprocess", id="controlnet-preprocess-tile"),
    "runware:ffmpeg@0": ModelEntry(task_type="tools", id="ffmpeg"),
    "runware:flux-1-dev@style-lora-training": ModelEntry(task_type="training", id="runware-flux-1-dev-style-lora-training"),
    "runware:flux-2-klein-4b@style-lora-training": ModelEntry(task_type="training", id="runware-flux-2-klein-4b-style-lora-training"),
    "runware:flux-2-klein-9b@style-lora-training": ModelEntry(task_type="training", id="runware-flux-2-klein-9b-style-lora-training"),
    "runware:kandinsky-5.0-image-lite@1": ModelEntry(task_type="imageInference", id="kandinsky-5-0-image-lite"),
    "runware:llama-3.1-8b@prompt-enhancer": ModelEntry(task_type="promptEnhance", id="llama-3-1-8b-prompt-enhancer"),
    "runware:qwen-image@style-lora-training": ModelEntry(task_type="training", id="runware-qwen-image-style-lora-training"),
    "runware:twinflow-z-image-turbo@0": ModelEntry(task_type="imageInference", id="twinflow-z-image-turbo"),
    "runware:z-image@0": ModelEntry(task_type="imageInference", id="alibaba-z-image"),
    "runware:z-image@style-lora-training": ModelEntry(task_type="training", id="runware-z-image-style-lora-training"),
    "runware:z-image@turbo": ModelEntry(task_type="imageInference", id="alibaba-z-image-turbo"),
    "runway:1@1": ModelEntry(task_type="videoInference", id="runway-gen-4-turbo"),
    "runway:1@2": ModelEntry(task_type="videoInference", id="runway-gen-4-5"),
    "runway:4@1": ModelEntry(task_type="imageInference", id="runway-gen-4-image"),
    "runway:4@2": ModelEntry(task_type="imageInference", id="runway-gen-4-image-turbo"),
    "runway:aleph@2.0": ModelEntry(task_type="videoInference", id="runway-aleph-2-0"),
    "skywork:skyreels@v4": ModelEntry(task_type="videoInference", id="skywork-skyreels-v4"),
    "sourceful:riverflow-2.0@fast": ModelEntry(task_type="imageInference", id="sourceful-riverflow-2-0-fast"),
    "sourceful:riverflow-2.0@pro": ModelEntry(task_type="imageInference", id="sourceful-riverflow-2-0-pro"),
    "sourceful:riverflow-2.5@fast": ModelEntry(task_type="imageInference", id="sourceful-riverflow-2-5-fast"),
    "sourceful:riverflow-2.5@pro": ModelEntry(task_type="imageInference", id="sourceful-riverflow-2-5-pro"),
    "sync:3@0": ModelEntry(task_type="videoInference", id="sync-3"),
    "sync:lipsync-2-pro@1": ModelEntry(task_type="videoInference", id="sync-lipsync-2-pro"),
    "sync:lipsync-2@1": ModelEntry(task_type="videoInference", id="sync-lipsync-2"),
    "sync:react-1@1": ModelEntry(task_type="videoInference", id="sync-react-1"),
    "tencent:hunyuan-3d@3.1-pro": ModelEntry(task_type="3dInference", id="tencent-hunyuan-3d-3-1-pro"),
    "tencent:hunyuan-3d@3.1-rapid": ModelEntry(task_type="3dInference", id="tencent-hunyuan-3d-3-1-rapid"),
    "tencent:hunyuan-3d@3.6": ModelEntry(task_type="3dInference", id="tencent-hunyuan-3d-3-6"),
    "tencent:hy-image@3.5": ModelEntry(task_type="imageInference", id="tencent-hy-image-3-5"),
    "topazlabs:aion@1": ModelEntry(task_type="videoInference", id="topazlabs-aion-1"),
    "topazlabs:apollo-fast@2": ModelEntry(task_type="videoInference", id="topazlabs-apollo-fast-2"),
    "topazlabs:apollo@8": ModelEntry(task_type="videoInference", id="topazlabs-apollo-8"),
    "topazlabs:chronos-fast@3": ModelEntry(task_type="videoInference", id="topazlabs-chronos-fast-3"),
    "topazlabs:chronos@2": ModelEntry(task_type="videoInference", id="topazlabs-chronos-2"),
    "topazlabs:face-recovery@3": ModelEntry(task_type="upscale", id="topazlabs-face-recovery-3"),
    "topazlabs:hyperion-bit-depth@3": ModelEntry(task_type="videoInference", id="topazlabs-hyperion-bit-depth-3"),
    "topazlabs:hyperion-hdr@3": ModelEntry(task_type="videoInference", id="topazlabs-hyperion-hdr-3"),
    "topazlabs:proteus@4": ModelEntry(task_type="upscale", id="topazlabs-proteus-4"),
    "topazlabs:starlight-precise@2.5": ModelEntry(task_type="upscale", id="topazlabs-starlight-precise-2-5"),
    "topazlabs:starlight@2.7": ModelEntry(task_type="upscale", id="topazlabs-starlight-2-7"),
    "topazlabs:wonder@3.5": ModelEntry(task_type="upscale", id="topazlabs-wonder-3-5"),
    "topazlabs:wonder@4": ModelEntry(task_type="upscale", id="topazlabs-wonder-4"),
    "tripo:p2@0": ModelEntry(task_type="3dInference", id="tripo-p2"),
    "tripo:v3.1@0": ModelEntry(task_type="3dInference", id="tripo-v3-1"),
    "tripo:v3.5@0": ModelEntry(task_type="3dInference", id="tripo-v3-5"),
    "veed:fabric@1.0-hosted": ModelEntry(task_type="videoInference", id="veed-fabric-1-0-hosted"),
    "vidu:1@0": ModelEntry(task_type="videoInference", id="vidu-q1-classic"),
    "vidu:1@1": ModelEntry(task_type="videoInference", id="vidu-q1"),
    "vidu:2@0": ModelEntry(task_type="videoInference", id="vidu-2-0"),
    "vidu:3@1": ModelEntry(task_type="videoInference", id="vidu-q2-pro"),
    "vidu:3@2": ModelEntry(task_type="videoInference", id="vidu-q2-turbo"),
    "vidu:4@1": ModelEntry(task_type="videoInference", id="vidu-q3"),
    "vidu:4@2": ModelEntry(task_type="videoInference", id="vidu-q3-turbo"),
    "vidu:q1@image": ModelEntry(task_type="imageInference", id="vidu-q1-image"),
    "vidu:q4@preview": ModelEntry(task_type="videoInference", id="vidu-q4-preview"),
    "xai:grok-imagine@image": ModelEntry(task_type="imageInference", id="xai-grok-imagine-image"),
    "xai:grok-imagine@image-2.0": ModelEntry(task_type="imageInference", id="xai-grok-imagine-image-2-0"),
    "xai:grok-imagine@video": ModelEntry(task_type="videoInference", id="xai-grok-imagine-video"),
    "xai:grok-imagine@video-1.5": ModelEntry(task_type="videoInference", id="xai-grok-imagine-video-1-5"),
    "xai:grok-imagine@video-1.5-lite": ModelEntry(task_type="videoInference", id="xai-grok-imagine-video-1-5-lite"),
    "xai:grok@4.3": ModelEntry(task_type="textInference", id="xai-grok-4-3"),
    "xai:tts@0": ModelEntry(task_type="audioInference", id="xai-tts"),
    "zai:glm@5.1": ModelEntry(task_type="textInference", id="zai-glm-5-1"),
}

architecture_task_types: dict[str, str] = {
    "exactly-illustrative": "imageInference",
    "flux-1-dev": "imageInference",
    "flux-1-kontext-dev": "imageInference",
    "flux-1-schnell": "imageInference",
    "illustrious": "imageInference",
    "noobai": "imageInference",
    "pony": "imageInference",
    "sd-1-5": "imageInference",
    "sdxl": "imageInference",
    "sdxl-lightning": "imageInference",
    "sdxl-turbo": "imageInference",
    "z-image": "imageInference",
    "z-image-turbo": "imageInference",
}

modality_task_types: dict[str, str] = {
    "3d": "3dInference",
    "audio": "audioInference",
    "image": "imageInference",
    "text": "textInference",
    "video": "videoInference",
    "world": "worldInference"
}

operation_task_types: dict[str, str] = {
    "caption": "caption",
    "caption-audio": "caption",
    "caption-image": "caption",
    "caption-video": "caption",
    "controlnet-preprocess": "controlNetPreprocess",
    "masking": "imageMasking",
    "prompt-enhance": "promptEnhance",
    "remove-background": "removeBackground",
    "remove-background-image": "removeBackground",
    "remove-background-video": "removeBackground",
    "tools": "tools",
    "training": "training",
    "upscale": "upscale",
    "upscale-image": "upscale",
    "upscale-video": "upscale",
    "vectorize": "vectorize"
}
