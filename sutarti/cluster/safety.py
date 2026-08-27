from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
import re

from .errors import ClusterSafetyError
from .topology import ClusterTopology


@dataclass(slots=True)
class ClusterSafetyEnforcer:
    allowed_visibility: frozenset[str] = field(default_factory=lambda: frozenset({"public", "exported", "explicit_export"}))
    forbidden_tokens: tuple[str, ...] = ("secret", "token", "password", "signature", "random", "uuid", "time")

    def enforce_topology(self, topology: ClusterTopology) -> None:
        metadata = topology.cluster_metadata.canonical_projection()
        visibility = dict(metadata.get("cluster_telemetry_metadata", {}).get("visibility", {})) if isinstance(metadata.get("cluster_telemetry_metadata", {}), dict) else {}
        mode = str(visibility.get("mode", "public"))
        exported = bool(visibility.get("exported", True))
        if mode not in self.allowed_visibility or not exported:
            raise ClusterSafetyError(
                code="E-SUT-CLUSTER-SAFETY-VISIBILITY",
                message="cluster visibility is not permitted",
                details={"mode": mode, "exported": exported},
            )
        self._scan_tokens(metadata)
        for node in topology.nodes:
            projection = node.canonical_projection()
            self._scan_tokens(projection.get("node_metadata", {}))
            if "deterministic_only" not in node.node_constraints:
                raise ClusterSafetyError(
                    code="E-SUT-CLUSTER-SAFETY-NODE",
                    message="cluster node must enforce deterministic_only constraint",
                    details={"node_id": node.node_id},
                )

    def enforce_request(self, request: dict[str, Any]) -> None:
        if not isinstance(request, dict):
            raise ClusterSafetyError(
                code="E-SUT-CLUSTER-SAFETY-REQUEST",
                message="cluster request must be a mapping",
            )
        metadata = dict(request.get("metadata", {})) if isinstance(request.get("metadata", {}), dict) else {}
        self._scan_tokens(metadata)
        visibility = dict(metadata.get("visibility", {})) if isinstance(metadata.get("visibility", {}), dict) else {}
        mode = str(visibility.get("mode", "public"))
        exported = bool(visibility.get("exported", True))
        if mode not in self.allowed_visibility or not exported:
            raise ClusterSafetyError(
                code="E-SUT-CLUSTER-SAFETY-REQUEST",
                message="cluster request visibility is not permitted",
                details={"mode": mode, "exported": exported},
            )

    def enforce_compatibility(self, *, request: dict[str, Any], node_capabilities: tuple[str, ...]) -> None:
        needs_persona = bool(str(request.get("persona_id", "")).strip())
        needs_scena = bool(str(request.get("scena_id", "")).strip())
        needs_ir = bool(str(request.get("ir_id", "")).strip())
        caps = set(node_capabilities)
        if needs_persona and "execute_persona" not in caps and "execute" not in caps:
            raise ClusterSafetyError(
                code="E-SUT-CLUSTER-SAFETY-COMPAT",
                message="selected node does not support persona execution",
            )
        if needs_scena and "execute_scena" not in caps and "execute" not in caps:
            raise ClusterSafetyError(
                code="E-SUT-CLUSTER-SAFETY-COMPAT",
                message="selected node does not support scena execution",
            )
        if needs_ir and "execute_ir" not in caps and "execute" not in caps:
            raise ClusterSafetyError(
                code="E-SUT-CLUSTER-SAFETY-COMPAT",
                message="selected node does not support ir execution",
            )

    def _scan_tokens(self, value: Any) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                lowered = str(key).lower()
                if any(token in lowered for token in self.forbidden_tokens):
                    raise ClusterSafetyError(
                        code="E-SUT-CLUSTER-SAFETY-METADATA",
                        message="cluster metadata contains forbidden field",
                        details={"field": str(key)},
                    )
                self._scan_tokens(item)
            return
        if isinstance(value, list):
            for item in value:
                self._scan_tokens(item)
            return
        if isinstance(value, str):
            lowered = value.lower()
            if any(re.search(rf"\b{re.escape(token)}\b", lowered) for token in self.forbidden_tokens):
                raise ClusterSafetyError(
                    code="E-SUT-CLUSTER-SAFETY-METADATA",
                    message="cluster metadata contains forbidden token",
                    details={"value": value},
                )


ClusterSafetyPolicy = ClusterSafetyEnforcer


__all__ = ["ClusterSafetyEnforcer", "ClusterSafetyPolicy"]
