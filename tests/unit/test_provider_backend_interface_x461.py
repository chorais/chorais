"""Unit tests for X.4.6.1 - ProviderBackend protocol interface and integration."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone

from chorais.provider.backend.interface import (
    ProviderBackend,
    ProviderBackendConformanceError,
    assert_provider_backend_conformance,
    invoke_provider_backend,
    maybe_load_model,
    maybe_shutdown,
)
from chorais.providers.models import (
    ProviderBackendCapabilities,
    ProviderExecutionError,
    ProviderRequest,
    ProviderResponse,
    ProviderResponseError,
    ProviderSignal,
)
from chorais.providers.registry import ProviderRegistry


def _signal() -> ProviderSignal:
    return ProviderSignal(text="hello", source="user", timestamp=datetime.now(timezone.utc))


def _request(provider: str = "mock") -> ProviderRequest:
    return ProviderRequest(
        provider_name=provider,
        model_name="gpt-4",
        signal=_signal(),
        parameters={"temperature": 0.0, "max_tokens": 64},
        metadata={"scena_name": "Analyst@1.0"},
    )


class _DeterministicBackend:
    def __init__(self) -> None:
        self._caps = ProviderBackendCapabilities(
            supports_streaming=False,
            supports_batch=False,
            supported_models=("gpt-4",),
            metadata={"tier": "test"},
        )

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=f"echo:{request.signal.text}",
            raw_output={"echo": request.signal.text},
            metadata={"deterministic": True},
        )

    def capabilities(self) -> ProviderBackendCapabilities:
        return self._caps


class _LegacyContextBackend:
    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(metadata={"legacy": True})

    def invoke(self, request: ProviderRequest, context):  # type: ignore[override]
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=f"ctx:{context.request_id}",
            raw_output={"context": True},
            metadata={"legacy": True},
        )


class _MalformedBackend:
    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities()

    def invoke(self, request: ProviderRequest):  # type: ignore[override]
        return {"output": "not-canonical"}


class _FailingBackend:
    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities()

    def invoke(self, request: ProviderRequest):  # type: ignore[override]
        raise RuntimeError("backend down")


class _LifecycleBackend(_DeterministicBackend):
    def __init__(self) -> None:
        super().__init__()
        self.loaded = 0
        self.closed = 0

    def load_model(self) -> None:
        self.loaded += 1

    def shutdown(self) -> None:
        self.closed += 1


class TestProviderBackendProtocolX461(unittest.TestCase):
    def test_protocol_is_runtime_checkable(self) -> None:
        backend = _DeterministicBackend()
        self.assertIsInstance(backend, ProviderBackend)
        assert_provider_backend_conformance(backend)

    def test_non_conforming_backend_rejected(self) -> None:
        class MissingCapabilities:
            def invoke(self, request: ProviderRequest) -> ProviderResponse:  # pragma: no cover
                return ProviderResponse(provider_name="x", model_name=None, output_text="x")

        with self.assertRaises(ProviderBackendConformanceError):
            assert_provider_backend_conformance(MissingCapabilities())

    def test_registry_register_backend_and_get(self) -> None:
        registry = ProviderRegistry()
        backend = _DeterministicBackend()
        registry.register_backend("mock", backend, identity_version="1.0")
        self.assertIs(registry.get("mock"), backend)

    def test_registry_capabilities_from_backend(self) -> None:
        registry = ProviderRegistry()
        registry.register_backend("mock", _DeterministicBackend(), identity_version="1.0")
        caps = registry.get_capabilities("mock")
        self.assertEqual(caps.supported_models, ("gpt-4",))
        self.assertEqual(caps.metadata["tier"], "test")

    def test_invoke_returns_canonical_provider_response(self) -> None:
        backend = _DeterministicBackend()
        response = invoke_provider_backend(backend, _request())
        self.assertIsInstance(response, ProviderResponse)
        self.assertEqual(response.output_text, "echo:hello")

    def test_invoke_is_deterministic_for_identical_requests(self) -> None:
        backend = _DeterministicBackend()
        req = _request()
        first = invoke_provider_backend(backend, req)
        second = invoke_provider_backend(backend, req)
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_no_mutation_of_request_or_signal(self) -> None:
        backend = _DeterministicBackend()
        req = _request()
        before = req.to_dict()
        invoke_provider_backend(backend, req)
        after = req.to_dict()
        self.assertEqual(before, after)
        with self.assertRaises(FrozenInstanceError):
            req.signal.text = "mutate"  # type: ignore[misc]

    def test_legacy_invoke_signature_supported_with_context(self) -> None:
        class _Context:
            request_id = "req-legacy"

        backend = _LegacyContextBackend()
        response = invoke_provider_backend(backend, _request(), context=_Context())
        self.assertEqual(response.output_text, "ctx:req-legacy")

    def test_non_provider_response_raises_typed_error(self) -> None:
        with self.assertRaises(ProviderResponseError):
            invoke_provider_backend(_MalformedBackend(), _request())

    def test_backend_exception_wrapped_as_provider_execution_error(self) -> None:
        with self.assertRaises(ProviderExecutionError) as cm:
            invoke_provider_backend(_FailingBackend(), _request())
        msg = str(cm.exception)
        self.assertIn("backend down", msg)
        self.assertIn("provider='mock'", msg)
        self.assertIn("scena='Analyst@1.0'", msg)

    def test_lifecycle_helpers_call_optional_hooks(self) -> None:
        backend = _LifecycleBackend()
        maybe_load_model(backend)
        maybe_load_model(backend)
        maybe_shutdown(backend)
        maybe_shutdown(backend)
        self.assertEqual(backend.loaded, 2)
        self.assertEqual(backend.closed, 2)


if __name__ == "__main__":
    unittest.main()
