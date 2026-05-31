"""
Tests for event routing logic.

Tests the EventRouter class and event routing integration in SyncExecutionEngine.
"""

import unittest
from datetime import datetime

from chorais.execution.event_router import EventRouter
from chorais.execution.types import Event, ExecutionContext
from chord.ir.types import EffectiveAssemblyIR, NormalizedGraph


class MockEventRoute:
    """Mock event route for testing."""

    def __init__(self, source: str, target: str, event: str = "any"):
        self.source = source
        self.target = target
        self.event = event


class TestEventRouter(unittest.TestCase):
    """Test cases for EventRouter class."""

    def setUp(self):
        """Set up test fixtures."""
        self.router = EventRouter()
        self.context = ExecutionContext()

    def test_event_router_initialization(self):
        """Test EventRouter initializes correctly."""
        self.assertEqual(self.router.events_processed, 0)
        self.assertEqual(self.router.events_routed, 0)

    def test_route_matches_event_exact_source(self):
        """Test route matching with exact source node."""
        route = MockEventRoute(source="nodeA", target="nodeB", event="custom_event")
        event = Event(
            type="custom_event",
            timestamp=datetime.now(),
            node="nodeA",
            data={},
        )

        self.assertTrue(self.router._route_matches_event(route, event))

    def test_route_matches_event_wildcard_source(self):
        """Test route matching with wildcard source."""
        route = MockEventRoute(source="any", target="nodeB", event="custom_event")
        event = Event(
            type="custom_event",
            timestamp=datetime.now(),
            node="nodeA",
            data={},
        )

        self.assertTrue(self.router._route_matches_event(route, event))

    def test_route_matches_event_wildcard_event_type(self):
        """Test route matching with wildcard event type."""
        route = MockEventRoute(source="nodeA", target="nodeB", event="any")
        event = Event(
            type="any_event_type",
            timestamp=datetime.now(),
            node="nodeA",
            data={},
        )

        self.assertTrue(self.router._route_matches_event(route, event))

    def test_route_no_match_different_source(self):
        """Test route doesn't match with different source."""
        route = MockEventRoute(source="nodeA", target="nodeB", event="custom_event")
        event = Event(
            type="custom_event",
            timestamp=datetime.now(),
            node="nodeC",
            data={},
        )

        self.assertFalse(self.router._route_matches_event(route, event))

    def test_route_no_match_different_event_type(self):
        """Test route doesn't match with different event type."""
        route = MockEventRoute(source="nodeA", target="nodeB", event="event_type_1")
        event = Event(
            type="event_type_2",
            timestamp=datetime.now(),
            node="nodeA",
            data={},
        )

        self.assertFalse(self.router._route_matches_event(route, event))

    def test_process_events_single_route(self):
        """Test processing events with single matching route."""
        # Set up context with an event
        event = Event(
            type="process_complete",
            timestamp=datetime.now(),
            node="nodeA",
            data={"status": "ok"},
        )
        self.context.record_event(event)

        # Create mock graph with event route
        mock_graph = NormalizedGraph(
            nodes=["nodeA", "nodeB", "nodeC"],
            edges=[],
            event_routes=[
                MockEventRoute(source="nodeA", target="nodeB", event="process_complete")
            ],
            error_routes=[],
            adjacency={"nodeA": [], "nodeB": [], "nodeC": []},
            reverse_adjacency={"nodeA": [], "nodeB": [], "nodeC": []},
        )

        # Create mock effective IR
        mock_ir = EffectiveAssemblyIR(
            name="test_assembly",
            version="1.0.0",
            description="Test assembly",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes={},
            graph=mock_graph,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

        # Process events
        triggered = self.router.process_events(self.context, mock_ir)

        self.assertEqual(triggered, ["nodeB"])
        self.assertEqual(self.router.events_processed, 1)
        self.assertEqual(self.router.events_routed, 1)

    def test_process_events_multiple_routes(self):
        """Test processing events with multiple matching routes."""
        # Set up context with events
        event1 = Event(
            type="complete",
            timestamp=datetime.now(),
            node="nodeA",
            data={},
        )
        event2 = Event(
            type="warning",
            timestamp=datetime.now(),
            node="nodeB",
            data={},
        )
        self.context.record_event(event1)
        self.context.record_event(event2)

        # Create mock graph with multiple routes
        mock_graph = NormalizedGraph(
            nodes=["nodeA", "nodeB", "nodeC", "nodeD"],
            edges=[],
            event_routes=[
                MockEventRoute(source="nodeA", target="nodeC", event="complete"),
                MockEventRoute(source="nodeB", target="nodeD", event="warning"),
            ],
            error_routes=[],
            adjacency={"nodeA": [], "nodeB": [], "nodeC": [], "nodeD": []},
            reverse_adjacency={"nodeA": [], "nodeB": [], "nodeC": [], "nodeD": []},
        )

        mock_ir = EffectiveAssemblyIR(
            name="test_assembly",
            version="1.0.0",
            description="Test assembly",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes={},
            graph=mock_graph,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

        triggered = self.router.process_events(self.context, mock_ir)

        self.assertEqual(set(triggered), {"nodeC", "nodeD"})
        self.assertEqual(self.router.events_processed, 2)
        self.assertEqual(self.router.events_routed, 2)

    def test_process_events_duplicate_targets(self):
        """Test deduplication of triggered nodes."""
        event = Event(
            type="complete",
            timestamp=datetime.now(),
            node="nodeA",
            data={},
        )
        self.context.record_event(event)

        # Create routes that both target the same node
        mock_graph = NormalizedGraph(
            nodes=["nodeA", "nodeB"],
            edges=[],
            event_routes=[
                MockEventRoute(source="nodeA", target="nodeB", event="complete"),
                MockEventRoute(source="any", target="nodeB", event="any"),
            ],
            error_routes=[],
            adjacency={"nodeA": [], "nodeB": []},
            reverse_adjacency={"nodeA": [], "nodeB": []},
        )

        mock_ir = EffectiveAssemblyIR(
            name="test_assembly",
            version="1.0.0",
            description="Test assembly",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes={},
            graph=mock_graph,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

        triggered = self.router.process_events(self.context, mock_ir)

        # Should only have nodeB once despite matching multiple routes
        self.assertEqual(triggered, ["nodeB"])

    def test_process_events_no_routes(self):
        """Test processing when graph has no event routes."""
        event = Event(
            type="complete",
            timestamp=datetime.now(),
            node="nodeA",
            data={},
        )
        self.context.record_event(event)

        mock_graph = NormalizedGraph(
            nodes=["nodeA", "nodeB"],
            edges=[],
            event_routes=None,
            error_routes=[],
            adjacency={"nodeA": [], "nodeB": []},
            reverse_adjacency={"nodeA": [], "nodeB": []},
        )

        mock_ir = EffectiveAssemblyIR(
            name="test_assembly",
            version="1.0.0",
            description="Test assembly",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes={},
            graph=mock_graph,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

        triggered = self.router.process_events(self.context, mock_ir)

        self.assertEqual(triggered, [])
        self.assertEqual(self.router.events_processed, 1)
        self.assertEqual(self.router.events_routed, 0)

    def test_process_events_event_bubbling(self):
        """Test event bubbling through multiple hops."""
        # Initial event
        event = Event(
            type="start",
            timestamp=datetime.now(),
            node="nodeA",
            data={},
        )
        self.context.record_event(event)

        # Set up chains: A -> B, B -> C
        mock_graph = NormalizedGraph(
            nodes=["nodeA", "nodeB", "nodeC"],
            edges=[],
            event_routes=[
                MockEventRoute(source="nodeA", target="nodeB", event="start")
            ],
            error_routes=[],
            adjacency={"nodeA": [], "nodeB": [], "nodeC": []},
            reverse_adjacency={"nodeA": [], "nodeB": [], "nodeC": []},
        )

        mock_ir = EffectiveAssemblyIR(
            name="test_assembly",
            version="1.0.0",
            description="Test assembly",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes={},
            graph=mock_graph,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

        # First processing: A triggers B
        triggered1 = self.router.process_events(self.context, mock_ir)
        self.assertEqual(triggered1, ["nodeB"])

        # Simulate nodeB executing and generating event
        event2 = Event(
            type="start",
            timestamp=datetime.now(),
            node="nodeB",
            data={},
        )
        self.context.record_event(event2)

        # Add route for B -> C
        mock_graph.event_routes.append(
            MockEventRoute(source="nodeB", target="nodeC", event="start")
        )

        # Second processing: B triggers C
        triggered2 = self.router.process_events(self.context, mock_ir)
        self.assertIn("nodeC", triggered2)

    def test_get_events_by_type(self):
        """Test filtering events by type."""
        self.context.record_event(
            Event(
                type="start",
                timestamp=datetime.now(),
                node="nodeA",
                data={},
            )
        )
        self.context.record_event(
            Event(
                type="complete",
                timestamp=datetime.now(),
                node="nodeB",
                data={},
            )
        )
        self.context.record_event(
            Event(
                type="start",
                timestamp=datetime.now(),
                node="nodeC",
                data={},
            )
        )

        start_events = self.router.get_events_by_type(self.context, "start")
        self.assertEqual(len(start_events), 2)
        self.assertTrue(all(e.type == "start" for e in start_events))

    def test_get_events_by_source(self):
        """Test filtering events by source node."""
        self.context.record_event(
            Event(
                type="event1",
                timestamp=datetime.now(),
                node="nodeA",
                data={},
            )
        )
        self.context.record_event(
            Event(
                type="event2",
                timestamp=datetime.now(),
                node="nodeB",
                data={},
            )
        )
        self.context.record_event(
            Event(
                type="event3",
                timestamp=datetime.now(),
                node="nodeA",
                data={},
            )
        )

        nodeA_events = self.router.get_events_by_source(self.context, "nodeA")
        self.assertEqual(len(nodeA_events), 2)
        self.assertTrue(all(e.node == "nodeA" for e in nodeA_events))

    def test_deduplicate_nodes(self):
        """Test node deduplication preserves order."""
        nodes = ["nodeA", "nodeB", "nodeA", "nodeC", "nodeB"]
        deduplicated = self.router._deduplicate_nodes(nodes)

        self.assertEqual(deduplicated, ["nodeA", "nodeB", "nodeC"])

    def test_process_events_logs_routing(self):
        """Test that event routing is logged."""
        event = Event(
            type="complete",
            timestamp=datetime.now(),
            node="nodeA",
            data={},
        )
        self.context.record_event(event)

        mock_graph = NormalizedGraph(
            nodes=["nodeA", "nodeB"],
            edges=[],
            event_routes=[
                MockEventRoute(source="nodeA", target="nodeB", event="complete")
            ],
            error_routes=[],
            adjacency={"nodeA": [], "nodeB": []},
            reverse_adjacency={"nodeA": [], "nodeB": []},
        )

        mock_ir = EffectiveAssemblyIR(
            name="test_assembly",
            version="1.0.0",
            description="Test assembly",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes={},
            graph=mock_graph,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

        self.router.process_events(self.context, mock_ir)

        # Check that a log entry was created
        log_entries = [log for log in self.context.logs if "Event route triggered" in log.message]
        self.assertGreaterEqual(len(log_entries), 1)
        self.assertIn("nodeA", log_entries[0].message)
        self.assertIn("nodeB", log_entries[0].message)


class TestEventRoutingIntegration(unittest.TestCase):
    """Integration tests for event routing in execution flow."""

    def test_empty_event_routes(self):
        """Test handling of empty event routes list."""
        router = EventRouter()
        context = ExecutionContext()

        mock_graph = NormalizedGraph(
            nodes=[],
            edges=[],
            event_routes=[],
            error_routes=[],
            adjacency={},
            reverse_adjacency={},
        )

        mock_ir = EffectiveAssemblyIR(
            name="test",
            version="1.0.0",
            description="Test assembly",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
            graph=mock_graph,
            nodes={},
        )

        triggered = router.process_events(context, mock_ir)
        self.assertEqual(triggered, [])

    def test_no_matching_routes(self):
        """Test when no routes match any events."""
        router = EventRouter()
        context = ExecutionContext()

        event = Event(
            type="type1",
            timestamp=datetime.now(),
            node="nodeA",
            data={},
        )
        context.record_event(event)

        mock_graph = NormalizedGraph(
            nodes=["nodeA", "nodeB"],
            edges=[],
            event_routes=[
                MockEventRoute(source="nodeC", target="nodeD", event="type2")
            ],
            error_routes=[],
            adjacency={"nodeA": [], "nodeB": []},
            reverse_adjacency={"nodeA": [], "nodeB": []},
        )

        mock_ir = EffectiveAssemblyIR(
            name="test",
            version="1.0.0",
            description="Test assembly",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes={},
            graph=mock_graph,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

        triggered = router.process_events(context, mock_ir)
        self.assertEqual(triggered, [])
        self.assertEqual(router.events_processed, 1)
        self.assertEqual(router.events_routed, 0)

    def test_event_router_state_persistence(self):
        """Test that EventRouter tracks state across multiple calls."""
        router = EventRouter()
        context1 = ExecutionContext()
        context2 = ExecutionContext()

        # First call
        event1 = Event(type="e1", timestamp=datetime.now(), node="n1", data={})
        context1.record_event(event1)

        mock_graph1 = NormalizedGraph(
            nodes=[],
            edges=[],
            event_routes=[],
            error_routes=[],
            adjacency={},
            reverse_adjacency={},
        )
        mock_ir1 = EffectiveAssemblyIR(
            name="test1",
            version="1.0.0",
            description="Test assembly",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes={},
            graph=mock_graph1,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

        router.process_events(context1, mock_ir1)
        self.assertEqual(router.events_processed, 1)

        # Second call
        event2 = Event(type="e2", timestamp=datetime.now(), node="n2", data={})
        context2.record_event(event2)

        mock_graph2 = NormalizedGraph(
            nodes=[],
            edges=[],
            event_routes=[],
            error_routes=[],
            adjacency={},
            reverse_adjacency={},
        )
        mock_ir2 = EffectiveAssemblyIR(
            name="test2",
            version="1.0.0",
            description="Test assembly",
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes={},
            graph=mock_graph2,
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

        router.process_events(context2, mock_ir2)
        self.assertEqual(router.events_processed, 2)


if __name__ == "__main__":
    unittest.main()
