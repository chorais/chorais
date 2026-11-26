"""Unit tests for Ticket 6.14: MockExecutionEngine + MockProviderRegistry."""

from __future__ import annotations

import unittest

from chorais.execution.engine import ExecutionEngine
from chorais.execution.mock_engine import (
    MockExecutionEngine,
    MockProviderBackend,
    MockProviderRegistry,
)
from chord.ir.types import (
    AssemblyEffectiveIR,
    NodeIR,
    NormalizedGraph,
    StringIR,
)


def _create_test_node(node_id: str, provider: str = "openai", model: str = "gpt-4") -> NodeIR:
    return NodeIR(
        id=node_id,
        using="persona@v1",
        args={"input": StringIR(value=f"input_{node_id}")},
        routing={},
        providers={provider: StringIR(value=provider)},
        models={model: StringIR(value=model)},
        execution={},
        memory={},
        generic_blocks={},
        hooks={},
        signals={},
    )


def _create_test_effective_ir(node_ids: list[str]) -> AssemblyEffectiveIR:
    nodes = {node_id: _create_test_node(node_id) for node_id in node_ids}
    graph = NormalizedGraph(
        nodes=node_ids,
        edges=[],
        event_routes=[],
        error_routes=[],
        adjacency={node_id: [] for node_id in node_ids},
        reverse_adjacency={node_id: [] for node_id in node_ids},
    )
    return AssemblyEffectiveIR(
        name="test_assembly",
        version="v1",
        description="mock test",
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


class TestMockProviderBackend(unittest.TestCase):
    def test_default_response_and_call_tracking(self):
        backend = MockProviderBackend(default_response={"result": "ok"})
        from chorais.execution.types import ExecutionContext

        context = ExecutionContext()
        result = backend.execute("gpt-4", {"arg_input": "hello"}, context)

        self.assertEqual(result, {"result": "ok"})
        self.assertEqual(backend.call_count, 1)
        self.assertEqual(len(backend.calls), 1)
        self.assertEqual(backend.calls[0]["model"], "gpt-4")
        self.assertEqual(backend.calls[0]["args"], {"arg_input": "hello"})

    def test_model_specific_response(self):
        backend = MockProviderBackend(default_response={"result": "default"})
        backend.set_model_response("gpt-4", {"result": "special"})
        from chorais.execution.types import ExecutionContext

        context = ExecutionContext()
        result = backend.execute("gpt-4", {}, context)

        self.assertEqual(result, {"result": "special"})

    def test_failure_mode(self):
        backend = MockProviderBackend(should_fail=True)
        from chorais.execution.types import ExecutionContext

        context = ExecutionContext()
        with self.assertRaises(RuntimeError):
            backend.execute("gpt-4", {}, context)


class TestMockProviderRegistry(unittest.TestCase):
    def test_register_and_get_backend(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend()

        registry.register_backend("openai", backend, identity_version="1.0")

        self.assertIs(registry.get_backend("openai"), backend)

    def test_persona_and_cluster_payloads(self):
        registry = MockProviderRegistry()
        registry.register_persona_payload("writer", "v1", {"tone": "formal"})
        registry.register_cluster_payload("ops", "v1", {"region": "us-east-1"})

        self.assertEqual(registry.get_persona_payload("writer", "v1"), {"tone": "formal"})
        self.assertEqual(registry.get_cluster_payload("ops", "v1"), {"region": "us-east-1"})


class TestMockExecutionEngine(unittest.TestCase):
    def test_is_execution_engine(self):
        engine = MockExecutionEngine()
        self.assertIsInstance(engine, ExecutionEngine)

    def test_executes_graph_with_mock_backend(self):
        engine = MockExecutionEngine()
        backend = engine.register_mock_backend("openai")
        backend.set_default_response({"result": "ok"})

        result = engine.run(_create_test_effective_ir(["n1", "n2"]))

        self.assertTrue(result.is_success())
        self.assertEqual(result.status, "success")
        self.assertEqual(backend.call_count, 2)

    def test_uses_provided_mock_registry(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(default_response={"result": "ok"})
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = MockExecutionEngine(registry=registry)

        result = engine.run(_create_test_effective_ir(["n1"]))

        self.assertTrue(result.is_success())
        self.assertEqual(backend.call_count, 1)


if __name__ == "__main__":
    unittest.main()
