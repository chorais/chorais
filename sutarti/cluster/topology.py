from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
import re

from ..engine.communication.signer import CanonicalSigner
from .errors import ClusterContractError
from .metadata import ClusterMetadata
from .node_schema import ClusterNode


_ALLOWED_ROUTING_STRATEGIES = frozenset({"primary_first", "role_weighted", "stable_hash"})
_VERSION_PATTERN = re.compile(r"^\d+\.\d+(?:\.\d+)?$")


@dataclass(frozen=True, slots=True)
class ClusterEdge:
    source: str
    target: str

    @classmethod
    def from_definition(cls, definition: dict[str, Any]) -> "ClusterEdge":
        if not isinstance(definition, dict):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="cluster edge definition must be a mapping",
            )
        source = str(definition.get("source", "")).strip()
        target = str(definition.get("target", "")).strip()
        if not source or not target:
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="cluster edge source and target are required",
            )
        if any(token in source.lower() or token in target.lower() for token in ("random", "uuid", "time")):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="cluster edge contains nondeterministic token",
                details={"source": source, "target": target},
            )
        return cls(source=source, target=target)

    def canonical_projection(self) -> dict[str, str]:
        return {"source": self.source, "target": self.target}


@dataclass(frozen=True, slots=True)
class ClusterTopology:
    cluster_id: str
    cluster_version: str
    cluster_metadata: ClusterMetadata
    nodes: tuple[ClusterNode, ...]
    edges: tuple[ClusterEdge, ...]
    routing_strategy: str
    allow_cycles: bool
    cluster_hash: str
    signer: CanonicalSigner = field(default_factory=CanonicalSigner, repr=False, compare=False)

    @classmethod
    def from_definition(cls, definition: dict[str, Any]) -> "ClusterTopology":
        if not isinstance(definition, dict):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="cluster definition must be a mapping",
            )
        cluster_id = str(definition.get("cluster_id", "")).strip()
        cluster_version = str(definition.get("cluster_version", "")).strip()
        routing_strategy = str(definition.get("routing_strategy", "")).strip()
        allow_cycles = bool(definition.get("allow_cycles", False))
        if not cluster_id or not re.match(r"^[a-z][a-z0-9_.-]*$", cluster_id):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="cluster_id is invalid",
                details={"cluster_id": cluster_id},
            )
        if not cluster_version or not _VERSION_PATTERN.match(cluster_version):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="cluster_version is invalid",
                details={"cluster_version": cluster_version},
            )
        if routing_strategy not in _ALLOWED_ROUTING_STRATEGIES:
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="routing_strategy is invalid",
                details={"routing_strategy": routing_strategy},
            )
        metadata = ClusterMetadata.from_definition(definition.get("cluster_metadata", {}))
        nodes_raw = definition.get("nodes", [])
        if not isinstance(nodes_raw, list) or not nodes_raw:
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="nodes must be a non-empty list",
            )
        nodes = tuple(sorted((ClusterNode.from_definition(item) for item in nodes_raw), key=lambda item: item.node_id))
        edges_raw = definition.get("edges", [])
        if not isinstance(edges_raw, list):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="edges must be a list",
            )
        edges = tuple(sorted((ClusterEdge.from_definition(item) for item in edges_raw), key=lambda item: (item.source, item.target)))
        cls._validate_graph(nodes=nodes, edges=edges, allow_cycles=allow_cycles)
        signer = CanonicalSigner()
        projection = {
            "cluster_id": cluster_id,
            "cluster_version": cluster_version,
            "cluster_metadata": metadata.canonical_projection(),
            "nodes": [node.canonical_projection() for node in nodes],
            "edges": [edge.canonical_projection() for edge in edges],
            "routing_strategy": routing_strategy,
            "allow_cycles": allow_cycles,
        }
        cluster_hash = signer.canonical_hash(projection, apply_redaction=False)
        provided_hash = str(definition.get("cluster_hash", "")).strip()
        if provided_hash and provided_hash != cluster_hash:
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY-HASH",
                message="cluster hash mismatch",
                details={"cluster_id": cluster_id, "expected": cluster_hash, "provided": provided_hash},
            )
        return cls(
            cluster_id=cluster_id,
            cluster_version=cluster_version,
            cluster_metadata=metadata,
            nodes=nodes,
            edges=edges,
            routing_strategy=routing_strategy,
            allow_cycles=allow_cycles,
            cluster_hash=cluster_hash,
            signer=signer,
        )

    @staticmethod
    def _validate_graph(*, nodes: tuple[ClusterNode, ...], edges: tuple[ClusterEdge, ...], allow_cycles: bool) -> None:
        node_ids = {node.node_id for node in nodes}
        if len(node_ids) != len(nodes):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="cluster node ids must be unique",
            )
        role_index: dict[str, int] = {}
        for node in nodes:
            role_index[node.node_role] = role_index.get(node.node_role, 0) + 1
        if role_index.get("primary", 0) != 1:
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="cluster requires exactly one primary node",
            )
        adjacency: dict[str, list[str]] = {node_id: [] for node_id in sorted(node_ids)}
        indegree: dict[str, int] = {node_id: 0 for node_id in sorted(node_ids)}
        for edge in edges:
            if edge.source not in node_ids or edge.target not in node_ids:
                raise ClusterContractError(
                    code="E-SUT-CLUSTER-TOPOLOGY",
                    message="cluster edge references unknown node",
                    details={"source": edge.source, "target": edge.target},
                )
            adjacency[edge.source].append(edge.target)
            indegree[edge.target] += 1
        primary = next(node.node_id for node in nodes if node.node_role == "primary")
        reachable: set[str] = set()
        queue: list[str] = [primary]
        while queue:
            current = queue.pop(0)
            if current in reachable:
                continue
            reachable.add(current)
            for target in sorted(adjacency.get(current, [])):
                queue.append(target)
        unreachable = sorted(node_id for node_id in node_ids if node_id not in reachable)
        if unreachable:
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="cluster topology has unreachable nodes",
                details={"nodes": unreachable},
            )
        if allow_cycles:
            return
        visited: set[str] = set()
        active: set[str] = set()

        def _has_cycle(node_id: str) -> bool:
            if node_id in active:
                return True
            if node_id in visited:
                return False
            visited.add(node_id)
            active.add(node_id)
            for target in sorted(adjacency.get(node_id, [])):
                if _has_cycle(target):
                    return True
            active.remove(node_id)
            return False

        if any(_has_cycle(node_id) for node_id in sorted(node_ids) if node_id not in visited):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-TOPOLOGY",
                message="cluster topology contains cycle",
            )

    def node_index(self) -> dict[str, ClusterNode]:
        return {node.node_id: node for node in self.nodes}

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "cluster_id": self.cluster_id,
            "cluster_version": self.cluster_version,
            "cluster_metadata": self.cluster_metadata.canonical_projection(),
            "nodes": [node.canonical_projection() for node in self.nodes],
            "edges": [edge.canonical_projection() for edge in self.edges],
            "routing_strategy": self.routing_strategy,
            "allow_cycles": self.allow_cycles,
            "cluster_hash": self.cluster_hash,
        }


__all__ = ["ClusterEdge", "ClusterTopology"]
