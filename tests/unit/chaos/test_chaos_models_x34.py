"""
Tests for Chaos Models — CEIT-2.8.5.4
"""

import pytest
from datetime import datetime
from chorais.chaos.chaos_models import (
    ChaosEventType, ChaosSeverity, ChaosStatus,
    ChaosScenario, ChaosEvent, NodeChaosConfig,
    RoutingChaosConfig, ChaosTestResult, ChaosTestStats
)


class TestChaosModels:
    """Test chaos model definitions."""
    
    def test_chaos_event_creation(self):
        """Test ChaosEvent creation."""
        event = ChaosEvent(
            event_type=ChaosEventType.NODE_FAILURE,
            severity=ChaosSeverity.CRITICAL,
            affected_nodes=["node_0", "node_1"],
            description="Node failure event",
        )
        
        assert event.event_type == ChaosEventType.NODE_FAILURE
        assert event.severity == ChaosSeverity.CRITICAL
        assert len(event.affected_nodes) == 2
    
    def test_node_chaos_config_creation(self):
        """Test NodeChaosConfig creation."""
        config = NodeChaosConfig(
            chaos_type="failure",
            affected_nodes=["node_0", "node_1"],
            duration_seconds=120,
        )
        
        assert config.chaos_type == "failure"
        assert config.duration_seconds == 120
    
    def test_routing_chaos_config_creation(self):
        """Test RoutingChaosConfig creation."""
        config = RoutingChaosConfig(
            chaos_type="edge_removal",
            affected_edges=[("node_0", "node_1"), ("node_1", "node_2")],
            corruption_rate_percent=80,
        )
        
        assert config.chaos_type == "edge_removal"
        assert len(config.affected_edges) == 2
        assert config.corruption_rate_percent == 80
    
    def test_chaos_scenario_creation(self):
        """Test ChaosScenario creation."""
        config = NodeChaosConfig(
            chaos_type="restart",
            affected_nodes=["node_0"],
            duration_seconds=60,
        )
        scenario = ChaosScenario(
            name="node_restart_test",
            description="Test node restart",
            node_config=config,
            status=ChaosStatus.CREATED,
        )
        
        assert scenario.name == "node_restart_test"
        assert scenario.node_config.chaos_type == "restart"
        assert scenario.status == ChaosStatus.CREATED
    
    def test_chaos_test_result_creation(self):
        """Test ChaosTestResult creation."""
        result = ChaosTestResult(
            scenario_id="test-123",
            name="Node failure test",
            duration_seconds=60.0,
            total_events=100,
            successful_events=95,
            failed_events=5,
            nodes_affected=10,
            success=False,
        )
        
        assert result.total_events == 100
        assert result.successful_events == 95
        assert result.failed_events == 5
        assert result.success is False
    
    def test_chaos_event_type_all_values(self):
        """Test all ChaosEventType values are defined."""
        types = {t.value for t in ChaosEventType}
        
        # Node chaos
        assert "node_failure" in types
        assert "node_restart" in types
        assert "node_partition" in types
        
        # Routing chaos
        assert "edge_removal" in types
        assert "edge_corruption" in types
        
        # Provenance chaos
        assert "chain_corruption" in types
        
        # Certification chaos
        assert "cert_revocation_storm" in types
        
        # Fastlane chaos
        assert "cache_poisoning" in types
    
    def test_chaos_severity_enum_values(self):
        """Test ChaosSeverity enum values."""
        assert ChaosSeverity.INFO.value == "info"
        assert ChaosSeverity.WARN.value == "warn"
        assert ChaosSeverity.CRITICAL.value == "critical"
    
    def test_chaos_status_enum_values(self):
        """Test ChaosStatus enum values."""
        assert ChaosStatus.CREATED.value == "created"
        assert ChaosStatus.RUNNING.value == "running"
        assert ChaosStatus.COMPLETED.value == "completed"
    
    def test_scenario_immutability(self):
        """Test that ChaosScenario is immutable."""
        scenario = ChaosScenario(name="test")
        
        with pytest.raises(AttributeError):
            scenario.name = "modified"  # type: ignore
    
    def test_event_immutability(self):
        """Test that ChaosEvent is immutable."""
        event = ChaosEvent()
        
        with pytest.raises(AttributeError):
            event.severity = ChaosSeverity.INFO  # type: ignore
