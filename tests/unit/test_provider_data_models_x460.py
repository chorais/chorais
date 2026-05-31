"""Unit tests for X.4.6.0 — canonical provider runtime data models."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone

from chorais.execution.registry_errors import ProviderRegistryError
from chorais.providers.models import (
    ProviderBackendCapabilities,
    ProviderErrorModel,
    ProviderExecutionError,
    ProviderFallbackPolicy,
    ProviderRequest,
    ProviderRequestError,
    ProviderResponse,
    ProviderResponseError,
    ProviderRetryPolicy,
    ProviderSignal,
    ProviderSignalError,
)


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


class TestProviderSignalModel(unittest.TestCase):
    def test_valid_signal_constructs(self) -> None:
        signal = ProviderSignal(
            text="hello",
            metadata={"k": "v"},
            source="user",
            timestamp=_utc(),
        )
        self.assertEqual(signal.text, "hello")
        self.assertEqual(signal.metadata["k"], "v")
        self.assertEqual(signal.source, "user")

    def test_signal_is_frozen(self) -> None:
        signal = ProviderSignal(text="hello", source="user", timestamp=_utc())
        with self.assertRaises(FrozenInstanceError):
            signal.text = "mutated"  # type: ignore[misc]

    def test_signal_to_dict_serializable(self) -> None:
        signal = ProviderSignal(text="hello", metadata={"x": 1}, source="ingress", timestamp=_utc())
        data = signal.to_dict()
        self.assertEqual(data["text"], "hello")
        self.assertEqual(data["source"], "ingress")
        self.assertEqual(data["metadata"]["x"], 1)
        self.assertIn("timestamp", data)

    def test_signal_invalid_source_raises(self) -> None:
        with self.assertRaises(ProviderSignalError):
            ProviderSignal(text="hello", source="invalid", timestamp=_utc())  # type: ignore[arg-type]

    def test_signal_empty_text_raises(self) -> None:
        with self.assertRaises(ProviderSignalError):
            ProviderSignal(text="", source="user", timestamp=_utc())


class TestProviderRequestModel(unittest.TestCase):
    def test_valid_request_constructs(self) -> None:
        signal = ProviderSignal(text="hello", source="user", timestamp=_utc())
        req = ProviderRequest(
            provider_name="openai",
            model_name="gpt-4",
            signal=signal,
            parameters={"temperature": 0.2, "max_tokens": 256},
            metadata={"persona": "Analyst@1.0"},
        )
        self.assertEqual(req.provider_name, "openai")
        self.assertEqual(req.model_name, "gpt-4")
        self.assertEqual(req.signal.text, "hello")
        self.assertEqual(req.temperature, 0.2)
        self.assertEqual(req.max_tokens, 256)

    def test_request_compat_properties(self) -> None:
        signal = ProviderSignal(text="prompt", source="user", timestamp=_utc())
        req = ProviderRequest(
            provider_name="openai",
            model_name="gpt-4",
            signal=signal,
            parameters={"temperature": 0.4, "max_tokens": 128},
        )
        self.assertEqual(req.model, "gpt-4")
        self.assertEqual(req.prompt, "prompt")
        self.assertEqual(req.temperature, 0.4)
        self.assertEqual(req.max_tokens, 128)

    def test_request_is_frozen(self) -> None:
        signal = ProviderSignal(text="hello", source="user", timestamp=_utc())
        req = ProviderRequest(provider_name="openai", model_name="gpt-4", signal=signal)
        with self.assertRaises(FrozenInstanceError):
            req.provider_name = "x"  # type: ignore[misc]

    def test_request_to_dict(self) -> None:
        signal = ProviderSignal(text="hello", source="user", timestamp=_utc())
        req = ProviderRequest(provider_name="openai", model_name=None, signal=signal)
        data = req.to_dict()
        self.assertEqual(data["provider_name"], "openai")
        self.assertIsNone(data["model_name"])
        self.assertEqual(data["signal"]["text"], "hello")

    def test_request_invalid_provider_name_raises(self) -> None:
        signal = ProviderSignal(text="hello", source="user", timestamp=_utc())
        with self.assertRaises(ProviderRequestError):
            ProviderRequest(provider_name="", model_name="gpt-4", signal=signal)


class TestProviderResponseModel(unittest.TestCase):
    def test_valid_response_constructs(self) -> None:
        resp = ProviderResponse(
            provider_name="openai",
            model_name="gpt-4",
            output_text="world",
            raw_output={"id": "abc", "usage": {"prompt_tokens": 1, "completion_tokens": 2}},
            latency_ms=12.5,
            metadata={"provider": "openai"},
        )
        self.assertEqual(resp.provider_name, "openai")
        self.assertEqual(resp.output_text, "world")
        self.assertEqual(resp.latency_ms, 12.5)

    def test_response_compat_properties(self) -> None:
        resp = ProviderResponse(
            provider_name="openai",
            model_name="gpt-4",
            output_text="world",
            raw_output={"id": "abc"},
            metadata={"provider": "openai"},
        )
        self.assertEqual(resp.output, "world")
        self.assertEqual(resp.raw["id"], "abc")
        self.assertEqual(resp.provider_metadata["provider"], "openai")

    def test_response_is_frozen(self) -> None:
        resp = ProviderResponse(provider_name="openai", model_name=None, output_text="ok")
        with self.assertRaises(FrozenInstanceError):
            resp.output_text = "x"  # type: ignore[misc]

    def test_response_to_dict(self) -> None:
        resp = ProviderResponse(provider_name="openai", model_name=None, output_text="ok")
        data = resp.to_dict()
        self.assertEqual(data["output_text"], "ok")
        self.assertEqual(data["provider_name"], "openai")

    def test_response_negative_latency_raises(self) -> None:
        with self.assertRaises(ProviderResponseError):
            ProviderResponse(
                provider_name="openai",
                model_name=None,
                output_text="ok",
                latency_ms=-1,
            )

    def test_response_non_serializable_raw_output_raises(self) -> None:
        with self.assertRaises(ProviderResponseError):
            ProviderResponse(
                provider_name="openai",
                model_name=None,
                output_text="ok",
                raw_output={"bad": object()},
            )


class TestProviderErrorModel(unittest.TestCase):
    def test_error_model_constructs_and_serializes(self) -> None:
        err = ProviderErrorModel(
            provider_name="openai",
            model_name="gpt-4",
            error_type="rate_limit",
            message="rate limited",
            metadata={"retry_after_ms": 1000},
            timestamp=_utc(),
        )
        data = err.to_dict()
        self.assertEqual(data["provider_name"], "openai")
        self.assertEqual(data["error_type"], "rate_limit")
        self.assertEqual(data["metadata"]["retry_after_ms"], 1000)

    def test_error_model_invalid_type_raises(self) -> None:
        with self.assertRaises(ProviderExecutionError):
            ProviderErrorModel(
                provider_name="openai",
                model_name="gpt-4",
                error_type="bad",  # type: ignore[arg-type]
                message="x",
                timestamp=_utc(),
            )


class TestProviderPoliciesAndCapabilities(unittest.TestCase):
    def test_backend_capabilities_constructs(self) -> None:
        caps = ProviderBackendCapabilities(
            supports_streaming=True,
            supports_batch=True,
            supported_models=("gpt-4", "gpt-4o"),
            metadata={"tier": "gold"},
        )
        self.assertTrue(caps.supports_streaming)
        self.assertTrue(caps.supports_batch)
        self.assertEqual(caps.supported_models, ("gpt-4", "gpt-4o"))

    def test_retry_policy_constructs(self) -> None:
        policy = ProviderRetryPolicy(
            max_retries=3,
            retry_on=("rate_limit", "timeout"),
            backoff_strategy="exponential",
            backoff_ms=200,
        )
        self.assertEqual(policy.max_retries, 3)
        self.assertEqual(policy.retry_on, ("rate_limit", "timeout"))

    def test_retry_policy_invalid_backoff_raises(self) -> None:
        with self.assertRaises(ProviderRequestError):
            ProviderRetryPolicy(
                max_retries=1,
                retry_on=("timeout",),
                backoff_strategy="random",  # type: ignore[arg-type]
                backoff_ms=100,
            )

    def test_fallback_policy_constructs(self) -> None:
        policy = ProviderFallbackPolicy(
            fallback_providers=("anthropic", "azure"),
            fallback_models=("claude-sonnet",),
            conditions={"on": "rate_limit"},
        )
        self.assertEqual(policy.fallback_providers, ("anthropic", "azure"))
        self.assertEqual(policy.fallback_models, ("claude-sonnet",))

    def test_fallback_policy_invalid_provider_raises(self) -> None:
        with self.assertRaises(ProviderRequestError):
            ProviderFallbackPolicy(fallback_providers=("",))


class TestProviderTypedErrors(unittest.TestCase):
    def test_typed_errors_inherit_provider_registry_error(self) -> None:
        self.assertTrue(issubclass(ProviderSignalError, ProviderRegistryError))
        self.assertTrue(issubclass(ProviderRequestError, ProviderRegistryError))
        self.assertTrue(issubclass(ProviderResponseError, ProviderRegistryError))
        self.assertTrue(issubclass(ProviderExecutionError, ProviderRegistryError))


if __name__ == "__main__":
    unittest.main()
