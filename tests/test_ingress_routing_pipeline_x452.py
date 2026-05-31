"""
Unit tests for X.4.5.2 — IngressRoutingRuntime pipeline.

Covers:
- Signal construction from text + runtime metadata
- Backend resolution via RuntimeRegistryHub ingress registry
- Deterministic route ordering and selection
- Apply allowed constraints (persona/cluster/provider filtering)
- Deny pattern matching on signal text
- Fallback route behaviour
- IngressDecision construction and field values
- ExecutionContext metadata update
- Error propagation (signal, policy, backend resolution)
"""

from __future__ import annotations

import re
import unittest
from datetime import datetime, timezone
from unittest.mock import MagicMock

from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.ingress import (
    IngressBackendResolutionError,
    IngressRoutingError,
    IngressRoutingRuntime,
)
from chorais.ingress import (
    IngressBackendCapabilities,
    IngressDecision,
    IngressPipelineConfig,
    IngressPolicy,
    IngressRoute,
    IngressSignal,
    IngressSignalError,
    IngressRegistry,
)
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContext, ScenaRuntimeContext
from chorais.safety.registry import SafetyRegistry


# ── Helpers ───────────────────────────────────────────────────────────────────


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


# ── Mock backend ──────────────────────────────────────────────────────────────


class _DeterministicIngressBackend:
    """
    Deterministic mock ingress backend.

    Routes:
    - "persona"   → persona_a  (confidence 0.9)
    - "cluster"   → cluster_x  (confidence 0.8)
    - "provider"  → gpt-4      (confidence 0.7)
    - otherwise   → default_persona (confidence 0.5, fallback=True)
    """

    def __init__(self, name: str = "mock_ingress") -> None:
        self.name = name

    def route(self, signal: IngressSignal) -> list[IngressRoute]:
        routes: list[IngressRoute] = []
        lower = signal.text.lower()
        if "persona" in lower:
            routes.append(
                IngressRoute(target_persona="persona_a", confidence=0.9)
            )
        if "cluster" in lower:
            routes.append(
                IngressRoute(target_cluster="cluster_x", confidence=0.8)
            )
        if "provider" in lower:
            routes.append(
                IngressRoute(target_provider="gpt-4", confidence=0.7)
            )
        if not routes:
            routes.append(
                IngressRoute(
                    target_persona="default_persona",
                    confidence=0.5,
                    metadata={"fallback": True},
                )
            )
        return sorted(routes)

    def capabilities(self) -> IngressBackendCapabilities:
        return IngressBackendCapabilities(
            supports_multi_route=True,
            supports_confidence_scores=True,
        )


def _make_hub(
    backend_name: str = "mock_ingress",
    backend: object | None = None,
) -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    memory = MemoryRegistry()
    safety = SafetyRegistry()
    ingress_reg = IngressRegistry()
    ingress_reg.register_backend(
        backend_name, backend or _DeterministicIngressBackend(backend_name)
    )
    return RuntimeRegistryHub(
        providers=providers,
        memory=memory,
        safety=safety,
        ingress=ingress_reg,
    )


def _make_context(
    config: IngressPipelineConfig | None = None,
    backend_name: str = "mock_ingress",
    backend: object | None = None,
    ingress_map: dict | None = None,
) -> ExecutionContext:
    scena = ScenaRuntimeContext(resources_effective_ir=MagicMock())
    if config is not None:
        scena.ingress_config = config
    if ingress_map:
        scena.ingress_map.update(ingress_map)

    hub = _make_hub(backend_name=backend_name, backend=backend)
    ctx = ExecutionContext(
        request_id="req-x452",
        timestamp=_utc(),
        persona_id="test-persona",
        cluster_id="test-cluster",
        assembly_id="test-assembly",
        registry=hub,
        registry_hub=hub,
        scena_context=scena,
    )
    return ctx


def _basic_config(
    backend_name: str = "mock_ingress",
    policy: IngressPolicy | None = None,
) -> IngressPipelineConfig:
    return IngressPipelineConfig(
        pipeline_name="test_pipeline",
        backend_name=backend_name,
        policy=policy,
    )


# ── Signal construction ───────────────────────────────────────────────────────


class TestSignalConstruction(unittest.TestCase):
    def test_signal_text_matches_input(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")
        self.assertEqual(decision.signal.text, "route to persona")

    def test_signal_metadata_includes_pipeline_info(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")
        self.assertIn("pipeline_name", decision.signal.metadata)
        self.assertIn("backend_name", decision.signal.metadata)
        self.assertEqual(decision.signal.metadata["pipeline_name"], "test_pipeline")

    def test_signal_metadata_includes_persona_and_cluster(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")
        self.assertEqual(decision.signal.metadata.get("persona_id"), "test-persona")
        self.assertEqual(decision.signal.metadata.get("cluster_id"), "test-cluster")

    def test_signal_not_mutated_after_routing(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")
        original = decision.signal.to_dict()
        # Routing again should not change the first signal
        rt.route("second call")
        self.assertEqual(decision.signal.to_dict(), original)

    def test_signal_source_defaults_to_user(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        self.assertEqual(decision.signal.source, "user")

    def test_signal_source_from_ingress_map(self) -> None:
        ctx = _make_context(
            config=_basic_config(),
            ingress_map={"source": "system"},
        )
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        self.assertEqual(decision.signal.source, "system")


# ── Backend resolution ────────────────────────────────────────────────────────


class TestBackendResolution(unittest.TestCase):
    def test_backend_resolved_via_registry(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        # Should route without raising
        decision = rt.route("route to persona")
        self.assertIsInstance(decision, IngressDecision)

    def test_missing_backend_raises_resolution_error(self) -> None:
        ctx = _make_context(config=_basic_config(backend_name="nonexistent"))
        rt = IngressRoutingRuntime(ctx)
        with self.assertRaises(IngressBackendResolutionError):
            rt.route("hello")

    def test_no_ingress_config_raises_routing_error(self) -> None:
        # No ingress_config set on scena context
        ctx = _make_context(config=None)
        rt = IngressRoutingRuntime(ctx)
        with self.assertRaises(IngressRoutingError):
            rt.route("hello")

    def test_no_registry_raises_routing_error(self) -> None:
        from chorais.runtime.context import ExecutionContext, ScenaRuntimeContext

        scena = ScenaRuntimeContext(resources_effective_ir=MagicMock())
        scena.ingress_config = _basic_config()
        ctx = ExecutionContext(
            request_id="req-no-hub",
            timestamp=_utc(),
            persona_id="p",
            cluster_id="c",
            assembly_id="a",
            scena_context=scena,
        )
        # registry is None — must raise
        with self.assertRaises(IngressRoutingError):
            IngressRoutingRuntime(ctx)


# ── Route selection ───────────────────────────────────────────────────────────


class TestRouteSelection(unittest.TestCase):
    def test_highest_confidence_route_selected(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona cluster provider")
        # persona_a has confidence 0.9 (highest)
        self.assertEqual(decision.selected_route.target_persona, "persona_a")
        self.assertAlmostEqual(decision.selected_route.confidence, 0.9)

    def test_candidate_routes_sorted_descending(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona cluster provider")
        confidences = [r.confidence for r in decision.candidate_routes]
        self.assertEqual(confidences, sorted(confidences, reverse=True))

    def test_identical_inputs_produce_identical_decisions(self) -> None:
        ctx1 = _make_context(config=_basic_config())
        ctx2 = _make_context(config=_basic_config())
        d1 = IngressRoutingRuntime(ctx1).route("route to persona")
        d2 = IngressRoutingRuntime(ctx2).route("route to persona")
        self.assertEqual(
            d1.selected_route.to_dict(),
            d2.selected_route.to_dict(),
        )

    def test_fallback_route_returned_for_unrecognised_input(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("no matching keywords here at all")
        self.assertEqual(decision.selected_route.target_persona, "default_persona")


# ── Policy: allowed constraints ───────────────────────────────────────────────


class TestAllowedConstraints(unittest.TestCase):
    def test_allowed_personas_filters_routes(self) -> None:
        policy = IngressPolicy(
            policy_name="allow_ops",
            allowed_personas=("ops_persona",),
            escalation_policy="none",
        )
        # Backend would produce persona_a + default_persona for "persona" text
        # Neither is "ops_persona" — expect fallback or error if no fallback
        fallback = IngressRoute(target_persona="ops_persona", confidence=0.1)
        policy_with_fallback = IngressPolicy(
            policy_name="allow_ops",
            allowed_personas=("ops_persona",),
            escalation_policy="none",
            fallback_route=fallback,
        )
        ctx = _make_context(config=_basic_config(policy=policy_with_fallback))
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")
        self.assertEqual(decision.selected_route.target_persona, "ops_persona")
        self.assertTrue(decision.is_allowed)

    def test_no_allowed_constraints_passes_all(self) -> None:
        policy = IngressPolicy(
            policy_name="open_policy",
            escalation_policy="none",
        )
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona cluster")
        self.assertTrue(decision.is_allowed)
        self.assertGreater(len(decision.candidate_routes), 0)

    def test_matching_allowed_persona_passes(self) -> None:
        policy = IngressPolicy(
            policy_name="only_persona_a",
            allowed_personas=("persona_a",),
            escalation_policy="none",
        )
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")
        self.assertEqual(decision.selected_route.target_persona, "persona_a")
        self.assertTrue(decision.is_allowed)

    def test_no_allowed_routes_and_no_fallback_raises(self) -> None:
        policy = IngressPolicy(
            policy_name="only_impossible",
            allowed_personas=("nonexistent",),
            escalation_policy="none",
        )
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        with self.assertRaises(IngressRoutingError):
            rt.route("route to persona")


# ── Policy: deny patterns ─────────────────────────────────────────────────────


class TestDenyPatterns(unittest.TestCase):
    def test_deny_pattern_blocks_all_routes(self) -> None:
        fallback = IngressRoute(target_persona="safe_persona", confidence=0.1)
        policy = IngressPolicy(
            policy_name="no_admin",
            deny_patterns={"admin": r"\badmin\b"},
            fallback_route=fallback,
            escalation_policy="none",
        )
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("I need admin access please")
        self.assertFalse(decision.is_allowed)
        self.assertEqual(decision.selected_route.target_persona, "safe_persona")

    def test_no_deny_match_allows_routing(self) -> None:
        policy = IngressPolicy(
            policy_name="no_admin",
            deny_patterns={"admin": r"\badmin\b"},
            escalation_policy="none",
        )
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona for billing help")
        self.assertTrue(decision.is_allowed)

    def test_deny_pattern_no_fallback_raises(self) -> None:
        policy = IngressPolicy(
            policy_name="no_admin",
            deny_patterns={"admin": r"\badmin\b"},
            escalation_policy="none",
        )
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        with self.assertRaises(IngressRoutingError):
            rt.route("I need admin access")


# ── Policy: escalation ────────────────────────────────────────────────────────


class TestEscalationPolicy(unittest.TestCase):
    def test_none_policy_never_escalates(self) -> None:
        fallback = IngressRoute(target_persona="default", confidence=0.1)
        policy = IngressPolicy(
            policy_name="p",
            allowed_personas=("nonexistent",),
            fallback_route=fallback,
            escalation_policy="none",
        )
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")
        self.assertFalse(decision.requires_escalation)

    def test_log_policy_escalates_on_fallback(self) -> None:
        fallback = IngressRoute(target_persona="fallback_p", confidence=0.1)
        policy = IngressPolicy(
            policy_name="p",
            allowed_personas=("nonexistent",),
            fallback_route=fallback,
            escalation_policy="log",
        )
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")
        self.assertTrue(decision.requires_escalation)

    def test_log_policy_no_escalation_on_normal_route(self) -> None:
        policy = IngressPolicy(
            policy_name="p",
            allowed_personas=("persona_a",),
            escalation_policy="log",
        )
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")
        self.assertFalse(decision.requires_escalation)

    def test_block_and_escalate_always_escalates(self) -> None:
        policy = IngressPolicy(
            policy_name="p",
            escalation_policy="block_and_escalate",
        )
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        self.assertTrue(decision.requires_escalation)


# ── IngressDecision construction ──────────────────────────────────────────────


class TestDecisionConstruction(unittest.TestCase):
    def test_decision_fields_populated(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")

        self.assertIsInstance(decision.signal, IngressSignal)
        self.assertIsInstance(decision.selected_route, IngressRoute)
        self.assertIsInstance(decision.candidate_routes, tuple)
        self.assertTrue(decision.is_allowed)
        self.assertIsInstance(decision.policy_applied, str)
        self.assertTrue(decision.policy_applied)

    def test_policy_applied_uses_policy_name_when_policy_present(self) -> None:
        policy = IngressPolicy(policy_name="my_scena_policy", escalation_policy="none")
        ctx = _make_context(config=_basic_config(policy=policy))
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        self.assertEqual(decision.policy_applied, "my_scena_policy")

    def test_policy_applied_uses_pipeline_name_when_no_policy(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        self.assertEqual(decision.policy_applied, "test_pipeline")

    def test_decision_metadata_includes_timestamps(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        self.assertIn("timestamp", decision.metadata)

    def test_decision_is_immutable(self) -> None:
        from dataclasses import FrozenInstanceError

        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        with self.assertRaises(FrozenInstanceError):
            decision.is_allowed = False  # type: ignore[misc]


# ── ExecutionContext metadata update ──────────────────────────────────────────


class TestContextMetadataUpdate(unittest.TestCase):
    def test_context_metadata_updated_after_route(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        rt.route("route to persona")

        ingress_meta = ctx.metadata.get("ingress")
        self.assertIsNotNone(ingress_meta)
        self.assertIn("selected_route", ingress_meta)
        self.assertIn("is_allowed", ingress_meta)
        self.assertIn("policy_applied", ingress_meta)
        self.assertIn("timestamp", ingress_meta)

    def test_metadata_selected_route_matches_decision(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("route to persona")

        meta_route = ctx.metadata["ingress"]["selected_route"]
        self.assertEqual(
            meta_route["target_persona"],
            decision.selected_route.target_persona,
        )

    def test_metadata_is_allowed_matches_decision(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        self.assertEqual(ctx.metadata["ingress"]["is_allowed"], decision.is_allowed)

    def test_metadata_candidate_routes_serializable(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        rt.route("route to persona cluster")
        routes_meta = ctx.metadata["ingress"]["candidate_routes"]
        self.assertIsInstance(routes_meta, list)
        for entry in routes_meta:
            self.assertIn("confidence", entry)


# ── Error propagation ─────────────────────────────────────────────────────────


class TestErrorPropagation(unittest.TestCase):
    def test_empty_text_raises_signal_error(self) -> None:
        ctx = _make_context(config=_basic_config())
        rt = IngressRoutingRuntime(ctx)
        with self.assertRaises(IngressSignalError):
            rt.route("")

    def test_ingress_routing_error_inherits_ingress_registry_error(self) -> None:
        from chorais.execution.registry_errors import IngressRegistryError

        self.assertTrue(issubclass(IngressRoutingError, IngressRegistryError))

    def test_backend_resolution_error_inherits_ingress_registry_error(self) -> None:
        from chorais.execution.registry_errors import IngressRegistryError

        self.assertTrue(issubclass(IngressBackendResolutionError, IngressRegistryError))


# ── Ingress config via ingress_map ────────────────────────────────────────────


class TestIngressMapConfigPath(unittest.TestCase):
    """Test backward-compat config resolution via scena_context.ingress_map."""

    def test_ingress_config_from_ingress_map(self) -> None:
        hub = _make_hub()
        scena = ScenaRuntimeContext(resources_effective_ir=MagicMock())
        scena.ingress_map["ingress"] = IngressPipelineConfig(
            pipeline_name="map_pipeline",
            backend_name="mock_ingress",
        )
        ctx = ExecutionContext(
            request_id="req-map",
            timestamp=_utc(),
            persona_id="p",
            cluster_id="c",
            assembly_id="a",
            registry=hub,
            registry_hub=hub,
            scena_context=scena,
        )
        decision = IngressRoutingRuntime(ctx).route("hello")
        self.assertIsInstance(decision, IngressDecision)
        self.assertEqual(decision.policy_applied, "map_pipeline")


if __name__ == "__main__":
    unittest.main()
