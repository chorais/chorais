"""Tests for hook execution semantics and hook-driven events."""

import unittest
from typing import Any

from chorais.execution.hook_manager import HookManager
from chorais.execution.mock_engine import (
    MockProviderBackend as MockBackend,
    MockProviderRegistry as MockRegistry,
)
from chorais.execution.sync_engine import SyncExecutionEngine
from chorais.execution.types import ExecutionContext
from chord.ir.types import EffectiveAssemblyIR, HookIR, MapIR, NodeIR, NormalizedGraph, SignalIR, StringIR


class MockEventRoute:
    def __init__(self, source: str = "any", target: str = "n2", event: str = "any"):
        self.source = source
        self.target = target
        self.event = event


def _node(
    node_id: str,
    hooks: dict[str, HookIR] | None = None,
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
        hooks=hooks or {},
        signals=signals or {},
    )


def _make_ir(
    node_ids: list[str],
    node_hooks: dict[str, dict[str, HookIR]] | None = None,
    node_signals: dict[str, dict[str, SignalIR]] | None = None,
    assembly_hooks: dict[str, HookIR] | None = None,
    assembly_signals: dict[str, SignalIR] | None = None,
    event_routes: list[Any] | None = None,
    name: str = "assembly_under_test",
) -> EffectiveAssemblyIR:
    node_hooks = node_hooks or {}
    node_signals = node_signals or {}
    nodes = {
        node_id: _node(node_id, node_hooks.get(node_id, {}), node_signals.get(node_id, {}))
        for node_id in node_ids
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
        hooks=assembly_hooks or {},
        signals=assembly_signals or {},
        overrides_applied=True,
    )


class TestHookManager(unittest.TestCase):
    def setUp(self):
        self.manager = HookManager()
        self.context = ExecutionContext()

    def test_execute_node_hook_records_hook_event(self):
        node = _node("n1", hooks={"on_start": HookIR(name="on_start", body={"command": StringIR("init")})})

        executed = self.manager.execute_node_hook(node, "on_start", self.context, {"phase": "start"})

        self.assertTrue(executed)
        self.assertEqual(self.manager.hooks_executed, 1)
        self.assertEqual(self.context.events[-1].type, "hook_executed")
        self.assertEqual(self.context.events[-1].data["hook"], "on_start")

    def test_execute_assembly_hook_records_assembly_scope(self):
        ir = _make_ir(["n1"], assembly_hooks={"on_start": HookIR(name="on_start", body={})})

        executed = self.manager.execute_assembly_hook(ir, "on_start", self.context)

        self.assertTrue(executed)
        self.assertEqual(self.context.events[-1].data["scope"], "assembly")

    def test_execute_hook_emits_declared_event_action(self):
        node = _node(
            "n1",
            hooks={
                "on_complete": HookIR(
                    name="on_complete",
                    body={"emit ready": MapIR(entries={"phase": StringIR("warm")})},
                )
            },
        )

        self.manager.execute_node_hook(node, "on_complete", self.context)

        event_types = [event.type for event in self.context.events]
        self.assertIn("hook_executed", event_types)
        self.assertIn("ready", event_types)
        ready_event = next(event for event in self.context.events if event.type == "ready")
        self.assertEqual(ready_event.data["phase"], "warm")

    def test_missing_hook_returns_false(self):
        node = _node("n1")
        self.assertFalse(self.manager.execute_node_hook(node, "missing", self.context))


class TestHookIntegration(unittest.TestCase):
    def test_node_lifecycle_hook_executes_during_successful_run(self):
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        ir = _make_ir(
            ["n1"],
            node_hooks={
                "n1": {
                    "on_start": HookIR(name="on_start", body={"command": StringIR("init")}),
                    "on_complete": HookIR(name="on_complete", body={"command": StringIR("finish")}),
                }
            },
        )

        result = engine.run(ir)

        hook_events = [log for log in result.logs if log.category == "event" and log.action == "hook_executed"]
        hook_names = [log.metadata.get("event_data", {}).get("hook") for log in hook_events]
        self.assertEqual(result.status, "success")
        self.assertIn("on_start", hook_names)
        self.assertIn("on_complete", hook_names)

    def test_node_on_error_hook_executes_on_failure(self):
        engine = SyncExecutionEngine(MockRegistry(MockBackend(should_fail=True)))
        ir = _make_ir(
            ["n1"],
            node_hooks={
                "n1": {"on_error": HookIR(name="on_error", body={"command": StringIR("notify")})}
            },
        )

        result = engine.run(ir)

        hook_events = [
            log for log in result.logs
            if log.category == "event"
            and log.action == "hook_executed"
            and log.metadata.get("event_data", {}).get("hook") == "on_error"
        ]
        self.assertEqual(result.status, "failure")
        self.assertEqual(len(hook_events), 1)

    def test_hook_emitted_event_routes_through_event_router(self):
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        ir = _make_ir(
            ["n1", "n2"],
            node_hooks={
                "n1": {
                    "on_complete": HookIR(
                        name="on_complete",
                        body={"emit ready": MapIR(entries={"phase": StringIR("warm")})},
                    )
                }
            },
            event_routes=[MockEventRoute(source="n1", target="n2", event="ready")],
        )

        result = engine.run(ir)

        route_events = [log for log in result.logs if log.category == "event" and log.action == "event_route_triggered"]
        self.assertEqual(result.status, "success")
        self.assertEqual(len(route_events), 1)
        self.assertEqual(route_events[0].metadata.get("event_data", {}).get("event_type"), "ready")

    def test_assembly_hook_executes(self):
        engine = SyncExecutionEngine(MockRegistry(MockBackend()))
        ir = _make_ir(
            ["n1"],
            assembly_hooks={"on_start": HookIR(name="on_start", body={"command": StringIR("boot")})},
        )

        result = engine.run(ir)

        assembly_hook_events = [
            log for log in result.logs
            if log.category == "event"
            and log.action == "hook_executed"
            and log.metadata.get("event_data", {}).get("scope") == "assembly"
        ]
        self.assertEqual(len(assembly_hook_events), 1)


if __name__ == "__main__":
    unittest.main()