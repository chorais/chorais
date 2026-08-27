from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any
import re

from ..engine.communication.signer import CanonicalSigner
from .errors import ScenaContractError
from .metadata import ScenaMetadata, thaw_value
from .nodes import ScenaNode, node_from_definition


_VERSION_PATTERN = re.compile(r"^\d+\.\d+(?:\.\d+)?$")
_ALLOWED_SCENA_TYPES = frozenset({"flow", "decision", "mapping", "orchestration"})
_ALLOWED_VISIBILITY = frozenset({"public", "private", "exported"})


def _freeze_transitions(transitions: dict[str, Any]) -> MappingProxyType[str, Any]:
    frozen: dict[str, Any] = {}
    for node_id in sorted(transitions.keys()):
        mapping = transitions[node_id]
        if not isinstance(mapping, dict) or not mapping:
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT",
                message="scena transitions must contain non-empty mappings",
                details={"node_id": node_id},
            )
        canonical: dict[str, str] = {}
        for outcome in sorted(mapping.keys()):
            outcome_key = str(outcome).strip()
            target = str(mapping[outcome]).strip()
            if not outcome_key or not target:
                raise ScenaContractError(
                    code="E-SUT-SCENA-CONTRACT",
                    message="scena transitions require non-empty outcome and target",
                    details={"node_id": node_id},
                )
            if any(token in outcome_key.lower() for token in ("random", "time", "uuid")):
                raise ScenaContractError(
                    code="E-SUT-SCENA-CONTRACT",
                    message="scena transitions contain nondeterministic outcome",
                    details={"node_id": node_id, "outcome": outcome_key},
                )
            canonical[outcome_key] = target
        frozen[str(node_id)] = MappingProxyType(canonical)
    return MappingProxyType(frozen)


@dataclass(frozen=True, slots=True)
class ScenaContract:
    scena_id: str
    scena_version: str
    scena_type: str
    scena_metadata: ScenaMetadata
    scena_nodes: tuple[ScenaNode, ...]
    scena_transitions: MappingProxyType[str, Any]
    scena_visibility: str
    scena_hash: str
    signer: CanonicalSigner = field(default_factory=CanonicalSigner, repr=False, compare=False)

    @classmethod
    def from_definition(cls, definition: dict[str, Any]) -> "ScenaContract":
        if not isinstance(definition, dict):
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT",
                message="scena definition must be a mapping",
            )
        scena_id = str(definition.get("scena_id", "")).strip()
        scena_version = str(definition.get("scena_version", "")).strip()
        scena_type = str(definition.get("scena_type", "")).strip()
        scena_visibility = str(definition.get("scena_visibility", "")).strip()
        if not scena_id or not re.match(r"^[a-z][a-z0-9_.-]*$", scena_id):
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT",
                message="scena_id is invalid",
                details={"scena_id": scena_id},
            )
        if not scena_version or not _VERSION_PATTERN.match(scena_version):
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT",
                message="scena_version is invalid",
                details={"scena_version": scena_version},
            )
        if scena_type not in _ALLOWED_SCENA_TYPES:
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT",
                message="scena_type is invalid",
                details={"scena_type": scena_type},
            )
        if scena_visibility not in _ALLOWED_VISIBILITY:
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT",
                message="scena_visibility is invalid",
                details={"scena_visibility": scena_visibility},
            )
        metadata = ScenaMetadata.from_definition(definition.get("scena_metadata", {}))
        nodes_raw = definition.get("scena_nodes", [])
        if not isinstance(nodes_raw, list) or not nodes_raw:
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT",
                message="scena_nodes must be a non-empty list",
            )
        nodes = tuple(node_from_definition(item) for item in nodes_raw)
        transitions_raw = definition.get("scena_transitions", {})
        if not isinstance(transitions_raw, dict) or not transitions_raw:
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT",
                message="scena_transitions must be a non-empty mapping",
            )
        transitions = _freeze_transitions(transitions_raw)
        cls._validate_graph(nodes, transitions)
        signer = CanonicalSigner()
        projection = {
            "scena_id": scena_id,
            "scena_version": scena_version,
            "scena_type": scena_type,
            "scena_metadata": metadata.canonical_projection(),
            "scena_nodes": [node.canonical_projection() for node in nodes],
            "scena_transitions": {node_id: thaw_value(transitions[node_id]) for node_id in sorted(transitions.keys())},
            "scena_visibility": scena_visibility,
        }
        scena_hash = signer.canonical_hash(projection, apply_redaction=False)
        provided_hash = str(definition.get("scena_hash", "")).strip()
        if provided_hash and provided_hash != scena_hash:
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT-HASH",
                message="scena contract hash mismatch",
                details={"expected": scena_hash, "provided": provided_hash},
            )
        return cls(
            scena_id=scena_id,
            scena_version=scena_version,
            scena_type=scena_type,
            scena_metadata=metadata,
            scena_nodes=nodes,
            scena_transitions=transitions,
            scena_visibility=scena_visibility,
            scena_hash=scena_hash,
            signer=signer,
        )

    @staticmethod
    def _validate_graph(nodes: tuple[ScenaNode, ...], transitions: MappingProxyType[str, Any]) -> None:
        node_ids = {node.node_id for node in nodes}
        start_nodes = [node for node in nodes if node.node_type == "start"]
        end_nodes = [node for node in nodes if node.node_type == "end"]
        if len(start_nodes) != 1 or len(end_nodes) != 1:
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT",
                message="scena requires exactly one start node and one end node",
            )
        if len(node_ids) != len(nodes):
            raise ScenaContractError(
                code="E-SUT-SCENA-CONTRACT",
                message="scena node ids must be unique",
            )

        adjacency: dict[str, list[str]] = {node.node_id: [] for node in nodes}
        for source_node_id in transitions.keys():
            source = str(source_node_id)
            if source not in node_ids:
                raise ScenaContractError(
                    code="E-SUT-SCENA-CONTRACT",
                    message="scena transitions reference unknown source node",
                    details={"node_id": source},
                )
            for target in transitions[source_node_id].values():
                target_node_id = str(target)
                if target_node_id not in node_ids:
                    raise ScenaContractError(
                        code="E-SUT-SCENA-CONTRACT",
                        message="scena transition targets unknown node",
                        details={"node_id": source, "target": target_node_id},
                    )
                adjacency[source].append(target_node_id)

        start_node_id = start_nodes[0].node_id
        reachable: set[str] = set()
        queue: list[str] = [start_node_id]
        while queue:
            current = queue.pop(0)
            if current in reachable:
                continue
            reachable.add(current)
            for target in sorted(adjacency.get(current, [])):
                queue.append(target)
        unreachable_nodes = sorted(node_id for node_id in node_ids if node_id not in reachable)
        if unreachable_nodes:
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="scena graph has unreachable nodes",
                details={"nodes": unreachable_nodes},
            )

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

        if any(_has_cycle(node.node_id) for node in nodes if node.node_id not in visited):
            raise ScenaContractError(
                code="E-SUT-SCENA-GRAPH",
                message="scena graph contains cycle",
            )

        for node in nodes:
            if node.node_type == "end":
                if node.node_id in transitions:
                    raise ScenaContractError(
                        code="E-SUT-SCENA-CONTRACT",
                        message="end node must not define transitions",
                        details={"node_id": node.node_id},
                    )
                continue
            node_transitions = transitions.get(node.node_id)
            if node_transitions is None:
                raise ScenaContractError(
                    code="E-SUT-SCENA-CONTRACT",
                    message="node transitions are missing",
                    details={"node_id": node.node_id},
                )

    def node_index(self) -> dict[str, ScenaNode]:
        return {node.node_id: node for node in self.scena_nodes}

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "scena_id": self.scena_id,
            "scena_version": self.scena_version,
            "scena_type": self.scena_type,
            "scena_metadata": self.scena_metadata.canonical_projection(),
            "scena_nodes": [node.canonical_projection() for node in self.scena_nodes],
            "scena_transitions": {node_id: thaw_value(self.scena_transitions[node_id]) for node_id in sorted(self.scena_transitions.keys())},
            "scena_visibility": self.scena_visibility,
            "scena_hash": self.scena_hash,
        }


__all__ = ["ScenaContract"]
