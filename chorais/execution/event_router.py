"""
Event routing logic for execution graph.

EventRouter processes events emitted by nodes and routes them to target nodes
according to event routes defined in the NormalizedGraph.

Features:
- Event queue management
- Route matching and processing
- Event bubbling (propagation through the graph)
- Triggering downstream nodes
- Comprehensive event tracking
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from chorais.execution.types import Event, ExecutionContext, ExecutionLogEntry
from chord.ir.types import AssemblyEffectiveIR, NormalizedGraph


class EventRouter:
    """
    Routes events to target nodes based on event routes.

    EventRouter maintains an event queue and processes events in order,
    triggering downstream node execution based on matching event routes.

    Features:
    - Event queue management
    - Route matching (event type and source node)
    - Event bubbling (events propagate up the graph)
    - Tracking of routed events
    - Integration with execution context
    """

    def __init__(
        self,
        max_events_per_cycle: int = 256,
        max_event_backlog: int = 10000,
    ):
        """Initialize the event router."""
        if max_events_per_cycle <= 0:
            raise ValueError("max_events_per_cycle must be > 0")
        if max_event_backlog <= 0:
            raise ValueError("max_event_backlog must be > 0")

        self.max_events_per_cycle = max_events_per_cycle
        self.max_event_backlog = max_event_backlog
        self.events_processed = 0
        self.events_routed = 0
        self._cursor_key = "event_router_cursor"
        self._dropped_key = "event_router_events_dropped"

    def process_events(
        self,
        context: ExecutionContext,
        effective_ir: AssemblyEffectiveIR,
    ) -> list[str]:
        """
        Process all pending events and return list of triggered nodes.

        Processes events in the order they were recorded, matches them against
        event routes in the NormalizedGraph, and returns the list of nodes
        that should be executed next due to event routing.

        Args:
            context: Execution context containing events
            effective_ir: The effective assembly IR with graph and event routes

        Returns:
            List of node IDs that should be triggered by events
        """
        triggered_nodes = []

        # Get event routes from normalized graph
        if not hasattr(effective_ir.graph, "event_routes"):
            return triggered_nodes

        event_routes = effective_ir.graph.event_routes or []

        cursor = self._apply_queue_bounds(context)
        end = min(cursor + self.max_events_per_cycle, len(context.events))
        pending_events = context.events[cursor:end]
        context.metadata[self._cursor_key] = end

        # Process only events that were pending at entry time.
        for event in pending_events:
            # Skip events that don't have event routing metadata
            if not hasattr(event, "node") or not event.node:
                continue

            # Avoid feedback loops from internal router events.
            if not self._is_routable_event(event):
                self.events_processed += 1
                continue

            # Find matching routes for this event
            for route in event_routes:
                if self._route_matches_event(route, event):
                    target_node = route.target
                    triggered_nodes.append(target_node)
                    self.events_routed += 1

                    # Log the routing decision
                    context.log(
                        level="INFO",
                        message=f"Event route triggered: {event.node} -> {target_node} (event: {event.type})",
                        source="EventRouter",
                        category="event",
                        action="route",
                        metadata={
                            "source_node": event.node,
                            "target_node": target_node,
                            "event_type": event.type,
                        },
                    )

                    # Record routing event
                    context.record_event(
                        Event(
                            type="event_route_triggered",
                            timestamp=datetime.now(),
                            node=event.node,
                            data={
                                "source": event.node,
                                "target": target_node,
                                "event_type": event.type,
                            },
                        )
                    )

            self.events_processed += 1

        # Remove duplicates while preserving order
        return self._deduplicate_nodes(triggered_nodes)

    def _apply_queue_bounds(self, context: ExecutionContext) -> int:
        """
        Keep the in-memory event queue bounded and return the current cursor.

        Queue controls:
        - FIFO dispatch order via cursor progression.
        - Bounded memory by dropping oldest events when backlog exceeds limit.
        """
        cursor = int(context.metadata.get(self._cursor_key, 0))

        if len(context.events) > self.max_event_backlog:
            overflow = len(context.events) - self.max_event_backlog
            del context.events[:overflow]
            cursor = max(0, cursor - overflow)
            context.metadata[self._dropped_key] = (
                int(context.metadata.get(self._dropped_key, 0)) + overflow
            )
            context.log(
                level="WARNING",
                message=(
                    "Event backlog exceeded cap; oldest events were dropped "
                    f"(dropped={overflow}, cap={self.max_event_backlog})"
                ),
                source="EventRouter",
                category="event",
                action="drop_backlog",
                metadata={
                    "dropped": overflow,
                    "cap": self.max_event_backlog,
                },
            )

        if cursor > len(context.events):
            cursor = len(context.events)

        context.metadata[self._cursor_key] = cursor
        return cursor

    def _is_routable_event(self, event: Event) -> bool:
        """Return True for external events that should participate in routing."""
        if event.type.startswith("event_route_"):
            return False
        return True

    def _route_matches_event(self, route: Any, event: Event) -> bool:
        """
        Check if an event route matches a given event.

        Event routes match based on event type and source node:
        - Route source "any" matches any source node
        - Route source "node_id" matches that specific source node
        - Route event field must match event type (or be "any")

        Args:
            route: EventRouteIR from the graph
            event: Event to check

        Returns:
            True if the route matches the event
        """
        # Check event type match (if route specifies one)
        route_event_type = getattr(route, "event", None)
        if route_event_type and route_event_type != event.type and route_event_type != "any":
            return False

        # Check source match
        route_source = getattr(route, "source", None)
        if route_source == "any":
            return True
        if route_source == event.node:
            return True

        return False

    def _deduplicate_nodes(self, nodes: list[str]) -> list[str]:
        """
        Remove duplicate nodes while preserving order.

        Args:
            nodes: List of node IDs (possibly with duplicates)

        Returns:
            List of node IDs with duplicates removed
        """
        seen = set()
        result = []
        for node in nodes:
            if node not in seen:
                seen.add(node)
                result.append(node)
        return result

    def get_events_by_type(self, context: ExecutionContext, event_type: str) -> list[Event]:
        """
        Get all events of a specific type from context.

        Args:
            context: Execution context
            event_type: Type of events to retrieve

        Returns:
            List of events matching the type
        """
        return [e for e in context.events if e.type == event_type]

    def get_events_by_source(self, context: ExecutionContext, source_node: str) -> list[Event]:
        """
        Get all events emitted by a specific source node.

        Args:
            context: Execution context
            source_node: Source node ID

        Returns:
            List of events from that node
        """
        return [e for e in context.events if e.node == source_node]


__all__ = ["EventRouter"]
