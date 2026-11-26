from __future__ import annotations

import json
import unittest
from pathlib import Path

from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chord.ir.types import EdgeIR, AssemblyEffectiveIR, NodeIR, NormalizedGraph, StringIR
from chorais.runtime.assembly_executor import AssemblyExecutor
from chorais.runtime.cluster_executor import ClusterExecutor
from chorais.runtime.context import ExecutionContextBuilder
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.errors import AssemblyGraphError, AssemblyNodeError


_FIXTURE_DIR = Path(__file__).resolve().parent.parent / "fixtures" / "execution"


def _load_json(name: str) -> dict:
    return json.loads((_FIXTURE_DIR / name).read_text(encoding="utf-8"))


class TestExecutionAssemblyRegression(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.assembly_fixture = _load_json("minimal_assembly.json")
        cls.expected_outputs = _load_json("expected_outputs.json")
        cls.expected_errors = _load_json("expected_errors.json")

    def _node(self, node_data: dict) -> NodeIR:
        return NodeIR(
            id=node_data["id"],
            using=node_data["using"],
            args={},
            routing={},
            providers={node_data["provider"]: StringIR(node_data["provider"])},
            models={node_data["model"]: StringIR(node_data["model"])},
            execution={},
            memory={},
            generic_blocks={},
            hooks={},
            signals={},
        )

    def _assembly(self, edge_key: str) -> AssemblyEffectiveIR:
        edges = [EdgeIR(source=e["source"], target=e["target"]) for e in self.assembly_fixture[edge_key]]
        included_ids: set[str] = set()
        for edge in edges:
            included_ids.add(edge.source)
            included_ids.add(edge.target)

        nodes = {
            node["id"]: self._node(node)
            for node in self.assembly_fixture["nodes"]
            if node["id"] in included_ids
        }
        adjacency = {node_id: [] for node_id in nodes.keys()}
        reverse_adjacency = {node_id: [] for node_id in nodes.keys()}
        for edge in edges:
            adjacency[edge.source].append(edge.target)
            reverse_adjacency[edge.target].append(edge.source)

        return AssemblyEffectiveIR(
            name=self.assembly_fixture["name"],
            version=self.assembly_fixture["version"],
            description=None,
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes=nodes,
            graph=NormalizedGraph(
                nodes=list(nodes.keys()),
                edges=edges,
                event_routes=[],
                error_routes=[],
                adjacency=adjacency,
                reverse_adjacency=reverse_adjacency,
            ),
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

    def _executor(self, *, should_fail: bool = False) -> AssemblyExecutor:
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            model_responses={
                "gpt-4": {"text": "analyst-response"},
                "gpt-4o": {"text": "reviewer-response"},
            },
            should_fail=should_fail,
            failure_message="node failed",
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        persona_executor = PersonaExecutor(registry)
        return AssemblyExecutor(persona_executor, ClusterExecutor(persona_executor))

    def test_linear_graph(self):
        executor = self._executor()
        assembly = self._assembly("linear_edges")
        context = ExecutionContextBuilder().from_ir(assembly)

        result = executor.execute(assembly, {"prompt": "x"}, context)

        self.assertEqual(result.output, self.expected_outputs["assembly_linear_output"])

    def test_branching_graph(self):
        executor = self._executor()
        assembly = self._assembly("branching_edges")
        context = ExecutionContextBuilder().from_ir(assembly)

        result = executor.execute(assembly, {"prompt": "x"}, context)

        self.assertEqual(result.output, self.expected_outputs["assembly_branching_output"])

    def test_fanin_fanout(self):
        executor = self._executor()
        assembly = self._assembly("fanin_edges")
        context = ExecutionContextBuilder().from_ir(assembly)

        result = executor.execute(assembly, {"prompt": "x"}, context)

        self.assertIn("n3", result.node_outputs)
        self.assertEqual(result.graph_metadata["node_count"], 3)

    def test_invalid_graph(self):
        executor = self._executor()
        assembly = self._assembly("linear_edges")
        assembly.graph.adjacency["n2"] = ["n1"]
        context = ExecutionContextBuilder().from_ir(assembly)

        with self.assertRaises(AssemblyGraphError) as cm:
            executor.execute(assembly, {"prompt": "x"}, context)

        self.assertIn(self.expected_errors["assembly_invalid_graph"], str(cm.exception))

    def test_node_failure_propagation(self):
        executor = self._executor(should_fail=True)
        assembly = self._assembly("linear_edges")
        context = ExecutionContextBuilder().from_ir(assembly)

        with self.assertRaises(AssemblyNodeError) as cm:
            executor.execute(assembly, {"prompt": "x"}, context)

        self.assertIn(self.expected_errors["assembly_node_failure"], str(cm.exception))


if __name__ == "__main__":
    unittest.main()
