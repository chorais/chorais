"""Tests for trace context (execution_id, trace_id) in execution logging."""

import unittest
from typing import Any

from chorais.execution.mock_engine import (
    MockProviderBackend as MockBackend,
    MockProviderRegistry as MockRegistry,
)
from chorais.execution.sync_engine import SyncExecutionEngine
from chorais.execution.types import ExecutionContext
from chord.ir.types import AssemblyEffectiveIR, NodeIR, NormalizedGraph, StringIR


def _make_node(node_id: str) -> NodeIR:
    return NodeIR(
        id=node_id,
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


def _make_ir(nodes: dict[str, NodeIR]) -> AssemblyEffectiveIR:
    graph = NormalizedGraph(
        nodes=list(nodes.keys()),
        edges=[],
        event_routes=[],
        error_routes=[],
        adjacency={node_id: [] for node_id in nodes},
        reverse_adjacency={node_id: [] for node_id in nodes},
    )
    return AssemblyEffectiveIR(
        name="trace_test",
        version="1.0.0",
        description="Trace context test",
        metadata={"owner": StringIR(value="tests")},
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


class TestTraceContext(unittest.TestCase):
    """Test suite for trace context functionality."""

    def test_execution_context_auto_generates_execution_id(self):
        """Test that ExecutionContext auto-generates a unique execution_id."""
        ctx1 = ExecutionContext()
        ctx2 = ExecutionContext()

        # Both should have execution IDs (non-empty strings)
        self.assertIsInstance(ctx1.execution_id, str)
        self.assertIsInstance(ctx2.execution_id, str)
        self.assertTrue(len(ctx1.execution_id) > 0)
        self.assertTrue(len(ctx2.execution_id) > 0)

        # IDs should be unique
        self.assertNotEqual(ctx1.execution_id, ctx2.execution_id)

    def test_execution_context_auto_generates_trace_id(self):
        """Test that ExecutionContext auto-generates a unique trace_id."""
        ctx1 = ExecutionContext()
        ctx2 = ExecutionContext()

        # Both should have trace IDs (non-empty strings)
        self.assertIsInstance(ctx1.trace_id, str)
        self.assertIsInstance(ctx2.trace_id, str)
        self.assertTrue(len(ctx1.trace_id) > 0)
        self.assertTrue(len(ctx2.trace_id) > 0)

        # IDs should be unique by default
        self.assertNotEqual(ctx1.trace_id, ctx2.trace_id)

    def test_trace_context_injected_into_logs(self):
        """Test that execution_id and trace_id are automatically injected into logs."""
        ctx = ExecutionContext()
        
        # Log something
        ctx.log(
            level="INFO",
            message="Test log message",
            source="test_source",
            category="test",
            action="test_action",
        )

        # Retrieve the log entry
        self.assertEqual(len(ctx.logs), 1)
        log_entry = ctx.logs[0]

        # Check that execution_id and trace_id are in metadata
        self.assertIn("execution_id", log_entry.metadata)
        self.assertIn("trace_id", log_entry.metadata)

        # Check that values match context
        self.assertEqual(log_entry.metadata["execution_id"], ctx.execution_id)
        self.assertEqual(log_entry.metadata["trace_id"], ctx.trace_id)

    def test_trace_context_in_structured_logs(self):
        """Test that trace context appears in structured log dicts."""
        ctx = ExecutionContext()
        original_execution_id = ctx.execution_id
        original_trace_id = ctx.trace_id

        ctx.log(
            level="INFO",
            message="Structured log test",
            source="test_source",
            category="test",
            action="test_action",
            metadata={"custom_field": "custom_value"},
        )

        log_entry = ctx.logs[0]
        structured_dict = log_entry.to_dict()

        # Trace context should be preserved in structured dict
        self.assertEqual(
            structured_dict["metadata"]["execution_id"], original_execution_id
        )
        self.assertEqual(structured_dict["metadata"]["trace_id"], original_trace_id)
        self.assertEqual(structured_dict["metadata"]["custom_field"], "custom_value")

    def test_engine_passes_trace_id_to_context(self):
        """Test that run() accepts and sets trace_id in context."""
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        ir = _make_ir({"node_a": _make_node("node_a")})

        custom_trace_id = "custom-trace-id-12345"
        result = engine.run(ir, trace_id=custom_trace_id)

        # trace_id should match the provided value in metadata
        self.assertEqual(result.metadata["trace_id"], custom_trace_id)

    def test_engine_generates_trace_id_if_not_provided(self):
        """Test that run() generates a trace_id if not provided."""
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        ir = _make_ir({"node_a": _make_node("node_a")})

        result = engine.run(ir)

        # Should have an auto-generated trace_id
        self.assertIn("trace_id", result.metadata)
        self.assertIsInstance(result.metadata["trace_id"], str)
        self.assertTrue(len(result.metadata["trace_id"]) > 0)

    def test_engine_includes_execution_id_in_result_metadata(self):
        """Test that ExecutionResult includes execution_id in metadata."""
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        ir = _make_ir({"node_a": _make_node("node_a")})

        result = engine.run(ir)

        # execution_id should be in metadata
        self.assertIn("execution_id", result.metadata)
        self.assertIsInstance(result.metadata["execution_id"], str)
        self.assertTrue(len(result.metadata["execution_id"]) > 0)

    def test_trace_context_consistent_across_all_logs(self):
        """Test that execution_id and trace_id are consistent across all logs in an execution."""
        engine = SyncExecutionEngine(MockRegistry(MockBackend({"output": "test"})))
        ir = _make_ir({"node_a": _make_node("node_a"), "node_b": _make_node("node_b")})

        custom_trace_id = "consistent-trace-id"
        result = engine.run(ir, trace_id=custom_trace_id)

        execution_id = result.metadata["execution_id"]
        trace_id = result.metadata["trace_id"]

        # All structured logs should have the same execution_id and trace_id
        for log_entry in result.logs:
            self.assertEqual(log_entry.metadata.get("execution_id"), execution_id)
            self.assertEqual(log_entry.metadata.get("trace_id"), trace_id)

    def test_trace_context_preserved_in_error_case(self):
        """Test that trace context is preserved even when execution fails."""
        engine = SyncExecutionEngine(MockRegistry(MockBackend(should_fail=True)))
        ir = _make_ir({"node_a": _make_node("node_a")})

        custom_trace_id = "error-trace-id"
        result = engine.run(ir, trace_id=custom_trace_id)

        # Even in error case, metadata should have execution_id and trace_id
        self.assertIn("execution_id", result.metadata)
        self.assertIn("trace_id", result.metadata)
        self.assertEqual(result.metadata["trace_id"], custom_trace_id)

        # Structured logs should still have context
        for log_entry in result.logs:
            self.assertEqual(log_entry.metadata.get("trace_id"), custom_trace_id)

    def test_multiple_executions_have_unique_ids(self):
        """Test that multiple sequential executions have unique execution_ids."""
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        ir = _make_ir({"node_a": _make_node("node_a")})

        result1 = engine.run(ir)
        result2 = engine.run(ir)
        result3 = engine.run(ir)

        exec_ids = [
            result1.metadata["execution_id"],
            result2.metadata["execution_id"],
            result3.metadata["execution_id"],
        ]

        # All execution_ids should be unique
        self.assertEqual(len(set(exec_ids)), 3)

    def test_different_executions_can_share_trace_id(self):
        """Test that different executions can be correlated with same trace_id."""
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        ir = _make_ir({"node_a": _make_node("node_a")})

        shared_trace_id = "shared-trace-correlation-id"
        result1 = engine.run(ir, trace_id=shared_trace_id)
        result2 = engine.run(ir, trace_id=shared_trace_id)

        # Both should have the same trace_id (for correlation)
        self.assertEqual(result1.metadata["trace_id"], shared_trace_id)
        self.assertEqual(result2.metadata["trace_id"], shared_trace_id)

        # But different execution_ids
        self.assertNotEqual(
            result1.metadata["execution_id"],
            result2.metadata["execution_id"],
        )


if __name__ == "__main__":
    unittest.main()
