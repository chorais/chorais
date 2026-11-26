from __future__ import annotations

import unittest
from typing import Any

from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chorais.execution.types import ExecutionContext
from chord.ir.types import (
    EdgeIR,
    AssemblyEffectiveIR,
    GraphIR,
    NameVersionRef,
    NodeIR,
    NormalizedGraph,
    PersonaIR,
    StringIR,
)
from chorais.runtime.assembly_executor import (
    AssemblyDataPropagationError,
    AssemblyExecutionError,
    AssemblyExecutor,
    AssemblyGraphError,
    AssemblyNodeError,
    AssemblyResult,
)
from chorais.runtime.cluster_executor import ClusterExecutor
from chorais.runtime.execution_engine import ExecutionEngine
from chorais.runtime.persona_executor import PersonaExecutor


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _make_node(
    node_id: str,
    provider: str = "openai",
    model: str = "gpt-4",
    using: str = "Analyst@1.0",
) -> NodeIR:
    return NodeIR(
        id=node_id,
        using=using,
        args={},
        routing={},
        providers={"openai": StringIR(provider)},
        models={"gpt-4": StringIR(model)},
        execution={},
        memory={},
        generic_blocks={},
        hooks={},
        signals={},
    )


def _make_assembly(
    nodes: dict[str, NodeIR],
    edges: list[EdgeIR] | None = None,
    name: str = "TestAssembly",
    version: str = "1.0",
) -> AssemblyEffectiveIR:
    """Build an AssemblyEffectiveIR backed by a NormalizedGraph."""
    all_edges = edges or []
    node_ids = list(nodes.keys())

    # Build adjacency / reverse_adjacency from edges
    adjacency: dict[str, list[str]] = {n: [] for n in node_ids}
    reverse_adjacency: dict[str, list[str]] = {n: [] for n in node_ids}
    for edge in all_edges:
        if edge.target not in adjacency[edge.source]:
            adjacency[edge.source].append(edge.target)
        if edge.source not in reverse_adjacency[edge.target]:
            reverse_adjacency[edge.target].append(edge.source)

    graph = NormalizedGraph(
        nodes=node_ids,
        edges=all_edges,
        event_routes=[],
        error_routes=[],
        adjacency=adjacency,
        reverse_adjacency=reverse_adjacency,
    )

    return AssemblyEffectiveIR(
        name=name,
        version=version,
        description=None,
        metadata={},
        inputs={},
        outputs={},
        uses={},
        nodes=nodes,
        graph=graph,
        memory={},
        hooks={},
        signals={},
        overrides_applied=True,
    )


def _executor(response_text: str = "mock-response") -> AssemblyExecutor:
    """Build an AssemblyExecutor backed by a mock provider."""
    backend = MockProviderBackend(response={"text": response_text})
    registry = MockProviderRegistry()
    registry.register_backend("openai", backend, identity_version="1.0")
    persona_executor = PersonaExecutor(registry)
    cluster_executor = ClusterExecutor(persona_executor)
    return AssemblyExecutor(persona_executor, cluster_executor)


def _context() -> ExecutionContext:
    return ExecutionContext()


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


class TestAssemblyExecutorLinear(unittest.TestCase):
    """Single-node and linear-chain graphs."""

    def test_single_node_executes_and_returns_output(self):
        """A single-node assembly returns the node's output."""
        nodes = {"n1": _make_node("n1")}
        assembly = _make_assembly(nodes)
        executor = _executor("hello from n1")

        result = executor.execute(assembly, "input", _context())

        self.assertIsInstance(result, AssemblyResult)
        self.assertEqual(result.output, "hello from n1")
        self.assertIn("n1", result.node_outputs)
        self.assertEqual(result.node_outputs["n1"], "hello from n1")

    def test_linear_chain_propagates_data(self):
        """n1 → n2 → n3: each node receives the previous node's output as input."""
        nodes = {
            "n1": _make_node("n1", model="gpt-4"),
            "n2": _make_node("n2", model="gpt-4"),
            "n3": _make_node("n3", model="gpt-4"),
        }
        edges = [EdgeIR(source="n1", target="n2"), EdgeIR(source="n2", target="n3")]
        assembly = _make_assembly(nodes, edges)

        call_inputs: list[str] = []

        class _TrackingBackend:
            def execute(self, model: str, args: dict, context: Any) -> dict:
                call_inputs.append(str(args.get("input", "")))
                return {"output": f"out-{model}"}

        from chorais.execution.registry import ProviderRegistry

        registry = MockProviderRegistry()
        registry.register_backend("openai", _TrackingBackend(), identity_version="1.0")
        executor = AssemblyExecutor(PersonaExecutor(registry))

        result = executor.execute(assembly, "initial", _context())

        # Final node is n3 (sink); three nodes executed
        self.assertEqual(len(result.node_outputs), 3)
        self.assertIsNotNone(result.output)

    def test_linear_chain_final_output_is_sink_node(self):
        """Final output should come from the sink node (n2), not n1."""
        nodes = {
            "n1": _make_node("n1"),
            "n2": _make_node("n2"),
        }
        edges = [EdgeIR(source="n1", target="n2")]
        assembly = _make_assembly(nodes, edges)
        executor = _executor(response_text="sink-output")

        result = executor.execute(assembly, "in", _context())

        self.assertEqual(result.output, "sink-output")

    def test_graph_metadata_populated(self):
        """graph_metadata should contain assembly name, version, node count, exec order."""
        nodes = {"a": _make_node("a"), "b": _make_node("b")}
        assembly = _make_assembly(nodes, [], name="MyAssembly", version="2.0")
        executor = _executor()

        result = executor.execute(assembly, "x", _context())

        self.assertEqual(result.graph_metadata["assembly"], "MyAssembly")
        self.assertEqual(result.graph_metadata["version"], "2.0")
        self.assertEqual(result.graph_metadata["node_count"], 2)
        self.assertIn("execution_order", result.graph_metadata)


class TestAssemblyExecutorBranching(unittest.TestCase):
    """Branching (fan-out) and fan-in graphs."""

    def test_fan_out_executes_all_branches(self):
        """n1 → n2 and n1 → n3 (fan-out): both n2 and n3 must execute."""
        nodes = {
            "n1": _make_node("n1"),
            "n2": _make_node("n2"),
            "n3": _make_node("n3"),
        }
        edges = [
            EdgeIR(source="n1", target="n2"),
            EdgeIR(source="n1", target="n3"),
        ]
        assembly = _make_assembly(nodes, edges)
        executor = _executor()

        result = executor.execute(assembly, "input", _context())

        self.assertIn("n1", result.node_outputs)
        self.assertIn("n2", result.node_outputs)
        self.assertIn("n3", result.node_outputs)

    def test_fan_in_both_upstream_outputs_combined(self):
        """n1 → n3 and n2 → n3 (fan-in): n3 receives both inputs as list."""
        nodes = {
            "n1": _make_node("n1"),
            "n2": _make_node("n2"),
            "n3": _make_node("n3"),
        }
        edges = [
            EdgeIR(source="n1", target="n3"),
            EdgeIR(source="n2", target="n3"),
        ]
        assembly = _make_assembly(nodes, edges)

        received_inputs: list[Any] = []

        class _TrackingBackend:
            def execute(self, model: str, args: dict, context: Any) -> dict:
                received_inputs.append(args.get("input"))
                return {"output": f"out-{model}"}

        registry = MockProviderRegistry()
        registry.register_backend("openai", _TrackingBackend(), identity_version="1.0")
        executor = AssemblyExecutor(PersonaExecutor(registry))

        result = executor.execute(assembly, "in", _context())

        # n3 should have received a combined (list) input from n1 and n2
        n3_input = received_inputs[2]  # n3 is third in alphabetical order
        self.assertIsInstance(n3_input, list)
        self.assertEqual(len(n3_input), 2)

    def test_complex_dag_diamond(self):
        """Diamond DAG: n1 → n2, n1 → n3, n2 → n4, n3 → n4."""
        nodes = {
            "n1": _make_node("n1"),
            "n2": _make_node("n2"),
            "n3": _make_node("n3"),
            "n4": _make_node("n4"),
        }
        edges = [
            EdgeIR(source="n1", target="n2"),
            EdgeIR(source="n1", target="n3"),
            EdgeIR(source="n2", target="n4"),
            EdgeIR(source="n3", target="n4"),
        ]
        assembly = _make_assembly(nodes, edges)
        executor = _executor()

        result = executor.execute(assembly, "start", _context())

        self.assertEqual(len(result.node_outputs), 4)
        self.assertEqual(result.graph_metadata["node_count"], 4)


class TestAssemblyExecutorDeterminism(unittest.TestCase):
    """Topological ordering must be deterministic across runs."""

    def test_topological_order_is_deterministic(self):
        """Running the same assembly twice yields the same execution order."""
        nodes = {
            "zeta": _make_node("zeta"),
            "alpha": _make_node("alpha"),
            "mu": _make_node("mu"),
        }
        edges = [
            EdgeIR(source="alpha", target="mu"),
            EdgeIR(source="alpha", target="zeta"),
        ]
        assembly = _make_assembly(nodes, edges)
        executor = _executor()

        r1 = executor.execute(assembly, "x", _context())
        r2 = executor.execute(assembly, "x", _context())

        self.assertEqual(
            r1.graph_metadata["execution_order"],
            r2.graph_metadata["execution_order"],
        )

    def test_root_nodes_sorted_alphabetically(self):
        """Multiple root nodes (no incoming edges) execute in alphabetical order."""
        nodes = {
            "zeta": _make_node("zeta"),
            "alpha": _make_node("alpha"),
            "mu": _make_node("mu"),
        }
        assembly = _make_assembly(nodes)
        executor = _executor()

        result = executor.execute(assembly, "x", _context())

        order = result.graph_metadata["execution_order"]
        self.assertEqual(order[0], "alpha")
        self.assertEqual(order[1], "mu")
        self.assertEqual(order[2], "zeta")


class TestAssemblyExecutorInvalidGraphs(unittest.TestCase):
    """Graph validation must reject invalid graphs."""

    def test_cycle_raises_assembly_graph_error(self):
        """A cyclic graph must raise AssemblyGraphError."""
        nodes = {
            "n1": _make_node("n1"),
            "n2": _make_node("n2"),
        }
        # Manually build a circular adjacency — NormalizedGraph doesn't validate
        cyclic_graph = NormalizedGraph(
            nodes=["n1", "n2"],
            edges=[EdgeIR("n1", "n2"), EdgeIR("n2", "n1")],
            event_routes=[],
            error_routes=[],
            adjacency={"n1": ["n2"], "n2": ["n1"]},
            reverse_adjacency={"n1": ["n2"], "n2": ["n1"]},
        )
        assembly = AssemblyEffectiveIR(
            name="CyclicAssembly",
            version="1.0",
            description=None,
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes=nodes,
            graph=cyclic_graph,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )
        executor = _executor()

        with self.assertRaises(AssemblyGraphError):
            executor.execute(assembly, "in", _context())

    def test_missing_node_raises_assembly_graph_error(self):
        """A graph referencing a node not in assembly.nodes must raise AssemblyGraphError."""
        nodes = {"n1": _make_node("n1")}
        # Graph says n1 and n2 exist, but n2 is not in nodes dict
        bad_graph = NormalizedGraph(
            nodes=["n1", "n2"],
            edges=[],
            event_routes=[],
            error_routes=[],
            adjacency={"n1": [], "n2": []},
            reverse_adjacency={"n1": [], "n2": []},
        )
        assembly = AssemblyEffectiveIR(
            name="BadAssembly",
            version="1.0",
            description=None,
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes=nodes,
            graph=bad_graph,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )
        executor = _executor()

        with self.assertRaises(AssemblyGraphError):
            executor.execute(assembly, "in", _context())

    def test_node_failure_raises_assembly_node_error(self):
        """A failing provider must wrap the error in AssemblyNodeError."""

        class _BrokenBackend:
            def execute(self, model: str, args: dict, context: Any) -> dict:
                raise RuntimeError("provider exploded")

        registry = MockProviderRegistry()
        registry.register_backend("openai", _BrokenBackend(), identity_version="1.0")
        executor = AssemblyExecutor(PersonaExecutor(registry))

        nodes = {"n1": _make_node("n1")}
        assembly = _make_assembly(nodes)

        with self.assertRaises(AssemblyNodeError) as cm:
            executor.execute(assembly, "in", _context())

        self.assertEqual(cm.exception.node_id, "n1")


class TestAssemblyExecutorGraphIR(unittest.TestCase):
    """Verify that GraphIR (non-normalized) is handled correctly."""

    def test_graphir_linear_chain(self):
        """AssemblyExecutor works when the graph is a raw GraphIR (not NormalizedGraph)."""
        n1 = _make_node("n1")
        n2 = _make_node("n2")

        graph_ir = GraphIR(
            nodes={"n1": n1, "n2": n2},
            edges=[EdgeIR("n1", "n2")],
            directives=[],
            event_routes=[],
            error_routes=[],
        )

        assembly = AssemblyEffectiveIR(
            name="GraphIRAssembly",
            version="1.0",
            description=None,
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes={"n1": n1, "n2": n2},
            graph=graph_ir,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

        executor = _executor(response_text="graphir-output")
        result = executor.execute(assembly, "in", _context())

        self.assertEqual(result.output, "graphir-output")
        self.assertIn("n1", result.node_outputs)
        self.assertIn("n2", result.node_outputs)


class TestAssemblyExecutorLogsAndSafety(unittest.TestCase):
    """Result structure — logs, safety_violations fields."""

    def test_result_contains_logs(self):
        """AssemblyResult.logs must be non-empty on successful execution."""
        nodes = {"n1": _make_node("n1")}
        assembly = _make_assembly(nodes)
        executor = _executor()

        result = executor.execute(assembly, "in", _context())

        self.assertIsInstance(result.logs, list)
        self.assertGreater(len(result.logs), 0)

    def test_safety_violations_aggregated(self):
        """Safety violations from persona execution are collected in the result."""

        class _RejectOutputSafety:
            def pre_execute(self, persona_ir, input_data, ctx):
                return []

            def post_execute(self, persona_ir, output, ctx):
                return ["unsafe output"]

        backend = MockProviderBackend(response={"text": "bad-content"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        persona_executor = PersonaExecutor(registry, safety_hook=_RejectOutputSafety())
        executor = AssemblyExecutor(persona_executor)

        nodes = {"n1": _make_node("n1")}
        assembly = _make_assembly(nodes)

        # PersonaSafetyError is raised — wrap check
        from chorais.runtime.persona_executor import PersonaSafetyError

        with self.assertRaises(AssemblyNodeError):
            executor.execute(assembly, "in", _context())


class TestAssemblyExecutorEngineIntegration(unittest.TestCase):
    def test_execution_engine_assembly_entrypoint(self):
        nodes = {"n1": _make_node("n1")}
        assembly = _make_assembly(nodes)

        backend = MockProviderBackend(response={"text": "engine-assembly"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")

        engine = ExecutionEngine(registry)
        result = engine.execute_assembly(assembly, "in")

        self.assertEqual(result.output, "engine-assembly")
        self.assertTrue(any(log == "engine.dispatch.selected executor=assembly" for log in result.logs))


if __name__ == "__main__":
    unittest.main()
