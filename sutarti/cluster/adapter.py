from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .envelopes import ClusterEnvelopeBuilder
from .errors import ClusterExecutionError
from .execution_runtime import ClusterExecutionRuntime
from .registry import ClusterRegistry
from .routing import ClusterRouter
from .safety import ClusterSafetyEnforcer
from .verification import ClusterVerifier


@dataclass(slots=True)
class ClusterAdapter:
    registry: ClusterRegistry
    telemetry: Any | None = None
    router: ClusterRouter = field(default_factory=ClusterRouter)
    safety: ClusterSafetyEnforcer = field(default_factory=ClusterSafetyEnforcer)
    verifier: ClusterVerifier = field(default_factory=ClusterVerifier)
    envelope_builder: ClusterEnvelopeBuilder = field(default_factory=ClusterEnvelopeBuilder)
    execution_runtime: ClusterExecutionRuntime | None = None

    def route_request(
        self,
        *,
        cluster_id: str,
        request: dict[str, Any],
        logical_time: int = 0,
        source: str = "execution",
    ) -> dict[str, Any]:
        if self.execution_runtime is not None:
            return self.execution_runtime.execute(
                cluster_id=cluster_id,
                request=request,
                logical_time=logical_time,
                source=source,
            )
        request_payload = dict(request) if isinstance(request, dict) else {}
        request_payload["cluster_id"] = str(cluster_id)
        self.verifier.verify_request(request_payload)
        self.safety.enforce_request(request_payload)
        topology = self.registry.lookup(cluster_id)
        node = self.router.select_node(topology=topology, request=request_payload)
        envelope = self.envelope_builder.build(
            cluster_id=topology.cluster_id,
            node_id=node.node_id,
            routing_strategy=topology.routing_strategy,
            cluster_metadata=topology.cluster_metadata.canonical_projection(),
            node_metadata=dict(node.canonical_projection().get("node_metadata", {})),
        )
        context = {
            "cluster_id": topology.cluster_id,
            "cluster_version": topology.cluster_version,
            "cluster_hash": topology.cluster_hash,
            "node_id": node.node_id,
            "node_role": node.node_role,
            "routing_strategy": topology.routing_strategy,
            "cluster_envelope": envelope,
        }
        self._emit_event(
            message="cluster route resolved",
            operation="cluster_route",
            logical_time=logical_time,
            metadata={
                "cluster_id": topology.cluster_id,
                "node_id": node.node_id,
                "node_role": node.node_role,
                "routing_strategy": topology.routing_strategy,
                "source": source,
                "visibility": {"mode": "public", "exported": True},
            },
        )
        return context

    def attach_to_envelope(
        self,
        *,
        envelope: dict[str, Any],
        cluster_context: dict[str, Any],
    ) -> dict[str, Any]:
        adapted = dict(envelope)
        metadata_block = dict(adapted.get("metadata", {}))
        safety_metadata = dict(adapted.get("safety_metadata", {}))
        input_metadata = dict(adapted.get("input_metadata", {}))
        cluster_block = {
            "cluster_id": str(cluster_context.get("cluster_id", "")),
            "cluster_version": str(cluster_context.get("cluster_version", "")),
            "cluster_hash": str(cluster_context.get("cluster_hash", "")),
            "node_id": str(cluster_context.get("node_id", "")),
            "node_role": str(cluster_context.get("node_role", "")),
            "routing_strategy": str(cluster_context.get("routing_strategy", "")),
            "cluster_envelope": dict(cluster_context.get("cluster_envelope", {})),
        }
        metadata_block["cluster"] = cluster_block
        safety_metadata["cluster_id"] = cluster_block["cluster_id"]
        safety_metadata["cluster_hash"] = cluster_block["cluster_hash"]
        safety_metadata["cluster_node_id"] = cluster_block["node_id"]
        input_metadata["cluster"] = cluster_block
        adapted["metadata"] = metadata_block
        adapted["safety_metadata"] = safety_metadata
        adapted["input_metadata"] = input_metadata
        return adapted

    def _emit_event(self, *, message: str, operation: str, logical_time: int, metadata: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        emit_fn = getattr(self.telemetry, "emit_cluster_event", None)
        if callable(emit_fn):
            emit_fn(message=message, operation=operation, logical_time=logical_time, metadata=metadata)
            return
        self.telemetry.emit_log(
            level="INFO",
            message=message,
            subsystem="execution",
            operation=operation,
            logical_time=logical_time,
            metadata=metadata,
            safety_metadata={"privacy_mode": "public"},
        )

    def deterministic_failure(self, *, code: str, message: str, details: dict[str, Any] | None = None) -> ClusterExecutionError:
        return ClusterExecutionError(code=code, message=message, details=details or {})


__all__ = ["ClusterAdapter"]
