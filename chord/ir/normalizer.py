"""Graph normalization for EffectiveAssemblyIR (Task 5)."""

from __future__ import annotations

import copy
import heapq
import re

from chord.ir.types import (
    EdgeIR,
    EffectiveAssemblyIR,
    ErrorRouteIR,
    EventRouteIR,
    NormalizedGraph,
    ValueIR,
)


class GraphNormalizationError(Exception):
    pass


class UnknownGraphNodeError(GraphNormalizationError):
    pass


class UnknownEventRouteTargetError(GraphNormalizationError):
    pass


class UnknownErrorRouteTargetError(GraphNormalizationError):
    pass


class InvalidEventRouteNameError(GraphNormalizationError):
    pass


class GraphCycleError(GraphNormalizationError):
    def __init__(self, cycles: list[list[str]]):
        self.cycles = cycles
        super().__init__(f"Detected graph cycles: {cycles}")


class DegenerateGraphError(GraphNormalizationError):
    pass


class IsolatedGraphNodeError(GraphNormalizationError):
    def __init__(self, nodes: list[str]):
        self.nodes = nodes
        super().__init__(f"Isolated graph nodes: {nodes}")


class UnreachableGraphNodeError(GraphNormalizationError):
    def __init__(self, nodes: list[str]):
        self.nodes = nodes
        super().__init__(f"Unreachable graph nodes: {nodes}")


class NodeReadinessError(GraphNormalizationError):
    def __init__(self, failures: dict[str, list[str]]):
        self.failures = failures
        super().__init__(f"Node readiness validation failed: {failures}")


class GraphNormalizer:
    """Top-level normalizer for EffectiveAssemblyIR graph structures.

    Task 5.1 skeleton responsibilities:
    - hold effective IR input
    - expose normalize() entrypoint
    - produce deterministic normalized graph structure
    """

    def __init__(self, effective_ir: EffectiveAssemblyIR):
        self.effective_ir = effective_ir

    def _validate_graph_node_existence(
        self,
        node_ids: set[str],
    ) -> None:
        for edge in self.effective_ir.graph.edges:
            if edge.source not in node_ids:
                raise UnknownGraphNodeError(
                    f"Unknown edge source node '{edge.source}'"
                )
            if edge.target not in node_ids:
                raise UnknownGraphNodeError(
                    f"Unknown edge target node '{edge.target}'"
                )

        for route in self.effective_ir.graph.event_routes:
            if route.target not in node_ids:
                raise UnknownEventRouteTargetError(
                    f"Unknown event route target node '{route.target}' for event '{route.event}'"
                )

        for route in self.effective_ir.graph.error_routes:
            if route.target not in node_ids:
                raise UnknownErrorRouteTargetError(
                    f"Unknown error route target node '{route.target}'"
                )
            if route.source != "any" and route.source not in node_ids:
                raise UnknownGraphNodeError(
                    f"Unknown error route source node '{route.source}'"
                )

    def _canonicalize_event_name(self, event_name: str) -> str:
        canonical = event_name.strip().lower()
        if not canonical:
            raise InvalidEventRouteNameError("Event route event name must be non-empty")

        for part in canonical.split("."):
            if not part:
                raise InvalidEventRouteNameError(
                    f"Invalid event route name '{event_name}': empty segment"
                )
            if re.fullmatch(r"[a-z_][a-z0-9_]*", part) is None:
                raise InvalidEventRouteNameError(
                    f"Invalid event route name '{event_name}': segment '{part}' is not a valid identifier"
                )

        return canonical

    def _build_adjacency(self, nodes: list[str], edges: list[EdgeIR]) -> dict[str, list[str]]:
        adjacency: dict[str, list[str]] = {node_id: [] for node_id in nodes}
        for edge in edges:
            if edge.source in adjacency:
                adjacency[edge.source].append(edge.target)
        return adjacency

    def _build_reverse_adjacency(
        self,
        nodes: list[str],
        edges: list[EdgeIR],
    ) -> dict[str, list[str]]:
        reverse: dict[str, list[str]] = {node_id: [] for node_id in nodes}
        for edge in edges:
            if edge.target in reverse:
                reverse[edge.target].append(edge.source)
        return reverse

    def build_adjacency(self) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
        """Build directional adjacency maps from graph edges only.

        Returns:
            tuple of (adjacency, reverse_adjacency), where both maps include all nodes,
            including isolated nodes with empty neighbor lists.
        """
        nodes = list(self.effective_ir.nodes.keys())
        self._validate_graph_node_existence(set(nodes))
        edges = self.effective_ir.graph.edges

        adjacency = self._build_adjacency(nodes, edges)
        reverse_adjacency = self._build_reverse_adjacency(nodes, edges)
        return adjacency, reverse_adjacency

    def normalize_event_routes(self) -> list[EventRouteIR]:
        """Normalize event routes into canonical execution form.

        Rules:
        - validate event names
        - validate source nodes
        - validate target nodes
        - canonicalize event names to lowercase
        - deduplicate identical routes
        - sort deterministically by (source, event, target)
        """
        known_node_ids = set(self.effective_ir.nodes.keys())
        normalized_keys: set[tuple[str, str, str]] = set()

        for route in self.effective_ir.graph.event_routes:
            if route.source != "any" and route.source not in known_node_ids:
                raise UnknownGraphNodeError(
                    f"Unknown event route source node '{route.source}'"
                )
            canonical_event = self._canonicalize_event_name(route.event)
            if route.target not in known_node_ids:
                raise UnknownEventRouteTargetError(
                    f"Unknown event route target node '{route.target}' for event '{route.event}'"
                )
            normalized_keys.add((route.source, canonical_event, route.target))

        return [
            EventRouteIR(source=source, event=event, target=target)
            for source, event, target in sorted(normalized_keys)
        ]

    def normalize_error_routes(self) -> list[ErrorRouteIR]:
        """Normalize error routes into canonical execution form.

        Rules:
        - validate source ('any' or known node id)
        - validate target node
        - deduplicate identical routes
        - sort deterministically by (source, target)
        """
        known_node_ids = set(self.effective_ir.nodes.keys())
        normalized_keys: set[tuple[str, str]] = set()

        for route in self.effective_ir.graph.error_routes:
            if route.source != "any" and route.source not in known_node_ids:
                raise UnknownGraphNodeError(
                    f"Unknown error route source node '{route.source}'"
                )
            if route.target not in known_node_ids:
                raise UnknownErrorRouteTargetError(
                    f"Unknown error route target node '{route.target}'"
                )
            normalized_keys.add((route.source, route.target))

        return [
            ErrorRouteIR(source=source, target=target)
            for source, target in sorted(normalized_keys)
        ]

    def detect_cycles(self, adjacency: dict[str, list[str]]) -> list[list[str]]:
        """Detect all directed cycles in the adjacency graph.

        Returns full cycle paths where the start node is repeated at the end,
        e.g. ["a", "b", "c", "a"].
        """
        cycles: set[tuple[str, ...]] = set()
        nodes = sorted(adjacency.keys())

        def canonicalize_cycle(path: list[str]) -> tuple[str, ...]:
            # path is [n0, n1, ..., nk, n0]
            ring = path[:-1]
            n = len(ring)
            rotations = [tuple(ring[i:] + ring[:i]) for i in range(n)]
            best = min(rotations)
            return best + (best[0],)

        def dfs(start: str, current: str, path: list[str], in_path: set[str]) -> None:
            for neighbor in adjacency.get(current, []):
                if neighbor == start:
                    cycle_path = path + [start]
                    cycles.add(canonicalize_cycle(cycle_path))
                    continue
                if neighbor in in_path:
                    continue
                if neighbor < start:
                    # Prevent duplicate cycle discovery from lower lexical starts.
                    continue
                dfs(start, neighbor, path + [neighbor], in_path | {neighbor})

        for start in nodes:
            dfs(start, start, [start], {start})

        return [list(cycle) for cycle in sorted(cycles)]

    def compute_execution_order(self, adjacency: dict[str, list[str]]) -> list[str]:
        """Compute deterministic topological order using Kahn's algorithm.

        Uses lexicographic tie-breaking to ensure stable ordering across identical
        input graphs. Raises GraphCycleError when no valid topological order exists.
        """
        indegree: dict[str, int] = {node: 0 for node in adjacency}
        for source in adjacency:
            for target in adjacency[source]:
                indegree[target] += 1

        ready: list[str] = [node for node, degree in indegree.items() if degree == 0]
        heapq.heapify(ready)

        order: list[str] = []
        while ready:
            node = heapq.heappop(ready)
            order.append(node)
            for neighbor in adjacency.get(node, []):
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    heapq.heappush(ready, neighbor)

        if len(order) != len(adjacency):
            cycles = self.detect_cycles(adjacency)
            raise GraphCycleError(cycles)

        return order

    def validate_graph_connectivity(
        self,
        adjacency: dict[str, list[str]],
        reverse_adjacency: dict[str, list[str]],
        event_routes: list[EventRouteIR],
    ) -> None:
        """Validate graph connectivity and non-degenerate execution shape.

        Rules:
        - at least one node is reachable from at least one root
        - isolated nodes are rejected
        - unreachable nodes are rejected

        Root selection:
        - roots are nodes with indegree 0
        """
        _ = event_routes
        if not adjacency:
            raise DegenerateGraphError("Graph must contain at least one node")

        roots = sorted(
            node for node, predecessors in reverse_adjacency.items() if not predecessors
        )

        if not roots:
            raise DegenerateGraphError("Graph has no execution roots")

        visited: set[str] = set()
        stack: list[str] = list(roots)
        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            stack.extend(adjacency.get(node, []))

        if not visited:
            raise DegenerateGraphError("No nodes are reachable from execution roots")

        isolated_nodes = sorted(
            node
            for node in adjacency
            if not adjacency[node] and not reverse_adjacency.get(node, [])
        )
        if isolated_nodes:
            raise IsolatedGraphNodeError(isolated_nodes)

        unreachable_nodes = sorted(node for node in adjacency if node not in visited)
        if unreachable_nodes:
            raise UnreachableGraphNodeError(unreachable_nodes)

    def validate_node_readiness(self) -> None:
        """Validate node readiness preconditions for execution.

        Readiness checks:
        - required node blocks are dict-like: args/providers/models/memory
        - block keys are non-empty strings
        - block values are ValueIR instances
        """
        failures: dict[str, list[str]] = {}
        required_blocks = ("args", "providers", "models", "memory")

        for node_id, node in sorted(self.effective_ir.nodes.items()):
            node_failures: list[str] = []
            for block_name in required_blocks:
                block = getattr(node, block_name, None)
                if not isinstance(block, dict):
                    node_failures.append(f"{block_name} must be dict")
                    continue

                for key, value in block.items():
                    if not isinstance(key, str) or not key.strip():
                        node_failures.append(
                            f"{block_name} contains invalid key: {key!r}"
                        )
                    if not isinstance(value, ValueIR):
                        node_failures.append(
                            f"{block_name}.{key} must be ValueIR (got {type(value).__name__})"
                        )

            if node_failures:
                failures[node_id] = node_failures

        if failures:
            raise NodeReadinessError(failures)

    def normalize(self, strict_connectivity: bool = True) -> NormalizedGraph:
        """Produce a normalized graph artifact from effective assembly graph state."""
        nodes = list(self.effective_ir.nodes.keys())
        self._validate_graph_node_existence(set(nodes))

        edges = copy.deepcopy(self.effective_ir.graph.edges)
        adjacency, reverse_adjacency = self.build_adjacency()
        cycles = self.detect_cycles(adjacency)
        if cycles:
            raise GraphCycleError(cycles)

        execution_order = self.compute_execution_order(adjacency)

        event_routes = self.normalize_event_routes()
        error_routes = self.normalize_error_routes()
        self.validate_node_readiness()
        if strict_connectivity:
            self.validate_graph_connectivity(adjacency, reverse_adjacency, event_routes)

        return NormalizedGraph(
            nodes=execution_order,
            edges=edges,
            event_routes=event_routes,
            error_routes=error_routes,
            adjacency=adjacency,
            reverse_adjacency=reverse_adjacency,
        )


__all__ = [
    "DegenerateGraphError",
    "GraphCycleError",
    "GraphNormalizer",
    "GraphNormalizationError",
    "InvalidEventRouteNameError",
    "IsolatedGraphNodeError",
    "NodeReadinessError",
    "UnreachableGraphNodeError",
    "UnknownErrorRouteTargetError",
    "UnknownEventRouteTargetError",
    "UnknownGraphNodeError",
]
