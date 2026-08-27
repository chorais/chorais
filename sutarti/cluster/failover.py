from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .errors import ClusterExecutionError
from .topology import ClusterNode, ClusterTopology


_ROLE_PRIORITY: dict[str, int] = {
    "primary": 0,
    "gateway": 1,
    "secondary": 2,
    "worker": 3,
}


@dataclass(slots=True)
class ClusterFailoverRules:
    strategy: str = "next_eligible"

    def select_fallback(
        self,
        *,
        topology: ClusterTopology,
        current_node_id: str,
        failed_node_ids: list[str] | None = None,
        strategy: str | None = None,
    ) -> ClusterNode:
        resolved = str(strategy or self.strategy)
        if resolved not in {"next_eligible", "primary_then_weighted"}:
            raise ClusterExecutionError(
                code="E-SUT-CLUSTER-FAILOVER",
                message="failover strategy is not deterministic",
                details={"failover_strategy": resolved},
            )
        failed = set(str(item) for item in (failed_node_ids or []))
        failed.add(str(current_node_id))
        candidates = [
            node
            for node in sorted(topology.nodes, key=lambda item: (_ROLE_PRIORITY.get(item.node_role, 99), item.node_id))
            if node.node_id not in failed and "inactive" not in node.node_constraints
        ]
        if not candidates:
            raise ClusterExecutionError(
                code="E-SUT-CLUSTER-FAILOVER",
                message="no deterministic fallback node available",
                details={"cluster_id": topology.cluster_id, "failed": sorted(failed)},
            )
        if resolved == "primary_then_weighted":
            primary = next((node for node in candidates if node.node_role == "primary"), None)
            if primary is not None:
                return primary
        return candidates[0]


__all__ = ["ClusterFailoverRules"]
