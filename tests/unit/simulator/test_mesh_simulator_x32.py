"""Tests for mesh simulator (CEIT-2.8.5.2)."""

from __future__ import annotations

import pytest
from datetime import datetime, timezone

from chorais.simulator import (
    MeshSimulator,
    SimulationEvent,
    SimulationEventType,
    SimulationScenario,
    get_mesh_simulator,
    reset_mesh_simulator,
)
from chorais.web.mesh.models import (
    NodeHealth,
    NodePosture,
    NodeTrustRank,
    CertificationStatus,
    create_mesh_node,
    create_mesh_topology,
)


class TestSimulationEvent:
    """Test SimulationEvent dataclass."""

    def test_event_creation(self):
        """Test creating simulation event."""
        event = SimulationEvent(
            event_id="event_1",
            event_type=SimulationEventType.NODE_HEALTH_DEGRADE,
            node_id="node_0",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        assert event.node_id == "node_0"
        assert event.event_type == SimulationEventType.NODE_HEALTH_DEGRADE

    def test_event_to_dict(self):
        """Test converting event to dict."""
        event = SimulationEvent(
            event_id="event_1",
            event_type=SimulationEventType.NODE_HEALTH_DEGRADE,
            node_id="node_0",
            timestamp_utc="2026-07-16T00:00:00Z",
            parameters={"target_health": "degraded"},
            duration_seconds=60,
        )
        data = event.to_dict()
        assert data["event_id"] == "event_1"
        assert data["event_type"] == "node_health_degrade"
        assert data["duration_seconds"] == 60


class TestSimulationScenario:
    """Test SimulationScenario dataclass."""

    def test_scenario_creation(self):
        """Test creating scenario."""
        scenario = SimulationScenario(
            scenario_id="scenario_1",
            scenario_name="Test Scenario",
            description="A test scenario",
        )
        assert scenario.scenario_id == "scenario_1"

    def test_scenario_to_dict(self):
        """Test converting scenario to dict."""
        scenario = SimulationScenario(
            scenario_id="scenario_1",
            scenario_name="Test Scenario",
            description="A test scenario",
        )
        data = scenario.to_dict()
        assert data["scenario_id"] == "scenario_1"
        assert data["scenario_name"] == "Test Scenario"


class TestMeshSimulator:
    """Test MeshSimulator class."""

    def setup_method(self):
        """Setup before each test."""
        reset_mesh_simulator()
        self.simulator = MeshSimulator()

    def test_simulator_initialization(self):
        """Test simulator initialization."""
        assert self.simulator.topology is None
        assert len(self.simulator.active_scenarios) == 0
        assert len(self.simulator.completed_scenarios) == 0

    def test_set_topology(self):
        """Test setting mesh topology."""
        nodes = [create_mesh_node("node_0", "Node 0")]
        topology = create_mesh_topology("topo_1", nodes)
        
        self.simulator.set_topology(topology)
        assert self.simulator.topology == topology

    def test_create_scenario(self):
        """Test creating scenario."""
        scenario = self.simulator.create_scenario(
            scenario_id="scenario_1",
            scenario_name="Test Scenario",
            description="Test description",
        )
        assert scenario.scenario_id == "scenario_1"
        assert scenario.active is False

    def test_add_scenario(self):
        """Test adding scenario."""
        scenario = self.simulator.create_scenario(
            scenario_id="scenario_1",
            scenario_name="Test Scenario",
            description="Test",
        )
        self.simulator.add_scenario(scenario)
        
        assert len(self.simulator.active_scenarios) == 1
        assert self.simulator.active_scenarios[0] == scenario

    def test_apply_node_health_degradation(self):
        """Test applying node health degradation."""
        event = self.simulator.apply_node_health_degradation(
            node_id="node_0",
            target_health=NodeHealth.DEGRADED,
            duration_seconds=60,
        )
        assert event.event_type == SimulationEventType.NODE_HEALTH_DEGRADE
        assert event.node_id == "node_0"
        assert event.duration_seconds == 60

    def test_apply_node_posture_change(self):
        """Test applying node posture change."""
        event = self.simulator.apply_node_posture_change(
            node_id="node_0",
            target_posture=NodePosture.RESTRICTED,
            duration_seconds=0,
        )
        assert event.event_type == SimulationEventType.NODE_POSTURE_CHANGE
        assert event.parameters["target_posture"] == "restricted"

    def test_apply_node_trust_rank_change(self):
        """Test applying node trust rank change."""
        event = self.simulator.apply_node_trust_rank_change(
            node_id="node_0",
            target_rank=NodeTrustRank.LOW,
        )
        assert event.event_type == SimulationEventType.NODE_TRUST_RANK_CHANGE
        assert event.parameters["target_rank"] == "low"

    def test_apply_routing_latency_spike(self):
        """Test applying routing latency spike."""
        event = self.simulator.apply_routing_latency_spike(
            node_id="node_0",
            spike_ms=500.0,
            duration_seconds=60,
        )
        assert event.event_type == SimulationEventType.ROUTING_LATENCY_SPIKE
        assert event.parameters["spike_ms"] == 500.0
        assert event.duration_seconds == 60

    def test_apply_certification_expiry(self):
        """Test applying certificate expiry."""
        event = self.simulator.apply_certification_expiry(
            node_id="node_0",
            status=CertificationStatus.EXPIRED,
        )
        assert event.event_type == SimulationEventType.NODE_CERTIFICATION_EXPIRE
        assert event.parameters["cert_status"] == "expired"

    def test_apply_fastlane_cache_invalidation(self):
        """Test applying cache invalidation."""
        event = self.simulator.apply_fastlane_cache_invalidation(
            node_id="node_0",
            cache_size=1000,
            duration_seconds=300,
        )
        assert event.event_type == SimulationEventType.NODE_CACHE_INVALIDATE
        assert event.parameters["cache_size"] == 1000
        assert event.duration_seconds == 300

    def test_apply_provenance_event_storm(self):
        """Test applying event storm."""
        event = self.simulator.apply_provenance_event_storm(
            node_id="node_0",
            event_count=50000,
            duration_seconds=120,
        )
        assert event.event_type == SimulationEventType.PROVENANCE_EVENT_STORM
        assert event.parameters["event_count"] == 50000
        assert event.duration_seconds == 120

    def test_get_simulation_state(self):
        """Test getting simulation state."""
        state = self.simulator.get_simulation_state()
        assert state.topology_id == "unknown"
        assert len(state.active_scenarios) == 0
        assert len(state.completed_scenarios) == 0

    def test_stop_scenario(self):
        """Test stopping scenario."""
        scenario = self.simulator.create_scenario(
            scenario_id="scenario_1",
            scenario_name="Test",
            description="Test",
        )
        self.simulator.add_scenario(scenario)
        
        assert len(self.simulator.active_scenarios) == 1
        self.simulator.stop_scenario("scenario_1")
        assert len(self.simulator.active_scenarios) == 0
        assert len(self.simulator.completed_scenarios) == 1


class TestSimulatorSingleton:
    """Test simulator singleton."""

    def setup_method(self):
        """Setup before each test."""
        reset_mesh_simulator()

    def test_get_simulator_singleton(self):
        """Test getting simulator singleton."""
        sim1 = get_mesh_simulator()
        sim2 = get_mesh_simulator()
        assert sim1 is sim2

    def test_reset_simulator(self):
        """Test resetting simulator."""
        sim1 = get_mesh_simulator()
        scenario = sim1.create_scenario("scenario_1", "Test", "Test")
        sim1.add_scenario(scenario)
        
        reset_mesh_simulator()
        
        sim2 = get_mesh_simulator()
        assert len(sim2.active_scenarios) == 0


class TestComplexScenarios:
    """Test complex simulation scenarios."""

    def setup_method(self):
        """Setup before each test."""
        reset_mesh_simulator()
        self.simulator = MeshSimulator()

    def test_cascade_failures(self):
        """Test creating cascade failure scenario."""
        events = [
            self.simulator.apply_node_health_degradation("node_0", NodeHealth.DEGRADED, 30),
            self.simulator.apply_routing_latency_spike("node_0", 1000.0, 30),
            self.simulator.apply_certification_expiry("node_0"),
        ]
        
        scenario = self.simulator.create_scenario(
            scenario_id="cascade_1",
            scenario_name="Cascade Failure",
            description="Node degradation + latency spike + cert expiry",
            events=events,
        )
        
        assert len(scenario.events) == 3
        self.simulator.add_scenario(scenario)
        assert self.simulator.total_events_applied == 3

    def test_staggered_node_failures(self):
        """Test staggered failures across multiple nodes."""
        events = []
        for node_idx in range(3):
            events.append(
                self.simulator.apply_node_health_degradation(
                    f"node_{node_idx}",
                    NodeHealth.DEGRADED,
                    60 + (node_idx * 30),  # Staggered duration
                )
            )
        
        scenario = self.simulator.create_scenario(
            scenario_id="staggered_1",
            scenario_name="Staggered Failures",
            description="Node failures staggered across time",
            events=events,
        )
        
        self.simulator.add_scenario(scenario)
        state = self.simulator.get_simulation_state()
        assert len(state.active_scenarios) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
