from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .dispatch import ClusterDispatchRules
from .errors import ClusterExecutionError
from .execution_envelopes import ClusterExecutionEnvelopeBuilder
from .failover import ClusterFailoverRules
from .load_balancing import ClusterLoadBalancingRules
from .registry import ClusterRegistry
from .retry import ClusterRetryRules
from .safety import ClusterSafetyEnforcer
from .scheduling import ClusterSchedulingRules
from .verification import ClusterVerifier


@dataclass(slots=True)
class ClusterExecutionRuntime:
    registry: ClusterRegistry
    telemetry: Any | None = None
    dispatch_rules: ClusterDispatchRules = field(default_factory=ClusterDispatchRules)
    scheduling_rules: ClusterSchedulingRules = field(default_factory=ClusterSchedulingRules)
    failover_rules: ClusterFailoverRules = field(default_factory=ClusterFailoverRules)
    retry_rules: ClusterRetryRules = field(default_factory=ClusterRetryRules)
    load_balancing_rules: ClusterLoadBalancingRules = field(default_factory=ClusterLoadBalancingRules)
    safety: ClusterSafetyEnforcer = field(default_factory=ClusterSafetyEnforcer)
    verifier: ClusterVerifier = field(default_factory=ClusterVerifier)
    envelope_builder: ClusterExecutionEnvelopeBuilder = field(default_factory=ClusterExecutionEnvelopeBuilder)

    def execute(
        self,
        *,
        cluster_id: str,
        request: dict[str, Any],
        logical_time: int = 0,
        source: str = "execution",
    ) -> dict[str, Any]:
        topology = self.registry.lookup(cluster_id)
        request_payload = dict(request) if isinstance(request, dict) else {}
        request_payload["cluster_id"] = topology.cluster_id
        self.verifier.verify_topology(topology)
        self.verifier.verify_request(request_payload)
        self.safety.enforce_request(request_payload)

        scheduling_strategy = self._optional_string(request_payload.get("scheduling_strategy"))
        load_balancing_strategy = self._optional_string(request_payload.get("load_balancing_strategy"))
        failover_strategy = self._optional_string(request_payload.get("failover_strategy"))
        retry_strategy = self._optional_string(request_payload.get("retry_strategy"))

        scheduling = self.scheduling_rules.schedule(
            request=request_payload,
            strategy=scheduling_strategy,
        )
        self._emit_event(
            message="cluster scheduling resolved",
            operation="cluster_scheduling",
            logical_time=logical_time,
            metadata={
                "cluster_id": topology.cluster_id,
                "scheduling_strategy": scheduling["scheduling_strategy"],
                "execution_order": list(scheduling["execution_order"]),
                "source": source,
                "visibility": {"mode": "public", "exported": True},
            },
        )

        balanced_nodes = self.load_balancing_rules.order_nodes(
            topology=topology,
            strategy=load_balancing_strategy,
            request=request_payload,
        )
        self._emit_event(
            message="cluster load balancing resolved",
            operation="cluster_load_balancing",
            logical_time=logical_time,
            metadata={
                "cluster_id": topology.cluster_id,
                "load_balancing_strategy": load_balancing_strategy or self.load_balancing_rules.strategy,
                "candidate_nodes": [node.node_id for node in balanced_nodes],
                "source": source,
                "visibility": {"mode": "public", "exported": True},
            },
        )

        node = self.dispatch_rules.dispatch(topology=topology, request=request_payload)
        self._emit_event(
            message="cluster dispatch resolved",
            operation="cluster_dispatch",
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

        failover = self.failover_rules.select_fallback(
            topology=topology,
            current_node_id=str(request_payload.get("failed_node_id", "")).strip(),
            failed_node_ids=list(request_payload.get("failed_node_ids", [])) if isinstance(request_payload.get("failed_node_ids", []), list) else [],
            strategy=failover_strategy,
        )
        self._emit_event(
            message="cluster failover resolved",
            operation="cluster_failover",
            logical_time=logical_time,
            metadata={
                "cluster_id": topology.cluster_id,
                "current_node_id": node.node_id,
                "fallback_node_id": failover.node_id,
                "failover_strategy": failover_strategy or self.failover_rules.strategy,
                "visibility": {"mode": "public", "exported": True},
            },
        )

        retry = self.retry_rules.plan(
            strategy=retry_strategy,
            max_attempts=int(request_payload.get("max_attempts", self.retry_rules.max_attempts) or self.retry_rules.max_attempts),
        )
        self._emit_event(
            message="cluster retry resolved",
            operation="cluster_retry",
            logical_time=logical_time,
            metadata={
                "cluster_id": topology.cluster_id,
                "retry_strategy": retry["retry_strategy"],
                "max_attempts": retry["max_attempts"],
                "visibility": {"mode": "public", "exported": True},
            },
        )

        envelope = self.envelope_builder.build(
            cluster_id=topology.cluster_id,
            node_id=node.node_id,
            routing_strategy=topology.routing_strategy,
            scheduling_strategy=str(scheduling["scheduling_strategy"]),
            failover_strategy=failover_strategy or self.failover_rules.strategy,
            retry_strategy=retry_strategy or self.retry_rules.strategy,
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
            "scheduling_strategy": str(scheduling["scheduling_strategy"]),
            "failover_strategy": failover_strategy or self.failover_rules.strategy,
            "retry_strategy": retry_strategy or self.retry_rules.strategy,
            "load_balancing_strategy": load_balancing_strategy or self.load_balancing_rules.strategy,
            "fallback_node_id": failover.node_id,
            "retry_plan": list(retry["attempt_plan"]),
            "execution_order": list(scheduling["execution_order"]),
            "cluster_envelope": envelope,
            "cluster_execution_envelope": envelope,
        }
        self._emit_event(
            message="cluster execution resolved",
            operation="cluster_execution",
            logical_time=logical_time,
            metadata={
                "cluster_id": topology.cluster_id,
                "node_id": node.node_id,
                "envelope_hash": envelope["envelope_hash"],
                "source": source,
                "visibility": {"mode": "public", "exported": True},
            },
        )
        return context

    def deterministic_failure(self, *, code: str, message: str, details: dict[str, Any] | None = None) -> ClusterExecutionError:
        self._emit_event(
            message="cluster execution failed",
            operation="cluster_execution_error",
            logical_time=0,
            metadata={
                "code": code,
                "error": message,
                "visibility": {"mode": "public", "exported": True},
            },
            level="ERROR",
        )
        return ClusterExecutionError(code=code, message=message, details=details or {})

    def _emit_event(
        self,
        *,
        message: str,
        operation: str,
        logical_time: int,
        metadata: dict[str, Any],
        level: str = "INFO",
    ) -> None:
        if self.telemetry is None:
            return
        emit_fn = getattr(self.telemetry, "emit_cluster_event", None)
        if callable(emit_fn):
            emit_fn(message=message, operation=operation, logical_time=logical_time, level=level, metadata=metadata)
            return
        self.telemetry.emit_log(
            level=level,
            message=message,
            subsystem="execution",
            operation=operation,
            logical_time=logical_time,
            metadata=metadata,
            safety_metadata={"privacy_mode": "public"},
        )

    @staticmethod
    def _optional_string(value: Any) -> str | None:
        if value is None:
            return None
        text = str(value).strip()
        return text or None


__all__ = ["ClusterExecutionRuntime"]
