from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from chord.errors import ChordIRError


def topological_sort_graph(nodes: tuple[str, ...], edges: tuple[tuple[str, str], ...]) -> list[str]:
    """Deterministic topological sort (Kahn's algorithm with sorted queues)."""
    in_degree: dict[str, int] = {node: 0 for node in nodes}
    adjacency: dict[str, list[str]] = {node: [] for node in nodes}
    for src, dst in edges:
        if src in adjacency and dst in in_degree:
            adjacency[src].append(dst)
            in_degree[dst] += 1

    queue = sorted(node for node, degree in in_degree.items() if degree == 0)
    result: list[str] = []
    while queue:
        node = queue.pop(0)
        result.append(node)
        for neighbor in sorted(adjacency.get(node, [])):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
                queue.sort()

    for node in sorted(nodes):
        if node not in result:
            result.append(node)
    return result


def validate_chorus_runtime_graph(canonical: Any) -> None:
    node_set = set(canonical.orchestration_graph.nodes)
    invalid_edges = sorted(
        {
            ref
            for src, dst in canonical.orchestration_graph.edges
            for ref in (src, dst)
            if ref not in node_set
        }
    )
    if invalid_edges:
        refs = ", ".join(invalid_edges)
        raise ChordIRError(f"Chorus graph contains edges to unknown nodes: {refs}")

    valid_nodes = set(canonical.persona_members) | set(canonical.cluster_members) | set(canonical.assembly_keys)
    unknown_nodes = sorted(node for node in canonical.orchestration_graph.nodes if node not in valid_nodes)
    if unknown_nodes:
        refs = ", ".join(unknown_nodes)
        raise ChordIRError(f"Chorus graph contains unknown nodes that are not members or assemblies: {refs}")


def is_gated_off(node_id: str, schedule_surface: Mapping[str, Any]) -> bool:
    gating = schedule_surface.get("gating")
    if not isinstance(gating, Mapping):
        return False
    mode = gating.get("mode")
    target = gating.get("target")
    if mode in {"never", "disabled"} and (target is None or target == node_id):
        return True
    return False


def build_chorus_execution_trace(
    canonical: Any,
    execution_plan: tuple[str, ...],
) -> tuple[Mapping[str, Any], ...]:
    incoming_by_node: dict[str, list[str]] = {node: [] for node in canonical.orchestration_graph.nodes}
    for src, dst in canonical.orchestration_graph.edges:
        if dst in incoming_by_node:
            incoming_by_node[dst].append(src)

    trace: list[Mapping[str, Any]] = []
    for order, node_id in enumerate(execution_plan):
        gated_off = is_gated_off(node_id, canonical.metadata.schedule)
        trace.append(
            {
                "order": order,
                "node": node_id,
                "node_kind": (
                    "persona"
                    if node_id in canonical.persona_members
                    else "cluster" if node_id in canonical.cluster_members else "assembly"
                ),
                "inputs_from": tuple(sorted(incoming_by_node.get(node_id, []))),
                "status": "skipped" if gated_off else "executed",
                "output_ref": f"{canonical.chorus_id}:{node_id}:out",
            }
        )
    return tuple(trace)


# Backward-compatible aliases for monolith naming style.
_topological_sort_graph = topological_sort_graph
_validate_chorus_runtime_graph = validate_chorus_runtime_graph
_is_gated_off = is_gated_off
_build_chorus_execution_trace = build_chorus_execution_trace

__all__ = [
    "topological_sort_graph",
    "validate_chorus_runtime_graph",
    "is_gated_off",
    "build_chorus_execution_trace",
    "_topological_sort_graph",
    "_validate_chorus_runtime_graph",
    "_is_gated_off",
    "_build_chorus_execution_trace",
]
