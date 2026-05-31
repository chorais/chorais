"""
Unit tests for X.4.5.0 — Ingress Runtime Data Models.

Covers canonical ingress model behavior:
- immutability
- validation
- serialization
- deterministic ordering
- error hierarchy and contextual fields
"""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone

from chorais.execution.registry_errors import IngressRegistryError
from chorais.ingress.models import (
    IngressBackendCapabilities,
    IngressDecision,
    IngressEscalation,
    IngressEscalationError,
    IngressPolicy,
    IngressPolicyError,
    IngressRoute,
    IngressRouteError,
    IngressSignal,
    IngressSignalError,
)


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


class TestIngressSignal(unittest.TestCase):
    def test_constructs(self) -> None:
        sig = IngressSignal(text="hello", source="user", timestamp=_utc())
        self.assertEqual(sig.text, "hello")
        self.assertEqual(sig.source, "user")

    def test_immutable(self) -> None:
        sig = IngressSignal(text="hello", source="system", timestamp=_utc())
        with self.assertRaises(FrozenInstanceError):
            sig.text = "changed"  # type: ignore[misc]

    def test_invalid_empty_text_raises(self) -> None:
        with self.assertRaises(IngressSignalError):
            IngressSignal(text="", source="user", timestamp=_utc())

    def test_invalid_source_raises(self) -> None:
        with self.assertRaises(IngressSignalError):
            IngressSignal(
                text="x",
                source="unknown",  # type: ignore[arg-type]
                timestamp=_utc(),
            )

    def test_to_dict_serializable(self) -> None:
        sig = IngressSignal(
            text="hello",
            source="memory",
            metadata={"channel": "web"},
            timestamp=_utc(),
        )
        payload = sig.to_dict()
        self.assertEqual(payload["text"], "hello")
        self.assertEqual(payload["source"], "memory")
        self.assertEqual(payload["metadata"]["channel"], "web")


class TestIngressRoute(unittest.TestCase):
    def test_constructs(self) -> None:
        route = IngressRoute(
            target_persona="assistant",
            target_cluster="support",
            target_provider="openai",
            confidence=0.9,
        )
        self.assertEqual(route.target_persona, "assistant")
        self.assertEqual(route.confidence, 0.9)

    def test_invalid_confidence_raises(self) -> None:
        with self.assertRaises(IngressRouteError):
            IngressRoute(confidence=-0.1)
        with self.assertRaises(IngressRouteError):
            IngressRoute(confidence=1.1)

    def test_deterministic_sort_by_confidence_then_targets(self) -> None:
        r1 = IngressRoute(target_persona="b", confidence=0.8)
        r2 = IngressRoute(target_persona="a", confidence=0.8)
        r3 = IngressRoute(target_persona="z", confidence=0.95)

        ordered = sorted([r1, r2, r3])
        self.assertEqual([r.target_persona for r in ordered], ["z", "a", "b"])

    def test_to_dict(self) -> None:
        route = IngressRoute(
            target_persona="assistant",
            confidence=0.7,
            metadata={"backend": "mock"},
        )
        payload = route.to_dict()
        self.assertEqual(payload["confidence"], 0.7)
        self.assertEqual(payload["metadata"]["backend"], "mock")


class TestIngressPolicy(unittest.TestCase):
    def test_constructs_and_normalizes_lists(self) -> None:
        policy = IngressPolicy(
            policy_name="default",
            allowed_personas=["assistant", "ops"],  # type: ignore[arg-type]
            allowed_clusters=["support"],  # type: ignore[arg-type]
            escalation_policy="block",
        )
        self.assertEqual(policy.allowed_personas, ("assistant", "ops"))
        self.assertEqual(policy.allowed_clusters, ("support",))

    def test_immutable(self) -> None:
        policy = IngressPolicy(policy_name="default")
        with self.assertRaises(FrozenInstanceError):
            policy.policy_name = "changed"  # type: ignore[misc]

    def test_validation(self) -> None:
        with self.assertRaises(IngressPolicyError):
            IngressPolicy(policy_name="")
        with self.assertRaises(IngressPolicyError):
            IngressPolicy(
                policy_name="p",
                escalation_policy="panic",  # type: ignore[arg-type]
            )
        with self.assertRaises(IngressPolicyError):
            IngressPolicy(
                policy_name="p",
                allowed_personas=("",),
            )

    def test_to_dict(self) -> None:
        fallback = IngressRoute(target_provider="openai", confidence=0.5)
        policy = IngressPolicy(
            policy_name="default",
            fallback_route=fallback,
            deny_patterns={"text": ["blocked"]},
        )
        payload = policy.to_dict()
        self.assertEqual(payload["policy_name"], "default")
        self.assertEqual(payload["fallback_route"]["target_provider"], "openai")


class TestIngressDecision(unittest.TestCase):
    def _signal(self) -> IngressSignal:
        return IngressSignal(text="hello", source="user", timestamp=_utc())

    def test_constructs_and_sorts_candidates(self) -> None:
        decision = IngressDecision(
            signal=self._signal(),
            selected_route=IngressRoute(target_persona="assistant", confidence=0.8),
            candidate_routes=[
                IngressRoute(target_persona="b", confidence=0.8),
                IngressRoute(target_persona="a", confidence=0.8),
                IngressRoute(target_persona="c", confidence=0.95),
            ],
            policy_applied="default",
            is_allowed=True,
            requires_escalation=False,
        )
        self.assertEqual(
            [r.target_persona for r in decision.candidate_routes],
            ["c", "a", "b"],
        )

    def test_validation(self) -> None:
        with self.assertRaises(IngressPolicyError):
            IngressDecision(
                signal="not-signal",  # type: ignore[arg-type]
                selected_route=IngressRoute(confidence=0.5),
                candidate_routes=(),
                policy_applied="default",
            )
        with self.assertRaises(IngressPolicyError):
            IngressDecision(
                signal=self._signal(),
                selected_route=IngressRoute(confidence=0.5),
                candidate_routes=(),
                policy_applied="",
            )

    def test_to_dict(self) -> None:
        decision = IngressDecision(
            signal=self._signal(),
            selected_route=IngressRoute(target_provider="openai", confidence=0.9),
            candidate_routes=[IngressRoute(target_provider="openai", confidence=0.9)],
            policy_applied="default",
            metadata={"reason": "best_confidence"},
        )
        payload = decision.to_dict()
        self.assertEqual(payload["policy_applied"], "default")
        self.assertEqual(payload["selected_route"]["target_provider"], "openai")


class TestIngressEscalationAndCapabilities(unittest.TestCase):
    def test_escalation_constructs(self) -> None:
        esc = IngressEscalation(
            route=IngressRoute(target_cluster="support", confidence=0.8),
            policy="block",
            timestamp=_utc(),
            context_snapshot={"request_id": "r1"},
        )
        self.assertEqual(esc.policy, "block")
        self.assertEqual(esc.context_snapshot["request_id"], "r1")

    def test_escalation_validation(self) -> None:
        route = IngressRoute(confidence=0.8)
        with self.assertRaises(IngressEscalationError):
            IngressEscalation(
                route="bad",  # type: ignore[arg-type]
                policy="block",
                timestamp=_utc(),
            )
        with self.assertRaises(IngressEscalationError):
            IngressEscalation(route=route, policy="", timestamp=_utc())

    def test_capabilities_to_dict(self) -> None:
        caps = IngressBackendCapabilities(
            supports_multi_route=True,
            supports_confidence_scores=True,
            metadata={"version": "1"},
        )
        payload = caps.to_dict()
        self.assertTrue(payload["supports_multi_route"])
        self.assertEqual(payload["metadata"]["version"], "1")


class TestTypedErrors(unittest.TestCase):
    def test_error_hierarchy(self) -> None:
        self.assertTrue(issubclass(IngressSignalError, IngressRegistryError))
        self.assertTrue(issubclass(IngressRouteError, IngressRegistryError))
        self.assertTrue(issubclass(IngressPolicyError, IngressRegistryError))
        self.assertTrue(issubclass(IngressEscalationError, IngressRegistryError))

    def test_error_context_fields(self) -> None:
        err = IngressPolicyError(
            "bad policy",
            backend_name="ingress-backend",
            scena_name="ScenaA",
            context_metadata={"request_id": "r1"},
        )
        self.assertEqual(err.backend_name, "ingress-backend")
        self.assertEqual(err.scena_name, "ScenaA")
        self.assertEqual(err.context_metadata["request_id"], "r1")


if __name__ == "__main__":
    unittest.main()
