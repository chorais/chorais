from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .errors import ClusterExecutionError
from .topology import ClusterNode, ClusterTopology


@dataclass(slots=True)
class ClusterLoadBalancingRules:
    strategy: str = "weighted_sorted"

    def order_nodes(self, *, topology: ClusterTopology, strategy: str | None = None, request: dict[str, Any] | None = None) -> list[ClusterNode]:
        resolved = str(strategy or self.strategy)
        if resolved not in {"weighted_sorted", "role_sorted"}:
            raise ClusterExecutionError(
                code="E-SUT-CLUSTER-LB",
                message="load-balancing strategy is not deterministic",
                details={"load_balancing_strategy": resolved},
            )
        nodes = list(topology.nodes)
        if resolved == "role_sorted":
            role_rank = {"primary": 0, "gateway": 1, "secondary": 2, "worker": 3}
            return sorted(nodes, key=lambda item: (role_rank.get(item.node_role, 99), item.node_id))

        def _weight(node: ClusterNode) -> int:
            metadata = node.canonical_projection().get("node_metadata", {})
            raw = metadata.get("weight", 0) if isinstance(metadata, dict) else 0
            try:
                return int(raw)
            except Exception:
                return 0

        return sorted(nodes, key=lambda item: (-_weight(item), item.node_id))


__all__ = ["ClusterLoadBalancingRules"]
