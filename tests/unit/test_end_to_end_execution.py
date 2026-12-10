"""End-to-end execution tests for Ticket 6.16.

Covers full execution flow using MockProviderRegistry/MockProviderBackend:
- node execution
- event routing
- error routing
- memory semantics
- signals
- metadata propagation
- final output contract
"""

from __future__ import annotations

import unittest
from typing import Any

from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chorais.execution.sync_engine import SyncExecutionEngine
from chord.ir.types import (
    AssemblyEffectiveIR,
    ErrorRouteIR,
    EventRouteIR,
    InterpolatedStringIR,
    InterpolationIR,
    MapIR,
    NodeIR,
    NumberIR,
    NormalizedGraph,
    FilterCallIR,
    ReferenceIR,
    SignalIR,
    StringIR,
)


def _node(
    node_id: str,
    *,
    provider: str = "openai",
    model: str = "gpt-4",
    memory: dict[str, Any] | None = None,
    signals: dict[str, SignalIR] | None = None,
) -> NodeIR:
    return NodeIR(
        id=node_id,
        using="persona@v1",
        args={"input": StringIR(value=f"in_{node_id}")},
        routing={},
        providers={provider: StringIR(value=provider)},
        models={model: StringIR(value=model)},
        execution={},
        memory=memory or {},
        generic_blocks={},
        hooks={},
        signals=signals or {},
    )


def _ir(
    nodes: dict[str, NodeIR],
    graph_nodes: list[str],
    *,
    event_routes: list[EventRouteIR] | None = None,
    error_routes: list[ErrorRouteIR] | None = None,
    assembly_signals: dict[str, SignalIR] | None = None,
) -> AssemblyEffectiveIR:
    graph = NormalizedGraph(
        nodes=graph_nodes,
        edges=[],
        event_routes=event_routes or [],
        error_routes=error_routes or [],
        adjacency={node_id: [] for node_id in graph_nodes},
        reverse_adjacency={node_id: [] for node_id in graph_nodes},
    )
    return AssemblyEffectiveIR(
        name="e2e_execution",
        version="1.0.0",
        description="End-to-end execution test",
        metadata={"owner": StringIR(value="tests")},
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


class TestEndToEndExecution(unittest.TestCase):
    def test_node_execution_and_final_output_contract(self):
        registry = MockProviderRegistry()
        registry.register_backend(
            "openai",
            MockProviderBackend(response={"answer": 42}),
         identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "n1": _node("n1"),
            "n2": _node("n2"),
        }
        result = engine.run(_ir(nodes, ["n1", "n2"]))

        # node execution
        self.assertEqual(result.status, "success")
        self.assertIn("n1_output", result.outputs)
        self.assertIn("n2_output", result.outputs)

        # final output contract
        self.assertIsInstance(result.outputs, dict)
        self.assertIsInstance(result.memory, dict)
        self.assertIsInstance(result.logs, list)
        self.assertIsInstance(result.metadata, dict)
        self.assertIsInstance(result.signals, dict)
        self.assertIn("status", result.metadata)
        self.assertIn("execution_id", result.metadata)
        self.assertIn("trace_id", result.metadata)

    def test_event_routing_triggers_target_node_execution(self):
        registry = MockProviderRegistry()
        registry.register_backend("openai", MockProviderBackend(response={"result": "ok"}), identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            # target is intentionally excluded from graph_nodes so event routing must schedule it
            "target": _node("target"),
        }
        result = engine.run(
            _ir(
                nodes,
                ["source"],
                event_routes=[
                    EventRouteIR(event="node_completed", source="source", target="target")
                ],
            )
        )

        self.assertEqual(result.status, "success")
        self.assertIn("source_output", result.outputs)
        self.assertIn("target_output", result.outputs)

        routed = [
            log
            for log in result.logs
            if log.category == "event"
            and log.action == "event_route_triggered"
            and log.metadata.get("event_data", {}).get("target") == "target"
        ]
        self.assertEqual(len(routed), 1)

    def test_error_routing_executes_fallback_node(self):
        registry = MockProviderRegistry()
        registry.register_backend("bad", MockProviderBackend(should_fail=True, fail_message="boom"), identity_version="1.0")
        registry.register_backend("openai", MockProviderBackend(response={"recovered": True}), identity_version="1.0")
        engine = SyncExecutionEngine(registry, fail_fast=True)

        nodes = {
            "failer": _node("failer", provider="bad"),
            "fallback": _node("fallback", provider="openai"),
        }
        result = engine.run(
            _ir(
                nodes,
                ["failer"],
                error_routes=[ErrorRouteIR(source="failer", target="fallback")],
            )
        )

        self.assertEqual(result.status, "failure")
        self.assertIn("fallback_output", result.outputs)

        routed_errors = [
            log
            for log in result.logs
            if log.category == "event"
            and log.action == "error_route_taken"
            and log.metadata.get("event_data", {}).get("target") == "fallback"
        ]
        self.assertEqual(len(routed_errors), 1)

    def test_memory_semantics_read_write_update_clear(self):
        registry = MockProviderRegistry()
        registry.register_backend(
            "openai",
            MockProviderBackend(side_effect=lambda model, args, context: {"model": model}),
         identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "writer": _node("writer", model="m_write", memory={"state": StringIR(value="write")}),
            "reader": _node("reader", model="m_read", memory={"state": StringIR(value="read")}),
            "updater": _node("updater", model="m_update", memory={"state": StringIR(value="update")}),
            "clearer": _node("clearer", model="m_clear", memory={"state": StringIR(value="clear")}),
        }
        result = engine.run(_ir(nodes, ["writer", "reader", "updater", "clearer"]))

        self.assertEqual(result.status, "success")
        self.assertNotIn("state", result.memory)

        memory_actions = [log.action for log in result.logs if log.category == "memory"]
        self.assertIn("write", memory_actions)
        self.assertIn("read", memory_actions)
        self.assertIn("update", memory_actions)
        self.assertIn("clear", memory_actions)

    def test_signals_and_metadata_propagation(self):
        registry = MockProviderRegistry()
        registry.register_backend(
            "openai",
            MockProviderBackend(response={"result": "ok", "signals": ["ready"]}),
         identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "n1": _node(
                "n1",
                signals={
                    "on_start": SignalIR(name="on_start", description="node start"),
                    "on_complete": SignalIR(name="on_complete", description="node complete"),
                    "ready": SignalIR(name="ready", description="node ready"),
                },
            )
        }
        result = engine.run(
            _ir(
                nodes,
                ["n1"],
                assembly_signals={
                    "on_start": SignalIR(name="on_start", description="assembly start"),
                    "on_complete": SignalIR(name="on_complete", description="assembly complete"),
                },
            ),
            trace_id="trace-e2e-001",
        )

        self.assertEqual(result.status, "success")
        self.assertEqual(result.metadata.get("trace_id"), "trace-e2e-001")
        self.assertIn("execution_id", result.metadata)

        # Signals are surfaced as final signal state.
        self.assertIn("assembly:e2e_execution:on_start", result.signals)
        self.assertIn("assembly:e2e_execution:on_complete", result.signals)
        self.assertIn("node:n1:on_start", result.signals)
        self.assertIn("node:n1:on_complete", result.signals)
        self.assertIn("node:n1:ready", result.signals)

        # Metadata propagation: execution_id/trace_id are present on all structured logs.
        execution_id = result.metadata["execution_id"]
        for log in result.logs:
            self.assertEqual(log.metadata.get("execution_id"), execution_id)
            self.assertEqual(log.metadata.get("trace_id"), "trace-e2e-001")

    def test_interpolation_pipe_value_reaches_backend_payload(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["source"].args = {"input": StringIR(value="hello")}
        nodes["target"].args = {
            "input": InterpolatedStringIR(
                parts=[
                    InterpolationIR(
                        reference=ReferenceIR(path=["source", "echo"]),
                        pipes=[FilterCallIR(name="upper", args=[])],
                    )
                ]
            )
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        self.assertEqual(result.status, "success")
        self.assertEqual(backend.calls[0]["args"]["arg_input"], "hello")
        self.assertEqual(backend.calls[1]["args"]["arg_input"], "HELLO")

    def _interpolation_target(self, pipes, *, source="source", tail=("echo",)):
        return InterpolatedStringIR(
            parts=[
                InterpolationIR(
                    reference=ReferenceIR(path=[source, *tail]),
                    pipes=pipes,
                )
            ]
        )

    @staticmethod
    def _failed_node_ids(result) -> set[str]:
        return {
            log.metadata["node_id"]
            for log in result.logs
            if log.category == "error" and log.action == "node_failed"
        }

    def test_missing_value_fails_loudly_without_default(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["target"].args = {
            "input": self._interpolation_target([], tail=("missing",))
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        self.assertEqual(result.status, "failure")
        self.assertIn("target", self._failed_node_ids(result))

    def test_default_filter_substitutes_on_missing_value(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["target"].args = {
            "input": self._interpolation_target(
                [FilterCallIR(name="default", args=[StringIR(value="fallback")])],
                tail=("missing",),
            )
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        self.assertEqual(result.status, "success")
        self.assertEqual(backend.calls[1]["args"]["arg_input"], "fallback")

    def test_default_filter_ignores_present_value(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["source"].args = {"input": StringIR(value="hello")}
        nodes["target"].args = {
            "input": self._interpolation_target(
                [FilterCallIR(name="default", args=[StringIR(value="fallback")])]
            )
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        self.assertEqual(result.status, "success")
        self.assertEqual(backend.calls[1]["args"]["arg_input"], "hello")

    def test_default_filter_value_flows_through_remaining_filters(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["target"].args = {
            "input": self._interpolation_target(
                [
                    FilterCallIR(name="default", args=[StringIR(value="n/a")]),
                    FilterCallIR(name="upper", args=[]),
                ],
                tail=("missing",),
            )
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        self.assertEqual(result.status, "success")
        self.assertEqual(backend.calls[1]["args"]["arg_input"], "N/A")

    def test_exists_filter_answers_present_value(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["target"].args = {
            "input": self._interpolation_target([FilterCallIR(name="exists", args=[])])
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        self.assertEqual(result.status, "success")
        self.assertEqual(backend.calls[1]["args"]["arg_input"], "true")

    def test_exists_filter_answers_missing_value(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["target"].args = {
            "input": self._interpolation_target(
                [FilterCallIR(name="exists", args=[])], tail=("missing",)
            )
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        self.assertEqual(result.status, "success")
        self.assertEqual(backend.calls[1]["args"]["arg_input"], "false")

    def test_exists_filter_wins_over_default(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["target"].args = {
            "input": self._interpolation_target(
                [
                    FilterCallIR(name="default", args=[StringIR(value="fallback")]),
                    FilterCallIR(name="exists", args=[]),
                ],
                tail=("missing",),
            )
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        self.assertEqual(result.status, "success")
        self.assertEqual(backend.calls[1]["args"]["arg_input"], "false")

    def test_unknown_reference_root_fails_even_with_default(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["target"].args = {
            "input": self._interpolation_target(
                [FilterCallIR(name="default", args=[StringIR(value="fallback")])],
                source="nowhere_node",
            )
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        # Unknown reference root is a structural error: default must not mask it.
        self.assertEqual(result.status, "failure")
        self.assertIn("target", self._failed_node_ids(result))

    def test_filter_with_args_through_runtime(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["source"].args = {"input": StringIR(value="hello")}
        nodes["target"].args = {
            "input": self._interpolation_target(
                [
                    FilterCallIR(
                        name="replace",
                        args=[StringIR(value="hello"), StringIR(value="goodbye")],
                    )
                ]
            )
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        self.assertEqual(result.status, "success")
        self.assertEqual(backend.calls[1]["args"]["arg_input"], "goodbye")

    def test_format_shorthand_value_reaches_backend_payload(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(
            side_effect=lambda model, args, context: {"echo": args.get("arg_input")}
        )
        registry.register_backend("openai", backend, identity_version="1.0")
        engine = SyncExecutionEngine(registry)

        nodes = {
            "source": _node("source"),
            "target": _node("target"),
        }
        nodes["source"].args = {
            "input": MapIR(entries={"a": NumberIR(value=1), "b": NumberIR(value=2)})
        }
        nodes["target"].args = {
            "input": InterpolatedStringIR(
                parts=[
                    InterpolationIR(
                        reference=ReferenceIR(path=["source", "echo"]),
                        format="json",
                    )
                ]
            )
        }

        result = engine.run(_ir(nodes, ["source", "target"]))

        self.assertEqual(result.status, "success")
        self.assertEqual(backend.calls[1]["args"]["arg_input"], '{"a":1,"b":2}')

        # Output contract remains intact.
        self.assertIsInstance(result.outputs, dict)
        self.assertIsInstance(result.memory, dict)
        self.assertIsInstance(result.logs, list)
        self.assertIsInstance(result.metadata, dict)
        self.assertIsInstance(result.signals, dict)


if __name__ == "__main__":
    unittest.main()
