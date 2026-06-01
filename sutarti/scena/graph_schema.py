from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any

from ..engine.communication.signer import CanonicalSigner
from .errors import ScenaContractError


def _freeze_edges(edges: list[dict[str, str]]) -> tuple[MappingProxyType[str, str], ...]:
    normalized: list[MappingProxyType[str, str]] = []
    for edge in sorted(edges, key=lambda item: (str(item.get("source", "")), str(item.get("transition", "")), str(item.get("target", "")))):
        source = str(edge.get("source", "")).strip()
        transition = str(edge.get("transition", "")).strip()
        target = str(edge.get("target", "")).strip()
        if not source or not transition or not target:
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="graph edges require source, transition, and target",
                details={"edge": dict(edge)},
            )
        if any(token in transition.lower() for token in ("random", "time", "uuid")):
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="graph transition contains nondeterministic token",
                details={"source": source, "transition": transition},
            )
        normalized.append(MappingProxyType({"source": source, "transition": transition, "target": target}))
    return tuple(normalized)


@dataclass(frozen=True, slots=True)
class ScenaGraphSchema:
    scena_id: str
    scena_version: str
    nodes: tuple[str, ...]
    edges: tuple[MappingProxyType[str, str], ...]
    start_node_id: str
    end_node_ids: tuple[str, ...]
    allow_cycles: bool = False
    graph_hash: str = ""
    signer: CanonicalSigner = field(default_factory=CanonicalSigner, repr=False, compare=False)

    @classmethod
    def from_definition(
        cls,
        *,
        scena_id: str,
        scena_version: str,
        nodes: list[str],
        edges: list[dict[str, str]],
        start_node_id: str,
        end_node_ids: list[str],
        allow_cycles: bool = False,
        provided_hash: str | None = None,
    ) -> "ScenaGraphSchema":
        canonical_nodes = tuple(sorted(str(node).strip() for node in nodes if str(node).strip()))
        if not canonical_nodes:
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="graph must contain nodes",
                details={"scena_id": scena_id},
            )
        if len(set(canonical_nodes)) != len(canonical_nodes):
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="graph node ids must be unique",
                details={"scena_id": scena_id},
            )
        canonical_edges = _freeze_edges(edges)
        canonical_ends = tuple(sorted(str(node).strip() for node in end_node_ids if str(node).strip()))
        start = str(start_node_id).strip()
        if not start:
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="graph start node is required",
                details={"scena_id": scena_id},
            )
        if not canonical_ends:
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="graph requires at least one end node",
                details={"scena_id": scena_id},
            )
        node_set = set(canonical_nodes)
        if start not in node_set:
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="graph start node is not defined",
                details={"start_node_id": start},
            )
        for end_node in canonical_ends:
            if end_node not in node_set:
                raise ScenaContractError(
                    code="E-SUT-SCENA-GRAPH",
                    message="graph end node is not defined",
                    details={"end_node_id": end_node},
                )
        schema = cls(
            scena_id=str(scena_id),
            scena_version=str(scena_version),
            nodes=canonical_nodes,
            edges=canonical_edges,
            start_node_id=start,
            end_node_ids=canonical_ends,
            allow_cycles=bool(allow_cycles),
            graph_hash="",
        )
        schema._validate()
        projection = schema.canonical_projection(include_hash=False)
        graph_hash = schema.signer.canonical_hash(projection, apply_redaction=False)
        if provided_hash and str(provided_hash).strip() and str(provided_hash).strip() != graph_hash:
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH-HASH",
                message="scena graph hash mismatch",
                details={"expected": graph_hash, "provided": str(provided_hash)},
            )
        return cls(
            scena_id=schema.scena_id,
            scena_version=schema.scena_version,
            nodes=schema.nodes,
            edges=schema.edges,
            start_node_id=schema.start_node_id,
            end_node_ids=schema.end_node_ids,
            allow_cycles=schema.allow_cycles,
            graph_hash=graph_hash,
            signer=schema.signer,
        )

    def _validate(self) -> None:
        adjacency: dict[str, list[str]] = {node: [] for node in self.nodes}
        edge_keys: set[tuple[str, str]] = set()
        for edge in self.edges:
            source = edge["source"]
            transition = edge["transition"]
            target = edge["target"]
            if source not in adjacency or target not in adjacency:
                raise ScenaContractError(
                    code="E-SUT-SCENA-GRAPH",
                    message="graph edge references unknown node",
                    details={"source": source, "target": target},
                )
            key = (source, transition)
            if key in edge_keys:
                raise ScenaContractError(
                    code="E-SUT-SCENA-GRAPH",
                    message="graph has ambiguous branching transition",
                    details={"source": source, "transition": transition},
                )
            edge_keys.add(key)
            adjacency[source].append(target)
        reachable = self._reachable_nodes(adjacency)
        unreachable = sorted(node for node in self.nodes if node not in reachable)
        if unreachable:
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="graph has unreachable nodes",
                details={"nodes": unreachable},
            )
        if not self.allow_cycles and self._has_cycle(adjacency):
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="graph contains cycle and cycles are not allowed",
                details={"scena_id": self.scena_id},
            )

    def _reachable_nodes(self, adjacency: dict[str, list[str]]) -> set[str]:
        queue: deque[str] = deque([self.start_node_id])
        seen: set[str] = set()
        while queue:
            node_id = queue.popleft()
            if node_id in seen:
                continue
            seen.add(node_id)
            for target in sorted(adjacency.get(node_id, [])):
                queue.append(target)
        return seen

    def _has_cycle(self, adjacency: dict[str, list[str]]) -> bool:
        visited: set[str] = set()
        active: set[str] = set()

        def dfs(node_id: str) -> bool:
            if node_id in active:
                return True
            if node_id in visited:
                return False
            visited.add(node_id)
            active.add(node_id)
            for target in sorted(adjacency.get(node_id, [])):
                if dfs(target):
                    return True
            active.remove(node_id)
            return False

        return any(dfs(node) for node in self.nodes if node not in visited)

    def edges_for_source(self, source: str) -> tuple[MappingProxyType[str, str], ...]:
        source_id = str(source)
        return tuple(edge for edge in self.edges if edge["source"] == source_id)

    def topological_order(self) -> tuple[str, ...]:
        if self.allow_cycles:
            return self.nodes
        indegree: dict[str, int] = {node: 0 for node in self.nodes}
        adjacency: dict[str, list[str]] = {node: [] for node in self.nodes}
        for edge in self.edges:
            adjacency[edge["source"]].append(edge["target"])
            indegree[edge["target"]] += 1
        queue: deque[str] = deque(sorted(node for node, degree in indegree.items() if degree == 0))
        ordered: list[str] = []
        while queue:
            node = queue.popleft()
            ordered.append(node)
            for target in sorted(adjacency[node]):
                indegree[target] -= 1
                if indegree[target] == 0:
                    queue.append(target)
        if len(ordered) != len(self.nodes):
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="topological sort failed for scena graph",
                details={"scena_id": self.scena_id},
            )
        return tuple(ordered)

    def canonical_projection(self, *, include_hash: bool = True) -> dict[str, Any]:
        projection: dict[str, Any] = {
            "scena_id": self.scena_id,
            "scena_version": self.scena_version,
            "nodes": list(self.nodes),
            "edges": [dict(edge) for edge in self.edges],
            "start_node_id": self.start_node_id,
            "end_node_ids": list(self.end_node_ids),
            "allow_cycles": self.allow_cycles,
        }
        if include_hash:
            projection["graph_hash"] = self.graph_hash
        return projection


__all__ = ["ScenaGraphSchema"]
