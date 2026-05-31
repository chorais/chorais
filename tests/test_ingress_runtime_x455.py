"""Unit tests for IngressRuntime orchestration layer (X.4.5.5)."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from unittest.mock import MagicMock

from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.ingress import IngressRuntime
from chorais.ingress import (
    IngressBackendCapabilities,
    IngressDecision,
    IngressEscalation,
    IngressPipelineConfig,
    IngressPolicy,
    IngressRegistry,
    IngressRoute,
    IngressSignal,
)
from chorais.ingress.models import (
    IngressPolicyError,
    IngressRouteError,
    IngressSignalError,
)
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContext, ScenaRuntimeContext
from chorais.safety.registry import SafetyRegistry


class _DeterministicIngressBackend:
    def __init__(self, name: str = "runtime_ingress_backend") -> None:
        self.name = name

    def route(self, signal: IngressSignal) -> list[IngressRoute]:
        routes: list[IngressRoute] = []
        text = signal.text.lower()

        if "persona" in text:
            routes.append(IngressRoute(target_persona="persona_a", confidence=0.9))
        if "cluster" in text:
            routes.append(IngressRoute(target_cluster="cluster_x", confidence=0.8))
        if "provider" in text:
            routes.append(IngressRoute(target_provider="gpt-4", confidence=0.7))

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


def _make_hub(backend_name: str = "runtime_ingress_backend") -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    memory = MemoryRegistry()
    safety = SafetyRegistry()
    ingress = IngressRegistry()
    ingress.register_backend(backend_name, _DeterministicIngressBackend(backend_name))
    return RuntimeRegistryHub(
        providers=providers,
        memory=memory,
        safety=safety,
        ingress=ingress,
    )


def _make_context(config: IngressPipelineConfig | None = None) -> ExecutionContext:
    scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())
    if config is not None:
        scena_context.ingress_config = config

    hub = _make_hub()
    return ExecutionContext(
        request_id="req-x455",
        timestamp=datetime.now(timezone.utc),
        persona_id="persona-x455",
        cluster_id="cluster-x455",
        assembly_id="assembly-x455",
        registry=hub,
        registry_hub=hub,
        scena_context=scena_context,
    )


class TestIngressRuntimeComposition(unittest.TestCase):
    def test_runtime_composes_routing_and_policy_layers(self) -> None:
        runtime = IngressRuntime()
        self.assertIsNotNone(runtime.routing)
        self.assertIsNotNone(runtime.policy)


class TestIngressRuntimeRoute(unittest.TestCase):
    def test_route_is_registry_driven_and_policy_applied(self) -> None:
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=IngressPolicy(
                policy_name="runtime_ingress_policy",
                allowed_personas=("persona_a",),
                escalation_policy="none",
            ),
        )
        context = _make_context(config)
        runtime = IngressRuntime()

        decision = runtime.route(context, "persona cluster")

        self.assertIsInstance(decision, IngressDecision)
        self.assertEqual(decision.selected_route.target_persona, "persona_a")
        self.assertTrue(decision.is_allowed)

    def test_route_updates_context_ingress_snapshot(self) -> None:
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=IngressPolicy(policy_name="runtime_ingress_policy", escalation_policy="none"),
        )
        context = _make_context(config)
        runtime = IngressRuntime()

        decision = runtime.route(context, "persona")

        self.assertTrue(decision.is_allowed)
        self.assertIn("ingress", context.metadata)
        ingress = context.metadata["ingress"]
        self.assertEqual(ingress["pipeline_name"], "runtime_ingress_pipeline")
        self.assertEqual(ingress["backend_name"], "runtime_ingress_backend")
        self.assertIn("selected_route", ingress)
        self.assertIn("candidate_routes", ingress)
        self.assertIn("policy", ingress)
        self.assertIn("timestamp", ingress)

    def test_route_fallback_behavior(self) -> None:
        fallback = IngressRoute(target_persona="fallback", confidence=0.1)
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=IngressPolicy(
                policy_name="runtime_ingress_policy",
                allowed_personas=("never",),
                fallback_route=fallback,
                escalation_policy="log",
            ),
        )
        context = _make_context(config)
        runtime = IngressRuntime()

        decision = runtime.route(context, "persona")

        self.assertEqual(decision.selected_route.target_persona, "fallback")
        self.assertTrue(decision.requires_escalation)

    def test_route_deterministic_across_runs(self) -> None:
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=IngressPolicy(policy_name="runtime_ingress_policy", escalation_policy="none"),
        )
        context = _make_context(config)
        runtime = IngressRuntime()

        a = runtime.route(context, "persona cluster provider")
        b = runtime.route(context, "persona cluster provider")

        self.assertEqual(a.selected_route.to_dict(), b.selected_route.to_dict())
        self.assertEqual([r.to_dict() for r in a.candidate_routes], [r.to_dict() for r in b.candidate_routes])
        self.assertEqual(a.is_allowed, b.is_allowed)

    def test_missing_config_raises_ingress_policy_error(self) -> None:
        context = _make_context(None)
        runtime = IngressRuntime()

        with self.assertRaises(IngressPolicyError):
            runtime.route(context, "persona")

    def test_invalid_signal_source_raises_ingress_signal_error(self) -> None:
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=IngressPolicy(policy_name="runtime_ingress_policy", escalation_policy="none"),
        )
        context = _make_context(config)
        context.scena_context.ingress_map["source"] = "invalid_source"
        runtime = IngressRuntime()

        with self.assertRaises(IngressSignalError):
            runtime.route(context, "persona")

    def test_missing_backend_raises_ingress_route_error(self) -> None:
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="missing_backend",
            policy=IngressPolicy(policy_name="runtime_ingress_policy", escalation_policy="none"),
        )
        context = _make_context(config)
        runtime = IngressRuntime()

        with self.assertRaises(IngressRouteError):
            runtime.route(context, "persona")


class TestIngressRuntimeCheckAndGate(unittest.TestCase):
    def test_check_and_gate_records_gate_when_not_allowed(self) -> None:
        fallback = IngressRoute(target_persona="fallback", confidence=0.1)
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=IngressPolicy(
                policy_name="runtime_ingress_policy",
                deny_patterns={"kw": "blocked"},
                fallback_route=fallback,
                escalation_policy="block_and_escalate",
            ),
        )
        context = _make_context(config)
        runtime = IngressRuntime()

        result = runtime.check_and_gate(context, "blocked input")

        self.assertFalse(result.is_allowed)
        self.assertIn("runtime_gates", context.metadata["ingress"])
        gate_event = context.metadata["ingress"]["runtime_gates"][-1]
        self.assertTrue(gate_event["gated"])

    def test_check_and_gate_not_gated_when_allowed(self) -> None:
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=IngressPolicy(policy_name="runtime_ingress_policy", escalation_policy="none"),
        )
        context = _make_context(config)
        runtime = IngressRuntime()

        result = runtime.check_and_gate(context, "persona")

        self.assertTrue(result.is_allowed)
        gate_event = context.metadata["ingress"]["runtime_gates"][-1]
        self.assertFalse(gate_event["gated"])


class TestIngressRuntimeEscalateAndConvenience(unittest.TestCase):
    def test_escalate_delegates_and_attaches_event(self) -> None:
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=IngressPolicy(
                policy_name="runtime_ingress_policy",
                escalation_policy="block_and_escalate",
            ),
        )
        context = _make_context(config)
        runtime = IngressRuntime()
        route = IngressRoute(target_persona="persona_a", confidence=0.9)

        event = runtime.escalate(context, route)

        self.assertIsInstance(event, IngressEscalation)
        self.assertIn("ingress", context.metadata)
        self.assertIn("escalations", context.metadata["ingress"])
        self.assertGreaterEqual(len(context.metadata["ingress"]["escalations"]), 1)

    def test_escalate_requires_policy(self) -> None:
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=None,
        )
        context = _make_context(config)
        runtime = IngressRuntime()

        with self.assertRaises(IngressPolicyError):
            runtime.escalate(context, IngressRoute(target_persona="persona_a", confidence=0.9))

    def test_escalate_invalid_route_raises_ingress_route_error(self) -> None:
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=IngressPolicy(policy_name="runtime_ingress_policy"),
        )
        context = _make_context(config)
        runtime = IngressRuntime()

        with self.assertRaises(IngressRouteError):
            runtime.escalate(context, "not_a_route")  # type: ignore[arg-type]

    def test_is_allowed_wrapper(self) -> None:
        config = IngressPipelineConfig(
            pipeline_name="runtime_ingress_pipeline",
            backend_name="runtime_ingress_backend",
            policy=IngressPolicy(
                policy_name="runtime_ingress_policy",
                deny_patterns={"kw": "blocked"},
                fallback_route=IngressRoute(target_persona="fallback", confidence=0.1),
            ),
        )
        context = _make_context(config)
        runtime = IngressRuntime()

        self.assertFalse(runtime.is_allowed(context, "blocked text"))
        self.assertTrue(runtime.is_allowed(context, "safe text"))


if __name__ == "__main__":
    unittest.main()
