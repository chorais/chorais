"""Unit tests for X.4.7.0 — token and concurrency governor data models."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone
from unittest.mock import Mock

from chorais.execution.registry_errors import GovernorRegistryError
from chorais.governor.models import (
    ConcurrencyLimit,
    GovernorBackendCapabilities,
    GovernorConcurrencyError,
    GovernorDecision,
    GovernorEscalation,
    GovernorEscalationError,
    GovernorRateLimitError,
    GovernorTokenError,
    RateLimit,
    TokenBudget,
    TokenUsage,
)


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


class TestTokenUsage(unittest.TestCase):
    def test_constructs_and_serializes(self) -> None:
        usage = TokenUsage(
            input_tokens=10,
            output_tokens=5,
            total_tokens=15,
            provider_name="openai",
            model_name="gpt-4.1",
            timestamp=_utc(),
        )
        self.assertEqual(usage.total_tokens, 15)
        payload = usage.to_dict()
        self.assertEqual(payload["provider_name"], "openai")
        self.assertEqual(payload["model_name"], "gpt-4.1")

    def test_immutable(self) -> None:
        usage = TokenUsage(1, 2, 3, provider_name="openai", timestamp=_utc())
        with self.assertRaises(FrozenInstanceError):
            usage.total_tokens = 9  # type: ignore[misc]

    def test_invalid_totals_raise(self) -> None:
        with self.assertRaises(GovernorTokenError):
            TokenUsage(1, 2, 99, provider_name="openai", timestamp=_utc())


class TestTokenBudget(unittest.TestCase):
    def test_constructs_and_serializes(self) -> None:
        budget = TokenBudget(
            max_total_tokens=5000,
            max_input_tokens=3000,
            max_output_tokens=2000,
            window_seconds=60,
            metadata={"scena": "alpha"},
        )
        payload = budget.to_dict()
        self.assertEqual(payload["max_total_tokens"], 5000)
        self.assertEqual(payload["metadata"]["scena"], "alpha")

    def test_invalid_limits_raise(self) -> None:
        with self.assertRaises(GovernorTokenError):
            TokenBudget(max_total_tokens=0)
        with self.assertRaises(GovernorTokenError):
            TokenBudget(max_total_tokens=10, max_input_tokens=11)


class TestConcurrencyLimit(unittest.TestCase):
    def test_constructs_and_deterministic_equality(self) -> None:
        a = ConcurrencyLimit(
            max_concurrent_requests=8,
            provider_name="openai",
            model_name="gpt-4.1",
            metadata={"scope": "provider"},
        )
        b = ConcurrencyLimit(
            max_concurrent_requests=8,
            provider_name="openai",
            model_name="gpt-4.1",
            metadata={"scope": "provider"},
        )
        self.assertEqual(a, b)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_invalid_limit_raises(self) -> None:
        with self.assertRaises(GovernorConcurrencyError):
            ConcurrencyLimit(max_concurrent_requests=0)


class TestRateLimit(unittest.TestCase):
    def test_constructs_and_serializes(self) -> None:
        limit = RateLimit(
            max_requests=100,
            window_seconds=60,
            provider_name="openai",
            model_name="gpt-4.1",
            metadata={"tier": "standard"},
        )
        payload = limit.to_dict()
        self.assertEqual(payload["max_requests"], 100)
        self.assertEqual(payload["window_seconds"], 60)

    def test_invalid_values_raise(self) -> None:
        with self.assertRaises(GovernorRateLimitError):
            RateLimit(max_requests=0, window_seconds=60)
        with self.assertRaises(GovernorRateLimitError):
            RateLimit(max_requests=10, window_seconds=0)


class TestGovernorDecision(unittest.TestCase):
    def test_constructs_and_serializes(self) -> None:
        usage = TokenUsage(3, 2, 5, provider_name="openai", timestamp=_utc())
        decision = GovernorDecision(
            is_allowed=True,
            reason="within budget",
            token_usage=usage,
            concurrency_count=2,
            rate_limit_count=10,
            metadata={"policy": "default"},
            timestamp=_utc(),
        )
        payload = decision.to_dict()
        self.assertTrue(payload["is_allowed"])
        self.assertEqual(payload["token_usage"]["total_tokens"], 5)

    def test_deterministic_equality(self) -> None:
        usage = TokenUsage(1, 1, 2, provider_name="openai", timestamp=_utc())
        a = GovernorDecision(True, "ok", token_usage=usage, timestamp=_utc())
        b = GovernorDecision(True, "ok", token_usage=usage, timestamp=_utc())
        self.assertEqual(a, b)

    def test_malformed_inputs_raise(self) -> None:
        with self.assertRaises(GovernorTokenError):
            GovernorDecision(
                is_allowed=True,
                reason="x",
                token_usage=object(),  # type: ignore[arg-type]
            )
        with self.assertRaises(GovernorConcurrencyError):
            GovernorDecision(is_allowed=True, reason="x", concurrency_count=-1)
        with self.assertRaises(GovernorRateLimitError):
            GovernorDecision(is_allowed=True, reason="x", rate_limit_count=-1)


class TestGovernorEscalation(unittest.TestCase):
    def test_constructs_and_serializes(self) -> None:
        esc = GovernorEscalation(
            violation_type="token_budget",
            details={"max_total_tokens": 10, "observed": 11},
            context_snapshot={"scena": "alpha", "provider": "openai"},
            timestamp=_utc(),
        )
        payload = esc.to_dict()
        self.assertEqual(payload["violation_type"], "token_budget")
        self.assertEqual(payload["details"]["observed"], 11)

    def test_invalid_violation_type_raises(self) -> None:
        with self.assertRaises(GovernorEscalationError):
            GovernorEscalation(violation_type="other")  # type: ignore[arg-type]


class TestGovernorBackendCapabilities(unittest.TestCase):
    def test_constructs(self) -> None:
        caps = GovernorBackendCapabilities(
            supports_token_tracking=True,
            supports_concurrency_tracking=True,
            supports_rate_limits=True,
            metadata={"backend": "in-memory"},
        )
        self.assertTrue(caps.supports_token_tracking)
        self.assertEqual(caps.to_dict()["metadata"]["backend"], "in-memory")


class TestErrorsAndMocks(unittest.TestCase):
    def test_errors_inherit_registry_error(self) -> None:
        self.assertTrue(issubclass(GovernorTokenError, GovernorRegistryError))
        self.assertTrue(issubclass(GovernorConcurrencyError, GovernorRegistryError))
        self.assertTrue(issubclass(GovernorRateLimitError, GovernorRegistryError))
        self.assertTrue(issubclass(GovernorEscalationError, GovernorRegistryError))

    def test_error_context_fields_available(self) -> None:
        err = GovernorTokenError(
            "bad token",
            scena_name="alpha",
            provider_name="openai",
            context_metadata={"k": 1},
        )
        self.assertEqual(err.scena_name, "alpha")
        self.assertEqual(err.provider_name, "openai")
        self.assertEqual(dict(err.context_metadata), {"k": 1})

    def test_mock_objects_for_governor_models(self) -> None:
        mock_usage = Mock(spec=TokenUsage)
        mock_budget = Mock(spec=TokenBudget)
        mock_concurrency = Mock(spec=ConcurrencyLimit)
        mock_rate = Mock(spec=RateLimit)
        mock_decision = Mock(spec=GovernorDecision)

        mock_usage.total_tokens = 10
        mock_budget.max_total_tokens = 100
        mock_concurrency.max_concurrent_requests = 3
        mock_rate.max_requests = 5
        mock_decision.is_allowed = True

        self.assertEqual(mock_usage.total_tokens, 10)
        self.assertEqual(mock_budget.max_total_tokens, 100)
        self.assertEqual(mock_concurrency.max_concurrent_requests, 3)
        self.assertEqual(mock_rate.max_requests, 5)
        self.assertTrue(mock_decision.is_allowed)


if __name__ == "__main__":
    unittest.main()
