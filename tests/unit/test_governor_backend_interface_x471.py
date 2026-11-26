"""Unit tests for X.4.7.1 — GovernorBackend protocol interface and integration."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone

from chorais.execution.registry_errors import GovernorRegistryError
from chorais.governor.backend import (
    GovernorBackend,
    GovernorBackendConformanceError,
    GovernorBackendLifecycle,
    assert_governor_backend_conformance,
    maybe_load_model,
    maybe_shutdown,
)
from chorais.governor.models import (
    ConcurrencyLimit,
    GovernorBackendCapabilities,
    GovernorConcurrencyError,
    GovernorDecision,
    GovernorRateLimitError,
    GovernorTokenError,
    RateLimit,
    TokenBudget,
    TokenUsage,
)
from chorais.governor.registry import GovernorBackendNotFoundError, GovernorRegistry


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


class _DeterministicMockGovernorBackend:
    def __init__(self) -> None:
        self.loaded = 0
        self.closed = 0

    def evaluate_token_budget(
        self, usage: TokenUsage, budget: TokenBudget
    ) -> GovernorDecision:
        allowed = usage.total_tokens <= budget.max_total_tokens
        reason = "within_token_budget" if allowed else "token_budget_exceeded"
        return GovernorDecision(
            is_allowed=allowed,
            reason=reason,
            token_usage=usage,
            metadata={
                "limit": budget.max_total_tokens,
                "observed": usage.total_tokens,
                "window_seconds": budget.window_seconds,
            },
            timestamp=_utc(),
        )

    def evaluate_concurrency(
        self, current_concurrency: int, limit: ConcurrencyLimit
    ) -> GovernorDecision:
        if current_concurrency < 0:
            raise GovernorConcurrencyError(
                "current_concurrency must be non-negative",
                provider_name=limit.provider_name,
                context_metadata={"current_concurrency": current_concurrency},
            )
        allowed = current_concurrency < limit.max_concurrent_requests
        return GovernorDecision(
            is_allowed=allowed,
            reason="within_concurrency" if allowed else "concurrency_limit_reached",
            concurrency_count=current_concurrency,
            metadata={
                "limit": limit.max_concurrent_requests,
                "provider": limit.provider_name,
                "model": limit.model_name,
            },
            timestamp=_utc(),
        )

    def evaluate_rate_limit(self, current_count: int, limit: RateLimit) -> GovernorDecision:
        if current_count < 0:
            raise GovernorRateLimitError(
                "current_count must be non-negative",
                provider_name=limit.provider_name,
                context_metadata={"current_count": current_count},
            )
        allowed = current_count < limit.max_requests
        return GovernorDecision(
            is_allowed=allowed,
            reason="within_rate_limit" if allowed else "rate_limit_exceeded",
            rate_limit_count=current_count,
            metadata={
                "limit": limit.max_requests,
                "window_seconds": limit.window_seconds,
                "provider": limit.provider_name,
                "model": limit.model_name,
            },
            timestamp=_utc(),
        )

    def capabilities(self) -> GovernorBackendCapabilities:
        return GovernorBackendCapabilities(
            supports_token_tracking=True,
            supports_concurrency_tracking=True,
            supports_rate_limits=True,
            metadata={"backend": "deterministic-mock"},
        )

    def load_model(self) -> None:
        self.loaded += 1

    def shutdown(self) -> None:
        self.closed += 1


class _BadBackendMissingRateMethod:
    def evaluate_token_budget(
        self, usage: TokenUsage, budget: TokenBudget
    ) -> GovernorDecision:  # pragma: no cover
        return GovernorDecision(is_allowed=True, reason="ok", token_usage=usage)

    def evaluate_concurrency(
        self, current_concurrency: int, limit: ConcurrencyLimit
    ) -> GovernorDecision:  # pragma: no cover
        return GovernorDecision(is_allowed=True, reason="ok", concurrency_count=0)

    def capabilities(self) -> GovernorBackendCapabilities:
        return GovernorBackendCapabilities()


class _TypedErrorBackend(_DeterministicMockGovernorBackend):
    def evaluate_token_budget(
        self, usage: TokenUsage, budget: TokenBudget
    ) -> GovernorDecision:
        raise GovernorTokenError(
            "token backend failure",
            scena_name="Scena@1.0",
            provider_name=usage.provider_name,
            context_metadata={"phase": "evaluate_token_budget"},
        )


class TestGovernorBackendProtocolX471(unittest.TestCase):
    def setUp(self) -> None:
        self.backend = _DeterministicMockGovernorBackend()
        self.usage = TokenUsage(
            input_tokens=10,
            output_tokens=5,
            total_tokens=15,
            provider_name="openai",
            model_name="gpt-4.1",
            timestamp=_utc(),
        )
        self.budget = TokenBudget(
            max_total_tokens=20,
            max_input_tokens=15,
            max_output_tokens=10,
            window_seconds=60,
            metadata={"scena": "Scena@1.0"},
        )
        self.concurrency_limit = ConcurrencyLimit(
            max_concurrent_requests=3,
            provider_name="openai",
            model_name="gpt-4.1",
        )
        self.rate_limit = RateLimit(
            max_requests=100,
            window_seconds=60,
            provider_name="openai",
            model_name="gpt-4.1",
        )

    def test_protocol_runtime_checkable(self) -> None:
        self.assertIsInstance(self.backend, GovernorBackend)
        assert_governor_backend_conformance(self.backend)

    def test_non_conforming_backend_rejected(self) -> None:
        with self.assertRaises(GovernorBackendConformanceError):
            assert_governor_backend_conformance(_BadBackendMissingRateMethod())

    def test_conformance_error_inherits_registry_error(self) -> None:
        self.assertTrue(issubclass(GovernorBackendConformanceError, GovernorRegistryError))

    def test_decision_construction_token(self) -> None:
        decision = self.backend.evaluate_token_budget(self.usage, self.budget)
        self.assertIsInstance(decision, GovernorDecision)
        self.assertTrue(decision.is_allowed)
        self.assertEqual(decision.reason, "within_token_budget")
        self.assertEqual(decision.metadata["limit"], 20)

    def test_decision_construction_concurrency(self) -> None:
        decision = self.backend.evaluate_concurrency(2, self.concurrency_limit)
        self.assertTrue(decision.is_allowed)
        self.assertEqual(decision.concurrency_count, 2)

    def test_decision_construction_rate_limit(self) -> None:
        decision = self.backend.evaluate_rate_limit(50, self.rate_limit)
        self.assertTrue(decision.is_allowed)
        self.assertEqual(decision.rate_limit_count, 50)

    def test_deterministic_decisions_for_identical_inputs(self) -> None:
        first = self.backend.evaluate_token_budget(self.usage, self.budget)
        second = self.backend.evaluate_token_budget(self.usage, self.budget)
        self.assertEqual(first, second)
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_capabilities_reporting(self) -> None:
        caps = self.backend.capabilities()
        self.assertTrue(caps.supports_token_tracking)
        self.assertTrue(caps.supports_concurrency_tracking)
        self.assertTrue(caps.supports_rate_limits)
        self.assertEqual(caps.metadata["backend"], "deterministic-mock")

    def test_typed_error_propagation(self) -> None:
        backend = _TypedErrorBackend()
        with self.assertRaises(GovernorTokenError) as cm:
            backend.evaluate_token_budget(self.usage, self.budget)
        self.assertEqual(cm.exception.scena_name, "Scena@1.0")
        self.assertEqual(cm.exception.provider_name, "openai")

    def test_input_models_not_mutated(self) -> None:
        usage_before = self.usage.to_dict()
        budget_before = self.budget.to_dict()
        limit_before = self.concurrency_limit.to_dict()
        rate_before = self.rate_limit.to_dict()

        self.backend.evaluate_token_budget(self.usage, self.budget)
        self.backend.evaluate_concurrency(1, self.concurrency_limit)
        self.backend.evaluate_rate_limit(1, self.rate_limit)

        self.assertEqual(usage_before, self.usage.to_dict())
        self.assertEqual(budget_before, self.budget.to_dict())
        self.assertEqual(limit_before, self.concurrency_limit.to_dict())
        self.assertEqual(rate_before, self.rate_limit.to_dict())

        with self.assertRaises(FrozenInstanceError):
            self.usage.total_tokens = 99  # type: ignore[misc]

    def test_lifecycle_helpers(self) -> None:
        self.assertTrue(isinstance(self.backend, GovernorBackendLifecycle))
        maybe_load_model(self.backend)
        maybe_load_model(self.backend)
        maybe_shutdown(self.backend)
        maybe_shutdown(self.backend)
        self.assertEqual(self.backend.loaded, 2)
        self.assertEqual(self.backend.closed, 2)


class TestGovernorRegistryIntegrationX471(unittest.TestCase):
    def test_register_backend_and_get(self) -> None:
        registry = GovernorRegistry()
        backend = _DeterministicMockGovernorBackend()
        registry.register_backend("default_governor", backend, identity_version="1.0")
        self.assertIs(registry.get("default_governor"), backend)

    def test_get_unknown_backend_raises(self) -> None:
        registry = GovernorRegistry()
        with self.assertRaises(GovernorBackendNotFoundError):
            registry.get("missing")

    def test_list_backends_sorted(self) -> None:
        registry = GovernorRegistry()
        registry.register_backend("b", _DeterministicMockGovernorBackend(), identity_version="1.0")
        registry.register_backend("a", _DeterministicMockGovernorBackend(), identity_version="1.0")
        self.assertEqual(registry.list(), ["a", "b"])

    def test_registry_capabilities_from_backend(self) -> None:
        registry = GovernorRegistry()
        registry.register_backend("default_governor", _DeterministicMockGovernorBackend(), identity_version="1.0")
        caps = registry.capabilities("default_governor")
        self.assertTrue(caps.supports_token_tracking)


if __name__ == "__main__":
    unittest.main()
