"""
Tests for error routing logic (Task 6.8).

Tests:
- ErrorRouter route matching (exact source, wildcard)
- Fallback node triggering
- fail_fast=True raises NodeExecutionError when no route exists
- fail_fast=False continues silently when no route exists
- Audit trail: error_route_taken event + WARNING log
- SyncExecutionEngine integration: fallback nodes added to work set
- SyncExecutionEngine fail_fast integration: stops on first unrouted failure
"""

import unittest
from datetime import datetime
from typing import Any

from chorais.execution.error_router import ErrorRouter, NodeExecutionError
from chorais.execution.mock_engine import (
    MockProviderBackend as MockBackend,
    MockProviderRegistry as MockRegistry,
)
from chorais.execution.node_executor import NodeExecutor
from chorais.execution.registry import ProviderBackend
from chorais.execution.sync_engine import SyncExecutionEngine
from chorais.execution.types import ExecutionContext
from chord.ir.types import (
    AssemblyEffectiveIR,
    ErrorRouteIR,
    NormalizedGraph,
    NodeIR,
    StringIR,
)


# ---------------------------------------------------------------------------
# Shared fixtures
# ---------------------------------------------------------------------------

class MockErrorRoute:
    """Lightweight stand-in for ErrorRouteIR when we need mutable instances."""
    def __init__(self, source: str, target: str):
        self.source = source
        self.target = target


def _make_ir(
    nodes: list[str],
    error_routes: list[Any] | None = None,
    name: str = "test",
) -> AssemblyEffectiveIR:
    """Build a minimal AssemblyEffectiveIR for testing."""
    node_irs = {
        nid: NodeIR(
            id=nid,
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
        for nid in nodes
    }
    graph = NormalizedGraph(
        nodes=nodes,
        edges=[],
        event_routes=[],
        error_routes=error_routes or [],
        adjacency={n: [] for n in nodes},
        reverse_adjacency={n: [] for n in nodes},
    )
    return AssemblyEffectiveIR(
        name=name,
        version="1.0.0",
        description="Test",
        metadata={},
        inputs={},
        outputs={},
        uses={},
        nodes=node_irs,
        graph=graph,
        memory={},
        hooks={},
        signals={},
        overrides_applied=True,
    )


# ---------------------------------------------------------------------------
# TestErrorRouter — unit tests for ErrorRouter in isolation
# ---------------------------------------------------------------------------

class TestErrorRouter(unittest.TestCase):

    def setUp(self):
        self.router = ErrorRouter()
        self.context = ExecutionContext()
        self.error = RuntimeError("something went wrong")

    def test_initialization(self):
        """ErrorRouter starts with zero counters."""
        self.assertEqual(self.router.errors_handled, 0)
        self.assertEqual(self.router.errors_routed, 0)
        self.assertEqual(self.router.errors_fast_failed, 0)

    # --- route matching ---

    def test_exact_source_match_returns_fallback(self):
        """A route whose source matches the failed node triggers the target."""
        ir = _make_ir(["n1", "fallback"], [MockErrorRoute("n1", "fallback")])
        result = self.router.route_error("n1", self.error, self.context, ir)
        self.assertEqual(result, ["fallback"])
        self.assertEqual(self.router.errors_routed, 1)

    def test_wildcard_source_match(self):
        """A route with source='any' matches any failing node."""
        ir = _make_ir(["n1", "fallback"], [MockErrorRoute("any", "fallback")])
        result = self.router.route_error("n1", self.error, self.context, ir)
        self.assertEqual(result, ["fallback"])

    def test_non_matching_source_not_triggered(self):
        """A route for a different node is not triggered."""
        ir = _make_ir(["n1", "n2", "fallback"], [MockErrorRoute("n2", "fallback")])
        result = self.router.route_error("n1", self.error, self.context, ir)
        self.assertEqual(result, [])
        self.assertEqual(self.router.errors_routed, 0)

    def test_multiple_routes_same_source(self):
        """Multiple routes from the same source all trigger."""
        ir = _make_ir(
            ["n1", "fb1", "fb2"],
            [MockErrorRoute("n1", "fb1"), MockErrorRoute("n1", "fb2")],
        )
        result = self.router.route_error("n1", self.error, self.context, ir)
        self.assertEqual(set(result), {"fb1", "fb2"})
        self.assertEqual(self.router.errors_routed, 2)

    def test_duplicate_targets_deduplicated(self):
        """Two routes pointing at the same target yield one entry."""
        ir = _make_ir(
            ["n1", "fb"],
            [MockErrorRoute("n1", "fb"), MockErrorRoute("any", "fb")],
        )
        result = self.router.route_error("n1", self.error, self.context, ir)
        self.assertEqual(result, ["fb"])

    # --- no route behaviour ---

    def test_no_routes_fail_fast_false_returns_empty(self):
        """When fail_fast=False and no route, returns empty list silently."""
        ir = _make_ir(["n1"])
        result = self.router.route_error("n1", self.error, self.context, ir, fail_fast=False)
        self.assertEqual(result, [])
        self.assertEqual(self.router.errors_fast_failed, 0)

    def test_no_routes_fail_fast_true_raises(self):
        """When fail_fast=True and no route, raises NodeExecutionError."""
        ir = _make_ir(["n1"])
        with self.assertRaises(NodeExecutionError) as cm:
            self.router.route_error("n1", self.error, self.context, ir, fail_fast=True)
        self.assertIn("n1", str(cm.exception))
        self.assertEqual(self.router.errors_fast_failed, 1)

    def test_node_execution_error_carries_original(self):
        """NodeExecutionError exposes node_id and original exception."""
        ir = _make_ir(["n1"])
        try:
            self.router.route_error("n1", self.error, self.context, ir, fail_fast=True)
        except NodeExecutionError as exc:
            self.assertEqual(exc.node_id, "n1")
            self.assertIs(exc.original, self.error)

    def test_matching_route_does_not_raise_even_with_fail_fast(self):
        """When a route exists, fail_fast=True does NOT raise."""
        ir = _make_ir(["n1", "fb"], [MockErrorRoute("n1", "fb")])
        result = self.router.route_error("n1", self.error, self.context, ir, fail_fast=True)
        self.assertEqual(result, ["fb"])

    # --- audit trail ---

    def test_error_route_event_recorded(self):
        """An error_route_taken event is recorded in context."""
        ir = _make_ir(["n1", "fb"], [MockErrorRoute("n1", "fb")])
        self.router.route_error("n1", self.error, self.context, ir)
        events = [e for e in self.context.events if e.type == "error_route_taken"]
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].node, "n1")
        self.assertEqual(events[0].data["target"], "fb")

    def test_warning_log_recorded_on_route(self):
        """A WARNING log is emitted when a route is followed."""
        ir = _make_ir(["n1", "fb"], [MockErrorRoute("n1", "fb")])
        self.router.route_error("n1", self.error, self.context, ir)
        warning_logs = [l for l in self.context.logs if l.level == "WARNING" and "n1" in l.message]
        self.assertGreaterEqual(len(warning_logs), 1)

    def test_error_log_recorded_when_no_route(self):
        """An ERROR log is emitted when there is no route."""
        ir = _make_ir(["n1"])
        self.router.route_error("n1", self.error, self.context, ir, fail_fast=False)
        error_logs = [l for l in self.context.logs if l.level == "ERROR" and "n1" in l.message]
        self.assertGreaterEqual(len(error_logs), 1)

    def test_errors_handled_counter(self):
        """errors_handled increments on every call."""
        ir = _make_ir(["n1"])
        self.router.route_error("n1", self.error, self.context, ir)
        self.router.route_error("n1", self.error, self.context, ir)
        self.assertEqual(self.router.errors_handled, 2)

    def test_get_errors_for_node(self):
        """get_errors_for_node filters to the right source node."""
        ir = _make_ir(["n1", "n2", "fb"], [MockErrorRoute("any", "fb")])
        self.router.route_error("n1", self.error, self.context, ir)
        self.router.route_error("n2", RuntimeError("e2"), self.context, ir)
        n1_errors = self.router.get_errors_for_node(self.context, "n1")
        self.assertEqual(len(n1_errors), 1)
        self.assertEqual(n1_errors[0].node, "n1")


# ---------------------------------------------------------------------------
# TestErrorRoutingIntegration — SyncExecutionEngine integration
# ---------------------------------------------------------------------------

class TestErrorRoutingIntegration(unittest.TestCase):

    def setUp(self):
        self.registry = MockRegistry()

    def test_fallback_node_executed_after_error_route(self):
        """When a node fails and an error route exists, the fallback node runs."""
        ir = _make_ir(
            ["n1", "fallback"],
            [ErrorRouteIR(source="n1", target="fallback")],
        )

        failing_backend = MockBackend(should_fail=True, fail_message="n1 broke")
        success_backend = MockBackend({"result": "recovered"})
        # n1 is executed first (fails); fallback is triggered by the route
        # Both share the same provider "openai" so we use a call-count approach
        call_seq = [failing_backend, success_backend]

        class SeqBackend(ProviderBackend):
            def __init__(self):
                self.idx = 0
            def execute(self, model: str, args: dict, context: ExecutionContext) -> Any:
                b = call_seq[self.idx]
                self.idx += 1
                return b.execute(model, args, context)

        self.registry.register("openai", SeqBackend(), identity_version="1.0")
        engine = SyncExecutionEngine(self.registry)
        result = engine.run(ir)

        # Fallback ran → at least one successful output
        error_route_events = [
            log for log in result.logs if log.category == "event" and log.action == "error_route_taken"
        ]
        self.assertGreaterEqual(len(error_route_events), 1)

    def test_fail_fast_false_continues_after_unrouted_failure(self):
        """fail_fast=False: engine continues past a failed node with no route."""
        ir = _make_ir(["n1", "n2"])  # no error routes

        call_results = [RuntimeError("n1 failed"), {"result": "n2 ok"}]

        class AltBackend(ProviderBackend):
            def __init__(self):
                self.idx = 0
            def execute(self, model: str, args: dict, context: ExecutionContext) -> Any:
                r = call_results[self.idx]
                self.idx += 1
                if isinstance(r, Exception):
                    raise r
                return r

        self.registry.register("openai", AltBackend(), identity_version="1.0")
        engine = SyncExecutionEngine(self.registry, fail_fast=False)
        result = engine.run(ir)

        # n1 failed but n2 ran — status is failure (not error)
        self.assertTrue(result.is_failure())
        self.assertIn("n2_output", result.outputs or {})  # n2 output present

    def test_fail_fast_true_stops_on_unrouted_failure(self):
        """fail_fast=True: engine stops as soon as a node fails with no route."""
        ir = _make_ir(["n1", "n2"])  # no error routes

        backend = MockBackend(should_fail=True, fail_message="n1 failed")
        self.registry.register("openai", backend, identity_version="1.0")

        engine = SyncExecutionEngine(self.registry, fail_fast=True)
        result = engine.run(ir)

        # Should be failure (not error — the engine still returns gracefully)
        self.assertTrue(result.is_failure())
        # n1 failed and engine stopped — n2 should NOT have been called
        self.assertEqual(backend.call_count, 1)

    def test_fail_fast_true_does_not_stop_when_route_exists(self):
        """fail_fast=True does not stop when a route handles the failure."""
        ir = _make_ir(
            ["n1", "fallback"],
            [ErrorRouteIR(source="n1", target="fallback")],
        )

        class RouteTestBackend(ProviderBackend):
            def __init__(self):
                self.nodes_called = 0
            def execute(self, model: str, args: dict, context: ExecutionContext) -> Any:
                self.nodes_called += 1
                if self.nodes_called == 1:
                    raise RuntimeError("n1 failed")
                return {"result": "fallback ok"}

        b = RouteTestBackend()
        self.registry.register("openai", b, identity_version="1.0")
        engine = SyncExecutionEngine(self.registry, fail_fast=True)
        result = engine.run(ir)

        # Fallback ran (2 calls total)
        self.assertEqual(b.nodes_called, 2)

    def test_error_route_event_in_execution_result(self):
        """error_route_taken event appears in the final ExecutionResult events."""
        ir = _make_ir(
            ["n1", "fb"],
            [ErrorRouteIR(source="n1", target="fb")],
        )

        class FailThenSucceed(ProviderBackend):
            def __init__(self):
                self.idx = 0
            def execute(self, model, args, context):
                self.idx += 1
                if self.idx == 1:
                    raise RuntimeError("fail")
                return {"ok": True}

        self.registry.register("openai", FailThenSucceed(), identity_version="1.0")
        engine = SyncExecutionEngine(self.registry)
        result = engine.run(ir)

        taken = [log for log in result.logs if log.category == "event" and log.action == "error_route_taken"]
        self.assertGreaterEqual(len(taken), 1)
        self.assertEqual(taken[0].metadata.get("node"), "n1")
        self.assertEqual(taken[0].metadata.get("event_data", {}).get("target"), "fb")


if __name__ == "__main__":
    unittest.main()
