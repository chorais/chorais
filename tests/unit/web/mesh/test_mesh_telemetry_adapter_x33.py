"""Tests for mesh telemetry adapter (CEIT-2.8.5.3)."""

from __future__ import annotations

import pytest

from chorais.web.mesh.telemetry_adapter import (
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
    reset_telemetry_sequence,
)
from chorais.web.mesh.telemetry_models import TelemetrySeverity


class TestHealthEventFactory:
    """Test health event factory."""

    def test_health_event_creation(self):
        """Test creating health event."""
        event = create_health_event(
            node_id="node_0",
            old_health="healthy",
            new_health="degraded",
            reason="cpu_high",
        )
        assert event.node_id == "node_0"
        assert event.old_health == "healthy"
        assert event.new_health == "degraded"
        assert event.severity == TelemetrySeverity.WARNING

    def test_health_event_healthy_severity(self):
        """Test health event with healthy status."""
        event = create_health_event(
            node_id="node_0",
            old_health="degraded",
            new_health="healthy",
        )
        assert event.severity == TelemetrySeverity.INFO

    def test_health_event_critical_severity(self):
        """Test health event with unhealthy status."""
        event = create_health_event(
            node_id="node_0",
            old_health="healthy",
            new_health="unhealthy",
        )
        assert event.severity == TelemetrySeverity.CRITICAL


class TestPostureTelemetry:
    """Test posture event factory."""

    def test_posture_event(self):
        """Test posture event creation."""
        event = create_posture_event(
            node_id="node_0",
            old_posture="open",
            new_posture="restricted",
            reason="threat_detected",
        )
        assert event.node_id == "node_0"
        assert event.old_posture == "open"
        assert event.new_posture == "restricted"
        assert event.severity == TelemetrySeverity.WARNING


class TestTrustRankTelemetry:
    """Test trust rank event factory."""

    def test_trust_rank_event(self):
        """Test trust rank event."""
        event = create_trust_rank_event(
            node_id="node_0",
            old_rank="high",
            new_rank="low",
            reason="violations_detected",
        )
        assert event.node_id == "node_0"
        assert event.old_rank == "high"
        assert event.new_rank == "low"
        assert event.severity == TelemetrySeverity.WARNING


class TestLatencySample:
    """Test latency sample factory."""

    def test_latency_sample_normal(self):
        """Test normal latency sample."""
        event = create_latency_sample(
            node_id="node_0",
            latency_ms=45.5,
            min_ms=40.0,
            max_ms=50.0,
            p50_ms=45.0,
            p99_ms=49.0,
            sample_count=1000,
        )
        assert event.latency_ms == 45.5
        assert event.severity == TelemetrySeverity.INFO

    def test_latency_sample_high(self):
        """Test high latency sample."""
        event = create_latency_sample(
            node_id="node_0",
            latency_ms=150.0,
            min_ms=140.0,
            max_ms=160.0,
            p50_ms=150.0,
            p99_ms=159.0,
            sample_count=1000,
        )
        assert event.severity == TelemetrySeverity.WARNING


class TestThroughputSample:
    """Test throughput sample factory."""

    def test_throughput_sample(self):
        """Test throughput sample."""
        event = create_throughput_sample(
            node_id="node_0",
            throughput_ops=9500.0,
            min_ops=9000.0,
            max_ops=10000.0,
            avg_ops=9500.0,
            sample_count=5000,
        )
        assert event.throughput_ops == 9500.0


class TestErrorRateTelemetry:
    """Test error rate event factory."""

    def test_error_rate_low(self):
        """Test low error rate."""
        event = create_error_rate_event(
            node_id="node_0",
            old_error_rate=0.0,
            new_error_rate=0.01,
            error_count=10,
            total_count=1000,
        )
        assert event.new_error_rate == 0.01
        assert event.severity == TelemetrySeverity.INFO

    def test_error_rate_warning(self):
        """Test warning error rate."""
        event = create_error_rate_event(
            node_id="node_0",
            old_error_rate=0.01,
            new_error_rate=0.06,
            error_count=60,
            total_count=1000,
        )
        assert event.severity == TelemetrySeverity.WARNING

    def test_error_rate_critical(self):
        """Test critical error rate."""
        event = create_error_rate_event(
            node_id="node_0",
            old_error_rate=0.01,
            new_error_rate=0.15,
            error_count=150,
            total_count=1000,
        )
        assert event.severity == TelemetrySeverity.CRITICAL


class TestCertificationTelemetry:
    """Test certification event factory."""

    def test_certification_event_valid(self):
        """Test certification event."""
        event = create_certification_event(
            node_id="node_0",
            old_status="active",
            new_status="active",
            expires_at="2027-01-01T00:00:00Z",
            chain_length=3,
        )
        assert event.new_status == "active"
        assert event.chain_length == 3
        assert event.severity == TelemetrySeverity.INFO

    def test_certification_event_expired(self):
        """Test expired certification."""
        event = create_certification_event(
            node_id="node_0",
            old_status="active",
            new_status="expired",
        )
        assert event.severity == TelemetrySeverity.CRITICAL


class TestFastlaneTelemetry:
    """Test fastlane telemetry factories."""

    def test_fastlane_cache_event(self):
        """Test fastlane cache event."""
        event = create_fastlane_event(
            node_id="node_0",
            cache_size=1000,
            cache_hit_rate=0.95,
            hit_count=950,
            miss_count=50,
            ttl_remaining_seconds=300,
        )
        assert event.cache_size == 1000
        assert event.cache_hit_rate == 0.95

    def test_envelope_serialization_event(self):
        """Test envelope serialization event."""
        event = create_fastlane_envelope_event(
            node_id="node_0",
            envelope_size_bytes=2048,
            serialization_time_us=850.0,
            compression_ratio=0.75,
        )
        assert event.envelope_size_bytes == 2048
        assert event.compression_ratio == 0.75

    def test_cert_validation_event_valid(self):
        """Test cert validation event (valid)."""
        event = create_fastlane_cert_validation_event(
            node_id="node_0",
            chain_length=3,
            validation_time_ms=50.0,
            is_valid=True,
        )
        assert event.is_valid is True
        assert event.severity == TelemetrySeverity.INFO

    def test_cert_validation_event_invalid(self):
        """Test cert validation event (invalid)."""
        event = create_fastlane_cert_validation_event(
            node_id="node_0",
            chain_length=3,
            validation_time_ms=50.0,
            is_valid=False,
            error_reason="chain_broken",
        )
        assert event.is_valid is False
        assert event.severity == TelemetrySeverity.CRITICAL


class TestRoutingTelemetry:
    """Test routing telemetry factories."""

    def test_routing_plan_event(self):
        """Test routing plan event."""
        event = create_routing_plan_event(
            node_id="node_0",
            plan_id="plan_1",
            generation_time_ms=125.5,
            plan_size=512,
            source_nodes=["node_0", "node_1"],
            target_nodes=["node_3", "node_4"],
        )
        assert event.plan_id == "plan_1"
        assert len(event.source_nodes) == 2

    def test_latency_spike_event_normal(self):
        """Test latency spike (normal)."""
        event = create_routing_latency_spike_event(
            node_id="node_0",
            spike_ms=50.0,
            baseline_ms=100.0,
            affected_edges=5,
        )
        assert event.spike_ratio == 0.5
        assert event.severity == TelemetrySeverity.INFO

    def test_latency_spike_event_warning(self):
        """Test latency spike (warning)."""
        event = create_routing_latency_spike_event(
            node_id="node_0",
            spike_ms=300.0,
            baseline_ms=100.0,
            affected_edges=5,
        )
        assert event.spike_ratio == 3.0
        assert event.severity == TelemetrySeverity.WARNING

    def test_latency_spike_event_critical(self):
        """Test latency spike (critical)."""
        event = create_routing_latency_spike_event(
            node_id="node_0",
            spike_ms=600.0,
            baseline_ms=100.0,
            affected_edges=5,
        )
        assert event.spike_ratio == 6.0
        assert event.severity == TelemetrySeverity.CRITICAL


class TestProvenanceTelemetry:
    """Test provenance telemetry factories."""

    def test_provenance_event_generation(self):
        """Test provenance event generation."""
        event = create_provenance_event_generation(
            node_id="node_0",
            event_count=5000,
            generation_rate_eps=416.67,
            time_window_seconds=12,
        )
        assert event.event_count == 5000
        assert event.generation_rate_eps == 416.67

    def test_provenance_chain_replay(self):
        """Test provenance chain replay."""
        event = create_provenance_chain_replay_event(
            node_id="node_0",
            chain_id="chain_1",
            replay_time_ms=250.0,
            event_count=100,
            chain_length=50,
        )
        assert event.chain_id == "chain_1"
        assert event.event_count == 100


class TestTelemetryStore:
    """Test telemetry event store."""

    def setup_method(self):
        """Setup before each test."""
        clear_telemetry_events()
        reset_telemetry_sequence()

    def test_add_telemetry_event(self):
        """Test adding telemetry event."""
        event = create_health_event("node_0", "healthy", "degraded")
        add_telemetry_event(event.to_dict())
        events = get_telemetry_events()
        assert len(events) == 1

    def test_get_telemetry_events_limit(self):
        """Test getting events with limit."""
        for i in range(10):
            event = create_health_event("node_0", "healthy", "degraded")
            add_telemetry_event(event.to_dict())
        
        events = get_telemetry_events(limit=5)
        assert len(events) == 5

    def test_clear_telemetry_events(self):
        """Test clearing events."""
        event = create_health_event("node_0", "healthy", "degraded")
        add_telemetry_event(event.to_dict())
        clear_telemetry_events()
        events = get_telemetry_events()
        assert len(events) == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
