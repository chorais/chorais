from __future__ import annotations

import unittest

from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chorais.execution.types import ExecutionContext
from chord.ir.types import ClusterIR, ListIR, PersonaIR, StringIR
from chorais.runtime.cluster_executor import (
    ClusterArbitrationError,
    ClusterExecutor,
    ClusterRoutingError,
)
from chorais.runtime.execution_engine import ExecutionEngine
from chorais.runtime.persona_executor import PersonaExecutor


def _persona(name: str, provider: str = "openai", model: str = "gpt-4") -> PersonaIR:
    return PersonaIR(
        name=name,
        version="1.0",
        cognition={},
        config={
            "provider": StringIR(provider),
            "model": StringIR(model),
        },
        profile="major",
    )


def _cluster_with_personas(*refs: str) -> ClusterIR:
    return ClusterIR(
        name="Debate",
        version="1.0",
        cognition={},
        config={
            "personas": ListIR([StringIR(ref) for ref in refs]),
        },
        profile="major",
    )


class _SelectiveOutputSafety:
    def pre_execute(self, persona_ir, input_data, context):
        return []

    def post_execute(self, persona_ir, output, context):
        if persona_ir.name == "Analyst":
            return ["unsafe analyst output"]
        return []


class TestClusterExecutor(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = MockProviderRegistry()
        self.backend = MockProviderBackend(
            model_responses={
                "gpt-4": {"text": "analyst output"},
                "gpt-4o": {"text": "reviewer output"},
            }
        )
        self.registry.register_backend("openai", self.backend, identity_version="1.0")

    def test_multi_persona_execution_default_broadcast(self):
        persona_executor = PersonaExecutor(self.registry)
        cluster_executor = ClusterExecutor(persona_executor)
        context = ExecutionContext()
        context.metadata["persona_irs"] = {
            "Analyst@1.0": _persona("Analyst", model="gpt-4"),
            "Reviewer@1.0": _persona("Reviewer", model="gpt-4o"),
        }

        result = cluster_executor.execute(_cluster_with_personas("Analyst@1.0", "Reviewer@1.0"), {"q": "test"}, context)

        self.assertEqual(len(result.persona_results), 2)
        self.assertEqual(self.backend.execution_count, 2)
        self.assertIn("Analyst@1.0", result.persona_results)
        self.assertIn("Reviewer@1.0", result.persona_results)

    def test_arbitration_success_first_success_output(self):
        persona_executor = PersonaExecutor(self.registry)
        cluster_executor = ClusterExecutor(persona_executor)
        context = ExecutionContext()
        context.metadata["persona_irs"] = {
            "Analyst@1.0": _persona("Analyst", model="gpt-4"),
            "Reviewer@1.0": _persona("Reviewer", model="gpt-4o"),
        }

        result = cluster_executor.execute(_cluster_with_personas("Analyst@1.0", "Reviewer@1.0"), {"q": "test"}, context)

        self.assertEqual(result.output, "analyst output")
        self.assertEqual(result.arbitration_metadata["strategy"], "first_non_empty")
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Analyst@1.0")

    def test_arbitration_failure_raises_typed_error(self):
        bad_registry = MockProviderRegistry()
        persona_executor = PersonaExecutor(bad_registry)
        cluster_executor = ClusterExecutor(persona_executor)
        context = ExecutionContext()
        context.metadata["persona_irs"] = {
            "Analyst@1.0": _persona("Analyst", provider="missing", model="gpt-4"),
            "Reviewer@1.0": _persona("Reviewer", provider="missing", model="gpt-4o"),
        }

        with self.assertRaises(ClusterArbitrationError):
            cluster_executor.execute(_cluster_with_personas("Analyst@1.0", "Reviewer@1.0"), {"q": "test"}, context)

    def test_safety_propagation_keeps_cluster_running(self):
        safety = _SelectiveOutputSafety()
        persona_executor = PersonaExecutor(self.registry, safety_hook=safety)
        cluster_executor = ClusterExecutor(persona_executor)
        context = ExecutionContext()
        context.metadata["persona_irs"] = {
            "Analyst@1.0": _persona("Analyst", model="gpt-4"),
            "Reviewer@1.0": _persona("Reviewer", model="gpt-4o"),
        }

        result = cluster_executor.execute(_cluster_with_personas("Analyst@1.0", "Reviewer@1.0"), {"q": "test"}, context)

        self.assertEqual(result.output, "reviewer output")
        self.assertIn("unsafe analyst output", result.safety_violations)
        self.assertIn("Reviewer@1.0", result.persona_results)
        self.assertNotIn("Analyst@1.0", result.persona_results)

    def test_deterministic_output(self):
        persona_executor = PersonaExecutor(self.registry)
        cluster_executor = ClusterExecutor(persona_executor)

        context_a = ExecutionContext()
        context_a.metadata["persona_irs"] = {
            "Reviewer@1.0": _persona("Reviewer", model="gpt-4o"),
            "Analyst@1.0": _persona("Analyst", model="gpt-4"),
        }
        context_b = ExecutionContext()
        context_b.metadata["persona_irs"] = {
            "Reviewer@1.0": _persona("Reviewer", model="gpt-4o"),
            "Analyst@1.0": _persona("Analyst", model="gpt-4"),
        }

        cluster = _cluster_with_personas("Analyst@1.0", "Reviewer@1.0")
        result_a = cluster_executor.execute(cluster, {"q": "same"}, context_a)
        result_b = cluster_executor.execute(cluster, {"q": "same"}, context_b)

        self.assertEqual(result_a.output, result_b.output)
        self.assertEqual(result_a.arbitration_metadata, result_b.arbitration_metadata)

    def test_missing_persona_routes_raise_typed_routing_error(self):
        persona_executor = PersonaExecutor(self.registry)
        cluster_executor = ClusterExecutor(persona_executor)
        context = ExecutionContext()

        with self.assertRaises(ClusterRoutingError):
            cluster_executor.execute(_cluster_with_personas(), {"q": "test"}, context)

    def test_execution_engine_cluster_entrypoint(self):
        self.registry.register_persona_payload(
            "Analyst",
            "1.0",
            {"provider": "openai", "model": "gpt-4"},
        )
        engine = ExecutionEngine(self.registry)

        result = engine.execute_cluster(_cluster_with_personas("Analyst@1.0"), {"q": "test"})

        self.assertEqual(result.output, "analyst output")
        self.assertTrue(any(log == "engine.dispatch.selected executor=cluster" for log in result.logs))


if __name__ == "__main__":
    unittest.main()
