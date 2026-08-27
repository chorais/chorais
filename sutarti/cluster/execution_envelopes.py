from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..engine.communication.signer import CanonicalSigner


@dataclass(slots=True)
class ClusterExecutionEnvelopeBuilder:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)

    def build(
        self,
        *,
        cluster_id: str,
        node_id: str,
        routing_strategy: str,
        scheduling_strategy: str,
        failover_strategy: str,
        retry_strategy: str,
        cluster_metadata: dict[str, Any],
        node_metadata: dict[str, Any],
    ) -> dict[str, Any]:
        envelope = {
            "cluster_id": str(cluster_id),
            "node_id": str(node_id),
            "routing_strategy": str(routing_strategy),
            "scheduling_strategy": str(scheduling_strategy),
            "failover_strategy": str(failover_strategy),
            "retry_strategy": str(retry_strategy),
            "cluster_metadata": dict(cluster_metadata),
            "node_metadata": dict(node_metadata),
        }
        envelope_hash = self.signer.canonical_hash(envelope, apply_redaction=False)
        return {**envelope, "envelope_hash": envelope_hash}


__all__ = ["ClusterExecutionEnvelopeBuilder"]
