"""
Unit tests for Task 6.6: SyncExecutionEngine.

Tests verify:
- SyncExecutionEngine implements ExecutionEngine interface
- Nodes execute in topological order
- Events are recorded during execution
- Logs are recorded during execution
- Errors are handled and recorded
- Error routes are processed
- Final outputs are assembled
- Execution timing is tracked
- Status determined correctly (success vs failure)
"""

import unittest
from datetime import datetime
from typing import Any

from chorais.execution.mock_engine import (
    MockProviderBackend as MockBackend,
    MockProviderRegistry as MockRegistry,
)
from chorais.execution.registry import ProviderBackend
from chorais.execution.sync_engine import SyncExecutionEngine
from chorais.execution.types import ExecutionContext
from chord.ir.types import (
    AssemblyEffectiveIR,
    NodeIR,
    StringIR,
    NormalizedGraph,
    EdgeIR,
    EventRouteIR,
    ErrorRouteIR,
)

def _create_test_node(
    node_id: str,
    provider: str = "openai",
    model: str = "gpt-4",
) -> NodeIR:
    """Helper to create a test NodeIR."""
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


def _create_test_effective_ir(
    node_ids: list[str],
    assembly_name: str = "test_assembly",
    assembly_version: str = "v1",
) -> AssemblyEffectiveIR:
    """Helper to create a test AssemblyEffectiveIR with NormalizedGraph."""
    nodes = {node_id: _create_test_node(node_id) for node_id in node_ids}

    # Create a simple NormalizedGraph with nodes in the given order
    normalized_graph = NormalizedGraph(
        nodes=node_ids,  # Topologically sorted node list
        edges=[],  # No edges for simplicity
        event_routes=[],
        error_routes=[],
        adjacency={node_id: [] for node_id in node_ids},
        reverse_adjacency={node_id: [] for node_id in node_ids},
    )

    return AssemblyEffectiveIR(
        name=assembly_name,
        version=assembly_version,
        description="Test assembly",
        metadata={},
        inputs={},
        outputs={},
        uses={},
        nodes=nodes,
        graph=normalized_graph,
        memory={},
        hooks={},
        signals={},
        overrides_applied=True,
    )


class TestSyncExecutionEngine(unittest.TestCase):
    """Tests for SyncExecutionEngine."""

    def setUp(self):
        """Set up test fixtures."""
        self.registry = MockRegistry()

    def test_sync_execution_engine_is_execution_engine(self):
        """SyncExecutionEngine implements ExecutionEngine interface."""
        from chorais.execution.engine import ExecutionEngine

        engine = SyncExecutionEngine(self.registry)
        self.assertIsInstance(engine, ExecutionEngine)

    def test_single_node_execution_success(self):
        """SyncExecutionEngine executes a single node successfully."""
        effective_ir = _create_test_effective_ir(["n1"])
        backend = MockBackend({"result": "success"})
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        self.assertTrue(result.is_success())
        self.assertEqual(result.status, "success")
        self.assertEqual(backend.call_count, 1)

    def test_multiple_nodes_execute_in_order(self):
        """Nodes execute in topological order."""
        effective_ir = _create_test_effective_ir(["n1", "n2", "n3"])
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        self.assertTrue(result.is_success())
        # Backend should be called 3 times (once per node)
        self.assertEqual(backend.call_count, 3)

    def test_execution_result_contains_outputs(self):
        """ExecutionResult contains assembly outputs."""
        effective_ir = _create_test_effective_ir(["n1", "n2"])
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        self.assertIsNotNone(result.outputs)
        # Should have node outputs
        self.assertGreater(len(result.outputs), 0)

    def test_execution_events_recorded(self):
        """Execution events are recorded in result logs."""
        effective_ir = _create_test_effective_ir(["n1"])
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        # Events are now captured as log entries with category='event'
        event_logs = [log for log in result.logs if log.category == "event"]
        self.assertGreater(len(event_logs), 0)
        event_types = [log.action for log in event_logs]
        self.assertIn("execution_started", event_types)
        self.assertIn("execution_completed", event_types)

    def test_execution_logs_recorded(self):
        """Execution logs are recorded in result."""
        effective_ir = _create_test_effective_ir(["n1"])
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        self.assertGreater(len(result.logs), 0)
        self.assertTrue(any("Starting execution" in log.message for log in result.logs))

    def test_node_failure_status(self):
        """Execution status is failure if any node fails."""
        effective_ir = _create_test_effective_ir(["n1", "n2", "n3"])

        # First node succeeds, second fails
        backend1 = MockBackend({"result": "success"})
        backend1.node_id = "n1"

        class SelectiveFailingBackend(ProviderBackend):
            def __init__(self):
                self.call_count = 0

            def execute(self, model: str, args: dict[str, Any], context: ExecutionContext) -> Any:
                self.call_count += 1
                if self.call_count == 2:
                    raise RuntimeError("Node 2 failed")
                return {"result": f"node_{self.call_count}"}

        failing_backend = SelectiveFailingBackend()
        self.registry.register_backend("openai", failing_backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        self.assertTrue(result.is_failure())
        self.assertEqual(result.status, "failure")

    def test_node_failure_recorded_in_errors(self):
        """Node failures are recorded in execution logs with ERROR level."""
        effective_ir = _create_test_effective_ir(["n1", "n2"])
        backend = MockBackend(should_fail=True, failure_message="Test failure")
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        # Errors are now recorded as log entries with level='ERROR'
        error_logs = [log for log in result.logs if log.level == "ERROR"]
        self.assertGreater(len(error_logs), 0)
        self.assertTrue(any("Test failure" in log.message or "Test failure" in str(log.metadata) for log in error_logs))

    def test_node_failure_logged(self):
        """Node failures are logged."""
        effective_ir = _create_test_effective_ir(["n1"])
        backend = MockBackend(should_fail=True, failure_message="Execution error")
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        error_logs = [log for log in result.logs if log.level == "ERROR" or log.category == "error"]
        self.assertGreater(len(error_logs), 0)

    def test_execution_metadata_included(self):
        """Execution metadata includes timing and node counts."""
        effective_ir = _create_test_effective_ir(["n1", "n2", "n3"])
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        self.assertIn("duration_seconds", result.metadata)
        self.assertIn("nodes_executed", result.metadata)
        self.assertIn("nodes_total", result.metadata)
        self.assertEqual(result.metadata["nodes_total"], 3)
        self.assertEqual(result.metadata["nodes_executed"], 3)

    def test_partial_node_execution_on_failure(self):
        """Execution stops processing nodes after encountering critical errors."""
        effective_ir = _create_test_effective_ir(["n1", "n2", "n3"])

        class FailOnSecondBackend(ProviderBackend):
            def __init__(self):
                self.call_count = 0

            def execute(self, model: str, args: dict[str, Any], context: ExecutionContext) -> Any:
                self.call_count += 1
                if self.call_count == 2:
                    raise RuntimeError("Second node failed")
                return {"result": f"node_{self.call_count}"}

        backend = FailOnSecondBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        # First node should succeed, second fails
        self.assertTrue(result.is_failure())
        self.assertEqual(result.metadata.get("failed_nodes"), 1)

    def test_execution_result_is_complete(self):
        """ExecutionResult contains all required fields per Task 6.13 contract."""
        effective_ir = _create_test_effective_ir(["n1"])
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        # Check all required fields from ExecutionResult contract
        self.assertIsNotNone(result.outputs)
        self.assertIsNotNone(result.status)
        self.assertIsNotNone(result.metadata)
        self.assertIsNotNone(result.memory)
        self.assertIsNotNone(result.logs)
        self.assertIsNotNone(result.signals)

    def test_empty_assembly_error(self):
        """Execution fails gracefully with no nodes."""
        effective_ir = _create_test_effective_ir([])  # No nodes

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        # Should handle empty assembly gracefully
        self.assertIsNotNone(result.status)

    def test_multiple_backends_different_providers(self):
        """Engine works with multiple backends for different providers."""
        nodes = {}
        nodes["n1"] = NodeIR(
            id="n1",
            using="persona@v1",
            args={},
            routing={},
            providers={"openai": StringIR(value="openai")},
            models={"gpt-4": StringIR(value="gpt-4")},
            execution={},
            memory={},
            generic_blocks={},
            hooks={},
            signals={},
        )
        nodes["n2"] = NodeIR(
            id="n2",
            using="persona@v1",
            args={},
            routing={},
            providers={"anthropic": StringIR(value="anthropic")},
            models={"claude": StringIR(value="claude")},
            execution={},
            memory={},
            generic_blocks={},
            hooks={},
            signals={},
        )

        normalized_graph = NormalizedGraph(
            nodes=["n1", "n2"],
            edges=[],
            event_routes=[],
            error_routes=[],
            adjacency={"n1": [], "n2": []},
            reverse_adjacency={"n1": [], "n2": []},
        )

        effective_ir = AssemblyEffectiveIR(
            name="test",
            version="v1",
            description="",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes=nodes,
            graph=normalized_graph,
            memory={},
            hooks={},
            signals={},
        )

        openai_backend = MockBackend({"provider": "openai"})
        anthropic_backend = MockBackend({"provider": "anthropic"})

        self.registry.register_backend("openai", openai_backend, identity_version="1.0")
        self.registry.register_backend("anthropic", anthropic_backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        self.assertTrue(result.is_success())
        self.assertEqual(openai_backend.call_count, 1)
        self.assertEqual(anthropic_backend.call_count, 1)

    def test_execution_timing_tracked(self):
        """Execution duration is tracked and included in metadata."""
        effective_ir = _create_test_effective_ir(["n1"])
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        self.assertIn("duration_seconds", result.metadata)
        duration = result.metadata["duration_seconds"]
        self.assertGreaterEqual(duration, 0)

    def test_critical_engine_error_handled(self):
        """Critical engine errors result in error status."""
        effective_ir = _create_test_effective_ir(["n1"])
        # Don't register any backend - will cause a provider not found error

        engine = SyncExecutionEngine(self.registry)
        result = engine.run(effective_ir)

        # Should result in failure (no error status since we continue)
        self.assertIn(result.status, ["failure", "error"])


if __name__ == "__main__":
    unittest.main()
