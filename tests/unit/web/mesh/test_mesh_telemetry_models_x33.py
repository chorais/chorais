"""Tests for mesh telemetry models (CEIT-2.8.5.3)."""

from __future__ import annotations

import pytest
from datetime import datetime, timezone

from chorais.web.mesh.telemetry_models import (
    TelemetryEventType,
    TelemetrySeverity,
    LiveTelemetryEvent,
    NodeHealthTelemetry,
    NodeLatencySample,
    NodeThroughputSample,
    RoutingPlanGenerated,
    RoutingCacheHit,
    ProvenanceEventGenerated,
    FastlaneEnvelopeSerialized,
    Subscription,
    SubscriptionType,
    TelemetryMessage,
)


class TestTelemetryEventType:
    """Test TelemetryEventType enum."""

    def test_node_event_types(self):
        """Test node event types exist."""
        assert TelemetryEventType.NODE_HEALTH_CHANGED.value == "node_health_changed"
        assert TelemetryEventType.NODE_POSTURE_CHANGED.value == "node_posture_changed"
        assert TelemetryEventType.NODE_CERTIFICATION_CHANGED.value == "node_certification_changed"

    def test_routing_event_types(self):
        """Test routing event types exist."""
        assert TelemetryEventType.ROUTING_PLAN_GENERATED.value == "routing_plan_generated"
        assert TelemetryEventType.ROUTING_CACHE_HIT.value == "routing_cache_hit"

    def test_provenance_event_types(self):
        """Test provenance event types exist."""
        assert TelemetryEventType.PROVENANCE_EVENT_GENERATED.value == "provenance_event_generated"

    def test_fastlane_event_types(self):
        """Test fastlane event types exist."""
        assert TelemetryEventType.FASTLANE_ENVELOPE_SERIALIZED.value == "fastlane_envelope_serialized"


class TestLiveTelemetryEvent:
    """Test base LiveTelemetryEvent."""

    def test_event_creation(self):
        """Test creating base event."""
        event = LiveTelemetryEvent(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="health",
            change_sequence=1,
        )
        assert event.node_id == "node_0"
        assert event.severity == TelemetrySeverity.INFO

    def test_event_to_dict(self):
        """Test converting event to dict."""
        event = LiveTelemetryEvent(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.WARNING,
            subsystem="health",
            change_sequence=1,
            correlation_id="corr_1",
        )
        data = event.to_dict()
        assert data["event_type"] == "node_health_changed"
        assert data["severity"] == "warning"
        assert data["correlation_id"] == "corr_1"

    def test_event_immutable(self):
        """Test event is frozen."""
        event = LiveTelemetryEvent(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="health",
            change_sequence=1,
        )
        with pytest.raises(AttributeError):
            event.node_id = "node_1"


class TestNodeTelemetry:
    """Test node-specific telemetry events."""

    def test_health_telemetry(self):
        """Test node health telemetry."""
        event = NodeHealthTelemetry(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.WARNING,
            subsystem="health",
            change_sequence=1,
            old_health="healthy",
            new_health="degraded",
            reason="cpu_threshold_exceeded",
        )
        assert event.old_health == "healthy"
        assert event.new_health == "degraded"

    def test_latency_sample(self):
        """Test node latency sample."""
        event = NodeLatencySample(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_LATENCY_SAMPLE,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="routing",
            change_sequence=1,
            latency_ms=45.5,
            min_ms=40.0,
            max_ms=50.0,
            p50_ms=45.0,
            p99_ms=49.0,
            sample_count=1000,
        )
        assert event.latency_ms == 45.5
        assert event.sample_count == 1000

    def test_throughput_sample(self):
        """Test node throughput sample."""
        event = NodeThroughputSample(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_THROUGHPUT_SAMPLE,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="routing",
            change_sequence=1,
            throughput_ops=9500.0,
            min_ops=9000.0,
            max_ops=10000.0,
            avg_ops=9500.0,
            sample_count=5000,
        )
        assert event.throughput_ops == 9500.0


class TestRoutingTelemetry:
    """Test routing telemetry events."""

    def test_plan_generated(self):
        """Test routing plan generated."""
        event = RoutingPlanGenerated(
            event_id="evt_0",
            event_type=TelemetryEventType.ROUTING_PLAN_GENERATED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="routing",
            change_sequence=1,
            plan_id="plan_1",
            generation_time_ms=125.5,
            plan_size=512,
            source_nodes=["node_0", "node_1"],
            target_nodes=["node_3", "node_4"],
        )
        assert event.plan_id == "plan_1"
        assert len(event.source_nodes) == 2
        assert event.generation_time_ms == 125.5

    def test_cache_hit(self):
        """Test routing cache hit."""
        event = RoutingCacheHit(
            event_id="evt_0",
            event_type=TelemetryEventType.ROUTING_CACHE_HIT,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="routing",
            change_sequence=1,
            cache_key="route_node0_node3",
            hit_time_us=150.0,
        )
        assert event.cache_key == "route_node0_node3"
        assert event.hit_time_us == 150.0


class TestProvenanceTelemetry:
    """Test provenance telemetry."""

    def test_event_generated(self):
        """Test provenance event generated."""
        event = ProvenanceEventGenerated(
            event_id="evt_0",
            event_type=TelemetryEventType.PROVENANCE_EVENT_GENERATED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="provenance",
            change_sequence=1,
            event_count=5000,
            generation_rate_eps=416.67,
            time_window_seconds=12,
        )
        assert event.event_count == 5000
        assert event.generation_rate_eps == 416.67


class TestFastlaneTelemetry:
    """Test fastlane telemetry."""

    def test_envelope_serialized(self):
        """Test fastlane envelope serialized."""
        event = FastlaneEnvelopeSerialized(
            event_id="evt_0",
            event_type=TelemetryEventType.FASTLANE_ENVELOPE_SERIALIZED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="fastlane",
            change_sequence=1,
            envelope_size_bytes=2048,
            serialization_time_us=850.0,
            compression_ratio=0.75,
        )
        assert event.envelope_size_bytes == 2048
        assert event.compression_ratio == 0.75


class TestSubscription:
    """Test Subscription type."""

    def test_all_events_subscription(self):
        """Test subscription that matches all events."""
        sub = Subscription(
            subscription_id="sub_1",
            subscription_type=SubscriptionType.ALL_EVENTS,
        )
        event = NodeHealthTelemetry(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="health",
            change_sequence=1,
            old_health="healthy",
            new_health="degraded",
        )
        assert sub.matches(event)

    def test_node_events_subscription(self):
        """Test subscription filtered to node events."""
        sub = Subscription(
            subscription_id="sub_1",
            subscription_type=SubscriptionType.NODE_EVENTS,
        )
        node_event = NodeHealthTelemetry(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="health",
            change_sequence=1,
        )
        routing_event = RoutingCacheHit(
            event_id="evt_1",
            event_type=TelemetryEventType.ROUTING_CACHE_HIT,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="routing",
            change_sequence=2,
            cache_key="key",
            hit_time_us=100.0,
        )
        assert sub.matches(node_event)
        assert not sub.matches(routing_event)

    def test_node_id_filter(self):
        """Test subscription filtered by node_id."""
        sub = Subscription(
            subscription_id="sub_1",
            subscription_type=SubscriptionType.ALL_EVENTS,
            node_ids=["node_0", "node_1"],
        )
        event_0 = NodeHealthTelemetry(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="health",
            change_sequence=1,
        )
        event_2 = NodeHealthTelemetry(
            event_id="evt_1",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:01Z",
            node_id="node_2",
            severity=TelemetrySeverity.INFO,
            subsystem="health",
            change_sequence=2,
        )
        assert sub.matches(event_0)
        assert not sub.matches(event_2)

    def test_severity_filter(self):
        """Test subscription filtered by severity."""
        sub = Subscription(
            subscription_id="sub_1",
            subscription_type=SubscriptionType.ALL_EVENTS,
            min_severity=TelemetrySeverity.WARNING,
        )
        info_event = NodeHealthTelemetry(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="health",
            change_sequence=1,
        )
        warn_event = NodeHealthTelemetry(
            event_id="evt_1",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:01Z",
            node_id="node_0",
            severity=TelemetrySeverity.WARNING,
            subsystem="health",
            change_sequence=2,
        )
        assert not sub.matches(info_event)
        assert sub.matches(warn_event)


class TestTelemetryMessage:
    """Test TelemetryMessage wrapper."""

    def test_event_message(self):
        """Test message with event."""
        event = NodeHealthTelemetry(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="health",
            change_sequence=1,
        )
        msg = TelemetryMessage(
            message_type="event",
            event=event,
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        data = msg.to_dict()
        assert data["message_type"] == "event"
        assert "event" in data
        assert data["event"]["event_type"] == "node_health_changed"

    def test_error_message(self):
        """Test error message."""
        msg = TelemetryMessage(
            message_type="error",
            error_reason="connection_failed",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        data = msg.to_dict()
        assert data["message_type"] == "error"
        assert data["error_reason"] == "connection_failed"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
