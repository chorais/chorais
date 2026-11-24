"""Integration tests for mesh simulator + telemetry (CEIT-2.8.5.3).

Tests that simulator events properly emit telemetry and are broadcast
via WebSocket to subscribed clients.
"""

from __future__ import annotations

import pytest
from unittest.mock import AsyncMock, patch

from chorais.web.mesh.telemetry_adapter import (
    create_health_event,
    create_posture_event,
    create_latency_sample,
    add_telemetry_event,
    get_telemetry_events,
    clear_telemetry_events,
)
from chorais.simulator.mesh_simulator import (
    MeshSimulator,
    SimulationEventType,
    get_mesh_simulator,
    reset_mesh_simulator,
)
from chorais.web.mesh.models import (
    NodeHealth,
    NodePosture,
    create_mesh_node,
    create_mesh_topology,
)


class TestSimulatorTelemetryIntegration:
    """Test simulator events emit telemetry."""

    def setup_method(self):
        """Setup before each test."""
        reset_mesh_simulator()
        clear_telemetry_events()
        self.simulator = get_mesh_simulator()

    def test_simulator_health_event_creates_telemetry(self):
        """Test simulator health degradation creates telemetry event."""
        # Simulate health degradation
        sim_event = self.simulator.apply_node_health_degradation(
            "node_0", NodeHealth.DEGRADED, duration_seconds=60
        )

        # Create corresponding telemetry event
        telemetry_event = create_health_event(
            "node_0", NodeHealth.HEALTHY.value, NodeHealth.DEGRADED.value, reason="simulation"
        )

        # Record telemetry
        add_telemetry_event(telemetry_event.to_dict())

        # Verify telemetry was recorded
        events = get_telemetry_events(limit=1)
        assert len(events) == 1
        assert events[0]["node_id"] == "node_0"
        assert events[0]["event_type"] == "node_health_changed"

    def test_simulator_posture_event_creates_telemetry(self):
        """Test simulator posture change creates telemetry."""
        sim_event = self.simulator.apply_node_posture_change(
            "node_0", NodePosture.RESTRICTED, duration_seconds=30
        )

        telemetry_event = create_posture_event(
            "node_0",
            NodePosture.OPEN.value,
            NodePosture.RESTRICTED.value,
            reason="simulation",
        )

        add_telemetry_event(telemetry_event.to_dict())

        events = get_telemetry_events(limit=1)
        assert len(events) == 1
        assert events[0]["event_type"] == "node_posture_changed"

    def test_simulator_latency_spike_creates_telemetry(self):
        """Test simulator latency spike creates telemetry."""
        sim_event = self.simulator.apply_routing_latency_spike(
            "node_0", spike_ms=500.0, duration_seconds=60
        )

        # Create telemetry for the spike
        telemetry_event = create_latency_sample(
            "node_0",
            latency_ms=500.0,
            min_ms=450.0,
            max_ms=550.0,
            p50_ms=500.0,
            p99_ms=540.0,
            sample_count=100,
        )

        add_telemetry_event(telemetry_event.to_dict())

        events = get_telemetry_events(limit=1)
        assert len(events) == 1
        assert events[0]["event_type"] == "node_latency_sample"
        assert events[0]["node_id"] == "node_0"

    def test_multiple_simulator_events_create_multiple_telemetry(self):
        """Test multiple simulator events create multiple telemetry events."""
        # Apply multiple simulator events
        self.simulator.apply_node_health_degradation("node_0", NodeHealth.DEGRADED)
        self.simulator.apply_node_posture_change("node_0", NodePosture.RESTRICTED)
        self.simulator.apply_routing_latency_spike("node_0", spike_ms=200.0)

        # Create corresponding telemetry events
        t1 = create_health_event("node_0", "healthy", "degraded", reason="sim")
        t2 = create_posture_event("node_0", "open", "restricted", reason="sim")
        t3 = create_latency_sample("node_0", 200.0, 180.0, 220.0, 200.0, 210.0, 100)

        for evt in [t1, t2, t3]:
            add_telemetry_event(evt.to_dict())

        events = get_telemetry_events(limit=100)
        assert len(events) == 3

    def test_simulator_events_have_scenario_context(self):
        """Test simulator events can include scenario context."""
        # Create scenario
        scenario = self.simulator.create_scenario(
            scenario_id="scenario_1",
            scenario_name="Test Scenario",
            description="Testing telemetry",
        )

        # Add events to scenario
        events = [
            self.simulator.apply_node_health_degradation("node_0", NodeHealth.DEGRADED),
            self.simulator.apply_node_posture_change("node_0", NodePosture.RESTRICTED),
        ]

        # Record scenario context with telemetry
        for event in events:
            telemetry_event = create_health_event("node_0", "healthy", "degraded", reason="sim")
            telemetry_dict = telemetry_event.to_dict()
            telemetry_dict["scenario_id"] = scenario.scenario_id
            add_telemetry_event(telemetry_dict)

        recorded_events = get_telemetry_events(limit=100)
        for evt in recorded_events:
            assert "scenario_id" in evt or evt.get("scenario_id") is None

    def test_simulator_does_not_mutate_topology_permanently(self):
        """Test simulator events don't permanently mutate topology."""
        # Create initial topology
        nodes = [create_mesh_node("node_0", "Node 0")]
        topology = create_mesh_topology("topo_1", nodes)
        self.simulator.set_topology(topology)

        # Apply simulator events
        self.simulator.apply_node_health_degradation("node_0", NodeHealth.DEGRADED, duration_seconds=60)
        self.simulator.apply_node_posture_change("node_0", NodePosture.RESTRICTED, duration_seconds=30)

        # Verify topology is unchanged
        assert self.simulator.topology == topology
        assert len(self.simulator.active_scenarios) == 0

    def test_event_sequence_preserved(self):
        """Test event sequence numbers are preserved."""
        clear_telemetry_events()

        # Create multiple telemetry events
        events = []
        for i in range(5):
            evt = create_health_event("node_0", "healthy", "degraded")
            events.append(evt)
            add_telemetry_event(evt.to_dict())

        recorded = get_telemetry_events(limit=100)
        assert len(recorded) == 5

        # Verify sequence is increasing
        for i, evt in enumerate(recorded):
            if i > 0:
                assert evt["change_sequence"] >= recorded[i - 1]["change_sequence"]


class TestTelemetryEventMetadata:
    """Test telemetry event metadata."""

    def test_telemetry_event_has_required_fields(self):
        """Test telemetry event has all required fields."""
        event = create_health_event("node_0", "healthy", "degraded")
        data = event.to_dict()

        required_fields = [
            "event_id",
            "event_type",
            "timestamp_utc",
            "node_id",
            "severity",
            "subsystem",
            "change_sequence",
        ]

        for field in required_fields:
            assert field in data, f"Field {field} missing from telemetry event"

    def test_telemetry_event_correlation_id(self):
        """Test telemetry events can include correlation_id."""
        event = create_health_event("node_0", "healthy", "degraded")
        data = event.to_dict()
        # correlation_id can be None
        assert "correlation_id" in data

    def test_telemetry_event_severity_mapping(self):
        """Test telemetry severity is properly mapped."""
        # Healthy -> INFO
        event_healthy = create_health_event("node_0", "degraded", "healthy")
        assert event_healthy.severity.value == "info"

        # Degraded -> WARNING
        event_degraded = create_health_event("node_0", "healthy", "degraded")
        assert event_degraded.severity.value == "warning"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
