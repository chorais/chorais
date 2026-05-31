"""Tests for signal handling semantics (Task 6.10)."""

import unittest
from typing import Any

from chorais.execution.mock_engine import (
    MockProviderBackend as MockBackend,
    MockProviderRegistry as MockRegistry,
)
from chorais.execution.signal_manager import SignalManager
from chorais.execution.sync_engine import SyncExecutionEngine
from chorais.execution.types import ExecutionContext
from chord.ir.types import EffectiveAssemblyIR, NodeIR, NormalizedGraph, SignalIR, StringIR


class MockEventRoute:
    def __init__(self, source: str, target: str, event: str = "any"):
        self.source = source
        self.target = target
        self.event = event


def _node(
    node_id: str,
    signals: dict[str, SignalIR] | None = None,
) -> NodeIR:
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
        signals=signals or {},
    )


def _make_ir(
    node_ids: list[str],
    node_signals: dict[str, dict[str, SignalIR]] | None = None,
    assembly_signals: dict[str, SignalIR] | None = None,
    event_routes: list[Any] | None = None,
    name: str = "assembly_under_test",
) -> EffectiveAssemblyIR:
    node_signals = node_signals or {}
    nodes = {
        node_id: _node(node_id, node_signals.get(node_id, {})) for node_id in node_ids
    }
    graph = NormalizedGraph(
        nodes=node_ids,
        edges=[],
        event_routes=event_routes or [],
        error_routes=[],
        adjacency={node_id: [] for node_id in node_ids},
        reverse_adjacency={node_id: [] for node_id in node_ids},
    )
    return EffectiveAssemblyIR(
        name=name,
        version="1.0.0",
        description="Test assembly",
        metadata={},
        inputs={},
        outputs={},
        uses={},
        nodes=nodes,
        graph=graph,
        memory={},
        hooks={},
        signals=assembly_signals or {},
        overrides_applied=True,
    )


class TestSignalManager(unittest.TestCase):
    def setUp(self):
        self.manager = SignalManager()
        self.context = ExecutionContext()

    def test_initial_counters(self):
        self.assertEqual(self.manager.signals_emitted, 0)
        self.assertEqual(self.manager.builtin_signals_emitted, 0)
        self.assertEqual(self.manager.custom_signals_emitted, 0)

    def test_emit_node_builtin_signal_records_state_and_event(self):
        node = _node(
            "n1",
            {"on_start": SignalIR(name="on_start", description="node start")},
        )

        emitted = self.manager.emit_node_signal(node, "on_start", self.context, {"x": 1})

        self.assertTrue(emitted)
        self.assertIn("node:n1:on_start", self.context.signals)
        self.assertEqual(self.context.events[-1].type, "on_start")
        self.assertEqual(self.context.events[-1].node, "n1")
        self.assertEqual(self.manager.builtin_signals_emitted, 1)

    def test_emit_node_signal_skips_undeclared_signal(self):
        node = _node("n1", {})

        emitted = self.manager.emit_node_signal(node, "on_start", self.context)

        self.assertFalse(emitted)
        self.assertEqual(self.context.events, [])

    def test_emit_assembly_signal_records_state_and_event(self):
        ir = _make_ir(
            ["n1"],
            assembly_signals={
                "on_complete": SignalIR(name="on_complete", description="assembly done")
            },
        )

        emitted = self.manager.emit_assembly_signal(ir, "on_complete", self.context)

        self.assertTrue(emitted)
        self.assertIn("assembly:assembly_under_test:on_complete", self.context.signals)
        self.assertEqual(self.context.events[-1].node, "assembly_under_test")

    def test_emit_custom_node_signals_from_string(self):
        node = _node("n1", {"ready": SignalIR(name="ready", description="ready")})

        emitted = self.manager.emit_custom_node_signals(
            node,
            {"result": "ok", "signals": "ready"},
            self.context,
        )

        self.assertEqual(emitted, ["ready"])
        self.assertEqual(self.context.events[-1].type, "ready")
        self.assertEqual(self.manager.custom_signals_emitted, 1)

    def test_emit_custom_node_signals_from_mapping_payload(self):
        node = _node("n1", {"ready": SignalIR(name="ready", description="ready")})

        emitted = self.manager.emit_custom_node_signals(
            node,
            {"signals": {"ready": {"phase": "warm"}}},
            self.context,
        )

        self.assertEqual(emitted, ["ready"])
        self.assertEqual(self.context.events[-1].data["phase"], "warm")

    def test_emit_custom_node_signals_ignores_undeclared_signal(self):
        node = _node("n1", {})

        emitted = self.manager.emit_custom_node_signals(
            node,
            {"signals": ["ready"]},
            self.context,
        )

        self.assertEqual(emitted, [])
        self.assertEqual(len(self.context.events), 0)
        warning_logs = [log for log in self.context.logs if log.level == "WARNING"]
        self.assertEqual(len(warning_logs), 1)

    def test_get_signals_for_node_filters_signal_events(self):
        node = _node("n1", {"ready": SignalIR(name="ready", description="ready")})
        self.manager.emit_custom_node_signals(node, {"signals": ["ready"]}, self.context)

        result = self.manager.get_signals_for_node(self.context, "n1")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].type, "ready")

    def test_get_signals_for_assembly_filters_assembly_scope(self):
        ir = _make_ir(
            ["n1"],
            assembly_signals={"on_start": SignalIR(name="on_start", description="start")},
        )
        self.manager.emit_assembly_signal(ir, "on_start", self.context)

        result = self.manager.get_signals_for_assembly(self.context, ir.name)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].type, "on_start")


class TestSignalIntegration(unittest.TestCase):
    def test_node_level_builtin_signals_emit_during_successful_run(self):
        backend = MockBackend(response={"result": "ok"})
        engine = SyncExecutionEngine(MockRegistry(backend))
        ir = _make_ir(
            ["n1"],
            node_signals={
                "n1": {
                    "on_start": SignalIR(name="on_start", description="start"),
                    "on_complete": SignalIR(name="on_complete", description="done"),
                }
            },
        )

        result = engine.run(ir)

        # Assembly signals appear as events with types on_start, on_complete, on_error
        event_logs = [log for log in result.logs if log.category == "event"]
        event_types = [log.action for log in event_logs]
        self.assertIn("on_start", event_types)
        self.assertIn("on_complete", event_types)

    def test_node_on_error_signal_emits_on_failure(self):
        backend = MockBackend(should_fail=True)
        engine = SyncExecutionEngine(MockRegistry(backend))
        ir = _make_ir(
            ["n1"],
            node_signals={
                "n1": {"on_error": SignalIR(name="on_error", description="failed")}
            },
        )

        result = engine.run(ir)

        self.assertEqual(result.status, "failure")
        event_types = [log.action for log in result.logs if log.category == "event"]
        self.assertIn("on_error", event_types)

    def test_assembly_builtin_signals_emit_during_run(self):
        backend = MockBackend(response={"result": "ok"})
        engine = SyncExecutionEngine(MockRegistry(backend))
        ir = _make_ir(
            ["n1"],
            assembly_signals={
                "on_start": SignalIR(name="on_start", description="assembly start"),
                "on_complete": SignalIR(name="on_complete", description="assembly done"),
            },
        )

        result = engine.run(ir)

        # On_start/on_complete signals appear as events with scope annotation
        assembly_events = [
            log
            for log in result.logs
            if log.category == "event"
            and log.metadata.get("event_data", {}).get("scope") == "assembly"
        ]
        event_types = [event.action for event in assembly_events]
        self.assertIn("on_start", event_types)
        self.assertIn("on_complete", event_types)

    def test_assembly_on_error_signal_emits_once_on_failure(self):
        backend = MockBackend(should_fail=True)
        engine = SyncExecutionEngine(MockRegistry(backend))
        ir = _make_ir(
            ["n1", "n2"],
            assembly_signals={
                "on_error": SignalIR(name="on_error", description="assembly error")
            },
        )

        result = engine.run(ir)

        assembly_error_events = [
            log
            for log in result.logs
            if log.category == "event"
            and log.action == "on_error"
            and log.metadata.get("event_data", {}).get("scope") == "assembly"
        ]
        self.assertEqual(result.status, "failure")
        self.assertEqual(len(assembly_error_events), 1)

    def test_custom_node_signal_from_backend_output_emits_event(self):
        backend = MockBackend(response={"result": "ok", "signals": ["ready"]})
        engine = SyncExecutionEngine(MockRegistry(backend))
        ir = _make_ir(
            ["n1"],
            node_signals={
                "n1": {"ready": SignalIR(name="ready", description="node is ready")}
            },
        )

        result = engine.run(ir)

        ready_logs = [log for log in result.logs if log.category == "event" and log.action == "ready"]
        self.assertEqual(len(ready_logs), 1)
        self.assertEqual(ready_logs[0].metadata.get("node"), "n1")

    def test_custom_signal_routes_through_event_router(self):
        backend = MockBackend(response={"result": "ok", "signals": ["ready"]})
        engine = SyncExecutionEngine(MockRegistry(backend))
        ir = _make_ir(
            ["n1", "n2"],
            node_signals={
                "n1": {"ready": SignalIR(name="ready", description="node is ready")}
            },
            event_routes=[MockEventRoute(source="n1", target="n2", event="ready")],
        )

        result = engine.run(ir)

        # Custom signals trigger events that route through the event router
        routed_events = [
            log for log in result.logs if log.category == "event" and log.action == "event_route_triggered"
        ]
        self.assertEqual(result.status, "success")
        self.assertEqual(len(routed_events), 1)
        self.assertEqual(routed_events[0].metadata.get("event_data", {}).get("event_type"), "ready")


if __name__ == "__main__":
    unittest.main()