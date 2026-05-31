"""Unit tests for ProviderRuntime orchestration layer (X.4.6.5)."""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import patch

from chorais.execution.provider.runtime import ProviderRuntime
from chorais.execution.provider.execution_runtime import ProviderExecutionRuntime
from chorais.providers.models import (
    ProviderErrorModel,
    ProviderExecutionError,
    ProviderRequest,
    ProviderRequestError,
    ProviderResponse,
    ProviderSignal,
)


def _make_context() -> SimpleNamespace:
    return SimpleNamespace(metadata={"provider": {}}, persona_id="persona.alpha")


def test_invoke_success_updates_context_snapshot() -> None:
    runtime = ProviderRuntime()
    context = _make_context()
    response = ProviderResponse(
        provider_name="openai",
        model_name="gpt-4.1",
        output_text="ok",
        latency_ms=23,
        raw_output={"usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}},
    )

    with patch.object(ProviderExecutionRuntime, "invoke", return_value=response) as invoke_mock:
        result = runtime.invoke(context, "hello")

    invoke_mock.assert_called_once_with(context, "hello")
    assert result is response
    assert runtime.is_success(result) is True
    assert context.metadata["provider"]["provider"] == "openai"
    assert context.metadata["provider"]["model"] == "gpt-4.1"
    assert context.metadata["provider"]["latency_ms"] == 23
    assert context.metadata["provider"]["retry_attempts"] == []
    assert context.metadata["provider"]["fallbacks_used"] == []
    assert context.metadata["provider"]["final_outcome"] == "success"
    assert isinstance(context.metadata["provider"]["timestamp"], str)


def test_invoke_request_success_preserves_request_info() -> None:
    runtime = ProviderRuntime()
    context = _make_context()
    request = ProviderRequest(
        provider_name="anthropic",
        model_name="claude-3-5-sonnet",
        signal=ProviderSignal(text="hello"),
        parameters={"temperature": 0.1},
    )
    response = ProviderResponse(
        provider_name="anthropic",
        model_name="claude-3-5-sonnet",
        output_text="ok",
        latency_ms=10,
    )

    with patch.object(
        ProviderExecutionRuntime, "invoke_request", return_value=response
    ) as invoke_mock:
        result = runtime.invoke_request(context, request)

    invoke_mock.assert_called_once_with(context, request)
    assert result is response
    assert context.metadata["provider"]["provider"] == "anthropic"
    assert context.metadata["provider"]["model"] == "claude-3-5-sonnet"
    assert context.metadata["provider"]["parameters"] == {"temperature": 0.1}
    assert context.metadata["provider"]["final_outcome"] == "success"


def test_invoke_request_rejects_non_request_types() -> None:
    runtime = ProviderRuntime()
    context = _make_context()

    try:
        runtime.invoke_request(context, object())  # type: ignore[arg-type]
    except ProviderRequestError as exc:
        assert "ProviderRequest" in str(exc)
    else:
        raise AssertionError("Expected ProviderRequestError")


def test_invoke_converts_execution_error_to_error_model() -> None:
    runtime = ProviderRuntime()
    context = _make_context()

    with patch.object(
        ProviderExecutionRuntime, "invoke", side_effect=ProviderExecutionError("backend timeout")
    ):
        result = runtime.invoke(context, "hello")

    assert isinstance(result, ProviderErrorModel)
    assert runtime.is_success(result) is False
    assert result.error_type in {"timeout", "backend_error"}
    assert "timeout" in result.message.lower()
    assert context.metadata["provider"]["final_outcome"] == "error"
    assert isinstance(context.metadata["provider"]["final_error"], dict)


def test_invoke_uses_final_error_from_metadata_when_available() -> None:
    runtime = ProviderRuntime()
    context = _make_context()
    context.metadata["provider"]["final_error"] = {
        "provider_name": "openai",
        "model_name": "gpt-4.1",
        "error_type": "rate_limit",
        "message": "rate limit exceeded",
        "metadata": {"attempt": 2},
        "timestamp": "2026-01-01T00:00:00+00:00",
    }

    with patch.object(
        ProviderExecutionRuntime, "invoke", side_effect=ProviderExecutionError("ignored")
    ):
        result = runtime.invoke(context, "hello")

    assert isinstance(result, ProviderErrorModel)
    assert result.provider_name == "openai"
    assert result.model_name == "gpt-4.1"
    assert result.error_type == "rate_limit"
    assert result.metadata == {"attempt": 2}
