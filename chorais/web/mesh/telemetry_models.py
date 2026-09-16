"""Live mesh telemetry models (CEIT-2.8.5.3).

Defines telemetry event types for node health, routing, provenance, fastlane,
and certification metrics that stream over WebSocket.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional


class TelemetryEventType(Enum):
    """Telemetry event type enum."""

    # Node events
    NODE_HEALTH_CHANGED = "node_health_changed"
    NODE_POSTURE_CHANGED = "node_posture_changed"
    NODE_TRUST_RANK_CHANGED = "node_trust_rank_changed"
    NODE_LATENCY_SAMPLE = "node_latency_sample"
    NODE_THROUGHPUT_SAMPLE = "node_throughput_sample"
    NODE_ERROR_RATE_CHANGED = "node_error_rate_changed"
    NODE_CERTIFICATION_CHANGED = "node_certification_changed"
    NODE_FASTLANE_CHANGED = "node_fastlane_changed"

    # Routing events
    ROUTING_PLAN_GENERATED = "routing_plan_generated"
    ROUTING_GRAPH_UPDATED = "routing_graph_updated"
    ROUTING_LATENCY_SPIKE = "routing_latency_spike"
    ROUTING_CACHE_HIT = "routing_cache_hit"
    ROUTING_CACHE_MISS = "routing_cache_miss"

    # Provenance events
    PROVENANCE_EVENT_GENERATED = "provenance_event_generated"
    PROVENANCE_CHAIN_REPLAY = "provenance_chain_replay"
    PROVENANCE_CHAIN_INTEGRITY = "provenance_chain_integrity"

    # Fastlane events
    FASTLANE_ENVELOPE_SERIALIZED = "fastlane_envelope_serialized"
    FASTLANE_CERT_VALIDATION = "fastlane_cert_validation"
    FASTLANE_SCHEMA_VALIDATED = "fastlane_schema_validated"
    FASTLANE_CACHE_UPDATED = "fastlane_cache_updated"


class TelemetrySeverity(Enum):
    """Severity levels for telemetry events."""

    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"


@dataclass(frozen=True)
class LiveTelemetryEvent:
    """Base telemetry event."""

    event_id: str
    event_type: TelemetryEventType
    timestamp_utc: str
    node_id: str
    severity: TelemetrySeverity
    subsystem: str
    change_sequence: int
    correlation_id: Optional[str] = None
    metadata: Dict[str, Any] = None

    def __post_init__(self):
        """Validate event."""
        if self.metadata is None:
            object.__setattr__(self, "metadata", {})

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "event_id": self.event_id,
            "event_type": self.event_type.value,
            "timestamp_utc": self.timestamp_utc,
            "node_id": self.node_id,
            "severity": self.severity.value,
            "subsystem": self.subsystem,
            "change_sequence": self.change_sequence,
            "correlation_id": self.correlation_id,
            "metadata": self.metadata,
        }


@dataclass(frozen=True)
class NodeHealthTelemetry(LiveTelemetryEvent):
    """Node health telemetry event."""

    old_health: Optional[str] = None
    new_health: Optional[str] = None
    reason: Optional[str] = None


@dataclass(frozen=True)
class NodePostureTelemetry(LiveTelemetryEvent):
    """Node posture telemetry event."""

    old_posture: Optional[str] = None
    new_posture: Optional[str] = None
    reason: Optional[str] = None


@dataclass(frozen=True)
class NodeTrustRankTelemetry(LiveTelemetryEvent):
    """Node trust rank telemetry event."""

    old_rank: Optional[str] = None
    new_rank: Optional[str] = None
    reason: Optional[str] = None


@dataclass(frozen=True)
class NodeLatencySample(LiveTelemetryEvent):
    """Node latency sample."""

    latency_ms: float = 0.0
    min_ms: float = 0.0
    max_ms: float = 0.0
    p50_ms: float = 0.0
    p99_ms: float = 0.0
    sample_count: int = 0


@dataclass(frozen=True)
class NodeThroughputSample(LiveTelemetryEvent):
    """Node throughput sample."""

    throughput_ops: float = 0.0
    min_ops: float = 0.0
    max_ops: float = 0.0
    avg_ops: float = 0.0
    sample_count: int = 0


@dataclass(frozen=True)
class NodeErrorRateTelemetry(LiveTelemetryEvent):
    """Node error rate telemetry."""

    old_error_rate: float = 0.0
    new_error_rate: float = 0.0
    error_count: int = 0
    total_count: int = 0


@dataclass(frozen=True)
class NodeCertificationTelemetry(LiveTelemetryEvent):
    """Node certification telemetry."""

    old_status: Optional[str] = None
    new_status: Optional[str] = None
    expires_at: Optional[str] = None
    chain_length: Optional[int] = None


@dataclass(frozen=True)
class NodeFastlaneTelemetry(LiveTelemetryEvent):
    """Node fastlane cache telemetry."""

    cache_size: int = 0
    cache_hit_rate: float = 0.0
    hit_count: int = 0
    miss_count: int = 0
    ttl_remaining_seconds: int = 0


@dataclass(frozen=True)
class RoutingPlanGenerated(LiveTelemetryEvent):
    """Routing plan generation event."""

    plan_id: str = ""
    generation_time_ms: float = 0.0
    plan_size: int = 0
    source_nodes: List[str] = None
    target_nodes: List[str] = None

    def __post_init__(self):
        """Initialize list defaults."""
        super().__post_init__()
        if self.source_nodes is None:
            object.__setattr__(self, "source_nodes", [])
        if self.target_nodes is None:
            object.__setattr__(self, "target_nodes", [])


@dataclass(frozen=True)
class RoutingGraphUpdated(LiveTelemetryEvent):
    """Routing graph update event."""

    graph_id: str = ""
    build_time_ms: float = 0.0
    node_count: int = 0
    edge_count: int = 0


@dataclass(frozen=True)
class RoutingLatencySpike(LiveTelemetryEvent):
    """Routing latency spike event."""

    spike_ms: float = 0.0
    baseline_ms: float = 0.0
    spike_ratio: float = 0.0
    affected_edges: int = 0


@dataclass(frozen=True)
class RoutingCacheHit(LiveTelemetryEvent):
    """Routing cache hit event."""

    cache_key: str = ""
    hit_time_us: float = 0.0


@dataclass(frozen=True)
class RoutingCacheMiss(LiveTelemetryEvent):
    """Routing cache miss event."""

    cache_key: str = ""
    recompute_time_ms: float = 0.0


@dataclass(frozen=True)
class ProvenanceEventGenerated(LiveTelemetryEvent):
    """Provenance event generation."""

    event_count: int = 0
    generation_rate_eps: float = 0.0
    time_window_seconds: int = 0


@dataclass(frozen=True)
class ProvenanceChainReplay(LiveTelemetryEvent):
    """Provenance chain replay."""

    chain_id: str = ""
    replay_time_ms: float = 0.0
    event_count: int = 0
    chain_length: int = 0


@dataclass(frozen=True)
class ProvenanceChainIntegrity(LiveTelemetryEvent):
    """Provenance chain integrity check."""

    chain_id: str = ""
    is_valid: bool = True
    error_position: Optional[int] = None
    error_reason: Optional[str] = None


@dataclass(frozen=True)
class FastlaneEnvelopeSerialized(LiveTelemetryEvent):
    """Fastlane envelope serialization event."""

    envelope_size_bytes: int = 0
    serialization_time_us: float = 0.0
    compression_ratio: Optional[float] = None


@dataclass(frozen=True)
class FastlaneCertValidation(LiveTelemetryEvent):
    """Fastlane certification validation event."""

    chain_length: int = 0
    validation_time_ms: float = 0.0
    is_valid: bool = True
    error_reason: Optional[str] = None


@dataclass(frozen=True)
class FastlaneSchemaValidation(LiveTelemetryEvent):
    """Fastlane schema validation event."""

    schema_id: str = ""
    validation_time_ms: float = 0.0
    is_valid: bool = True
    field_count: int = 0


@dataclass(frozen=True)
class FastlaneCacheUpdated(LiveTelemetryEvent):
    """Fastlane cache update event."""

    cache_size_bytes: int = 0
    ttl_seconds: int = 0
    entries_updated: int = 0


# Subscription types
class SubscriptionType(Enum):
    """Subscription filter type."""

    ALL_EVENTS = "all_events"
    NODE_EVENTS = "node_events"
    ROUTING_EVENTS = "routing_events"
    PROVENANCE_EVENTS = "provenance_events"
    FASTLANE_EVENTS = "fastlane_events"
    CERTIFICATION_EVENTS = "certification_events"
    PERFORMANCE_EVENTS = "performance_events"
    CHAOS_EVENTS = "chaos_events"  # NEW: Chaos event subscription


@dataclass(frozen=True)
class Subscription:
    """Telemetry subscription."""

    subscription_id: str
    subscription_type: SubscriptionType
    node_ids: Optional[List[str]] = None
    subsystems: Optional[List[str]] = None
    metric_types: Optional[List[str]] = None
    min_severity: TelemetrySeverity = TelemetrySeverity.INFO

    def matches(self, event: LiveTelemetryEvent) -> bool:
        """Check if subscription matches event."""
        # Check severity
        severity_order = [TelemetrySeverity.INFO, TelemetrySeverity.WARNING, TelemetrySeverity.CRITICAL]
        if severity_order.index(event.severity) < severity_order.index(self.min_severity):
            return False

        # Check node filter
        if self.node_ids and event.node_id not in self.node_ids:
            return False

        # Check subsystem filter
        if self.subsystems and event.subsystem not in self.subsystems:
            return False

        # Check metric type filter
        if self.metric_types and event.event_type.value not in self.metric_types:
            return False

        # Check subscription type
        if self.subscription_type == SubscriptionType.ALL_EVENTS:
            return True
        elif self.subscription_type == SubscriptionType.NODE_EVENTS:
            return event.event_type in [
                TelemetryEventType.NODE_HEALTH_CHANGED,
                TelemetryEventType.NODE_POSTURE_CHANGED,
                TelemetryEventType.NODE_TRUST_RANK_CHANGED,
                TelemetryEventType.NODE_LATENCY_SAMPLE,
                TelemetryEventType.NODE_THROUGHPUT_SAMPLE,
                TelemetryEventType.NODE_ERROR_RATE_CHANGED,
                TelemetryEventType.NODE_CERTIFICATION_CHANGED,
                TelemetryEventType.NODE_FASTLANE_CHANGED,
            ]
        elif self.subscription_type == SubscriptionType.ROUTING_EVENTS:
            return event.event_type in [
                TelemetryEventType.ROUTING_PLAN_GENERATED,
                TelemetryEventType.ROUTING_GRAPH_UPDATED,
                TelemetryEventType.ROUTING_LATENCY_SPIKE,
                TelemetryEventType.ROUTING_CACHE_HIT,
                TelemetryEventType.ROUTING_CACHE_MISS,
            ]
        elif self.subscription_type == SubscriptionType.PROVENANCE_EVENTS:
            return event.event_type in [
                TelemetryEventType.PROVENANCE_EVENT_GENERATED,
                TelemetryEventType.PROVENANCE_CHAIN_REPLAY,
                TelemetryEventType.PROVENANCE_CHAIN_INTEGRITY,
            ]
        elif self.subscription_type == SubscriptionType.FASTLANE_EVENTS:
            return event.event_type in [
                TelemetryEventType.FASTLANE_ENVELOPE_SERIALIZED,
                TelemetryEventType.FASTLANE_CERT_VALIDATION,
                TelemetryEventType.FASTLANE_SCHEMA_VALIDATED,
                TelemetryEventType.FASTLANE_CACHE_UPDATED,
            ]
        elif self.subscription_type == SubscriptionType.CERTIFICATION_EVENTS:
            return event.event_type in [
                TelemetryEventType.NODE_CERTIFICATION_CHANGED,
                TelemetryEventType.FASTLANE_CERT_VALIDATION,
            ]
        elif self.subscription_type == SubscriptionType.PERFORMANCE_EVENTS:
            return event.event_type in [
                TelemetryEventType.NODE_LATENCY_SAMPLE,
                TelemetryEventType.NODE_THROUGHPUT_SAMPLE,
                TelemetryEventType.NODE_ERROR_RATE_CHANGED,
                TelemetryEventType.ROUTING_CACHE_HIT,
                TelemetryEventType.ROUTING_CACHE_MISS,
            ]

        return False


@dataclass(frozen=True)
class TelemetryMessage:
    """Wrapped telemetry message for transport."""

    message_type: str  # "event", "subscription_ack", "error"
    event: Optional[LiveTelemetryEvent] = None
    error_reason: Optional[str] = None
    timestamp_utc: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        data = {
            "message_type": self.message_type,
            "timestamp_utc": self.timestamp_utc,
        }
        if self.event:
            data["event"] = self.event.to_dict()
        if self.error_reason:
            data["error_reason"] = self.error_reason
        return data
