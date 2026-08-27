from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..engine.communication.signer import CanonicalSigner
from .errors import ClusterRoutingError
from .safety import ClusterSafetyEnforcer
from .verification import ClusterVerifier
from .topology import ClusterNode, ClusterTopology


_ROLE_PRIORITY: dict[str, int] = {
    "primary": 0,
    "gateway": 1,
    "secondary": 2,
    "worker": 3,
}


@dataclass(slots=True)
class ClusterRouter:
    verifier: ClusterVerifier = field(default_factory=ClusterVerifier)
    safety: ClusterSafetyEnforcer = field(default_factory=ClusterSafetyEnforcer)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)

    def select_node(self, *, topology: ClusterTopology, request: dict[str, Any]) -> ClusterNode:
        self.verifier.verify_topology(topology)
        self.verifier.verify_request(request)
        strategy = topology.routing_strategy
        node = self._resolve_node(topology=topology, strategy=strategy, request=request)
        self.safety.enforce_compatibility(request=request, node_capabilities=node.node_capabilities)
        return node

    def _resolve_node(self, *, topology: ClusterTopology, strategy: str, request: dict[str, Any]) -> ClusterNode:
        ordered = sorted(topology.nodes, key=lambda item: (_ROLE_PRIORITY.get(item.node_role, 99), item.node_id))
        eligible = [node for node in ordered if "inactive" not in node.node_constraints]
        if not eligible:
            raise ClusterRoutingError(
                code="E-SUT-CLUSTER-ROUTE",
                message="no active cluster nodes available",
                details={"cluster_id": topology.cluster_id},
            )
        if strategy == "primary_first":
            return eligible[0]
        route_kind = str(request.get("route_kind", "mixed") or "mixed")
        if strategy == "role_weighted":
            kind_priorities = {
                "persona": ["gateway", "primary", "secondary", "worker"],
                "scena": ["primary", "secondary", "worker", "gateway"],
                "ir": ["worker", "secondary", "primary", "gateway"],
                "mixed": ["primary", "gateway", "secondary", "worker"],
            }
            preferred = kind_priorities.get(route_kind, kind_priorities["mixed"])
            for role in preferred:
                candidate = next((node for node in eligible if node.node_role == role), None)
                if candidate is not None:
                    return candidate
            return eligible[0]
        if strategy == "stable_hash":
            routing_key = self._routing_key(request)
            index_hash = self.signer.canonical_hash(
                {
                    "cluster_id": topology.cluster_id,
                    "cluster_hash": topology.cluster_hash,
                    "routing_key": routing_key,
                    "node_ids": [node.node_id for node in eligible],
                },
                apply_redaction=False,
            )
            index = int(index_hash[:12], 16) % len(eligible)
            return eligible[index]
        raise ClusterRoutingError(
            code="E-SUT-CLUSTER-ROUTE",
            message="unsupported routing strategy",
            details={"routing_strategy": strategy},
        )

    def _routing_key(self, request: dict[str, Any]) -> str:
        persona_id = str(request.get("persona_id", "")).strip()
        scena_id = str(request.get("scena_id", "")).strip()
        ir_id = str(request.get("ir_id", "")).strip()
        execution_id = str(request.get("execution_id", "")).strip()
        route_kind = str(request.get("route_kind", "mixed") or "mixed")
        if route_kind == "persona":
            key = persona_id
        elif route_kind == "scena":
            key = scena_id
        elif route_kind == "ir":
            key = ir_id
        else:
            key = ":".join(part for part in [persona_id, scena_id, ir_id] if part)
        if not key:
            key = execution_id or "cluster-default-key"
        if any(token in key.lower() for token in ("random", "uuid", "time")):
            raise ClusterRoutingError(
                code="E-SUT-CLUSTER-ROUTE",
                message="routing key contains nondeterministic token",
                details={"key": key},
            )
        return key


__all__ = ["ClusterRouter"]
