"""Tests for the errors module — pure logic, mirrors test/errors.test.ts patterns."""

from __future__ import annotations

import pickle

import pytest

from runware import RunwareError, is_runware_error
from runware.errors import (
    build_documentation_url,
    create_runware_error,
    derive_code,
    is_retryable,
    parse_api_error,
)


class TestDeriveCode:
    @pytest.mark.parametrize(
        "raw, expected",
        [
            ("aborted", "aborted"),
            ("connectionFailed", "connection"),
            ("notConnected", "connection"),
            ("notOpen", "connection"),
            ("reconnectionFailed", "connection"),
            ("disconnected", "connection"),
            ("insufficientCredits", "quota"),
            ("quotaExceeded", "quota"),
            ("paymentRequired", "quota"),
            ("rateLimitExceeded", "rateLimit"),
            ("contentPolicyViolation", "safety"),
            ("nsfwContentDetected", "safety"),
            ("invalidProviderContent", "safety"),
            ("unauthorized", "auth"),
            ("invalidApiKey", "auth"),
            ("requestTimeout", "timeout"),
            ("timeout", "timeout"),
            ("taskFailedOrNotFound", "notFound"),
            ("modelNotFound", "notFound"),
            ("tokenExpired", "auth"),
            ("internalServerError", "serverError"),
            ("serviceOverloaded", "serverError"),
            ("temporarilyUnavailable", "serverError"),
            ("providerInternalError", "provider"),
            ("inferenceError", "provider"),
            ("invalidProviderResponse", "provider"),
            ("invalidModel", "validation"),
            ("missingParameter", "validation"),
            ("validationFailed", "validation"),
            ("parameterConflict", "validation"),
            ("parameterConflictNegative", "validation"),
            ("modelRouterUnknownModel", "validation"),
            ("modelRouterInvalidModelList", "validation"),
            ("modelRouterTooFewAllowedModels", "validation"),
            ("modelRouterConflictingModelLists", "validation"),
            ("modelRouterNeedsDescription", "validation"),
            ("modelRouterUnsupportedTaskType", "validation"),
            ("noEligibleModel", "validation"),
            ("modelRouterUnavailable", "serverError"),
            ("somethingNeverSeenBefore", "unknown"),
        ],
    )
    def test_known_codes(self, raw: str, expected: str) -> None:
        assert derive_code(raw) == expected

    @pytest.mark.parametrize(
        "raw, expected, retryable",
        [
            ("unreachableMedia", "validation", False),
            ("rejectedContent", "safety", False),
            ("rejectedRequest", "validation", False),
            ("unavailableProvider", "provider", True),
            ("timedOutTask", "timeout", True),
            ("failedGeneration", "provider", True),
            ("failedToTransferImage", "validation", False),
            ("fetchFailed", "validation", False),
            ("modelDownloadError", "validation", False),
            ("modelBadRequest", "validation", False),
            ("byokModelNotSupportedForProvider", "validation", False),
            ("failedLoraLoad", "validation", False),
            ("incompatibleFrameImageAspectRatio", "validation", False),
            ("kontextMissingDimensionsOrReferenceImage", "validation", False),
            ("thirdPartyMissingSeedImage", "validation", False),
            ("maskDimensionMismatch", "validation", False),
            ("maskOutsideEditRegion", "validation", False),
            ("mixedDeliveryMethods", "validation", False),
            ("streamingNotSupported", "validation", False),
            ("safetyModeRequiresCheckContent", "validation", False),
            ("wanAnimatePositivePromptRequiresLora", "validation", False),
            ("voiceLocaleNotSupported", "validation", False),
            ("exceededMediaSizeLimit", "validation", False),
            ("oversizedInlineInput", "validation", False),
            ("datasetContentsTooLarge", "validation", False),
            ("dateRangeTooLarge", "validation", False),
            ("toolNameTooLong", "validation", False),
            ("toolSchemaPropertiesEmpty", "validation", False),
            ("tokenLimitExceeded", "validation", False),
            ("requiredWidthAndHeight", "validation", False),
            ("requiredFirstFrameForFLF2V", "validation", False),
            ("requiredOneOfParameters", "validation", False),
            ("requiredPrompt", "validation", False),
            ("requiredFrameImages", "validation", False),
            ("requiredReferenceImages", "validation", False),
            ("requiredSeedImage", "validation", False),
            ("tooManyFrames", "validation", False),
            ("tooManyInputAudioFiles", "validation", False),
            ("tooManyModels", "validation", False),
            ("tooManyTools", "validation", False),
            # A usage report parameter, not the caller's key.
            ("tooManyApiKeys", "validation", False),
            ("invalidApiKeys", "validation", False),
            # The provider turned the request down.
            ("providerBadRequest", "validation", False),
            ("providerUnprocessableEntity", "validation", False),
            ("providerRequiredParameter", "validation", False),
            ("providerUnsupportedParameter", "validation", False),
            ("modelUploadNotEnabled", "auth", False),
            ("rateLimited", "rateLimit", True),
            ("concurrentRequestLimitExceeded", "rateLimit", True),
            ("throttleForAccountsWithoutPaymentMethod", "rateLimit", True),
            # A per-second throttle, not out of credits.
            ("throttleForAccountsWithLowCreditBalance", "rateLimit", True),
            ("trainingTimedOut", "timeout", True),
            ("internalError", "serverError", True),
            ("serverError", "serverError", True),
            ("unknownErrorWhileReadingResults", "serverError", True),
            ("errorRetrievingUsage", "serverError", True),
            ("failedToCreateWatermarkFromText", "serverError", True),
            ("modelDeletionFailed", "serverError", True),
            ("modelProcessingError", "serverError", True),
            ("trainingQueueFailed", "serverError", True),
            ("trainingResultUnavailable", "serverError", True),
            ("loraModelNotReady", "provider", True),
            ("hiresFixModelUnavailable", "provider", True),
            ("serviceBFLUnavailable", "provider", True),
            ("failedCheckpointDownload", "provider", True),
            ("promptEnhanceFailed", "provider", True),
            ("datasetLoadFailed", "provider", True),
            ("trainingFailed", "provider", True),
            # The provider rejected Runware's credentials, not the caller's.
            ("upstreamAuth", "provider", True),
        ],
    )
    def test_backend_codes(self, raw: str, expected: str, retryable: bool) -> None:
        error = RunwareError(raw, "x")
        assert error.code == expected
        assert error.retryable is retryable


class TestIsRetryable:
    def test_retryable_categories(self) -> None:
        for code in ("provider", "timeout", "connection", "rateLimit", "serverError"):
            assert is_retryable(code) is True  # type: ignore[arg-type]

    def test_non_retryable_categories(self) -> None:
        for code in ("validation", "auth", "quota", "safety", "notFound", "aborted", "unknown"):
            assert is_retryable(code) is False  # type: ignore[arg-type]


class TestRunwareError:
    def test_is_exception(self) -> None:
        err = RunwareError("invalidModel", "bad")
        assert isinstance(err, Exception)

    def test_message_attribute(self) -> None:
        err = RunwareError("invalidModel", "bad model")
        assert err.message == "bad model"

    def test_code_derived(self) -> None:
        assert RunwareError("invalidModel", "bad").code == "validation"
        assert RunwareError("internalServerError", "boom").code == "serverError"

    def test_retryable_flag_matches_code(self) -> None:
        assert RunwareError("timeout", "x").retryable is True
        assert RunwareError("invalidModel", "x").retryable is False

    def test_is_runware_error_type_guard(self) -> None:
        assert is_runware_error(RunwareError("invalidModel", "x")) is True
        assert is_runware_error(ValueError("not a runware error")) is False
        assert is_runware_error("string") is False


class TestCreateRunwareError:
    def test_populates_fields(self) -> None:
        err = create_runware_error(
            "invalidModel",
            "bad model",
            parameter="model",
            task_type="imageInference",
            task_uuid="abc",
            status_code=400,
        )
        assert err.code == "validation"
        assert err.parameter == "model"
        assert err.task_type == "imageInference"
        assert err.task_uuid == "abc"
        assert err.status_code == 400

    def test_validation_errors_only_attached_when_code_validation(self) -> None:
        err = create_runware_error(
            "invalidModel", "bad", validation_errors=[{"path": "/model"}]
        )
        assert err.validation_errors == [{"path": "/model"}]

        err2 = create_runware_error(
            "internalServerError", "boom", validation_errors=[{"path": "/x"}]
        )
        assert err2.validation_errors is None

    def test_documentation_url_for_curated_model(self, monkeypatch: pytest.MonkeyPatch) -> None:
        # Inject a known curated model into the generated bundle for this test.
        from runware.errors import ModelEntry, _bundled_models
        monkeypatch.setitem(
            _bundled_models, "runware:101@1", ModelEntry(task_type="imageInference", id="flux-1-dev")
        )
        err = create_runware_error(
            "invalidParameter",
            "bad",
            parameter="positivePrompt",
            model="runware:101@1",
        )
        assert err.documentation == (
            "https://runware.ai/docs/models/flux-1-dev#request-positiveprompt"
        )

    def test_documentation_url_for_utility_task(self) -> None:
        err = create_runware_error(
            "invalidParameter",
            "bad",
            parameter="search",
            task_type="modelSearch",
        )
        assert err.documentation == (
            "https://runware.ai/docs/platform/model-search#request-search"
        )

    def test_documentation_url_for_sdk_only_raw_code(self) -> None:
        err = create_runware_error("noFetchImpl", "no fetch")
        assert err.documentation == "https://runware.ai/docs/platform/errors"


class TestParseApiError:
    def test_parses_single_object(self) -> None:
        err = parse_api_error(
            {"code": "invalidParameter", "message": "bad", "parameter": "width"}
        )
        assert err.code == "validation"
        assert err.parameter == "width"
        assert err.message == "bad"

    def test_parses_errors_array(self) -> None:
        err = parse_api_error(
            {"errors": [{"code": "invalidApiKey", "message": "no auth"}]}
        )
        assert err.code == "auth"
        assert err.message == "no auth"

    def test_parses_pre_stream_error_envelope(self) -> None:
        err = parse_api_error(
            {
                "error": {"code": "rateLimitExceeded", "message": "slow down"},
                "taskUUID": "u1",
                "taskType": "imageInference",
            },
            task_type="imageInference",
        )
        assert err.code == "rateLimit"
        assert err.task_uuid == "u1"
        assert err.task_type == "imageInference"

    def test_context_task_type_fallback(self) -> None:
        err = parse_api_error(
            {"code": "invalidParameter", "message": "bad"},
            task_type="imageInference",
        )
        assert err.task_type == "imageInference"

    def test_string_input_falls_back_to_unknown(self) -> None:
        err = parse_api_error("just a string")
        assert err.code == "unknown"
        assert err.message == "just a string"

    def test_keeps_the_code_of_the_stable_catalog_and_the_rule_beside_it(self) -> None:
        err = parse_api_error(
            {
                "errors": [
                    {
                        "code": "invalidValue",
                        "message": "Parameter 'duration' must be an integer from 2 to 45, or 'auto'.",
                        "parameter": "duration",
                        "expectedType": ["integer"],
                        "min": 2,
                        "max": 45,
                        "allowedValues": ["auto"],
                        "taskUUID": "aa40d8e8-f38a-4578-aaf2-abf978315fe2",
                        "taskType": "videoInference",
                    }
                ]
            }
        )
        assert err.code == "validation"
        assert err.api_code == "invalidValue"
        assert err.parameter == "duration"
        assert err.details == {"expectedType": ["integer"], "min": 2, "max": 45, "allowedValues": ["auto"]}

    def test_leaves_api_code_and_details_out_for_a_code_outside_the_catalog(self) -> None:
        err = parse_api_error(
            {
                "errors": [
                    {
                        "code": "invalidWidth",
                        "message": "Invalid value for 'width' parameter.",
                        "parameter": "width",
                        "type": "integer",
                        "min": 128,
                        "max": 2048,
                        "multiplier": 64,
                        "documentation": "https://runware.ai/docs/image-inference/api-reference#request-width",
                        "taskUUID": "edeab3f7-c803-4904-934f-de76d1558b33",
                    }
                ]
            }
        )
        assert err.code == "validation"
        assert err.api_code is None
        assert err.details is None

    @pytest.mark.parametrize(
        "code",
        [
            "missingParameter",
            "unsupportedParameter",
            "invalidType",
            "invalidValue",
            "conflictParameters",
            "unreachableMedia",
            "invalidMedia",
            "rejectedContent",
            "rejectedRequest",
            "unavailableProvider",
            "failedGeneration",
            "timedOutTask",
        ],
    )
    def test_keeps_a_catalog_code_in_api_code(self, code: str) -> None:
        err = parse_api_error({"errors": [{"code": code, "message": "Failed.", "taskUUID": "t1"}]})
        assert err.api_code == code

    def test_leaves_details_out_when_the_api_sent_nothing_beside_the_code(self) -> None:
        err = parse_api_error(
            {"errors": [{"code": "rejectedContent", "message": "Refused.", "retryable": False, "taskUUID": "t1"}]}
        )
        assert err.api_code == "rejectedContent"
        assert err.retryable is False
        assert err.details is None

    def test_takes_the_wait_from_the_error(self) -> None:
        err = parse_api_error(
            {"errors": [{"code": "serviceOverloaded", "message": "Busy.", "retryAfter": 5, "taskUUID": "t1"}]}
        )
        assert err.retry_after == 5
        assert err.api_code is None
        assert err.details is None

    @pytest.mark.parametrize("code", ["connectionLost", "authFailed", "disconnected", "reconnectionFailed"])
    def test_gives_no_api_code_to_a_frame_the_sdk_writes_itself(self, code: str) -> None:
        err = parse_api_error({"errors": [{"code": code, "message": "Lost.", "taskUUID": "t1", "retryable": False}]})
        assert err.api_code is None


class TestBuildDocumentationUrl:
    def test_returns_none_when_no_signals(self) -> None:
        assert build_documentation_url(None, None, None, "somethingRandom") is None

    def test_models_fallback_when_model_set_but_unknown(self) -> None:
        url = build_documentation_url(None, "civitai:1@1", None, "invalidParameter")
        assert url == "https://runware.ai/docs/models"

    def test_param_anchor_lowercases_and_dot_to_hyphen(self) -> None:
        url = build_documentation_url(
            "modelSearch", None, "filters.category", "invalidParameter"
        )
        assert url == (
            "https://runware.ai/docs/platform/model-search#request-filters-category"
        )


class TestPickling:
    def test_an_error_survives_pickling_with_every_attribute(self) -> None:
        error = create_runware_error("invalidPositivePrompt", "Bad prompt", parameter="positivePrompt")
        error.status_code = 400
        error.retryable = False
        restored = pickle.loads(pickle.dumps(error))
        assert type(restored) is RunwareError
        assert restored.message == "Bad prompt"
        assert restored.code == error.code
        assert restored.parameter == "positivePrompt"
        assert restored.status_code == 400
        assert restored.retryable is False
