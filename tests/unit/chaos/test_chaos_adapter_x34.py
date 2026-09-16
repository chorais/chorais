"""
Tests for Chaos Adapter — CEIT-2.8.5.4
"""

import pytest
from chorais.chaos.chaos_adapter import (
    create_node_chaos_scenario,
    create_routing_chaos_scenario,
    create_provenance_chaos_scenario,
    create_certification_chaos_scenario,
    create_fastlane_chaos_scenario,
    get_chaos_scenario,
    get_all_chaos_scenarios,
    get_active_chaos_scenarios,
    add_chaos_result,
    get_chaos_result,
    compute_chaos_result,
    compute_chaos_stats,
    reset_chaos_store,
)
from chorais.chaos.chaos_models import (
    ChaosStatus, NodeChaosConfig
)


class TestChaosAdapter:
    """Test chaos adapter factory functions and store operations."""
    
    def setup_method(self):
        """Reset store before each test."""
        reset_chaos_store()
    
    def test_create_node_chaos_scenario(self):
        """Test creating node chaos scenario."""
        scenario = create_node_chaos_scenario(
            name="node_failure",
            description="Test node failure",
            chaos_type="failure",
            affected_nodes=["node_0", "node_1"],
            duration_seconds=60,
            failure_rate_percent=100,
        )
        
        assert scenario.name == "node_failure"
        assert scenario.node_config.chaos_type == "failure"
        assert len(scenario.node_config.affected_nodes) == 2
    
    def test_create_routing_chaos_scenario(self):
        """Test creating routing chaos scenario."""
        edges = [("node_0", "node_1"), ("node_1", "node_2")]
        scenario = create_routing_chaos_scenario(
            name="routing_corruption",
            description="Test routing disruption",
            chaos_type="edge_removal",
            affected_edges=edges,
            corruption_rate_percent=75,
            duration_seconds=120,
        )
        
        assert scenario.name == "routing_corruption"
        assert scenario.routing_config.chaos_type == "edge_removal"
        assert len(scenario.routing_config.affected_edges) == 2
    
    def test_create_provenance_chaos_scenario(self):
        """Test creating provenance chaos scenario."""
        scenario = create_provenance_chaos_scenario(
            name="provenance_corruption",
            description="Test provenance disruption",
            chaos_type="chain_corruption",
            affected_chains=["chain_0"],
            corruption_rate_percent=50,
            event_storm_rate_eps=500.0,
            duration_seconds=90,
        )
        
        assert scenario.name == "provenance_corruption"
        assert scenario.provenance_config.chaos_type == "chain_corruption"
    
    def test_create_certification_chaos_scenario(self):
        """Test creating certification chaos scenario."""
        scenario = create_certification_chaos_scenario(
            name="cert_revocation",
            description="Test certificate revocation",
            chaos_type="revocation_storm",
            affected_nodes=["node_0", "node_1"],
            revocation_rate_percent=100,
            duration_seconds=60,
        )
        
        assert scenario.name == "cert_revocation"
        assert scenario.certification_config.chaos_type == "revocation_storm"
    
    def test_create_fastlane_chaos_scenario(self):
        """Test creating fastlane chaos scenario."""
        scenario = create_fastlane_chaos_scenario(
            name="cache_poisoning",
            description="Test cache attack",
            chaos_type="cache_poisoning",
            poison_rate_percent=80,
            affected_nodes=["node_0", "node_1"],
            duration_seconds=45,
        )
        
        assert scenario.name == "cache_poisoning"
        assert scenario.fastlane_config.chaos_type == "cache_poisoning"
        assert scenario.fastlane_config.poison_rate_percent == 80
    
    def test_add_and_get_scenario(self):
        """Test adding and retrieving scenarios."""
        from chorais.chaos.chaos_adapter import add_chaos_scenario
        scenario = create_node_chaos_scenario(
            name="test", chaos_type="failure", affected_nodes=["node_0"]
        )
        add_chaos_scenario(scenario)
        
        retrieved = get_chaos_scenario(scenario.scenario_id)
        assert retrieved is not None
        assert retrieved.name == "test"
    
    def test_get_all_scenarios(self):
        """Test retrieving all scenarios."""
        from chorais.chaos.chaos_adapter import add_chaos_scenario
        
        scenario1 = create_node_chaos_scenario(
            name="test1", chaos_type="failure", affected_nodes=["node_0"]
        )
        scenario2 = create_routing_chaos_scenario(
            name="test2", chaos_type="edge_removal", affected_edges=[("a", "b")]
        )
        
        add_chaos_scenario(scenario1)
        add_chaos_scenario(scenario2)
        
        all_scenarios = get_all_chaos_scenarios()
        assert len(all_scenarios) == 2
    
    def test_add_result_and_get_result(self):
        """Test adding and retrieving results."""
        from chorais.chaos.chaos_models import ChaosTestResult
        
        result = ChaosTestResult(
            scenario_id="test-123",
            name="Test result",
            duration_seconds=60.0,
            total_events=100,
            successful_events=90,
            failed_events=10,
        )
        
        add_chaos_result(result)
        
        retrieved = get_chaos_result("test-123")
        assert retrieved is not None
        assert retrieved.total_events == 100
    
    def test_compute_chaos_result(self):
        """Test computing chaos result."""
        scenario = create_node_chaos_scenario(
            name="test", chaos_type="failure", affected_nodes=["node_0", "node_1"]
        )
        
        result = compute_chaos_result(
            scenario,
            successful_events=95,
            failed_events=5,
            nodes_affected=2,
            affected_nodes=["node_0", "node_1"],
        )
        
        assert result.total_events == 100
        assert result.successful_events == 95
        assert result.failed_events == 5
        assert result.nodes_affected == 2
    
    def test_compute_chaos_stats(self):
        """Test computing aggregate chaos statistics."""
        from chorais.chaos.chaos_adapter import add_chaos_scenario
        from chorais.chaos.chaos_models import ChaosTestResult
        
        scenario = create_node_chaos_scenario(
            name="test", chaos_type="failure", affected_nodes=["node_0"]
        )
        add_chaos_scenario(scenario)
        
        result = compute_chaos_result(
            scenario,
            successful_events=100,
            failed_events=0,
            nodes_affected=1,
            affected_nodes=["node_0"],
        )
        add_chaos_result(result)
        
        stats = compute_chaos_stats()
        assert stats.total_scenarios >= 1
        assert stats.total_events >= 100
    
    def test_reset_store(self):
        """Test resetting the chaos store."""
        from chorais.chaos.chaos_adapter import add_chaos_scenario
        
        scenario = create_node_chaos_scenario(
            name="test", chaos_type="failure", affected_nodes=["node_0"]
        )
        add_chaos_scenario(scenario)
        
        reset_chaos_store()
        
        all_scenarios = get_all_chaos_scenarios()
        assert len(all_scenarios) == 0
    
    def test_scenario_unique_ids(self):
        """Test that scenarios have unique IDs."""
        from chorais.chaos.chaos_adapter import add_chaos_scenario
        
        scenario1 = create_node_chaos_scenario(
            name="test1", chaos_type="failure", affected_nodes=["node_0"]
        )
        scenario2 = create_node_chaos_scenario(
            name="test2", chaos_type="failure", affected_nodes=["node_0"]
        )
        
        assert scenario1.scenario_id != scenario2.scenario_id
    
    def test_get_active_scenarios(self):
        """Test retrieving active scenarios."""
        from chorais.chaos.chaos_adapter import add_chaos_scenario, update_chaos_scenario
        from chorais.chaos.chaos_models import ChaosStatus
        
        scenario = create_node_chaos_scenario(
            name="test", chaos_type="failure", affected_nodes=["node_0"]
        )
        add_chaos_scenario(scenario)
        
        # Mark as running
        running = scenario.__class__(
            **{**scenario.__dict__, 'status': ChaosStatus.RUNNING}
        )
        update_chaos_scenario(running)
        
        active = get_active_chaos_scenarios()
        assert any(s.status == ChaosStatus.RUNNING for s in active)
