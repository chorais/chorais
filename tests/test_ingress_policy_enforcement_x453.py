"""
Unit tests for X.4.5.3 — IngressPolicyRuntime (policy enforcement & escalation).

Covers:
- apply_policies: deny pattern matching on signal text
- apply_policies: deny pattern matching on signal metadata
- apply_policies: allow constraint filtering (persona/cluster/provider)
- apply_policies: fallback route substitution when constraints empty routes
- apply_policies: fallback route returned on deny with fallback configured
- apply_policies: return tuple (filtered_routes, is_allowed, used_fallback)
- apply_policies: invalid policy raises IngressPolicyError
- should_gate: all four escalation policies (none/log/block/block_and_escalate)
- generate_escalation: returns immutable IngressEscalation
- generate_escalation: context snapshot fields captured correctly
- generate_escalation: IngressRouteError on non-IngressRoute argument
- Context metadata: policy_applications populated after apply_policies
- Context metadata: policy_applications accumulates across multiple calls
- Integration: IngressRoutingRuntime + IngressPolicyRuntime correct IngressDecision
- Integration: deny match + no fallback raises IngressRoutingError
- Integration: block_and_escalate sets requires_escalation=True
- Integration: log + used_fallback sets requires_escalation=True
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from unittest.mock import MagicMock

from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.ingress import (
    IngressBackendResolutionError,
    IngressRoutingError,
    IngressRoutingRuntime,
)
from chorais.execution.ingress.policy_runtime import IngressPolicyRuntime
from chorais.ingress import (
    IngressBackendCapabilities,
    IngressDecision,
    IngressEscalation,
    IngressPipelineConfig,
    IngressPolicy,
    IngressRoute,
    IngressRegistry,
    IngressSignal,
)
from chorais.ingress.models import IngressEscalationError, IngressPolicyError, IngressRouteError
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContext, ScenaRuntimeContext
from chorais.safety.registry import SafetyRegistry


# ── Helpers ───────────────────────────────────────────────────────────────────


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


def _route(
    *,
    persona: str | None = None,
    cluster: str | None = None,
    provider: str | None = None,
    confidence: float = 0.8,
    metadata: dict | None = None,
) -> IngressRoute:
    return IngressRoute(
        target_persona=persona,
        target_cluster=cluster,
        target_provider=provider,
        confidence=confidence,
        metadata=metadata or {},
    )


def _signal(text: str = "hello", metadata: dict | None = None) -> IngressSignal:
    return IngressSignal(
        text=text,
        metadata=metadata or {"channel": "chat"},
        source="user",
        timestamp=_utc(),
    )


def _policy(
    *,
    policy_name: str = "test_policy",
    allowed_personas: tuple[str, ...] | None = None,
    allowed_clusters: tuple[str, ...] | None = None,
    allowed_providers: tuple[str, ...] | None = None,
    deny_patterns: dict | None = None,
    fallback_route: IngressRoute | None = None,
    escalation_policy: str = "log",
) -> IngressPolicy:
    return IngressPolicy(
        policy_name=policy_name,
        allowed_personas=allowed_personas,
        allowed_clusters=allowed_clusters,
        allowed_providers=allowed_providers,
        deny_patterns=deny_patterns or {},
        fallback_route=fallback_route,
        escalation_policy=escalation_policy,
    )


class _PolicyContext:
    """Minimal context stub for IngressPolicyRuntime standalone tests."""

    def __init__(self, scena_name: str | None = "test_scena") -> None:
        self.request_id = "req-x453"
        self.timestamp = _utc()
        self.persona_id = "p1"
        self.cluster_id = "c1"
        self.assembly_id = "a1"
        self.metadata: dict = {}
        sc = MagicMock()
        sc.scena_name = scena_name
        self.scena_context = sc


# Shared IngressPolicyRuntime instance (stateless — safe to share)
_prt = IngressPolicyRuntime()


# ── Integration helpers (mirrors X.4.5.2) ────────────────────────────────────


class _DummyBackend:
    """Backend that returns a fixed list of routes."""

    def __init__(self, routes: list[IngressRoute]) -> None:
        self._routes = routes

    def route(self, signal: IngressSignal) -> list[IngressRoute]:
        return list(self._routes)

    def capabilities(self) -> IngressBackendCapabilities:
        return IngressBackendCapabilities(
            supports_multi_route=True,
            supports_confidence_scores=True,
        )


def _make_hub(
    backend_name: str = "mock_ingress",
    backend: object | None = None,
    routes: list[IngressRoute] | None = None,
) -> RuntimeRegistryHub:
    ingress_reg = IngressRegistry()
    ingress_reg.register_backend(
        backend_name,
        backend if backend is not None else _DummyBackend(routes or []),
    )
    return RuntimeRegistryHub(
        providers=ProviderRegistry(),
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
        ingress=ingress_reg,
    )


def _make_context(
    config: IngressPipelineConfig | None = None,
    backend_name: str = "mock_ingress",
    backend: object | None = None,
    routes: list[IngressRoute] | None = None,
) -> ExecutionContext:
    scena = ScenaRuntimeContext(resources_effective_ir=MagicMock())
    if config is not None:
        scena.ingress_config = config

    hub = _make_hub(backend_name=backend_name, backend=backend, routes=routes)
    return ExecutionContext(
        request_id="req-x453",
        timestamp=_utc(),
        persona_id="test-persona",
        cluster_id="test-cluster",
        assembly_id="test-assembly",
        registry=hub,
        registry_hub=hub,
        scena_context=scena,
    )


def _basic_config(
    backend_name: str = "mock_ingress",
    policy: IngressPolicy | None = None,
) -> IngressPipelineConfig:
    return IngressPipelineConfig(
        pipeline_name="test_pipeline",
        backend_name=backend_name,
        policy=policy,
    )


# ── apply_policies: allow constraint filtering ────────────────────────────────


class TestApplyPoliciesAllowConstraints(unittest.TestCase):
    def test_allowed_personas_filters_matching_route(self) -> None:
        routes = [_route(persona="p_a", confidence=0.9), _route(persona="p_b", confidence=0.7)]
        pol = _policy(allowed_personas=("p_a",))
        ctx = _PolicyContext()
        filtered, is_allowed, used_fallback = _prt.apply_policies(ctx, _signal(), routes, pol)
        self.assertTrue(is_allowed)
        self.assertFalse(used_fallback)
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0].target_persona, "p_a")

    def test_allowed_clusters_filters_matching_route(self) -> None:
        routes = [_route(cluster="c_x", confidence=0.9), _route(cluster="c_y", confidence=0.8)]
        pol = _policy(allowed_clusters=("c_x",))
        ctx = _PolicyContext()
        filtered, is_allowed, _ = _prt.apply_policies(ctx, _signal(), routes, pol)
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0].target_cluster, "c_x")

    def test_allowed_providers_filters_matching_route(self) -> None:
        routes = [_route(provider="gpt-4", confidence=0.9), _route(provider="claude", confidence=0.8)]
        pol = _policy(allowed_providers=("gpt-4",))
        ctx = _PolicyContext()
        filtered, is_allowed, _ = _prt.apply_policies(ctx, _signal(), routes, pol)
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0].target_provider, "gpt-4")

    def test_all_three_constraints_combined_and_semantics(self) -> None:
        good = _route(persona="pa", cluster="ca", provider="pr", confidence=0.9)
        bad_persona = _route(persona="pb", cluster="ca", provider="pr", confidence=0.8)
        bad_cluster = _route(persona="pa", cluster="cb", provider="pr", confidence=0.7)
        pol = _policy(allowed_personas=("pa",), allowed_clusters=("ca",), allowed_providers=("pr",))
        ctx = _PolicyContext()
        filtered, _, _ = _prt.apply_policies(ctx, _signal(), [good, bad_persona, bad_cluster], pol)
        self.assertEqual(len(filtered), 1)
        self.assertIs(filtered[0], good)

    def test_none_constraints_pass_all_routes(self) -> None:
        routes = [_route(persona="x", confidence=0.9), _route(cluster="y", confidence=0.7)]
        pol = _policy()  # all constraints = None
        ctx = _PolicyContext()
        filtered, is_allowed, used_fallback = _prt.apply_policies(ctx, _signal(), routes, pol)
        self.assertTrue(is_allowed)
        self.assertFalse(used_fallback)
        self.assertEqual(len(filtered), 2)

    def test_constraint_mismatch_activates_fallback(self) -> None:
        fallback = _route(persona="fallback", confidence=0.1)
        pol = _policy(allowed_personas=("allowed_only",), fallback_route=fallback)
        routes = [_route(persona="not_allowed", confidence=0.9)]
        ctx = _PolicyContext()
        filtered, is_allowed, used_fallback = _prt.apply_policies(ctx, _signal(), routes, pol)
        self.assertTrue(is_allowed)
        self.assertTrue(used_fallback)
        self.assertEqual(len(filtered), 1)
        self.assertIs(filtered[0], fallback)

    def test_constraint_mismatch_no_fallback_returns_empty(self) -> None:
        pol = _policy(allowed_personas=("allowed_only",))  # no fallback
        routes = [_route(persona="not_allowed", confidence=0.9)]
        ctx = _PolicyContext()
        filtered, is_allowed, used_fallback = _prt.apply_policies(ctx, _signal(), routes, pol)
        self.assertTrue(is_allowed)
        self.assertFalse(used_fallback)
        self.assertEqual(filtered, [])


# ── apply_policies: deny patterns on text ────────────────────────────────────


class TestApplyPoliciesDenyText(unittest.TestCase):
    def test_exact_text_match_marks_not_allowed(self) -> None:
        pol = _policy(deny_patterns={"keyword": "banned_word"})
        routes = [_route(persona="p", confidence=0.9)]
        ctx = _PolicyContext()
        filtered, is_allowed, _ = _prt.apply_policies(
            ctx, _signal("this contains banned_word somewhere"), routes, pol
        )
        self.assertFalse(is_allowed)

    def test_regex_text_match_marks_not_allowed(self) -> None:
        pol = _policy(deny_patterns={"numbers": r"\d{3}-\d{4}"})
        routes = [_route(persona="p", confidence=0.9)]
        ctx = _PolicyContext()
        _, is_allowed, _ = _prt.apply_policies(
            ctx, _signal("call 555-1234 for info"), routes, pol
        )
        self.assertFalse(is_allowed)

    def test_case_insensitive_match(self) -> None:
        pol = _policy(deny_patterns={"upper": "BLOCKED"})
        routes = [_route(persona="p", confidence=0.9)]
        ctx = _PolicyContext()
        _, is_allowed, _ = _prt.apply_policies(
            ctx, _signal("this is blocked content"), routes, pol
        )
        self.assertFalse(is_allowed)

    def test_no_deny_match_leaves_allowed(self) -> None:
        pol = _policy(deny_patterns={"keyword": "banned"})
        routes = [_route(persona="p", confidence=0.9)]
        ctx = _PolicyContext()
        _, is_allowed, _ = _prt.apply_policies(ctx, _signal("safe content"), routes, pol)
        self.assertTrue(is_allowed)

    def test_list_deny_patterns_any_match(self) -> None:
        pol = _policy(deny_patterns={"keywords": ["safe1", "bad_word", "safe2"]})
        routes = [_route(persona="p", confidence=0.9)]
        ctx = _PolicyContext()
        _, is_allowed, _ = _prt.apply_policies(
            ctx, _signal("contains bad_word here"), routes, pol
        )
        self.assertFalse(is_allowed)

    def test_deny_with_fallback_returns_fallback(self) -> None:
        fallback = _route(persona="fallback", confidence=0.1)
        pol = _policy(deny_patterns={"kw": "denied"}, fallback_route=fallback)
        routes = [_route(persona="p", confidence=0.9)]
        ctx = _PolicyContext()
        filtered, is_allowed, used_fallback = _prt.apply_policies(
            ctx, _signal("this is denied"), routes, pol
        )
        self.assertFalse(is_allowed)
        self.assertFalse(used_fallback)  # fallback from deny path — not the constraint path
        self.assertEqual(len(filtered), 1)
        self.assertIs(filtered[0], fallback)

    def test_deny_without_fallback_returns_empty(self) -> None:
        pol = _policy(deny_patterns={"kw": "denied"})
        routes = [_route(persona="p", confidence=0.9)]
        ctx = _PolicyContext()
        filtered, is_allowed, _ = _prt.apply_policies(
            ctx, _signal("this is denied"), routes, pol
        )
        self.assertFalse(is_allowed)
        self.assertEqual(filtered, [])


# ── apply_policies: deny patterns on metadata ────────────────────────────────


class TestApplyPoliciesDenyMetadata(unittest.TestCase):
    def test_metadata_value_match_marks_not_allowed(self) -> None:
        pol = _policy(deny_patterns={"source": "blocked_source"})
        routes = [_route(persona="p", confidence=0.9)]
        ctx = _PolicyContext()
        sig = _signal(text="normal text", metadata={"channel": "blocked_source"})
        _, is_allowed, _ = _prt.apply_policies(ctx, sig, routes, pol)
        self.assertFalse(is_allowed)

    def test_metadata_value_no_match_stays_allowed(self) -> None:
        pol = _policy(deny_patterns={"source": "blocked_source"})
        routes = [_route(persona="p", confidence=0.9)]
        ctx = _PolicyContext()
        sig = _signal(text="normal text", metadata={"channel": "safe_channel"})
        _, is_allowed, _ = _prt.apply_policies(ctx, sig, routes, pol)
        self.assertTrue(is_allowed)

    def test_metadata_match_with_safe_text_still_denies(self) -> None:
        pol = _policy(deny_patterns={"flag": "risky_meta"})
        routes = [_route(persona="p", confidence=0.9)]
        ctx = _PolicyContext()
        sig = _signal(text="completely safe text", metadata={"tag": "risky_meta"})
        _, is_allowed, _ = _prt.apply_policies(ctx, sig, routes, pol)
        self.assertFalse(is_allowed)


# ── apply_policies: tuple return values ──────────────────────────────────────


class TestApplyPoliciesReturnTuple(unittest.TestCase):
    def test_returns_three_element_tuple(self) -> None:
        pol = _policy()
        routes = [_route(persona="p", confidence=0.8)]
        ctx = _PolicyContext()
        result = _prt.apply_policies(ctx, _signal(), routes, pol)
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 3)

    def test_is_allowed_true_when_no_deny_match(self) -> None:
        pol = _policy(deny_patterns={"kw": "blocked"})
        routes = [_route(persona="p", confidence=0.8)]
        ctx = _PolicyContext()
        _, is_allowed, _ = _prt.apply_policies(ctx, _signal("safe text"), routes, pol)
        self.assertTrue(is_allowed)

    def test_is_allowed_false_when_deny_match(self) -> None:
        pol = _policy(deny_patterns={"kw": "blocked"})
        routes = [_route(persona="p", confidence=0.8)]
        ctx = _PolicyContext()
        _, is_allowed, _ = _prt.apply_policies(ctx, _signal("blocked text"), routes, pol)
        self.assertFalse(is_allowed)

    def test_used_fallback_true_on_constraint_depletion(self) -> None:
        fallback = _route(persona="fallback", confidence=0.1)
        pol = _policy(allowed_personas=("never_matches",), fallback_route=fallback)
        routes = [_route(persona="p", confidence=0.8)]
        ctx = _PolicyContext()
        _, _, used_fallback = _prt.apply_policies(ctx, _signal(), routes, pol)
        self.assertTrue(used_fallback)

    def test_used_fallback_false_on_deny_with_fallback(self) -> None:
        fallback = _route(persona="fallback", confidence=0.1)
        pol = _policy(deny_patterns={"kw": "blocked"}, fallback_route=fallback)
        routes = [_route(persona="p", confidence=0.8)]
        ctx = _PolicyContext()
        _, _, used_fallback = _prt.apply_policies(ctx, _signal("blocked text"), routes, pol)
        self.assertFalse(used_fallback)

    def test_invalid_policy_raises_ingress_policy_error(self) -> None:
        routes = [_route(persona="p", confidence=0.8)]
        ctx = _PolicyContext()
        with self.assertRaises(IngressPolicyError):
            _prt.apply_policies(ctx, _signal(), routes, "not_a_policy")  # type: ignore[arg-type]

    def test_empty_routes_with_no_constraints_returns_empty(self) -> None:
        pol = _policy()  # no deny, no constraints
        ctx = _PolicyContext()
        filtered, is_allowed, used_fallback = _prt.apply_policies(ctx, _signal(), [], pol)
        self.assertTrue(is_allowed)
        self.assertFalse(used_fallback)
        self.assertEqual(filtered, [])


# ── should_gate ───────────────────────────────────────────────────────────────


class TestShouldGate(unittest.TestCase):
    def test_none_never_gates_with_routes(self) -> None:
        pol = _policy(escalation_policy="none")
        ctx = _PolicyContext()
        self.assertFalse(_prt.should_gate(ctx, [_route()], pol))

    def test_none_never_gates_even_with_empty_routes(self) -> None:
        pol = _policy(escalation_policy="none")
        ctx = _PolicyContext()
        self.assertFalse(_prt.should_gate(ctx, [], pol))

    def test_log_never_gates_with_routes(self) -> None:
        pol = _policy(escalation_policy="log")
        ctx = _PolicyContext()
        self.assertFalse(_prt.should_gate(ctx, [_route()], pol))

    def test_log_never_gates_even_with_empty_routes(self) -> None:
        pol = _policy(escalation_policy="log")
        ctx = _PolicyContext()
        self.assertFalse(_prt.should_gate(ctx, [], pol))

    def test_block_gates_when_routes_empty(self) -> None:
        pol = _policy(escalation_policy="block")
        ctx = _PolicyContext()
        self.assertTrue(_prt.should_gate(ctx, [], pol))

    def test_block_does_not_gate_when_routes_present(self) -> None:
        pol = _policy(escalation_policy="block")
        ctx = _PolicyContext()
        self.assertFalse(_prt.should_gate(ctx, [_route()], pol))

    def test_block_and_escalate_gates_when_routes_empty(self) -> None:
        pol = _policy(escalation_policy="block_and_escalate")
        ctx = _PolicyContext()
        self.assertTrue(_prt.should_gate(ctx, [], pol))

    def test_block_and_escalate_does_not_gate_with_routes(self) -> None:
        pol = _policy(escalation_policy="block_and_escalate")
        ctx = _PolicyContext()
        self.assertFalse(_prt.should_gate(ctx, [_route()], pol))


# ── generate_escalation ───────────────────────────────────────────────────────


class TestGenerateEscalation(unittest.TestCase):
    def _make_escalation(self, **kwargs) -> IngressEscalation:
        ctx = _PolicyContext()
        pol = _policy(**kwargs)
        route = _route(persona="p", confidence=0.9)
        return _prt.generate_escalation(ctx, route, pol)

    def test_returns_ingress_escalation(self) -> None:
        esc = self._make_escalation()
        self.assertIsInstance(esc, IngressEscalation)

    def test_escalation_is_immutable(self) -> None:
        esc = self._make_escalation()
        with self.assertRaises(Exception):
            esc.policy = "tampered"  # type: ignore[misc]

    def test_escalation_policy_field_matches(self) -> None:
        esc = self._make_escalation(escalation_policy="block_and_escalate")
        self.assertEqual(esc.policy, "block_and_escalate")

    def test_escalation_route_matches_input(self) -> None:
        ctx = _PolicyContext()
        pol = _policy()
        route = _route(persona="specific_persona", confidence=0.75)
        esc = _prt.generate_escalation(ctx, route, pol)
        self.assertIs(esc.route, route)

    def test_escalation_has_iso_serializable_timestamp(self) -> None:
        esc = self._make_escalation()
        self.assertIsInstance(esc.timestamp, datetime)
        # Should not raise
        iso = esc.timestamp.isoformat()
        self.assertIsInstance(iso, str)

    def test_context_snapshot_includes_request_id(self) -> None:
        ctx = _PolicyContext()
        ctx.request_id = "my-request-123"
        pol = _policy()
        esc = _prt.generate_escalation(ctx, _route(), pol)
        self.assertEqual(esc.context_snapshot.get("request_id"), "my-request-123")

    def test_context_snapshot_includes_persona_id(self) -> None:
        ctx = _PolicyContext()
        ctx.persona_id = "pa-456"
        pol = _policy()
        esc = _prt.generate_escalation(ctx, _route(), pol)
        self.assertEqual(esc.context_snapshot.get("persona_id"), "pa-456")

    def test_context_snapshot_includes_policy_name(self) -> None:
        ctx = _PolicyContext()
        pol = _policy(policy_name="named_policy")
        esc = _prt.generate_escalation(ctx, _route(), pol)
        self.assertEqual(esc.context_snapshot.get("policy_name"), "named_policy")

    def test_context_snapshot_includes_scena_name(self) -> None:
        ctx = _PolicyContext(scena_name="my_scena")
        pol = _policy()
        esc = _prt.generate_escalation(ctx, _route(), pol)
        self.assertEqual(esc.context_snapshot.get("scena_name"), "my_scena")

    def test_to_dict_is_serializable(self) -> None:
        esc = self._make_escalation()
        d = esc.to_dict()
        self.assertIsInstance(d, dict)
        self.assertIn("route", d)
        self.assertIn("policy", d)
        self.assertIn("timestamp", d)
        self.assertIn("context_snapshot", d)

    def test_non_route_argument_raises_ingress_route_error(self) -> None:
        ctx = _PolicyContext()
        pol = _policy()
        with self.assertRaises(IngressRouteError):
            _prt.generate_escalation(ctx, "not_a_route", pol)  # type: ignore[arg-type]

    def test_deterministic_for_equivalent_inputs(self) -> None:
        ctx = _PolicyContext()
        pol = _policy()
        route = _route(persona="p", confidence=0.9)
        esc1 = _prt.generate_escalation(ctx, route, pol)
        esc2 = _prt.generate_escalation(ctx, route, pol)
        self.assertEqual(esc1.route, esc2.route)
        self.assertEqual(esc1.policy, esc2.policy)
        self.assertEqual(esc1.context_snapshot["request_id"], esc2.context_snapshot["request_id"])


# ── Context metadata ──────────────────────────────────────────────────────────


class TestContextMetadata(unittest.TestCase):
    def test_policy_applications_populated_after_apply(self) -> None:
        ctx = _PolicyContext()
        pol = _policy()
        routes = [_route(persona="p", confidence=0.9)]
        _prt.apply_policies(ctx, _signal(), routes, pol)
        apps = ctx.metadata.get("ingress", {}).get("policy_applications", [])
        self.assertEqual(len(apps), 1)

    def test_policy_application_record_fields(self) -> None:
        ctx = _PolicyContext()
        pol = _policy(policy_name="my_policy", escalation_policy="block")
        routes = [_route(persona="p", confidence=0.9)]
        _prt.apply_policies(ctx, _signal(), routes, pol)
        record = ctx.metadata["ingress"]["policy_applications"][0]
        self.assertEqual(record["policy_name"], "my_policy")
        self.assertEqual(record["escalation_policy"], "block")
        self.assertIn("deny_matched", record)
        self.assertIn("is_allowed", record)
        self.assertIn("used_fallback", record)
        self.assertIn("candidate_count_after", record)
        self.assertIn("timestamp", record)

    def test_policy_applications_accumulate_across_calls(self) -> None:
        ctx = _PolicyContext()
        pol = _policy()
        routes = [_route(persona="p", confidence=0.9)]
        _prt.apply_policies(ctx, _signal(), routes, pol)
        _prt.apply_policies(ctx, _signal(), routes, pol)
        apps = ctx.metadata["ingress"]["policy_applications"]
        self.assertEqual(len(apps), 2)

    def test_deny_matched_recorded_as_true_on_deny(self) -> None:
        ctx = _PolicyContext()
        pol = _policy(deny_patterns={"kw": "blocked"})
        routes = [_route(persona="p", confidence=0.9)]
        _prt.apply_policies(ctx, _signal("blocked content"), routes, pol)
        record = ctx.metadata["ingress"]["policy_applications"][0]
        self.assertTrue(record["deny_matched"])
        self.assertFalse(record["is_allowed"])

    def test_context_without_metadata_dict_does_not_raise(self) -> None:
        ctx = _PolicyContext()
        ctx.metadata = None  # type: ignore[assignment]
        pol = _policy()
        routes = [_route(persona="p", confidence=0.9)]
        # Should not raise even if metadata is None
        _prt.apply_policies(ctx, _signal(), routes, pol)


# ── Integration: IngressRoutingRuntime + IngressPolicyRuntime ─────────────────


class TestIntegrationPolicyEnforcement(unittest.TestCase):
    def test_no_policy_routes_pass_unfiltered(self) -> None:
        routes = [_route(persona="any_persona", confidence=0.9)]
        config = _basic_config(policy=None)
        ctx = _make_context(config=config, routes=routes)
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        self.assertTrue(decision.is_allowed)
        self.assertFalse(decision.requires_escalation)
        self.assertEqual(decision.selected_route.target_persona, "any_persona")

    def test_allow_persona_constraint_selects_correct_route(self) -> None:
        routes = [
            _route(persona="allowed", confidence=0.7),
            _route(persona="denied", confidence=0.9),
        ]
        pol = _policy(allowed_personas=("allowed",), escalation_policy="log")
        config = _basic_config(policy=pol)
        ctx = _make_context(config=config, routes=routes)
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        self.assertEqual(decision.selected_route.target_persona, "allowed")
        self.assertTrue(decision.is_allowed)

    def test_deny_pattern_with_fallback_sets_is_allowed_false(self) -> None:
        fallback = _route(persona="fallback", confidence=0.1)
        pol = _policy(deny_patterns={"kw": "blocked"}, fallback_route=fallback)
        routes = [_route(persona="p", confidence=0.9)]
        config = _basic_config(policy=pol)
        ctx = _make_context(config=config, routes=routes)
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("blocked content")
        self.assertFalse(decision.is_allowed)
        self.assertEqual(decision.selected_route.target_persona, "fallback")

    def test_deny_pattern_no_fallback_raises_routing_error(self) -> None:
        pol = _policy(deny_patterns={"kw": "blocked"})  # no fallback
        routes = [_route(persona="p", confidence=0.9)]
        config = _basic_config(policy=pol)
        ctx = _make_context(config=config, routes=routes)
        rt = IngressRoutingRuntime(ctx)
        with self.assertRaises(IngressRoutingError):
            rt.route("blocked content")

    def test_block_and_escalate_sets_requires_escalation(self) -> None:
        fallback = _route(persona="fallback", confidence=0.1)
        pol = _policy(
            deny_patterns={"kw": "blocked"},
            fallback_route=fallback,
            escalation_policy="block_and_escalate",
        )
        routes = [_route(persona="p", confidence=0.9)]
        config = _basic_config(policy=pol)
        ctx = _make_context(config=config, routes=routes)
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("blocked content")
        self.assertTrue(decision.requires_escalation)

    def test_context_metadata_escalations_populated_on_escalation(self) -> None:
        fallback = _route(persona="fallback", confidence=0.1)
        pol = _policy(
            deny_patterns={"kw": "blocked"},
            fallback_route=fallback,
            escalation_policy="block_and_escalate",
        )
        routes = [_route(persona="p", confidence=0.9)]
        config = _basic_config(policy=pol)
        ctx = _make_context(config=config, routes=routes)
        rt = IngressRoutingRuntime(ctx)
        rt.route("blocked content")
        escalations = ctx.metadata.get("ingress", {}).get("escalations", [])
        self.assertGreater(len(escalations), 0)

    def test_log_policy_used_fallback_sets_requires_escalation(self) -> None:
        fallback = _route(persona="fallback", confidence=0.1)
        pol = _policy(
            allowed_personas=("never_matches",),
            fallback_route=fallback,
            escalation_policy="log",
        )
        routes = [_route(persona="regular", confidence=0.9)]
        config = _basic_config(policy=pol)
        ctx = _make_context(config=config, routes=routes)
        rt = IngressRoutingRuntime(ctx)
        decision = rt.route("hello")
        self.assertTrue(decision.requires_escalation)

    def test_policy_applications_in_context_metadata_after_route(self) -> None:
        pol = _policy(escalation_policy="none")
        routes = [_route(persona="p", confidence=0.9)]
        config = _basic_config(policy=pol)
        ctx = _make_context(config=config, routes=routes)
        rt = IngressRoutingRuntime(ctx)
        rt.route("hello")
        apps = ctx.metadata.get("ingress", {}).get("policy_applications", [])
        self.assertGreater(len(apps), 0)


if __name__ == "__main__":
    unittest.main()
