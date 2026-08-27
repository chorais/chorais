from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any
import re

from ..engine.communication.signer import CanonicalSigner
from .errors import ClusterContractError
from .metadata import thaw_value


_ALLOWED_NODE_ROLES = frozenset({"primary", "secondary", "worker", "gateway"})


def _freeze_value(value: Any) -> Any:
    if isinstance(value, dict):
        return MappingProxyType({str(key): _freeze_value(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))})
    if isinstance(value, list):
        return tuple(_freeze_value(item) for item in value)
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    raise ClusterContractError(
        code="E-SUT-CLUSTER-NODE",
        message="cluster node metadata contains non-canonical value",
        details={"type": type(value).__name__},
    )


@dataclass(frozen=True, slots=True)
class ClusterNode:
    node_id: str
    node_role: str
    node_capabilities: tuple[str, ...]
    node_constraints: tuple[str, ...]
    node_metadata: MappingProxyType[str, Any]
    node_hash: str
    signer: CanonicalSigner = field(default_factory=CanonicalSigner, repr=False, compare=False)

    @classmethod
    def from_definition(cls, definition: dict[str, Any]) -> "ClusterNode":
        if not isinstance(definition, dict):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-NODE",
                message="cluster node definition must be a mapping",
            )
        node_id = str(definition.get("node_id", "")).strip()
        if not node_id or not re.match(r"^[a-z][a-z0-9_.-]*$", node_id):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-NODE",
                message="node_id is invalid",
                details={"node_id": node_id},
            )
        node_role = str(definition.get("node_role", "")).strip()
        if node_role not in _ALLOWED_NODE_ROLES:
            raise ClusterContractError(
                code="E-SUT-CLUSTER-NODE",
                message="node_role is invalid",
                details={"node_role": node_role},
            )
        node_capabilities = cls._normalize_string_list(definition.get("node_capabilities", []), field_name="node_capabilities")
        node_constraints = cls._normalize_string_list(definition.get("node_constraints", []), field_name="node_constraints")
        node_metadata_raw = definition.get("node_metadata", {})
        if not isinstance(node_metadata_raw, dict):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-NODE",
                message="node_metadata must be a mapping",
            )
        cls._validate_node_metadata(node_metadata_raw)
        node_metadata = _freeze_value(node_metadata_raw)
        signer = CanonicalSigner()
        projection = {
            "node_id": node_id,
            "node_role": node_role,
            "node_capabilities": list(node_capabilities),
            "node_constraints": list(node_constraints),
            "node_metadata": thaw_value(node_metadata),
        }
        node_hash = signer.canonical_hash(projection, apply_redaction=False)
        provided_hash = str(definition.get("node_hash", "")).strip()
        if provided_hash and provided_hash != node_hash:
            raise ClusterContractError(
                code="E-SUT-CLUSTER-NODE-HASH",
                message="cluster node hash mismatch",
                details={"node_id": node_id, "expected": node_hash, "provided": provided_hash},
            )
        return cls(
            node_id=node_id,
            node_role=node_role,
            node_capabilities=node_capabilities,
            node_constraints=node_constraints,
            node_metadata=node_metadata,
            node_hash=node_hash,
            signer=signer,
        )

    @staticmethod
    def _normalize_string_list(value: Any, *, field_name: str) -> tuple[str, ...]:
        if not isinstance(value, list):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-NODE",
                message=f"{field_name} must be a list",
            )
        return tuple(sorted(str(item).strip() for item in value if str(item).strip()))

    @staticmethod
    def _validate_node_metadata(metadata: dict[str, Any]) -> None:
        forbidden = ("random", "uuid", "nonce", "entropy", "wallclock", "timestamp")
        queue: list[Any] = [metadata]
        while queue:
            current = queue.pop(0)
            if isinstance(current, dict):
                for key, value in current.items():
                    lowered = str(key).lower()
                    if any(token in lowered for token in forbidden):
                        raise ClusterContractError(
                            code="E-SUT-CLUSTER-NODE",
                            message="cluster node metadata contains nondeterministic field",
                            details={"field": str(key)},
                        )
                    queue.append(value)
            elif isinstance(current, list):
                queue.extend(current)
            elif isinstance(current, str):
                lowered = current.lower()
                if any(token in lowered for token in forbidden):
                    raise ClusterContractError(
                        code="E-SUT-CLUSTER-NODE",
                        message="cluster node metadata contains nondeterministic token",
                        details={"value": current},
                    )

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "node_id": self.node_id,
            "node_role": self.node_role,
            "node_capabilities": list(self.node_capabilities),
            "node_constraints": list(self.node_constraints),
            "node_metadata": thaw_value(self.node_metadata),
            "node_hash": self.node_hash,
        }


__all__ = ["ClusterNode"]
