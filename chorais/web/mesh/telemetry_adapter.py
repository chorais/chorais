"""Telemetry adapter for building events from mesh data (CEIT-2.8.5.3).

Factory functions for creating telemetry events from mesh models,
performance metrics, simulator events, etc.
"""

from __future__ import annotations

from typing import Optional, List
from datetime import datetime, timezone

from chorais.web.mesh.models import (
    MeshNode,
    NodeHealth,
    NodePosture,
    NodeTrustRank,
)
from chorais.web.mesh.performance_models import PerformanceMetric, PerformanceMetricType

from .telemetry_models import (
    TelemetryEventType,
    TelemetrySeverity,
    NodeHealthTelemetry,
    NodePostureTelemetry,
    NodeTrustRankTelemetry,
    NodeLatencySample,
    NodeThroughputSample,
    NodeErrorRateTelemetry,
    NodeCertificationTelemetry,
    NodeFastlaneTelemetry,
    RoutingPlanGenerated,
    RoutingLatencySpike,
    ProvenanceEventGenerated,
    ProvenanceChainReplay,
    FastlaneEnvelopeSerialized,
    FastlaneCertValidation,
    FastlaneSchemaValidation,
)

# Global telemetry event store
_telemetry_events_store: List[dict] = []
_telemetry_event_sequence: int = 0


def get_next_sequence() -> int:
    """Get next change sequence number."""
    global _telemetry_event_sequence
    _telemetry_event_sequence += 1
    return _telemetry_event_sequence


def _get_now_utc() -> str:
    """Get current UTC timestamp."""
    return datetime.now(timezone.utc).isoformat() + "Z"


def _get_severity_for_health(health: NodeHealth) -> TelemetrySeverity:
    """Map node health to telemetry severity."""
    if health == NodeHealth.HEALTHY:
        return TelemetrySeverity.INFO
    elif health == NodeHealth.DEGRADED:
        return TelemetrySeverity.WARNING
    elif health == NodeHealth.UNHEALTHY:
        return TelemetrySeverity.CRITICAL
    else:
        return TelemetrySeverity.WARNING


def create_health_event(
    node_id: str,
    old_health: Optional[str],
    new_health: Optional[str],
    reason: Optional[str] = None,
) -> NodeHealthTelemetry:
    """Create node health change event."""
    new_health_enum = NodeHealth(new_health) if new_health else NodeHealth.HEALTHY
    severity = _get_severity_for_health(new_health_enum)

    return NodeHealthTelemetry(
        event_id=f"evt_{node_id}_health_{get_next_sequence()}",
        event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=severity,
        subsystem="health",
        change_sequence=get_next_sequence(),
        old_health=old_health,
        new_health=new_health,
        reason=reason,
    )


def create_posture_event(
    node_id: str,
    old_posture: Optional[str],
    new_posture: Optional[str],
    reason: Optional[str] = None,
) -> NodePostureTelemetry:
    """Create node posture change event."""
    severity = TelemetrySeverity.WARNING if new_posture == "restricted" else TelemetrySeverity.INFO

    return NodePostureTelemetry(
        event_id=f"evt_{node_id}_posture_{get_next_sequence()}",
        event_type=TelemetryEventType.NODE_POSTURE_CHANGED,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=severity,
        subsystem="governance",
        change_sequence=get_next_sequence(),
        old_posture=old_posture,
        new_posture=new_posture,
        reason=reason,
    )


def create_trust_rank_event(
    node_id: str,
    old_rank: Optional[str],
    new_rank: Optional[str],
    reason: Optional[str] = None,
) -> NodeTrustRankTelemetry:
    """Create node trust rank change event."""
    rank_order = ["low", "medium", "high"]
    severity = TelemetrySeverity.WARNING if new_rank in ["low", "medium"] else TelemetrySeverity.INFO

    return NodeTrustRankTelemetry(
        event_id=f"evt_{node_id}_trust_{get_next_sequence()}",
        event_type=TelemetryEventType.NODE_TRUST_RANK_CHANGED,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=severity,
        subsystem="security",
        change_sequence=get_next_sequence(),
        old_rank=old_rank,
        new_rank=new_rank,
        reason=reason,
    )


def create_latency_sample(
    node_id: str,
    latency_ms: float,
    min_ms: float,
    max_ms: float,
    p50_ms: float,
    p99_ms: float,
    sample_count: int,
) -> NodeLatencySample:
    """Create node latency sample event."""
    severity = TelemetrySeverity.WARNING if latency_ms > 100 else TelemetrySeverity.INFO

    return NodeLatencySample(
        event_id=f"evt_{node_id}_latency_{get_next_sequence()}",
        event_type=TelemetryEventType.NODE_LATENCY_SAMPLE,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=severity,
        subsystem="routing",
        change_sequence=get_next_sequence(),
        latency_ms=latency_ms,
        min_ms=min_ms,
        max_ms=max_ms,
        p50_ms=p50_ms,
        p99_ms=p99_ms,
        sample_count=sample_count,
    )


def create_throughput_sample(
    node_id: str,
    throughput_ops: float,
    min_ops: float,
    max_ops: float,
    avg_ops: float,
    sample_count: int,
) -> NodeThroughputSample:
    """Create node throughput sample event."""
    return NodeThroughputSample(
        event_id=f"evt_{node_id}_throughput_{get_next_sequence()}",
        event_type=TelemetryEventType.NODE_THROUGHPUT_SAMPLE,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=TelemetrySeverity.INFO,
        subsystem="routing",
        change_sequence=get_next_sequence(),
        throughput_ops=throughput_ops,
        min_ops=min_ops,
        max_ops=max_ops,
        avg_ops=avg_ops,
        sample_count=sample_count,
    )


def create_error_rate_event(
    node_id: str,
    old_error_rate: float,
    new_error_rate: float,
    error_count: int,
    total_count: int,
) -> NodeErrorRateTelemetry:
    """Create node error rate change event."""
    severity = TelemetrySeverity.CRITICAL if new_error_rate > 0.1 else TelemetrySeverity.WARNING if new_error_rate > 0.05 else TelemetrySeverity.INFO

    return NodeErrorRateTelemetry(
        event_id=f"evt_{node_id}_error_{get_next_sequence()}",
        event_type=TelemetryEventType.NODE_ERROR_RATE_CHANGED,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=severity,
        subsystem="routing",
        change_sequence=get_next_sequence(),
        old_error_rate=old_error_rate,
        new_error_rate=new_error_rate,
        error_count=error_count,
        total_count=total_count,
    )


def create_certification_event(
    node_id: str,
    old_status: Optional[str],
    new_status: Optional[str],
    expires_at: Optional[str] = None,
    chain_length: Optional[int] = None,
) -> NodeCertificationTelemetry:
    """Create node certification change event."""
    severity = TelemetrySeverity.CRITICAL if new_status == "expired" else TelemetrySeverity.WARNING if new_status == "expiring" else TelemetrySeverity.INFO

    return NodeCertificationTelemetry(
        event_id=f"evt_{node_id}_cert_{get_next_sequence()}",
        event_type=TelemetryEventType.NODE_CERTIFICATION_CHANGED,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=severity,
        subsystem="certification",
        change_sequence=get_next_sequence(),
        old_status=old_status,
        new_status=new_status,
        expires_at=expires_at,
        chain_length=chain_length,
    )


def create_fastlane_event(
    node_id: str,
    cache_size: int,
    cache_hit_rate: float,
    hit_count: int,
    miss_count: int,
    ttl_remaining_seconds: int,
) -> NodeFastlaneTelemetry:
    """Create node fastlane cache event."""
    return NodeFastlaneTelemetry(
        event_id=f"evt_{node_id}_fastlane_{get_next_sequence()}",
        event_type=TelemetryEventType.NODE_FASTLANE_CHANGED,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=TelemetrySeverity.INFO,
        subsystem="fastlane",
        change_sequence=get_next_sequence(),
        cache_size=cache_size,
        cache_hit_rate=cache_hit_rate,
        hit_count=hit_count,
        miss_count=miss_count,
        ttl_remaining_seconds=ttl_remaining_seconds,
    )


def create_routing_plan_event(
    node_id: str,
    plan_id: str,
    generation_time_ms: float,
    plan_size: int,
    source_nodes: List[str] = None,
    target_nodes: List[str] = None,
) -> RoutingPlanGenerated:
    """Create routing plan generated event."""
    if source_nodes is None:
        source_nodes = []
    if target_nodes is None:
        target_nodes = []

    return RoutingPlanGenerated(
        event_id=f"evt_{node_id}_plan_{get_next_sequence()}",
        event_type=TelemetryEventType.ROUTING_PLAN_GENERATED,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=TelemetrySeverity.INFO,
        subsystem="routing",
        change_sequence=get_next_sequence(),
        plan_id=plan_id,
        generation_time_ms=generation_time_ms,
        plan_size=plan_size,
        source_nodes=source_nodes,
        target_nodes=target_nodes,
    )


def create_routing_latency_spike_event(
    node_id: str,
    spike_ms: float,
    baseline_ms: float,
    affected_edges: int,
) -> RoutingLatencySpike:
    """Create routing latency spike event."""
    spike_ratio = spike_ms / baseline_ms if baseline_ms > 0 else 0
    severity = TelemetrySeverity.CRITICAL if spike_ratio > 5 else TelemetrySeverity.WARNING if spike_ratio > 2 else TelemetrySeverity.INFO

    return RoutingLatencySpike(
        event_id=f"evt_{node_id}_spike_{get_next_sequence()}",
        event_type=TelemetryEventType.ROUTING_LATENCY_SPIKE,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=severity,
        subsystem="routing",
        change_sequence=get_next_sequence(),
        spike_ms=spike_ms,
        baseline_ms=baseline_ms,
        spike_ratio=spike_ratio,
        affected_edges=affected_edges,
    )


def create_provenance_event_generation(
    node_id: str,
    event_count: int,
    generation_rate_eps: float,
    time_window_seconds: int,
) -> ProvenanceEventGenerated:
    """Create provenance event generation telemetry."""
    severity = TelemetrySeverity.WARNING if generation_rate_eps > 10000 else TelemetrySeverity.INFO

    return ProvenanceEventGenerated(
        event_id=f"evt_{node_id}_provenance_{get_next_sequence()}",
        event_type=TelemetryEventType.PROVENANCE_EVENT_GENERATED,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=severity,
        subsystem="provenance",
        change_sequence=get_next_sequence(),
        event_count=event_count,
        generation_rate_eps=generation_rate_eps,
        time_window_seconds=time_window_seconds,
    )


def create_provenance_chain_replay_event(
    node_id: str,
    chain_id: str,
    replay_time_ms: float,
    event_count: int,
    chain_length: int,
) -> ProvenanceChainReplay:
    """Create provenance chain replay event."""
    return ProvenanceChainReplay(
        event_id=f"evt_{node_id}_replay_{get_next_sequence()}",
        event_type=TelemetryEventType.PROVENANCE_CHAIN_REPLAY,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=TelemetrySeverity.INFO,
        subsystem="provenance",
        change_sequence=get_next_sequence(),
        chain_id=chain_id,
        replay_time_ms=replay_time_ms,
        event_count=event_count,
        chain_length=chain_length,
    )


def create_fastlane_envelope_event(
    node_id: str,
    envelope_size_bytes: int,
    serialization_time_us: float,
    compression_ratio: Optional[float] = None,
) -> FastlaneEnvelopeSerialized:
    """Create fastlane envelope serialization event."""
    return FastlaneEnvelopeSerialized(
        event_id=f"evt_{node_id}_envelope_{get_next_sequence()}",
        event_type=TelemetryEventType.FASTLANE_ENVELOPE_SERIALIZED,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=TelemetrySeverity.INFO,
        subsystem="fastlane",
        change_sequence=get_next_sequence(),
        envelope_size_bytes=envelope_size_bytes,
        serialization_time_us=serialization_time_us,
        compression_ratio=compression_ratio,
    )


def create_fastlane_cert_validation_event(
    node_id: str,
    chain_length: int,
    validation_time_ms: float,
    is_valid: bool,
    error_reason: Optional[str] = None,
) -> FastlaneCertValidation:
    """Create fastlane cert validation event."""
    severity = TelemetrySeverity.CRITICAL if not is_valid else TelemetrySeverity.INFO

    return FastlaneCertValidation(
        event_id=f"evt_{node_id}_cert_val_{get_next_sequence()}",
        event_type=TelemetryEventType.FASTLANE_CERT_VALIDATION,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=severity,
        subsystem="fastlane",
        change_sequence=get_next_sequence(),
        chain_length=chain_length,
        validation_time_ms=validation_time_ms,
        is_valid=is_valid,
        error_reason=error_reason,
    )


def create_fastlane_schema_validation_event(
    node_id: str,
    schema_id: str,
    validation_time_ms: float,
    is_valid: bool,
    field_count: int,
) -> FastlaneSchemaValidation:
    """Create fastlane schema validation event."""
    severity = TelemetrySeverity.CRITICAL if not is_valid else TelemetrySeverity.INFO

    return FastlaneSchemaValidation(
        event_id=f"evt_{node_id}_schema_val_{get_next_sequence()}",
        event_type=TelemetryEventType.FASTLANE_SCHEMA_VALIDATED,
        timestamp_utc=_get_now_utc(),
        node_id=node_id,
        severity=severity,
        subsystem="fastlane",
        change_sequence=get_next_sequence(),
        schema_id=schema_id,
        validation_time_ms=validation_time_ms,
        is_valid=is_valid,
        field_count=field_count,
    )


def add_telemetry_event(event: dict) -> None:
    """Add event to telemetry store."""
    _telemetry_events_store.append(event)
    # Keep only last 10000 events in memory
    if len(_telemetry_events_store) > 10000:
        _telemetry_events_store.pop(0)


def get_telemetry_events(limit: int = 100) -> List[dict]:
    """Get recent telemetry events."""
    return _telemetry_events_store[-limit:]


def clear_telemetry_events() -> None:
    """Clear all telemetry events."""
    global _telemetry_events_store
    _telemetry_events_store = []


def reset_telemetry_sequence() -> None:
    """Reset event sequence counter."""
    global _telemetry_event_sequence
    _telemetry_event_sequence = 0
