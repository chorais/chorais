"""
E2E Tests for CEIT-2.8.5.4 Chaos System Integration (Phase 6)
Tests: chaos engine, telemetry broadcast, cascade validation, dashboard integration.
"""

import pytest
import json
from datetime import datetime, timezone
from typing import Dict, List
from unittest.mock import AsyncMock, MagicMock, patch

from chorais.chaos.mesh_chaos_engine import (
    MeshChaosEngine,
    create_node_chaos_scenario,
    create_routing_chaos_scenario,
    create_provenance_chaos_scenario,
    create_certification_chaos_scenario,
    create_fastlane_chaos_scenario,
)
from chorais.chaos.chaos_models import (
    ChaosScenario, ChaosStatus, ChaosEventType, ChaosSeverity,
    ChaosTestStats, ChaosTestResult,
)
from chorais.web.telemetry.chaos_telemetry import (
    ChaosTelemetryEvent, ChaosMetricsUpdate, ChaosTelemetryBroadcaster,
)
from chorais.chaos.cascade_validation import (
    ChaosEventCascade, CascadeValidator, DistributedCascadeTracker,
    CascadePhase, CascadeImpact, get_cascade_tracker,
)


@pytest.mark.slow
class TestChaosEngineE2E:
    """E2E tests for chaos engine execution."""
    
    @pytest.fixture
    def chaos_engine(self) -> MeshChaosEngine:
        """Create chaos engine."""
        return MeshChaosEngine()
    
    @pytest.mark.asyncio
    async def test_node_chaos_execution_end_to_end(self, chaos_engine):
        """Test node chaos scenario execution."""
        # Create scenario
        scenario = create_node_chaos_scenario(
            name="Test Node Failure",
            chaos_type="failure",
            affected_nodes=["node_0", "node_1"],
            failure_rate_percent=80,
            duration_seconds=5,
        )
        assert scenario.status == ChaosStatus.CREATED
        
        # Run scenario
        result = await chaos_engine.run_scenario(scenario)
        
        # Validate result
        assert result.status == ChaosStatus.COMPLETED
        assert result.event_count > 0
        # ChaosScenario carries no aggregate affected_nodes list (that lives
        # on ChaosTestResult); affected nodes surface on the generated events.
        event_nodes = {node for event in result.events for node in event.affected_nodes}
        assert len(event_nodes) > 0
        assert result.node_config.duration_seconds == 5
    
    @pytest.mark.asyncio
    async def test_routing_chaos_execution_end_to_end(self, chaos_engine):
        """Test routing chaos scenario execution."""
        scenario = create_routing_chaos_scenario(
            name="Test Edge Removal",
            chaos_type="edge_removal",
            affected_edges=[["node_0", "node_1"], ["node_2", "node_3"]],
            corruption_rate_percent=50,
            duration_seconds=3,
        )
        
        result = await chaos_engine.run_scenario(scenario)
        
        assert result.status == ChaosStatus.COMPLETED
        assert result.event_count > 0
    
    @pytest.mark.asyncio
    async def test_provenance_chaos_execution_end_to_end(self, chaos_engine):
        """Test provenance chaos scenario execution."""
        scenario = create_provenance_chaos_scenario(
            name="Test Chain Corruption",
            chaos_type="chain_corruption",
            affected_chains=["chain_0", "chain_1"],
            corruption_rate_percent=70,
            duration_seconds=3,
        )
        
        result = await chaos_engine.run_scenario(scenario)
        
        assert result.status == ChaosStatus.COMPLETED
        assert result.event_count > 0
    
    @pytest.mark.asyncio
    async def test_certification_chaos_execution_end_to_end(self, chaos_engine):
        """Test certification chaos scenario execution."""
        scenario = create_certification_chaos_scenario(
            name="Test Revocation Storm",
            chaos_type="revocation_storm",
            affected_nodes=["node_0", "node_1", "node_2"],
            revocation_rate_percent=100,
            duration_seconds=2,
        )
        
        result = await chaos_engine.run_scenario(scenario)
        
        assert result.status == ChaosStatus.COMPLETED
        assert result.event_count > 0
    
    @pytest.mark.asyncio
    async def test_fastlane_chaos_execution_end_to_end(self, chaos_engine):
        """Test fastlane chaos scenario execution."""
        scenario = create_fastlane_chaos_scenario(
            name="Test Cache Poisoning",
            chaos_type="cache_poisoning",
            affected_nodes=["node_0", "node_1"],
            poison_rate_percent=60,
            duration_seconds=2,
        )
        
        result = await chaos_engine.run_scenario(scenario)
        
        assert result.status == ChaosStatus.COMPLETED
        assert result.event_count > 0


@pytest.mark.slow
class TestChaosTelemtryBroadcast:
    """E2E tests for chaos telemetry broadcast."""
    
    @pytest.fixture
    def mock_connection_manager(self):
        """Create mock connection manager."""
        manager = MagicMock()
        manager.broadcast = AsyncMock()
        manager.subscriptions = {
            "client_1": [MagicMock(subscription_type="chaos")],
            "client_2": [MagicMock(subscription_type="mesh")],
        }
        return manager
    
    @pytest.fixture
    def broadcaster(self, mock_connection_manager):
        """Create telemetry broadcaster."""
        return ChaosTelemetryBroadcaster(mock_connection_manager)
    
    @pytest.mark.asyncio
    async def test_broadcast_chaos_event(self, broadcaster):
        """Test broadcasting chaos event."""
        event = ChaosTelemetryEvent(
            event_id="evt_123",
            scenario_id="scen_456",
            event_type="node_failure",
            severity="critical",
            timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            affected_nodes=["node_0"],
            affected_edges=[],
            affected_chains=[],
            affected_subsystems=["routing"],
            description="Node 0 failed",
        )
        
        await broadcaster.broadcast_chaos_event(event)
        
        # Verify broadcast was called
        assert broadcaster.connection_manager.broadcast.called
    
    @pytest.mark.asyncio
    async def test_broadcast_chaos_metrics(self, broadcaster):
        """Test broadcasting chaos metrics."""
        metrics = ChaosMetricsUpdate(
            timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            active_scenarios=2,
            total_events_since_start=100,
            total_nodes_affected=3,
            total_edges_affected=2,
            total_chains_affected=1,
            total_certs_affected=0,
            failure_rate_percent=15.5,
            subsystem_failure_rates={"routing": 20.0, "provenance": 10.0},
        )
        
        await broadcaster.broadcast_chaos_metrics(metrics)
        
        assert broadcaster.connection_manager.broadcast.called


@pytest.mark.slow
class TestCascadeValidation:
    """E2E tests for cascade validation."""
    
    @pytest.fixture
    def validator(self) -> CascadeValidator:
        """Create cascade validator."""
        return CascadeValidator()
    
    def test_create_cascade(self, validator):
        """Test cascade creation."""
        cascade = validator.create_cascade(
            scenario_id="scen_123",
            initial_event_type="node_failure",
        )
        
        assert cascade.cascade_id is not None
        assert cascade.scenario_id == "scen_123"
        assert cascade.initial_event_type == "node_failure"
    
    def test_record_phase_impacts(self, validator):
        """Test recording impacts in cascade."""
        cascade = validator.create_cascade(
            scenario_id="scen_123",
            initial_event_type="node_failure",
        )
        
        node_impact = CascadeImpact(
            subsystem="nodes",
            event_count=2,
            affected_entities=["node_0", "node_1"],
            latency_ms=10.0,
            error_rate_percent=25.0,
            timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
        )
        
        validator.record_phase_impact(
            cascade.cascade_id,
            CascadePhase.NODE_IMPACT,
            node_impact,
        )
        
        assert cascade.total_events_generated == 2
        assert len(cascade.entities_affected) == 2
    
    def test_validate_node_chaos_cascade(self, validator):
        """Test validation of node chaos cascade."""
        cascade = validator.create_cascade(
            scenario_id="scen_123",
            initial_event_type="node_failure",
        )
        
        # Record node impact
        validator.record_phase_impact(
            cascade.cascade_id,
            CascadePhase.NODE_IMPACT,
            CascadeImpact(
                subsystem="nodes",
                event_count=2,
                affected_entities=["node_0", "node_1"],
                latency_ms=10.0,
                error_rate_percent=25.0,
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            ),
        )
        
        # Validate
        passed = validator.validate_cascade(cascade.cascade_id)
        assert passed
        assert cascade.validation_passed
        assert len(cascade.validation_errors) == 0
    
    def test_validate_routing_chaos_cascade(self, validator):
        """Test validation of routing chaos cascade."""
        cascade = validator.create_cascade(
            scenario_id="scen_124",
            initial_event_type="edge_removal",
        )
        
        validator.record_phase_impact(
            cascade.cascade_id,
            CascadePhase.ROUTING_IMPACT,
            CascadeImpact(
                subsystem="routing",
                event_count=3,
                affected_entities=["routing_plan_0"],
                latency_ms=50.0,
                error_rate_percent=10.0,
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            ),
        )
        
        passed = validator.validate_cascade(cascade.cascade_id)
        assert passed
    
    def test_cascade_validation_fails_on_missing_impact(self, validator):
        """Test validation fails when expected impact is missing."""
        cascade = validator.create_cascade(
            scenario_id="scen_125",
            initial_event_type="node_failure",
        )
        
        # Don't record any impacts
        passed = validator.validate_cascade(cascade.cascade_id)
        
        assert not passed
        assert len(cascade.validation_errors) > 0


@pytest.mark.slow
class TestDistributedCascadeTracking:
    """E2E tests for distributed cascade tracking."""
    
    @pytest.fixture
    def tracker(self) -> DistributedCascadeTracker:
        """Create cascade tracker."""
        return DistributedCascadeTracker()
    
    @pytest.mark.asyncio
    async def test_track_node_chaos_cascade(self, tracker):
        """Test tracking node chaos cascade."""
        cascade = await tracker.track_cascade_across_mesh(
            scenario_id="scen_200",
            initial_event_type="node_failure",
            initial_nodes=["node_0", "node_1"],
        )
        
        assert cascade.cascade_id is not None
        assert cascade.validation_passed
        assert CascadePhase.NODE_IMPACT in cascade.phases
        assert cascade.total_events_generated > 0
    
    @pytest.mark.asyncio
    async def test_track_routing_chaos_cascade(self, tracker):
        """Test tracking routing chaos cascade."""
        cascade = await tracker.track_cascade_across_mesh(
            scenario_id="scen_201",
            initial_event_type="edge_removal",
            initial_nodes=["node_0"],
        )
        
        assert cascade.validation_passed
        # Routing should trigger routing impact
        assert CascadePhase.ROUTING_IMPACT in cascade.phases
    
    @pytest.mark.asyncio
    async def test_cascade_multi_phase_propagation(self, tracker):
        """Test cascade propagates across multiple phases."""
        cascade = await tracker.track_cascade_across_mesh(
            scenario_id="scen_202",
            initial_event_type="node_failure",
            initial_nodes=["node_0", "node_1", "node_2"],
        )
        
        # Verify cascade includes multiple phases
        assert len(cascade.phases) >= 2
        assert cascade.validation_passed
        
        # Get summary
        summary = tracker.validator.get_cascade_summary(cascade.cascade_id)
        assert summary['total_events_generated'] > 0
        assert summary['total_entities_affected'] > 0
    
    @pytest.mark.asyncio
    async def test_cascade_latency_accumulation(self, tracker):
        """Test cascade accumulates latency across phases."""
        cascade = await tracker.track_cascade_across_mesh(
            scenario_id="scen_203",
            initial_event_type="node_failure",
            initial_nodes=["node_0"],
        )
        
        # Total latency should be sum of phase latencies
        assert cascade.total_latency_added_ms > 0
        assert cascade.total_error_rate_added_percent > 0


@pytest.mark.slow
class TestChaosIntegrationE2E:
    """Integration tests for entire chaos system."""
    
    @pytest.mark.asyncio
    async def test_full_node_chaos_workflow(self):
        """Test complete node chaos workflow."""
        # 1. Create engine
        engine = MeshChaosEngine()
        
        # 2. Create scenario
        scenario = create_node_chaos_scenario(
            name="Full Workflow Node Failure",
            affected_nodes=["node_0"],
            duration_seconds=2,
        )
        assert scenario.status == ChaosStatus.CREATED
        
        # 3. Run scenario
        result = await engine.run_scenario(scenario)
        assert result.status == ChaosStatus.COMPLETED
        
        # 4. Track cascade
        tracker = get_cascade_tracker()
        cascade = await tracker.track_cascade_across_mesh(
            scenario_id=scenario.scenario_id,
            initial_event_type="node_failure",
            initial_nodes=["node_0"],
        )
        
        # 5. Validate cascade
        assert cascade.validation_passed
        assert cascade.total_events_generated > 0
    
    @pytest.mark.asyncio
    async def test_multiple_chaos_scenarios_cascade_independently(self):
        """Test multiple chaos scenarios track independently."""
        engine = MeshChaosEngine()
        tracker = get_cascade_tracker()
        
        # Run 3 different chaos scenarios
        scenarios = [
            create_node_chaos_scenario(
                name="Chaos 1",
                affected_nodes=["node_0"],
                duration_seconds=1,
            ),
            create_routing_chaos_scenario(
                name="Chaos 2",
                affected_edges=[["node_1", "node_2"]],
                duration_seconds=1,
            ),
            create_provenance_chaos_scenario(
                name="Chaos 3",
                affected_chains=["chain_0"],
                duration_seconds=1,
            ),
        ]
        
        cascades = []
        for scenario in scenarios:
            result = await engine.run_scenario(scenario)
            assert result.status == ChaosStatus.COMPLETED
            
            cascade = await tracker.track_cascade_across_mesh(
                scenario_id=scenario.scenario_id,
                initial_event_type="node_failure" if "Chaos 1" in scenario.name else 
                                   "edge_removal" if "Chaos 2" in scenario.name else 
                                   "chain_corruption",
                initial_nodes=["node_0"],
            )
            cascades.append(cascade)
        
        # All cascades should be valid and independent
        for cascade in cascades:
            assert cascade.validation_passed
            assert cascade.cascade_id is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-m", "slow"])
