"""Unit tests for X.4.7.2 — GovernorRuntime enforcement pipeline."""

from __future__ import annotations

import unittest
from dataclasses import dataclass
from datetime import datetime, timezone
from types import SimpleNamespace

from chorais.execution.governor.runtime import GovernorRuntime
from chorais.execution.hub import RuntimeRegistryHub
from chorais.governor.models import (
    ConcurrencyLimit,
    GovernorDecision,
    GovernorEscalation,
    GovernorEscalationError,
    GovernorRateLimitError,
    GovernorTokenError,
    RateLimit,
    TokenBudget,
    TokenUsage,
)
from chorais.governor.registry import GovernorRegistry
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry


@dataclass(frozen=True)
class _GovernorConfig:
    backend_name: str
    token_budget: TokenBudget
    concurrency_limit: ConcurrencyLimit
    rate_limit: RateLimit


class _DeterministicGovernorBackend:
    def __init__(self) -> None:
        self.call_order: list[str] = []

    def evaluate_token_budget(
        self, usage: TokenUsage, budget: TokenBudget
    ) -> GovernorDecision:
        self.call_order.append("token")
        allowed = usage.total_tokens <= budget.max_total_tokens
        return GovernorDecision(
            is_allowed=allowed,
            reason="token_ok" if allowed else "token_exceeded",
            token_usage=usage,
            metadata={"stage": "token", "limit": budget.max_total_tokens},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

    def evaluate_concurrency(
        self, current_concurrency: int, limit: ConcurrencyLimit
    ) -> GovernorDecision:
        self.call_order.append("concurrency")
        allowed = current_concurrency < limit.max_concurrent_requests
        return GovernorDecision(
            is_allowed=allowed,
            reason="concurrency_ok" if allowed else "concurrency_exceeded",
            concurrency_count=current_concurrency,
            metadata={
                "stage": "concurrency",
                "limit": limit.max_concurrent_requests,
            },
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

    def evaluate_rate_limit(self, current_count: int, limit: RateLimit) -> GovernorDecision:
        self.call_order.append("rate")
        allowed = current_count < limit.max_requests
        return GovernorDecision(
            is_allowed=allowed,
            reason="rate_ok" if allowed else "rate_exceeded",
            rate_limit_count=current_count,
            metadata={"stage": "rate", "limit": limit.max_requests},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

    def capabilities(self):
        from chorais.governor.models import GovernorBackendCapabilities

        return GovernorBackendCapabilities()


class _TokenErrorBackend(_DeterministicGovernorBackend):
    def evaluate_token_budget(
        self, usage: TokenUsage, budget: TokenBudget
    ) -> GovernorDecision:
        raise GovernorTokenError(
            "token failure",
            scena_name="Scena@1.0",
            provider_name=usage.provider_name,
            context_metadata={"phase": "token"},
        )


class _RateErrorBackend(_DeterministicGovernorBackend):
    def evaluate_rate_limit(self, current_count: int, limit: RateLimit) -> GovernorDecision:
        raise GovernorRateLimitError(
            "rate failure",
            scena_name="Scena@1.0",
            provider_name=limit.provider_name,
            context_metadata={"phase": "rate"},
        )


def _usage(total: int = 15) -> TokenUsage:
    return TokenUsage(
        input_tokens=10,
        output_tokens=total - 10,
        total_tokens=total,
        provider_name="openai",
        model_name="gpt-4.1",
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _context(backend: object) -> SimpleNamespace:
    governors = GovernorRegistry()
    governors.register_backend("default_governor", backend, identity_version="1.0")

    hub = RuntimeRegistryHub(
        providers=ProviderRegistry(),
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
        governors=governors,
    )

    config = _GovernorConfig(
        backend_name="default_governor",
        token_budget=TokenBudget(max_total_tokens=20, window_seconds=60),
        concurrency_limit=ConcurrencyLimit(max_concurrent_requests=3),
        rate_limit=RateLimit(max_requests=5, window_seconds=60),
    )

    return SimpleNamespace(
        scena_context=SimpleNamespace(governor_config=config),
        registry=hub,
        metadata={"governor": {}},
        runtime_state={"current_concurrency": 1, "current_rate_count": 2},
        persona_id="Scena@1.0",
    )


class TestGovernorRuntimeX472(unittest.TestCase):
    def test_backend_resolution_via_hub_governors(self) -> None:
        backend = _DeterministicGovernorBackend()
        runtime = GovernorRuntime()
        ctx = _context(backend)

        decision = runtime.evaluate(ctx, _usage())

        self.assertTrue(decision.is_allowed)
        self.assertEqual(backend.call_order, ["token", "concurrency", "rate"])

    def test_combines_disallowed_decisions_deterministically(self) -> None:
        backend = _DeterministicGovernorBackend()
        runtime = GovernorRuntime()
        ctx = _context(backend)
        ctx.runtime_state["current_concurrency"] = 3
        ctx.runtime_state["current_rate_count"] = 5

        decision = runtime.evaluate(ctx, _usage(total=25))

        self.assertFalse(decision.is_allowed)
        self.assertIn("token_budget:token_exceeded", decision.reason)
        self.assertIn("concurrency:concurrency_exceeded", decision.reason)
        self.assertIn("rate_limit:rate_exceeded", decision.reason)
        self.assertEqual(decision.metadata["violations"], ["token_budget", "concurrency", "rate_limit"])

    def test_check_and_gate_sets_runtime_gate_metadata(self) -> None:
        backend = _DeterministicGovernorBackend()
        runtime = GovernorRuntime()
        ctx = _context(backend)

        decision = runtime.check_and_gate(ctx, _usage())

        self.assertTrue(decision.is_allowed)
        gates = ctx.metadata["governor"]["runtime_gates"]
        self.assertEqual(len(gates), 1)
        self.assertFalse(gates[0]["gated"])

    def test_escalation_generation_and_metadata_attachment(self) -> None:
        backend = _DeterministicGovernorBackend()
        runtime = GovernorRuntime()
        ctx = _context(backend)
        ctx.runtime_state["current_rate_count"] = 5

        decision = runtime.check_and_gate(ctx, _usage())
        self.assertFalse(decision.is_allowed)

        escalation = runtime.escalate(ctx, decision)
        self.assertIsInstance(escalation, GovernorEscalation)
        self.assertEqual(escalation.violation_type, "rate_limit")
        self.assertEqual(len(ctx.metadata["governor"]["escalations"]), 1)

    def test_is_allowed_wrapper(self) -> None:
        backend = _DeterministicGovernorBackend()
        runtime = GovernorRuntime()
        ctx = _context(backend)
        self.assertTrue(runtime.is_allowed(ctx, _usage()))

    def test_execution_context_metadata_shape(self) -> None:
        backend = _DeterministicGovernorBackend()
        runtime = GovernorRuntime()
        ctx = _context(backend)

        runtime.evaluate(ctx, _usage())

        meta = ctx.metadata["governor"]
        self.assertIn("token_usage", meta)
        self.assertIn("concurrency", meta)
        self.assertIn("rate_limit", meta)
        self.assertIn("decision", meta)
        self.assertIn("is_allowed", meta)
        self.assertIn("escalations", meta)
        self.assertIn("timestamp", meta)

    def test_deterministic_behavior_across_runs(self) -> None:
        backend = _DeterministicGovernorBackend()
        runtime = GovernorRuntime()
        ctx = _context(backend)

        first = runtime.evaluate(ctx, _usage())
        second = runtime.evaluate(ctx, _usage())

        self.assertEqual(first, second)
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_typed_error_propagation_token(self) -> None:
        runtime = GovernorRuntime()
        ctx = _context(_TokenErrorBackend())

        with self.assertRaises(GovernorTokenError):
            runtime.evaluate(ctx, _usage())

    def test_typed_error_propagation_rate(self) -> None:
        runtime = GovernorRuntime()
        ctx = _context(_RateErrorBackend())

        with self.assertRaises(GovernorRateLimitError):
            runtime.evaluate(ctx, _usage())

    def test_escalate_requires_decision(self) -> None:
        runtime = GovernorRuntime()
        ctx = _context(_DeterministicGovernorBackend())

        with self.assertRaises(GovernorEscalationError):
            runtime.escalate(ctx, object())  # type: ignore[arg-type]

    def test_missing_backend_raises_typed_orchestration_error(self) -> None:
        runtime = GovernorRuntime()
        ctx = _context(_DeterministicGovernorBackend())
        ctx.scena_context.governor_config = _GovernorConfig(
            backend_name="missing",
            token_budget=TokenBudget(max_total_tokens=20, window_seconds=60),
            concurrency_limit=ConcurrencyLimit(max_concurrent_requests=3),
            rate_limit=RateLimit(max_requests=5, window_seconds=60),
        )

        with self.assertRaises(GovernorEscalationError):
            runtime.evaluate(ctx, _usage())

    def test_missing_governor_config_raises_typed_orchestration_error(self) -> None:
        runtime = GovernorRuntime()
        ctx = _context(_DeterministicGovernorBackend())
        ctx.scena_context = SimpleNamespace()

        with self.assertRaises(GovernorEscalationError):
            runtime.evaluate(ctx, _usage())


if __name__ == "__main__":
    unittest.main()
