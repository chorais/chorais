from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .errors import ClusterSafetyError, ClusterVerificationError
from .safety import ClusterSafetyEnforcer
from .topology import ClusterTopology


@dataclass(slots=True)
class ClusterVerifier:
    safety: ClusterSafetyEnforcer = field(default_factory=ClusterSafetyEnforcer)

    def verify_topology(self, topology: ClusterTopology) -> None:
        try:
            if not topology.cluster_hash:
                raise ValueError("missing cluster_hash")
            self.safety.enforce_topology(topology)
        except ClusterSafetyError:
            raise
        except Exception as exc:
            raise ClusterVerificationError(
                code="E-SUT-CLUSTER-VERIFY",
                message="cluster topology verification failed",
                details={"cluster_id": getattr(topology, "cluster_id", ""), "error": str(exc)},
            ) from exc

    def verify_request(self, request: dict[str, Any]) -> None:
        if not isinstance(request, dict):
            raise ClusterVerificationError(
                code="E-SUT-CLUSTER-VERIFY-REQUEST",
                message="cluster request must be a mapping",
            )
        cluster_id = str(request.get("cluster_id", "")).strip()
        if not cluster_id:
            raise ClusterVerificationError(
                code="E-SUT-CLUSTER-VERIFY-REQUEST",
                message="cluster_id is required",
            )
        route_kind = str(request.get("route_kind", "")).strip() or "mixed"
        if route_kind not in {"persona", "scena", "ir", "mixed"}:
            raise ClusterVerificationError(
                code="E-SUT-CLUSTER-VERIFY-REQUEST",
                message="route_kind is invalid",
                details={"route_kind": route_kind},
            )
        self.safety.enforce_request(request)

    def verify_node(self, node_definition: dict[str, Any]) -> None:
        if not isinstance(node_definition, dict):
            raise ClusterVerificationError(
                code="E-SUT-CLUSTER-VERIFY-NODE",
                message="node definition must be a mapping",
            )
        node_id = str(node_definition.get("node_id", "")).strip()
        if not node_id:
            raise ClusterVerificationError(
                code="E-SUT-CLUSTER-VERIFY-NODE",
                message="node_id is required",
            )


__all__ = ["ClusterVerifier"]
