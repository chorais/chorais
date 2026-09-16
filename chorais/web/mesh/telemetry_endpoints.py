"""Mesh telemetry REST endpoints (CEIT-2.8.5.3).

Provides REST API for:
- Recording telemetry events
- Querying recent events
- Triggering events (simulator integration)
- Subscription management
"""

from __future__ import annotations

from typing import List, Dict, Any, Optional

from fastapi import APIRouter, Depends, HTTPException, status

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import (
    SecurityEnvelopeRequest,
    get_current_envelope,
)

from .telemetry_models import (
    LiveTelemetryEvent,
    TelemetryEventType,
    TelemetrySeverity,
)
from .telemetry_adapter import (
    create_health_event,
    create_posture_event,
    create_trust_rank_event,
    create_latency_sample,
    create_throughput_sample,
    create_error_rate_event,
    create_certification_event,
    create_fastlane_event,
    create_routing_plan_event,
    create_routing_latency_spike_event,
    create_provenance_event_generation,
    create_provenance_chain_replay_event,
    create_fastlane_envelope_event,
    create_fastlane_cert_validation_event,
    create_fastlane_schema_validation_event,
    add_telemetry_event,
    get_telemetry_events,
    clear_telemetry_events,
)
from .live_ws import broadcast_telemetry_event

router = APIRouter(prefix="/api/mesh/telemetry", tags=["mesh_telemetry"])


@router.post("/events/health")
async def record_health_event(
    node_id: str,
    old_health: Optional[str],
    new_health: Optional[str],
    reason: Optional[str] = None,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record node health change event."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_health_event(node_id, old_health, new_health, reason)
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/posture")
async def record_posture_event(
    node_id: str,
    old_posture: Optional[str],
    new_posture: Optional[str],
    reason: Optional[str] = None,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record node posture change event."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_posture_event(node_id, old_posture, new_posture, reason)
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/trust-rank")
async def record_trust_rank_event(
    node_id: str,
    old_rank: Optional[str],
    new_rank: Optional[str],
    reason: Optional[str] = None,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record node trust rank change event."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_trust_rank_event(node_id, old_rank, new_rank, reason)
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/latency-sample")
async def record_latency_sample(
    node_id: str,
    latency_ms: float,
    min_ms: float,
    max_ms: float,
    p50_ms: float,
    p99_ms: float,
    sample_count: int,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record latency sample."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_latency_sample(
        node_id, latency_ms, min_ms, max_ms, p50_ms, p99_ms, sample_count
    )
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/throughput-sample")
async def record_throughput_sample(
    node_id: str,
    throughput_ops: float,
    min_ops: float,
    max_ops: float,
    avg_ops: float,
    sample_count: int,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record throughput sample."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_throughput_sample(
        node_id, throughput_ops, min_ops, max_ops, avg_ops, sample_count
    )
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/error-rate")
async def record_error_rate_event(
    node_id: str,
    old_error_rate: float,
    new_error_rate: float,
    error_count: int,
    total_count: int,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record error rate change."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_error_rate_event(
        node_id, old_error_rate, new_error_rate, error_count, total_count
    )
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/certification")
async def record_certification_event(
    node_id: str,
    old_status: Optional[str],
    new_status: Optional[str],
    expires_at: Optional[str] = None,
    chain_length: Optional[int] = None,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record certification status change."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_certification_event(node_id, old_status, new_status, expires_at, chain_length)
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/fastlane")
async def record_fastlane_event(
    node_id: str,
    cache_size: int,
    cache_hit_rate: float,
    hit_count: int,
    miss_count: int,
    ttl_remaining_seconds: int,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record fastlane cache update."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_fastlane_event(
        node_id, cache_size, cache_hit_rate, hit_count, miss_count, ttl_remaining_seconds
    )
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/routing-plan")
async def record_routing_plan_event(
    node_id: str,
    plan_id: str,
    generation_time_ms: float,
    plan_size: int,
    source_nodes: Optional[List[str]] = None,
    target_nodes: Optional[List[str]] = None,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record routing plan generation."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_routing_plan_event(
        node_id, plan_id, generation_time_ms, plan_size, source_nodes, target_nodes
    )
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/latency-spike")
async def record_latency_spike_event(
    node_id: str,
    spike_ms: float,
    baseline_ms: float,
    affected_edges: int,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record routing latency spike."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_routing_latency_spike_event(node_id, spike_ms, baseline_ms, affected_edges)
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/provenance-generation")
async def record_provenance_generation_event(
    node_id: str,
    event_count: int,
    generation_rate_eps: float,
    time_window_seconds: int,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record provenance event generation."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_provenance_event_generation(
        node_id, event_count, generation_rate_eps, time_window_seconds
    )
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/provenance-replay")
async def record_provenance_replay_event(
    node_id: str,
    chain_id: str,
    replay_time_ms: float,
    event_count: int,
    chain_length: int,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record provenance chain replay."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_provenance_chain_replay_event(
        node_id, chain_id, replay_time_ms, event_count, chain_length
    )
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/fastlane-envelope")
async def record_fastlane_envelope_event(
    node_id: str,
    envelope_size_bytes: int,
    serialization_time_us: float,
    compression_ratio: Optional[float] = None,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record fastlane envelope serialization."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_fastlane_envelope_event(
        node_id, envelope_size_bytes, serialization_time_us, compression_ratio
    )
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/fastlane-cert-validation")
async def record_fastlane_cert_validation_event(
    node_id: str,
    chain_length: int,
    validation_time_ms: float,
    is_valid: bool,
    error_reason: Optional[str] = None,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record fastlane cert validation."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_fastlane_cert_validation_event(
        node_id, chain_length, validation_time_ms, is_valid, error_reason
    )
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.post("/events/fastlane-schema-validation")
async def record_fastlane_schema_validation_event(
    node_id: str,
    schema_id: str,
    validation_time_ms: float,
    is_valid: bool,
    field_count: int,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Record fastlane schema validation."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    event = create_fastlane_schema_validation_event(
        node_id, schema_id, validation_time_ms, is_valid, field_count
    )
    add_telemetry_event(event.to_dict())
    await broadcast_telemetry_event(event)

    return {"event_id": event.event_id, "status": "recorded"}


@router.get("/events")
async def get_recent_events(
    limit: int = 100,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Get recent telemetry events."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    events = get_telemetry_events(limit=limit)
    return {"events": events, "total": len(events)}


@router.delete("/events")
async def clear_all_events(
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Clear all telemetry events (admin only)."""
    if envelope:
        enforce_permission(envelope, "ADMIN_ACTION")

    clear_telemetry_events()
    return {"status": "cleared"}
