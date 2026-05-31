"""Tests for structured execution logging (Task 6.11)."""

import unittest
from datetime import datetime

from chorais.execution.mock_engine import (
    MockProviderBackend as MockBackend,
    MockProviderRegistry as MockRegistry,
)
from chorais.execution.sync_engine import SyncExecutionEngine
from chorais.execution.types import Event, ExecutionContext, ExecutionLogEntry
from chord.ir.types import EffectiveAssemblyIR, HookIR, NodeIR, NormalizedGraph, SignalIR, StringIR


def _make_node(
    node_id: str,
    memory: dict | None = None,
    hooks: dict | None = None,
    signals: dict | None = None,
) -> NodeIR:
    return NodeIR(
        id=node_id,
        using="persona@v1",
        args={},
        routing={},
        providers={"openai": StringIR(value="openai")},
        models={"gpt-4": StringIR(value="gpt-4")},
        execution={},
        memory=memory or {},
        generic_blocks={},
        hooks=hooks or {},
        signals=signals or {},
    )


def _make_ir(nodes: dict[str, NodeIR]) -> EffectiveAssemblyIR:
    graph = NormalizedGraph(
        nodes=list(nodes.keys()),
        edges=[],
        event_routes=[],
        error_routes=[],
        adjacency={node_id: [] for node_id in nodes},
        reverse_adjacency={node_id: [] for node_id in nodes},
    )
    return EffectiveAssemblyIR(
        name="logging_test",
        version="1.0.0",
        description="Logging test",
        metadata={"owner": StringIR(value="tests")},
        inputs={},
        outputs={},
        uses={},
        nodes=nodes,
        graph=graph,
        memory={},
        hooks={"on_start": HookIR(name="on_start", body={})},
        signals={"on_start": SignalIR(name="on_start", description="assembly start")},
        overrides_applied=True,
    )


class TestExecutionLogging(unittest.TestCase):
    def test_log_entry_to_dict_includes_structure(self):
        entry = ExecutionLogEntry(
            level="INFO",
            timestamp=datetime.now(),
            message="hello",
            source="tester",
            category="execution",
            action="start",
            metadata={"x": 1},
        )

        result = entry.to_dict()

        self.assertEqual(result["category"], "execution")
        self.assertEqual(result["action"], "start")
        self.assertEqual(result["metadata"], {"x": 1})
        self.assertIn("timestamp", result)

    def test_structured_logs_include_derived_event_entries(self):
        node = _make_node("n1")
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        result = engine.run(_make_ir({"n1": node}))

        event_logs = [log for log in result.logs if log.category == "event"]
        self.assertGreater(len(event_logs), 0)
        self.assertTrue(any(log.action == "execution_started" or log.action == "execution_completed" for log in event_logs))

    def test_execution_result_exposes_structured_logs(self):
        node = _make_node("n1")
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        result = engine.run(_make_ir({"n1": node}))

        self.assertGreater(len(result.logs), 0)
        self.assertTrue(all(hasattr(log, "category") for log in result.logs))
        self.assertTrue(any(log.category == "execution" for log in result.logs))

    def test_structured_logs_capture_node_start_and_end(self):
        node = _make_node("n1")
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        result = engine.run(_make_ir({"n1": node}))

        node_logs = [log for log in result.logs if log.category == "node"]
        actions = [log.action for log in node_logs]
        self.assertIn("start", actions)
        self.assertIn("complete", actions)

    def test_structured_logs_capture_errors(self):
        node = _make_node("n1")
        engine = SyncExecutionEngine(MockRegistry(MockBackend(should_fail=True)))
        result = engine.run(_make_ir({"n1": node}))

        error_logs = [log for log in result.logs if log.category == "error"]
        self.assertGreater(len(error_logs), 0)
        self.assertTrue(any(log.action in {"node_failed", "unrouted"} for log in error_logs))

    def test_structured_logs_capture_memory_updates(self):
        node = _make_node("n1", memory={"state": StringIR(value="write")})
        engine = SyncExecutionEngine(MockRegistry(MockBackend(response={"answer": 42})))
        result = engine.run(_make_ir({"n1": node}))

        memory_logs = [log for log in result.logs if log.category == "memory"]
        self.assertEqual(len(memory_logs), 1)
        self.assertEqual(memory_logs[0].action, "write")
        self.assertEqual(memory_logs[0].metadata["slot"], "state")

    def test_structured_logs_capture_signals(self):
        node = _make_node(
            "n1",
            signals={"ready": SignalIR(name="ready", description="node ready")},
        )
        engine = SyncExecutionEngine(MockRegistry(MockBackend(response={"signals": ["ready"]})))
        result = engine.run(_make_ir({"n1": node}))

        signal_logs = [log for log in result.logs if log.category == "signal"]
        self.assertGreater(len(signal_logs), 0)
        self.assertTrue(any(log.metadata.get("signal") == "ready" for log in signal_logs))

    def test_structured_logs_capture_metadata(self):
        node = _make_node("n1")
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        result = engine.run(_make_ir({"n1": node}))

        execution_start = next(
            log for log in result.logs
            if log.category == "execution" and log.action == "start"
        )
        self.assertEqual(execution_start.metadata["assembly"], "logging_test")
        self.assertEqual(execution_start.metadata["version"], "1.0.0")


if __name__ == "__main__":
    unittest.main()