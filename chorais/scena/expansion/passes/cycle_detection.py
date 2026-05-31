"""Expansion cycle detection pass for X.5.2.3."""

from __future__ import annotations

from typing import Any, Iterable, Mapping

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import ExpansionCycleError
from chorais.scena.expansion.trace import TraceEvent
from chorais.scena.validated import ValidatedExpansion


def _extract_expansion_refs(value: Any, known: set[str]) -> set[str]:
    refs: set[str] = set()
    if isinstance(value, str):
        if value in known:
            refs.add(value)
        return refs
    if isinstance(value, Mapping):
        # Common expansion reference shapes.
        for key in ("expansion", "name", "source"):
            ref = value.get(key)
            if isinstance(ref, str) and ref in known:
                refs.add(ref)
        uses = value.get("uses")
        if isinstance(uses, str) and uses in known:
            refs.add(uses)
        elif isinstance(uses, (list, tuple)):
            for item in uses:
                refs |= _extract_expansion_refs(item, known)
        for nested in value.values():
            refs |= _extract_expansion_refs(nested, known)
        return refs
    if isinstance(value, (list, tuple)):
        for item in value:
            refs |= _extract_expansion_refs(item, known)
    return refs


def _rotate_to_smallest(nodes: list[str]) -> list[str]:
    if not nodes:
        return []
    min_index = min(range(len(nodes)), key=lambda idx: nodes[idx])
    return nodes[min_index:] + nodes[:min_index]


def _canonical_cycle_key(cycle: list[str]) -> tuple[str, ...]:
    rotated = _rotate_to_smallest(cycle)
    return tuple(rotated)


def _find_simple_cycles(graph: dict[str, set[str]]) -> list[list[str]]:
    nodes = sorted(graph.keys())
    node_index = {name: idx for idx, name in enumerate(nodes)}
    seen: set[tuple[str, ...]] = set()
    cycles: list[list[str]] = []

    for start in nodes:
        start_idx = node_index[start]
        path: list[str] = [start]
        visited = {start}

        def dfs(current: str) -> None:
            for neighbor in sorted(graph.get(current, set())):
                if neighbor not in node_index:
                    continue
                if node_index[neighbor] < start_idx:
                    continue
                if neighbor == start:
                    cycle_nodes = path.copy()
                    key = _canonical_cycle_key(cycle_nodes)
                    if key not in seen:
                        seen.add(key)
                        cycles.append(list(key))
                    continue
                if neighbor in visited:
                    continue
                visited.add(neighbor)
                path.append(neighbor)
                dfs(neighbor)
                path.pop()
                visited.remove(neighbor)

        dfs(start)

    cycles.sort(key=lambda cycle: tuple(cycle))
    return cycles


def _to_cycle_paths(cycles: Iterable[list[str]]) -> list[str]:
    paths: list[str] = []
    for cycle in cycles:
        if not cycle:
            continue
        path = cycle + [cycle[0]]
        paths.append(" -> ".join(path))
    return sorted(paths)


def _contains_structural_expansion_cycle(
    cycle: list[str],
    ctx: ExpansionContext,
) -> bool:
    if not cycle:
        return False

    for stage_name in cycle:
        stage = ctx.stage_index.get(stage_name)
        if stage is not None and stage.origin.expansions:
            return True

    path = cycle + [cycle[0]]
    for idx in range(len(cycle)):
        edge = (path[idx], path[idx + 1])
        transition = ctx.transition_index.get(edge)
        if transition is not None and transition.origin.expansions:
            return True
    return False


class ExpansionCycleDetectionPass:
    name = "expansion_cycle_detection"

    def run(self, ctx: ExpansionContext) -> None:
        expansion_graph = self._build_expansion_graph(ctx)
        stage_graph = self._build_stage_graph(ctx)

        expansion_cycles = _find_simple_cycles(expansion_graph)
        stage_cycles = _find_simple_cycles(stage_graph)

        dependency_paths = _to_cycle_paths(expansion_cycles)
        structural_cycles = [
            cycle for cycle in stage_cycles if _contains_structural_expansion_cycle(cycle, ctx)
        ]
        structural_paths = _to_cycle_paths(structural_cycles)

        ctx.cycle_state["expansion_graph"] = {
            key: tuple(sorted(value)) for key, value in sorted(expansion_graph.items(), key=lambda item: item[0])
        }
        ctx.cycle_state["stage_graph"] = {
            key: tuple(sorted(value)) for key, value in sorted(stage_graph.items(), key=lambda item: item[0])
        }
        ctx.cycle_state["expansion_cycles"] = dependency_paths
        ctx.cycle_state["stage_cycles"] = structural_paths

        if dependency_paths:
            ctx.add_error(
                ExpansionCycleError(
                    code="SCENA_EXPANSION_CYCLE_DEPENDENCY",
                    message="Expansion dependency cycles detected",
                    cycle_paths=dependency_paths,
                    semantic_path="::expansion_graph",
                )
            )
            ctx.add_trace(
                TraceEvent(
                    kind="expansion_cycle_detected",
                    target_path="::expansion_graph",
                    details={"kind": "dependency", "cycle_paths": dependency_paths},
                )
            )

        if structural_paths:
            ctx.add_error(
                ExpansionCycleError(
                    code="SCENA_EXPANSION_CYCLE_STRUCTURAL",
                    message="Expansion structural cycles detected",
                    cycle_paths=structural_paths,
                    semantic_path="::stage_graph",
                )
            )
            ctx.add_trace(
                TraceEvent(
                    kind="expansion_cycle_detected",
                    target_path="::stage_graph",
                    details={"kind": "structural", "cycle_paths": structural_paths},
                )
            )

    def _build_expansion_graph(self, ctx: ExpansionContext) -> dict[str, set[str]]:
        expansions = sorted(ctx.validated.expansions, key=lambda exp: exp.name)
        known = {exp.name for exp in expansions}
        graph: dict[str, set[str]] = {exp.name: set() for exp in expansions}

        for exp in expansions:
            refs = _extract_expansion_refs(dict(exp.body), known)
            graph[exp.name] = set(sorted(refs))

        return graph

    def _build_stage_graph(self, ctx: ExpansionContext) -> dict[str, set[str]]:
        graph: dict[str, set[str]] = {name: set() for name in sorted(ctx.stage_index.keys())}

        for (from_stage, to_stage), transition in sorted(ctx.transition_index.items(), key=lambda item: item[0]):
            if from_stage not in graph:
                graph[from_stage] = set()
            if to_stage not in graph:
                graph[to_stage] = set()

            from_origin = ctx.stage_index.get(from_stage)
            to_origin = ctx.stage_index.get(to_stage)
            edge_is_expansion = bool(transition.origin.expansions)
            node_is_expansion = bool(from_origin and from_origin.origin.expansions) or bool(
                to_origin and to_origin.origin.expansions
            )

            if edge_is_expansion or node_is_expansion:
                graph[from_stage].add(to_stage)

        return graph


__all__ = ["ExpansionCycleDetectionPass"]
