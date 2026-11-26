from __future__ import annotations

import json
import unittest
from pathlib import Path

from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chord.ir.types import ClusterIR, ListIR, PersonaIR, StringIR
from chorais.runtime.cluster_executor import ClusterExecutor
from chorais.runtime.context import ExecutionContextBuilder
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.errors import ClusterArbitrationError


_FIXTURE_DIR = Path(__file__).resolve().parent.parent / "fixtures" / "execution"


def _load_json(name: str) -> dict:
    return json.loads((_FIXTURE_DIR / name).read_text(encoding="utf-8"))


class _AnalystRejectedSafety:
    def pre_execute(self, persona_ir, input_data, context):
        return []

    def post_execute(self, persona_ir, output, context):
        if persona_ir.name == "Analyst":
            return ["unsafe analyst"]
        return []


class TestExecutionClusterRegression(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cluster_fixture = _load_json("minimal_cluster.json")
        cls.expected_outputs = _load_json("expected_outputs.json")
        cls.expected_errors = _load_json("expected_errors.json")

    def _persona(self, name: str, model: str) -> PersonaIR:
        return PersonaIR(
            name=name,
            version="1.0",
            cognition={},
            config={"provider": StringIR("openai"), "model": StringIR(model)},
            profile="major",
        )

    def _cluster(self) -> ClusterIR:
        refs = [f"{p['name']}@{p['version']}" for p in self.cluster_fixture["personas"]]
        return ClusterIR(
            name=self.cluster_fixture["name"],
            version=self.cluster_fixture["version"],
            cognition={},
            config={"personas": ListIR([StringIR(ref) for ref in refs])},
            profile="major",
        )

    def _registry(self) -> MockProviderRegistry:
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            model_responses={
                "gpt-4": {"text": "analyst-response"},
                "gpt-4o": {"text": "reviewer-response"},
            }
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        return registry

    def test_multi_persona_routing(self):
        registry = self._registry()
        executor = ClusterExecutor(PersonaExecutor(registry))
        cluster = self._cluster()
        context = ExecutionContextBuilder().from_ir(cluster)
        context.metadata["persona_irs"] = {
            "Analyst@1.0": self._persona("Analyst", "gpt-4"),
            "Reviewer@1.0": self._persona("Reviewer", "gpt-4o"),
        }

        result = executor.execute(cluster, {"prompt": "test"}, context)

        self.assertEqual(sorted(result.persona_results.keys()), ["Analyst@1.0", "Reviewer@1.0"])

    def test_arbitration_success(self):
        registry = self._registry()
        executor = ClusterExecutor(PersonaExecutor(registry))
        cluster = self._cluster()
        context = ExecutionContextBuilder().from_ir(cluster)
        context.metadata["persona_irs"] = {
            "Analyst@1.0": self._persona("Analyst", "gpt-4"),
            "Reviewer@1.0": self._persona("Reviewer", "gpt-4o"),
        }

        result = executor.execute(cluster, {"prompt": "test"}, context)

        self.assertEqual(result.output, self.expected_outputs["cluster_selected_output"])

    def test_arbitration_failure(self):
        registry = MockProviderRegistry()
        executor = ClusterExecutor(PersonaExecutor(registry))
        cluster = self._cluster()
        context = ExecutionContextBuilder().from_ir(cluster)
        context.metadata["persona_irs"] = {
            "Analyst@1.0": self._persona("Analyst", "gpt-4"),
            "Reviewer@1.0": self._persona("Reviewer", "gpt-4o"),
        }

        with self.assertRaises(ClusterArbitrationError) as cm:
            executor.execute(cluster, {"prompt": "test"}, context)

        self.assertIn(self.expected_errors["cluster_arbitration_failure"], str(cm.exception))

    def test_safety_propagation(self):
        registry = self._registry()
        executor = ClusterExecutor(PersonaExecutor(registry, safety_hook=_AnalystRejectedSafety()))
        cluster = self._cluster()
        context = ExecutionContextBuilder().from_ir(cluster)
        context.metadata["persona_irs"] = {
            "Analyst@1.0": self._persona("Analyst", "gpt-4"),
            "Reviewer@1.0": self._persona("Reviewer", "gpt-4o"),
        }

        result = executor.execute(cluster, {"prompt": "test"}, context)

        self.assertEqual(result.output, "reviewer-response")
        self.assertIn("unsafe analyst", result.safety_violations)

    def test_deterministic_output(self):
        registry = self._registry()
        executor = ClusterExecutor(PersonaExecutor(registry))
        cluster = self._cluster()

        context_a = ExecutionContextBuilder().from_ir(cluster)
        context_a.metadata["persona_irs"] = {
            "Analyst@1.0": self._persona("Analyst", "gpt-4"),
            "Reviewer@1.0": self._persona("Reviewer", "gpt-4o"),
        }
        context_b = ExecutionContextBuilder().from_ir(cluster)
        context_b.metadata["persona_irs"] = {
            "Analyst@1.0": self._persona("Analyst", "gpt-4"),
            "Reviewer@1.0": self._persona("Reviewer", "gpt-4o"),
        }

        r1 = executor.execute(cluster, {"prompt": "same"}, context_a)
        r2 = executor.execute(cluster, {"prompt": "same"}, context_b)

        self.assertEqual(r1.output, r2.output)
        self.assertEqual(r1.arbitration_metadata, r2.arbitration_metadata)


if __name__ == "__main__":
    unittest.main()
