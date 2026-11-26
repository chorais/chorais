"""Unit tests for X.4.7.4 — GovernorOrchestrationRuntime final binding layer."""

from __future__ import annotations

import unittest
from dataclasses import dataclass
from datetime import datetime, timezone
from types import SimpleNamespace

from chorais.execution.governor.orchestration_runtime import GovernorOrchestrationRuntime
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
        self.calls: list[str] = []

    def evaluate_token_budget(self, usage: TokenUsage, budget: TokenBudget) -> GovernorDecision:
        self.calls.append("token")
        return GovernorDecision(
            is_allowed=usage.total_tokens <= budget.max_total_tokens,
            reason="token_ok" if usage.total_tokens <= budget.max_total_tokens else "token_exceeded",
            token_usage=usage,
            metadata={"limit": budget.max_total_tokens},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

    def evaluate_concurrency(self, current_concurrency: int, limit: ConcurrencyLimit) -> GovernorDecision:
        self.calls.append("concurrency")
        return GovernorDecision(
            is_allowed=current_concurrency < limit.max_concurrent_requests,
            reason="concurrency_ok" if current_concurrency < limit.max_concurrent_requests else "concurrency_exceeded",
            concurrency_count=current_concurrency,
            metadata={"limit": limit.max_concurrent_requests},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

    def evaluate_rate_limit(self, current_count: int, limit: RateLimit) -> GovernorDecision:
        self.calls.append("rate")
        return GovernorDecision(
            is_allowed=current_count < limit.max_requests,
            reason="rate_ok" if current_count < limit.max_requests else "rate_exceeded",
            rate_limit_count=current_count,
            metadata={"limit": limit.max_requests},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

    def capabilities(self):
        from chorais.governor.models import GovernorBackendCapabilities

        return GovernorBackendCapabilities()


class _TokenErrorBackend(_DeterministicGovernorBackend):
    def evaluate_token_budget(self, usage: TokenUsage, budget: TokenBudget) -> GovernorDecision:
        raise GovernorTokenError(
            "token fail",
            scena_name="Scena@1.0",
            provider_name=usage.provider_name,
            context_metadata={"phase": "token"},
        )


class _RateErrorBackend(_DeterministicGovernorBackend):
    def evaluate_rate_limit(self, current_count: int, limit: RateLimit) -> GovernorDecision:
        raise GovernorRateLimitError(
            "rate fail",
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

    cfg = _GovernorConfig(
        backend_name="default_governor",
        token_budget=TokenBudget(max_total_tokens=20, window_seconds=60),
        concurrency_limit=ConcurrencyLimit(max_concurrent_requests=3),
        rate_limit=RateLimit(max_requests=5, window_seconds=60),
    )

    return SimpleNamespace(
        scena_context=SimpleNamespace(governor_config=cfg),
        registry=hub,
        metadata={"governor": {}},
        runtime_state={"current_concurrency": 1, "current_rate_count": 2},
        persona_id="Scena@1.0",
    )


class TestGovernorOrchestrationRuntimeX474(unittest.TestCase):
    def test_composes_governor_runtime(self) -> None:
        rt = GovernorOrchestrationRuntime()
        self.assertIsInstance(rt.runtime, GovernorRuntime)

    def test_evaluate_uses_registry_hub_and_returns_decision(self) -> None:
        backend = _DeterministicGovernorBackend()
        rt = GovernorOrchestrationRuntime()
        ctx = _context(backend)

        decision = rt.evaluate(ctx, _usage())

        self.assertTrue(decision.is_allowed)
        self.assertEqual(backend.calls, ["token", "concurrency", "rate"])

    def test_check_and_gate_violation_path(self) -> None:
        backend = _DeterministicGovernorBackend()
        rt = GovernorOrchestrationRuntime()
        ctx = _context(backend)
        ctx.runtime_state["current_concurrency"] = 3

        decision = rt.check_and_gate(ctx, _usage())

        self.assertFalse(decision.is_allowed)
        self.assertGreaterEqual(len(ctx.metadata["governor"].get("runtime_gates", [])), 1)

    def test_escalate_generation(self) -> None:
        backend = _DeterministicGovernorBackend()
        rt = GovernorOrchestrationRuntime()
        ctx = _context(backend)
        ctx.runtime_state["current_rate_count"] = 5

        decision = rt.check_and_gate(ctx, _usage())
        esc = rt.escalate(ctx, decision)

        self.assertIsInstance(esc, GovernorEscalation)
        self.assertEqual(len(ctx.metadata["governor"]["escalations"]), 1)

    def test_is_allowed_wrapper(self) -> None:
        rt = GovernorOrchestrationRuntime()
        self.assertTrue(rt.is_allowed(_context(_DeterministicGovernorBackend()), _usage()))

    def test_metadata_shape_present(self) -> None:
        rt = GovernorOrchestrationRuntime()
        ctx = _context(_DeterministicGovernorBackend())

        rt.check_and_gate(ctx, _usage())

        meta = ctx.metadata["governor"]
        for key in ("token_usage", "concurrency", "rate_limit", "decision", "is_allowed", "escalations", "timestamp"):
            self.assertIn(key, meta)

    def test_deterministic_across_runs(self) -> None:
        rt = GovernorOrchestrationRuntime()
        ctx = _context(_DeterministicGovernorBackend())

        a = rt.evaluate(ctx, _usage())
        b = rt.evaluate(ctx, _usage())
        self.assertEqual(a, b)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_error_propagation_token(self) -> None:
        rt = GovernorOrchestrationRuntime()
        with self.assertRaises(GovernorTokenError):
            rt.evaluate(_context(_TokenErrorBackend()), _usage())

    def test_error_propagation_rate(self) -> None:
        rt = GovernorOrchestrationRuntime()
        with self.assertRaises(GovernorRateLimitError):
            rt.evaluate(_context(_RateErrorBackend()), _usage())

    def test_escalate_requires_decision(self) -> None:
        rt = GovernorOrchestrationRuntime()
        with self.assertRaises(GovernorEscalationError):
            rt.escalate(_context(_DeterministicGovernorBackend()), object())  # type: ignore[arg-type]

    def test_missing_backend_raises_typed_error(self) -> None:
        rt = GovernorOrchestrationRuntime()
        ctx = _context(_DeterministicGovernorBackend())
        ctx.scena_context.governor_config = _GovernorConfig(
            backend_name="missing",
            token_budget=TokenBudget(max_total_tokens=20, window_seconds=60),
            concurrency_limit=ConcurrencyLimit(max_concurrent_requests=3),
            rate_limit=RateLimit(max_requests=5, window_seconds=60),
        )

        with self.assertRaises(GovernorEscalationError):
            rt.evaluate(ctx, _usage())


if __name__ == "__main__":
    unittest.main()
