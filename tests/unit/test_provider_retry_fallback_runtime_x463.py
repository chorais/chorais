"""Unit tests for X.4.6.3 - ProviderRetryFallbackRuntime."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import MappingProxyType

from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.provider.retry_fallback_runtime import ProviderRetryFallbackRuntime
from chorais.memory.registry import MemoryRegistry
from chorais.providers.models import (
    ProviderErrorModel,
    ProviderExecutionError,
    ProviderFallbackPolicy,
    ProviderRequest,
    ProviderResponse,
    ProviderRetryPolicy,
    ProviderSignal,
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


def _context() -> ExecutionContext:
    providers = ProviderRegistry()
    hub = RuntimeRegistryHub(
        providers=providers,
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
    )
    return ExecutionContext(
        request_id="req-x463",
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
            active_provider="openai",
            provider_config={},
        ),
        memory_context=MemoryContext(memory_backend=None),
        safety_context={},
        token_budget_context=TokenBudgetContext(token_ceiling=100),
        metadata={},
        runtime_state=MappingProxyType({}),
        provider_info={},
    )


def _request(provider: str = "openai", model: str | None = "gpt-4") -> ProviderRequest:
    return ProviderRequest(
        provider_name=provider,
        model_name=model,
        signal=ProviderSignal(
            text="hello",
            source="user",
            timestamp=datetime.now(timezone.utc),
            metadata={"request_id": "req-x463", "scena_name": "Analyst@1.0"},
        ),
        parameters={"temperature": 0.0},
        metadata={"scena_name": "Analyst@1.0"},
    )


class TestProviderRetryFallbackRuntimeX463(unittest.TestCase):
    def test_should_retry_matches_retry_on(self) -> None:
        runtime = ProviderRetryFallbackRuntime()
        policy = ProviderRetryPolicy(max_retries=2, retry_on=("rate_limit",), backoff_strategy="none", backoff_ms=0)
        err = ProviderErrorModel(
            provider_name="openai",
            model_name="gpt-4",
            error_type="rate_limit",
            message="rate limited",
        )
        self.assertTrue(runtime.should_retry(err, policy))

    def test_should_fallback_matches_conditions(self) -> None:
        runtime = ProviderRetryFallbackRuntime()
        policy = ProviderFallbackPolicy(
            fallback_providers=("backup",),
            fallback_models=("backup-model",),
            conditions={"on": ["backend_error"]},
        )
        err = ProviderErrorModel(
            provider_name="openai",
            model_name="gpt-4",
            error_type="backend_error",
            message="backend down",
        )
        self.assertTrue(runtime.should_fallback(err, policy))

    def test_backoff_is_deterministic_linear_and_exponential(self) -> None:
        runtime = ProviderRetryFallbackRuntime()
        linear = ProviderRetryPolicy(max_retries=3, retry_on=("timeout",), backoff_strategy="linear", backoff_ms=10)
        expo = ProviderRetryPolicy(max_retries=3, retry_on=("timeout",), backoff_strategy="exponential", backoff_ms=10)

        self.assertEqual(runtime.backoff_ms(1, linear), 10)
        self.assertEqual(runtime.backoff_ms(2, linear), 20)
        self.assertEqual(runtime.backoff_ms(1, expo), 20)
        self.assertEqual(runtime.backoff_ms(2, expo), 40)

    def test_apply_fallback_selects_lexicographically_stable_candidate(self) -> None:
        runtime = ProviderRetryFallbackRuntime()
        context = _context()
        request = _request(provider="openai", model="gpt-4")
        error = ProviderErrorModel(
            provider_name="openai",
            model_name="gpt-4",
            error_type="backend_error",
            message="fail",
        )
        policy = ProviderFallbackPolicy(
            fallback_providers=("zeta", "alpha"),
            fallback_models=("z-model", "a-model"),
            conditions={"on": ["backend_error"]},
        )

        next_request = runtime.apply_fallback(
            context,
            request,
            error,
            policy,
            attempted={("openai", "gpt-4")},
        )

        self.assertIsNotNone(next_request)
        assert next_request is not None
        self.assertEqual(next_request.provider_name, "alpha")
        self.assertEqual(next_request.model_name, "a-model")

    def test_execute_with_retry_returns_response_on_recovered_error(self) -> None:
        runtime = ProviderRetryFallbackRuntime()
        context = _context()
        request = _request()
        policy = ProviderRetryPolicy(
            max_retries=2,
            retry_on=("rate_limit",),
            backoff_strategy="linear",
            backoff_ms=5,
        )
        fallback = ProviderFallbackPolicy()

        calls = {"n": 0}

        def _invoker(req: ProviderRequest) -> ProviderResponse:
            calls["n"] += 1
            if calls["n"] < 3:
                raise ProviderExecutionError("rate limit", provider_name=req.provider_name)
            return ProviderResponse(
                provider_name=req.provider_name,
                model_name=req.model_name,
                output_text="ok",
                metadata={"tokens_in": 1, "tokens_out": 1},
            )

        result = runtime.execute_with_retry(
            context,
            request,
            invoker=_invoker,
            retry_policy=policy,
            fallback_policy=fallback,
        )

        self.assertIsInstance(result, ProviderResponse)
        self.assertEqual(calls["n"], 3)
        self.assertEqual(len(context.metadata["provider"]["retries"]), 2)
        self.assertEqual(context.metadata["provider"]["final_outcome"], "success")

    def test_execute_with_retry_returns_error_model_when_exhausted(self) -> None:
        runtime = ProviderRetryFallbackRuntime()
        context = _context()
        request = _request()
        policy = ProviderRetryPolicy(
            max_retries=1,
            retry_on=("timeout",),
            backoff_strategy="none",
            backoff_ms=0,
        )
        fallback = ProviderFallbackPolicy()

        def _invoker(req: ProviderRequest) -> ProviderResponse:
            raise ProviderExecutionError("backend down", provider_name=req.provider_name)

        result = runtime.execute_with_retry(
            context,
            request,
            invoker=_invoker,
            retry_policy=policy,
            fallback_policy=fallback,
        )

        self.assertIsInstance(result, ProviderErrorModel)
        self.assertEqual(result.provider_name, "openai")
        self.assertEqual(context.metadata["provider"]["final_outcome"], "error")
        self.assertIn("final_error", context.metadata["provider"])

    def test_execute_with_retry_uses_fallback_request_then_succeeds(self) -> None:
        runtime = ProviderRetryFallbackRuntime()
        context = _context()
        request = _request(provider="openai", model="gpt-4")
        retry = ProviderRetryPolicy(max_retries=0, retry_on=("backend_error",), backoff_strategy="none", backoff_ms=0)
        fallback = ProviderFallbackPolicy(
            fallback_providers=("backup",),
            fallback_models=("backup-model",),
            conditions={"on": ["backend_error"]},
        )

        seen: list[tuple[str, str | None]] = []

        def _invoker(req: ProviderRequest) -> ProviderResponse:
            seen.append((req.provider_name, req.model_name))
            if req.provider_name == "openai":
                raise ProviderExecutionError("backend fail", provider_name=req.provider_name)
            return ProviderResponse(
                provider_name=req.provider_name,
                model_name=req.model_name,
                output_text="fallback-ok",
            )

        result = runtime.execute_with_retry(
            context,
            request,
            invoker=_invoker,
            retry_policy=retry,
            fallback_policy=fallback,
        )

        self.assertIsInstance(result, ProviderResponse)
        assert isinstance(result, ProviderResponse)
        self.assertEqual(result.provider_name, "backup")
        self.assertEqual(seen[0], ("openai", "gpt-4"))
        self.assertEqual(seen[1], ("backup", "backup-model"))
        self.assertEqual(len(context.metadata["provider"]["fallbacks"]), 1)


if __name__ == "__main__":
    unittest.main()
