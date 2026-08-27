from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any

from ..engine.communication.signer import CanonicalSigner
from .errors import IRContractError
from .metadata import IRMetadata, _freeze_value, _thaw_value

_VERSION_PATTERN = __import__("re").compile(r"^\d+\.\d+(?:\.\d+)?$")
_ALLOWED_IR_TYPES = frozenset({"mapping", "transform", "orchestration", "persona-call", "scena-call"})
_ALLOWED_VISIBILITY = frozenset({"public", "private", "exported"})
_ALLOWED_NODE_TYPES = frozenset({"start", "end", "mapping", "transform", "orchestration", "persona-call", "scena-call", "decision", "error"})


def _contains_forbidden(value: str) -> bool:
    lowered = value.lower()
    return any(token in lowered for token in ("random", "time", "uuid"))


def _freeze_nodes(nodes: list[dict[str, Any]]) -> tuple["IRNode", ...]:
    frozen: list[IRNode] = []
    for item in sorted(nodes, key=lambda entry: str(entry.get("node_id", ""))):
        node_id = str(item.get("node_id", "")).strip()
        node_type = str(item.get("node_type", "")).strip()
        node_metadata = item.get("node_metadata", {})
        if not node_id or not node_type:
            raise IRContractError(
                code="E-SUT-IR-SCHEMA",
                message="ir node requires node_id and node_type",
                details={"node": dict(item)},
            )
        if node_type not in _ALLOWED_NODE_TYPES:
            raise IRContractError(
                code="E-SUT-IR-SCHEMA",
                message="ir node type is invalid",
                details={"node_id": node_id, "node_type": node_type},
            )
        if _contains_forbidden(node_id) or _contains_forbidden(node_type):
            raise IRContractError(
                code="E-SUT-IR-SCHEMA",
                message="ir node contains nondeterministic token",
                details={"node_id": node_id, "node_type": node_type},
            )
        if not isinstance(node_metadata, dict):
            raise IRContractError(
                code="E-SUT-IR-SCHEMA",
                message="ir node metadata must be a mapping",
                details={"node_id": node_id},
            )
        frozen.append(IRNode(node_id=node_id, node_type=node_type, node_metadata=_freeze_value(node_metadata)))
    return tuple(frozen)


def _freeze_edges(edges: list[dict[str, Any]]) -> tuple["IREdge", ...]:
    frozen: list[IREdge] = []
    for item in sorted(edges, key=lambda entry: (str(entry.get("source", "")), str(entry.get("transition", "")), str(entry.get("target", "")))):
        source = str(item.get("source", "")).strip()
        transition = str(item.get("transition", "")).strip()
        target = str(item.get("target", "")).strip()
        if not source or not transition or not target:
            raise IRContractError(
                code="E-SUT-IR-SCHEMA",
                message="ir edge requires source, transition, and target",
                details={"edge": dict(item)},
            )
        if _contains_forbidden(transition):
            raise IRContractError(
                code="E-SUT-IR-SCHEMA",
                message="ir transition contains nondeterministic token",
                details={"source": source, "transition": transition},
            )
        frozen.append(IREdge(source=source, transition=transition, target=target))
    return tuple(frozen)


@dataclass(frozen=True, slots=True)
class IRNode:
    node_id: str
    node_type: str
    node_metadata: MappingProxyType[str, Any]

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "node_id": self.node_id,
            "node_type": self.node_type,
            "node_metadata": _thaw_value(self.node_metadata),
        }


@dataclass(frozen=True, slots=True)
class IREdge:
    source: str
    transition: str
    target: str

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "source": self.source,
            "transition": self.transition,
            "target": self.target,
        }


@dataclass(frozen=True, slots=True)
class IRSchema:
    ir_id: str
    ir_version: str
    ir_type: str
    ir_metadata: IRMetadata
    ir_nodes: tuple[IRNode, ...]
    ir_edges: tuple[IREdge, ...]
    ir_payload: MappingProxyType[str, Any]
    ir_visibility: str
    ir_hash: str
    signer: CanonicalSigner = field(default_factory=CanonicalSigner, repr=False, compare=False)

    @classmethod
    def from_definition(cls, definition: dict[str, Any]) -> "IRSchema":
        if not isinstance(definition, dict):
            raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir definition must be a mapping")
        ir_id = str(definition.get("ir_id", "")).strip()
        ir_version = str(definition.get("ir_version", "")).strip()
        ir_type = str(definition.get("ir_type", "")).strip()
        ir_visibility = str(definition.get("ir_visibility", "")).strip()
        if not ir_id or not __import__("re").match(r"^[a-z][a-z0-9_.-]*$", ir_id):
            raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir_id is invalid", details={"ir_id": ir_id})
        if not ir_version or not _VERSION_PATTERN.match(ir_version):
            raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir_version is invalid", details={"ir_version": ir_version})
        if ir_type not in _ALLOWED_IR_TYPES:
            raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir_type is invalid", details={"ir_type": ir_type})
        if ir_visibility not in _ALLOWED_VISIBILITY:
            raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir_visibility is invalid", details={"ir_visibility": ir_visibility})
        metadata = IRMetadata.from_definition(definition.get("ir_metadata", {}))
        nodes_raw = definition.get("ir_nodes", [])
        edges_raw = definition.get("ir_edges", [])
        payload_raw = definition.get("ir_payload", {})
        if not isinstance(nodes_raw, list) or not nodes_raw:
            raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir_nodes must be a non-empty list")
        if not isinstance(edges_raw, list) or not edges_raw:
            raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir_edges must be a non-empty list")
        if not isinstance(payload_raw, dict):
            raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir_payload must be a mapping")
        nodes = _freeze_nodes(nodes_raw)
        edges = _freeze_edges(edges_raw)
        schema = cls(
            ir_id=ir_id,
            ir_version=ir_version,
            ir_type=ir_type,
            ir_metadata=metadata,
            ir_nodes=nodes,
            ir_edges=edges,
            ir_payload=_freeze_value(payload_raw),
            ir_visibility=ir_visibility,
            ir_hash="",
        )
        schema._validate()
        projection = schema.canonical_projection(include_hash=False)
        ir_hash = schema.signer.canonical_hash(projection, apply_redaction=False)
        provided_hash = str(definition.get("ir_hash", "")).strip()
        if provided_hash and provided_hash != ir_hash:
            raise IRContractError(
                code="E-SUT-IR-HASH",
                message="ir hash mismatch",
                details={"expected": ir_hash, "provided": provided_hash},
            )
        return cls(
            ir_id=schema.ir_id,
            ir_version=schema.ir_version,
            ir_type=schema.ir_type,
            ir_metadata=schema.ir_metadata,
            ir_nodes=schema.ir_nodes,
            ir_edges=schema.ir_edges,
            ir_payload=schema.ir_payload,
            ir_visibility=schema.ir_visibility,
            ir_hash=ir_hash,
            signer=schema.signer,
        )

    def _validate(self) -> None:
        node_ids = {node.node_id for node in self.ir_nodes}
        start_nodes = [node for node in self.ir_nodes if node.node_type == "start"]
        end_nodes = [node for node in self.ir_nodes if node.node_type == "end"]
        if len(start_nodes) != 1 or len(end_nodes) != 1:
            raise IRContractError(
                code="E-SUT-IR-SCHEMA",
                message="ir requires exactly one start node and one end node",
            )
        if len(node_ids) != len(self.ir_nodes):
            raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir node ids must be unique")
        adjacency: dict[str, list[str]] = {node.node_id: [] for node in self.ir_nodes}
        transition_keys: set[tuple[str, str]] = set()
        for edge in self.ir_edges:
            if edge.source not in node_ids or edge.target not in node_ids:
                raise IRContractError(
                    code="E-SUT-IR-SCHEMA",
                    message="ir edge references unknown node",
                    details={"source": edge.source, "target": edge.target},
                )
            key = (edge.source, edge.transition)
            if key in transition_keys:
                raise IRContractError(
                    code="E-SUT-IR-SCHEMA",
                    message="ir has ambiguous transition",
                    details={"source": edge.source, "transition": edge.transition},
                )
            transition_keys.add(key)
            adjacency[edge.source].append(edge.target)
        reachable = self._reachable_nodes(adjacency)
        unreachable = sorted(node_id for node_id in node_ids if node_id not in reachable)
        if unreachable:
            raise IRContractError(
                code="E-SUT-IR-SCHEMA",
                message="ir has unreachable nodes",
                details={"nodes": unreachable},
            )
        if self._has_cycle(adjacency):
            raise IRContractError(
                code="E-SUT-IR-SCHEMA",
                message="ir contains cycle",
                details={"ir_id": self.ir_id},
            )
        self._scan_tokens(self.ir_payload)

    def _reachable_nodes(self, adjacency: dict[str, list[str]]) -> set[str]:
        queue: deque[str] = deque([node.node_id for node in self.ir_nodes if node.node_type == "start"])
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

        return any(dfs(node.node_id) for node in self.ir_nodes if node.node_id not in visited)

    def _scan_tokens(self, value: Any) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                if _contains_forbidden(str(key)):
                    raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir payload contains nondeterministic token", details={"field": key})
                self._scan_tokens(item)
            return
        if isinstance(value, list):
            for item in value:
                self._scan_tokens(item)
            return
        if isinstance(value, tuple):
            for item in value:
                self._scan_tokens(item)
            return
        if isinstance(value, str) and _contains_forbidden(value):
            raise IRContractError(code="E-SUT-IR-SCHEMA", message="ir payload contains nondeterministic token", details={"value": value})

    def canonical_projection(self, *, include_hash: bool = True) -> dict[str, Any]:
        projection = {
            "ir_id": self.ir_id,
            "ir_version": self.ir_version,
            "ir_type": self.ir_type,
            "ir_metadata": self.ir_metadata.canonical_projection(),
            "ir_nodes": [node.canonical_projection() for node in self.ir_nodes],
            "ir_edges": [edge.canonical_projection() for edge in self.ir_edges],
            "ir_payload": _thaw_value(self.ir_payload),
            "ir_visibility": self.ir_visibility,
        }
        if include_hash:
            projection["ir_hash"] = self.ir_hash
        return projection

    def recompute_hash(self) -> "IRSchema":
        return IRSchema.from_definition(self.canonical_projection(include_hash=False))


__all__ = ["IRSchema", "IRNode", "IREdge"]
