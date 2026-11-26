"""Unit tests for X.4.6.2 - ProviderExecutionRuntime pipeline."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import MappingProxyType

from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.provider import ProviderExecutionRuntime
from chorais.memory.registry import MemoryRegistry
from chorais.providers.models import (
    ProviderBackendCapabilities,
    ProviderExecutionError,
    ProviderFallbackPolicy,
    ProviderRequest,
    ProviderResponse,
    ProviderRetryPolicy,
)
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import (
    ExecutionContext,
    MemoryContext,
    ProviderContext,
    ScenaRuntimeContext,
    TokenBudgetContext,
)
from chorais.safety.registry import SafetyRegistry


class _RecordingBackend:
    def __init__(self, *, output: str = "ok") -> None:
        self.output = output
        self.invocations: list[ProviderRequest] = []

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        self.invocations.append(request)
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=self.output,
            raw_output={"usage": {"prompt_tokens": 3, "completion_tokens": 2}},
            metadata={"provider": request.provider_name, "tokens_in": 3, "tokens_out": 2},
        )

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(
            supports_streaming=False,
            supports_batch=False,
            supported_models=("gpt-4", "backup-model"),
            metadata={"tier": "test"},
        )


class _FlakyBackend(_RecordingBackend):
    def __init__(self, failures: int, message: str = "rate limit") -> None:
        super().__init__(output="recovered")
        self.failures = failures
        self.message = message

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        self.invocations.append(request)
        if len(self.invocations) <= self.failures:
            raise ProviderExecutionError(self.message, provider_name=request.provider_name)
        return super().invoke(request)


class _FailingBackend(_RecordingBackend):
    def __init__(self, message: str = "backend down") -> None:
        super().__init__(output="never")
        self.message = message

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        self.invocations.append(request)
        raise ProviderExecutionError(self.message, provider_name=request.provider_name)


class _TrackingProviderRegistry(ProviderRegistry):
    def __init__(self) -> None:
        super().__init__()
        self.get_calls: list[str] = []

    def get(self, name: str):  # type: ignore[override]
        self.get_calls.append(name)
        return super().get(name)


def _context(
    providers: ProviderRegistry,
    provider_config: dict,
    *,
    active_provider: str | None = None,
) -> ExecutionContext:
    hub = RuntimeRegistryHub(
        providers=providers,
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
    )
    return ExecutionContext(
        request_id="req-x462",
        timestamp=datetime.now(timezone.utc),
        persona_id="Analyst@1.0",
        cluster_id="Cluster@1.0",
        assembly_id=None,
        scena_context=ScenaRuntimeContext(resources_effective_ir={}),
        registry=hub,
        registry_hub=hub,
        provider_context=ProviderContext(
            provider_registry=providers,
            registry_hub=hub,
            active_provider=active_provider,
            provider_config=provider_config,
        ),
        memory_context=MemoryContext(memory_backend=None),
        safety_context={},
        token_budget_context=TokenBudgetContext(token_ceiling=100),
        metadata={},
        runtime_state=MappingProxyType({}),
        provider_info={},
    )


class TestProviderExecutionRuntimeX462(unittest.TestCase):
    def test_invoke_constructs_signal_and_request(self) -> None:
        providers = ProviderRegistry()
        backend = _RecordingBackend(output="constructed")
        providers.register_backend("openai", backend, identity_version="1.0")
        context = _context(
            providers,
            {
                "provider": "openai",
                "model": "gpt-4",
                "temperature": 0.2,
                "max_tokens": 64,
            },
        )

        runtime = ProviderExecutionRuntime()
        response = runtime.invoke(context, "hello pipeline")

        self.assertEqual(response.output_text, "constructed")
        self.assertEqual(len(backend.invocations), 1)
        request = backend.invocations[0]
        self.assertEqual(request.provider_name, "openai")
        self.assertEqual(request.model_name, "gpt-4")
        self.assertEqual(request.signal.text, "hello pipeline")
        self.assertEqual(request.signal.source, "user")
        self.assertEqual(request.parameters["temperature"], 0.2)
        self.assertEqual(request.parameters["max_tokens"], 64)

    def test_invoke_request_uses_registry_providers_get(self) -> None:
        providers = _TrackingProviderRegistry()
        backend = _RecordingBackend(output="registry")
        providers.register_backend("openai", backend, identity_version="1.0")
        context = _context(providers, {"provider": "openai", "model": "gpt-4"})

        request = ProviderRequest(
            provider_name="openai",
            model_name="gpt-4",
            signal=backend_request_signal("registry path"),
            parameters={},
            metadata={"scena_name": "Analyst@1.0"},
        )

        runtime = ProviderExecutionRuntime()
        response = runtime.invoke_request(context, request)

        self.assertEqual(response.output_text, "registry")
        self.assertEqual(providers.get_calls, ["openai"])

    def test_retry_policy_applied_with_deterministic_backoff_record(self) -> None:
        providers = ProviderRegistry()
        flaky = _FlakyBackend(failures=2, message="rate limit exceeded")
        providers.register_backend("openai", flaky, identity_version="1.0")
        context = _context(
            providers,
            {
                "provider": "openai",
                "model": "gpt-4",
                "retry_policy": ProviderRetryPolicy(
                    max_retries=2,
                    retry_on=("rate_limit",),
                    backoff_strategy="linear",
                    backoff_ms=10,
                ),
            },
        )

        runtime = ProviderExecutionRuntime()
        response = runtime.invoke(context, "retry me")

        self.assertEqual(response.output_text, "recovered")
        meta = context.metadata["provider"]
        self.assertEqual(len(meta["retry_attempts"]), 2)
        self.assertEqual(len(meta["retries"]), 2)
        self.assertEqual(meta["retry_attempts"][0]["backoff_ms"], 10)
        self.assertEqual(meta["retry_attempts"][1]["backoff_ms"], 20)
        self.assertEqual(meta["final_outcome"], "success")

    def test_fallback_policy_applied_in_order(self) -> None:
        providers = ProviderRegistry()
        primary = _FailingBackend("backend failure")
        backup = _RecordingBackend(output="fallback-ok")
        providers.register_backend("primary", primary, identity_version="1.0")
        providers.register_backend("backup", backup, identity_version="1.0")
        context = _context(
            providers,
            {
                "provider": "primary",
                "model": "gpt-4",
                "retry_policy": ProviderRetryPolicy(
                    max_retries=0,
                    retry_on=("backend_error",),
                    backoff_strategy="none",
                    backoff_ms=0,
                ),
                "fallback_policy": ProviderFallbackPolicy(
                    fallback_providers=("backup",),
                    fallback_models=("backup-model",),
                    conditions={"on": ["backend_error"]},
                ),
            },
        )

        runtime = ProviderExecutionRuntime()
        response = runtime.invoke(context, "needs fallback")

        self.assertEqual(response.output_text, "fallback-ok")
        self.assertEqual(response.provider_name, "backup")
        self.assertEqual(response.model_name, "backup-model")
        meta = context.metadata["provider"]
        self.assertEqual(len(meta["fallbacks_used"]), 1)
        self.assertEqual(len(meta["fallbacks"]), 1)
        self.assertEqual(meta["fallbacks_used"][0]["to_provider"], "backup")
        self.assertEqual(meta["final_outcome"], "success")

    def test_failure_path_records_provider_error_model(self) -> None:
        providers = ProviderRegistry()
        providers.register_backend("openai", _FailingBackend("rate limit hard fail"), identity_version="1.0")
        context = _context(
            providers,
            {
                "provider": "openai",
                "model": "gpt-4",
                "retry_policy": ProviderRetryPolicy(
                    max_retries=1,
                    retry_on=("timeout",),
                    backoff_strategy="none",
                    backoff_ms=0,
                ),
            },
        )

        runtime = ProviderExecutionRuntime()
        with self.assertRaises(ProviderExecutionError):
            runtime.invoke(context, "fail")

        meta = context.metadata["provider"]
        self.assertEqual(meta["final_outcome"], "error")
        self.assertIn("final_error", meta)
        self.assertGreaterEqual(len(meta["errors"]), 1)
        err = meta["errors"][-1]
        self.assertEqual(err["provider_name"], "openai")
        self.assertEqual(err["model_name"], "gpt-4")
        self.assertIn(err["error_type"], {"backend_error", "unknown", "rate_limit"})

    def test_invoke_request_does_not_mutate_prebuilt_request(self) -> None:
        providers = ProviderRegistry()
        backend = _RecordingBackend(output="immutable")
        providers.register_backend("openai", backend, identity_version="1.0")
        context = _context(providers, {"provider": "openai", "model": "gpt-4"})

        request = ProviderRequest(
            provider_name="openai",
            model_name="gpt-4",
            signal=backend_request_signal("immutable"),
            parameters={"temperature": 0.1},
            metadata={"scena_name": "Analyst@1.0"},
        )
        before = request.to_dict()

        runtime = ProviderExecutionRuntime()
        runtime.invoke_request(context, request)

        self.assertEqual(before, request.to_dict())

    def test_metadata_contains_required_execution_fields(self) -> None:
        providers = ProviderRegistry()
        providers.register_backend("openai", _RecordingBackend(output="meta"), identity_version="1.0")
        context = _context(providers, {"provider": "openai", "model": "gpt-4"})

        runtime = ProviderExecutionRuntime()
        runtime.invoke(context, "meta")

        meta = context.metadata["provider"]
        self.assertEqual(meta["primary_provider"], "openai")
        self.assertEqual(meta["primary_model"], "gpt-4")
        self.assertEqual(meta["selected_provider"], "openai")
        self.assertEqual(meta["selected_model"], "gpt-4")
        self.assertIn("started_at", meta)
        self.assertIn("finished_at", meta)
        self.assertIn("latency_ms", meta)

    def test_deterministic_output_for_identical_request(self) -> None:
        providers = ProviderRegistry()
        providers.register_backend("openai", _RecordingBackend(output="stable"), identity_version="1.0")
        context = _context(providers, {"provider": "openai", "model": "gpt-4"})
        request = ProviderRequest(
            provider_name="openai",
            model_name="gpt-4",
            signal=backend_request_signal("deterministic"),
            parameters={"temperature": 0.0},
            metadata={"scena_name": "Analyst@1.0"},
        )

        runtime = ProviderExecutionRuntime()
        a = runtime.invoke_request(context, request)
        b = runtime.invoke_request(context, request)

        self.assertEqual(a.to_dict(), b.to_dict())


def backend_request_signal(text: str):
    from chorais.providers.models import ProviderSignal

    return ProviderSignal(
        text=text,
        source="user",
        timestamp=datetime.now(timezone.utc),
        metadata={"request_id": "req-x462", "scena_name": "Analyst@1.0"},
    )


if __name__ == "__main__":
    unittest.main()
