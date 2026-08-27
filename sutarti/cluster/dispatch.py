from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .errors import ClusterRoutingError
from .routing import ClusterRouter
from .safety import ClusterSafetyEnforcer
from .topology import ClusterNode, ClusterTopology
from .verification import ClusterVerifier


@dataclass(slots=True)
class ClusterDispatchRules:
    router: ClusterRouter = field(default_factory=ClusterRouter)
    safety: ClusterSafetyEnforcer = field(default_factory=ClusterSafetyEnforcer)
    verifier: ClusterVerifier = field(default_factory=ClusterVerifier)

    def dispatch(self, *, topology: ClusterTopology, request: dict[str, Any]) -> ClusterNode:
        self.verifier.verify_topology(topology)
        self.verifier.verify_request(request)
        strategy = str(topology.routing_strategy)
        if strategy not in {"primary_first", "role_weighted", "stable_hash"}:
            raise ClusterRoutingError(
                code="E-SUT-CLUSTER-DISPATCH",
                message="dispatch strategy is not deterministic",
                details={"routing_strategy": strategy},
            )
        node = self.router.select_node(topology=topology, request=request)
        self.safety.enforce_compatibility(request=request, node_capabilities=node.node_capabilities)
        return node


__all__ = ["ClusterDispatchRules"]
