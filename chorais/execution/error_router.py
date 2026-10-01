"""
Error routing logic for execution graph.

ErrorRouter captures node errors, matches them against error routes defined in the
NormalizedGraph, and returns fallback node IDs to trigger.  If no matching route
exists and ``fail_fast`` is True, a NodeExecutionError is raised immediately so
that the engine can stop processing further nodes.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from chorais.execution.types import Event, ExecutionContext, ExecutionLogEntry
from chord.ir.types import AssemblyEffectiveIR


class NodeExecutionError(Exception):
    """
    Raised when a node fails and no error route is available in fail-fast mode.

    Attributes:
        node_id:  ID of the node that failed.
        original: The original exception raised by the node.
    """

    def __init__(self, node_id: str, original: Exception) -> None:
        self.node_id = node_id
        self.original = original
        super().__init__(f"Node '{node_id}' failed with no error route: {original}")


class ErrorRouter:
    """
    Routes node errors to fallback nodes based on error routes in the graph.

    Error routes are matched by source node ID or the wildcard ``"any"``.
    When a match is found the router records an ``error_route_taken`` event
    and a log entry, then returns the target node IDs so the engine can add
    them to its work set.

    When no matching route exists:
    - ``fail_fast=False`` (default): silently returns an empty list so the
      engine can continue to remaining nodes.
    - ``fail_fast=True``: raises :class:`NodeExecutionError` so the engine
      stops immediately.
    """

    def __init__(self) -> None:
        self.errors_handled: int = 0
        self.errors_routed: int = 0
        self.errors_fast_failed: int = 0

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def route_error(
        self,
        node_id: str,
        error: Exception,
        context: ExecutionContext,
        effective_ir: AssemblyEffectiveIR,
        fail_fast: bool = False,
    ) -> list[str]:
        """
        Handle a node error and return fallback node IDs to trigger.

        Args:
            node_id:      ID of the node that failed.
            error:        The exception raised during node execution.
            context:      Execution context for recording events and logs.
            effective_ir: Effective assembly IR containing the graph + routes.
            fail_fast:    When True, raise NodeExecutionError if no route matches.

        Returns:
            List of fallback node IDs to add to the engine's work set.

        Raises:
            NodeExecutionError: If fail_fast is True and no route is found.
        """
        self.errors_handled += 1

        error_routes = self._get_error_routes(effective_ir)

        # Match routes for this node (exact source or wildcard "any")
        fallback_nodes: list[str] = []
        for route in error_routes:
            route_source = getattr(route, "source", None)
            if route_source == "any" or route_source == node_id:
                target = route.target
                fallback_nodes.append(target)
                self.errors_routed += 1

                context.log(
                    level="WARNING",
                    message=(
                        f"Error route taken: {node_id} -> {target} "
                        f"(error: {type(error).__name__}: {error})"
                    ),
                    source="ErrorRouter",
                    category="error",
                    action="route",
                    metadata={
                        "source_node": node_id,
                        "target_node": target,
                        "error_type": type(error).__name__,
                        "error_message": str(error),
                    },
                )
                context.record_event(
                    Event(
                        type="error_route_taken",
                        timestamp=datetime.now(),
                        node=node_id,
                        data={
                            "source": node_id,
                            "target": target,
                            "error_type": type(error).__name__,
                            "error_message": str(error),
                        },
                    )
                )

        if not fallback_nodes:
            context.log(
                level="ERROR",
                message=(
                    f"Node '{node_id}' failed with no error route "
                    f"({'fail-fast' if fail_fast else 'continuing'})"
                ),
                source="ErrorRouter",
                category="error",
                action="unrouted",
                metadata={
                    "node_id": node_id,
                    "fail_fast": fail_fast,
                    "error_type": type(error).__name__,
                    "error_message": str(error),
                },
            )
            if fail_fast:
                self.errors_fast_failed += 1
                raise NodeExecutionError(node_id, error)

        return self._deduplicate_nodes(fallback_nodes)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _get_error_routes(self, effective_ir: AssemblyEffectiveIR) -> list[Any]:
        """Return the error routes from the graph, or an empty list."""
        if not hasattr(effective_ir.graph, "error_routes"):
            return []
        return effective_ir.graph.error_routes or []

    def _deduplicate_nodes(self, nodes: list[str]) -> list[str]:
        """Remove duplicate node IDs while preserving first-seen order."""
        seen: set[str] = set()
        result: list[str] = []
        for node in nodes:
            if node not in seen:
                seen.add(node)
                result.append(node)
        return result

    def get_errors_for_node(
        self, context: ExecutionContext, node_id: str
    ) -> list[Event]:
        """Return all error_route_taken events emitted for a specific node."""
        return [
            e
            for e in context.events
            if e.type == "error_route_taken" and e.node == node_id
        ]


__all__ = ["ErrorRouter", "NodeExecutionError"]
