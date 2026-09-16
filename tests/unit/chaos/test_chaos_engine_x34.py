"""
Tests for Chaos Engine — CEIT-2.8.5.4
"""

import pytest
import asyncio
from chorais.chaos.mesh_chaos_engine import get_chaos_engine
from chorais.chaos.chaos_adapter import (
    create_node_chaos_scenario,
    create_routing_chaos_scenario,
    create_provenance_chaos_scenario,
    create_certification_chaos_scenario,
    create_fastlane_chaos_scenario,
    get_chaos_result,
    reset_chaos_store,
)
from chorais.chaos.chaos_models import ChaosStatus


class TestChaosEngine:
    """Test chaos engine execution."""
    
    def setup_method(self):
        """Reset store before each test."""
        reset_chaos_store()
    
    def test_engine_singleton(self):
        """Test that engine is a singleton."""
        engine1 = get_chaos_engine()
        engine2 = get_chaos_engine()
        
        assert engine1 is engine2
    
    def test_run_node_chaos_scenario(self):
        """Test running node chaos scenario."""
        async def run_test():
            scenario = create_node_chaos_scenario(
                name="node_test",
                chaos_type="failure",
                affected_nodes=["node_0", "node_1"],
                duration_seconds=1,
                failure_rate_percent=100,
            )
            
            engine = get_chaos_engine()
            completed = await engine.run_scenario(scenario)
            
            assert completed.status == ChaosStatus.COMPLETED
            assert completed.event_count >= 0
            
            result = get_chaos_result(scenario.scenario_id)
            assert result is not None
            assert result.nodes_affected >= 1
        
        asyncio.run(run_test())
    
    def test_run_routing_chaos_scenario(self):
        """Test running routing chaos scenario."""
        async def run_test():
            edges = [("node_0", "node_1"), ("node_1", "node_2")]
            scenario = create_routing_chaos_scenario(
                name="routing_test",
                chaos_type="edge_removal",
                affected_edges=edges,
                corruption_rate_percent=50,
                duration_seconds=1,
            )
            
            engine = get_chaos_engine()
            completed = await engine.run_scenario(scenario)
            
            assert completed.status == ChaosStatus.COMPLETED
            
            result = get_chaos_result(scenario.scenario_id)
            assert result is not None
        
        asyncio.run(run_test())
    
    def test_run_provenance_chaos_scenario(self):
        """Test running provenance chaos scenario."""
        async def run_test():
            scenario = create_provenance_chaos_scenario(
                name="provenance_test",
                chaos_type="chain_corruption",
                affected_chains=["chain_0"],
                corruption_rate_percent=50,
                event_storm_rate_eps=100.0,
                duration_seconds=1,
            )
            
            engine = get_chaos_engine()
            completed = await engine.run_scenario(scenario)
            
            assert completed.status == ChaosStatus.COMPLETED
            
            result = get_chaos_result(scenario.scenario_id)
            assert result is not None
        
        asyncio.run(run_test())
    
    def test_run_certification_chaos_scenario(self):
        """Test running certification chaos scenario."""
        async def run_test():
            scenario = create_certification_chaos_scenario(
                name="cert_test",
                chaos_type="revocation_storm",
                affected_nodes=["node_0", "node_1"],
                revocation_rate_percent=100,
                duration_seconds=1,
            )
            
            engine = get_chaos_engine()
            completed = await engine.run_scenario(scenario)
            
            assert completed.status == ChaosStatus.COMPLETED
            
            result = get_chaos_result(scenario.scenario_id)
            assert result is not None
        
        asyncio.run(run_test())
    
    def test_run_fastlane_chaos_scenario(self):
        """Test running fastlane chaos scenario."""
        async def run_test():
            scenario = create_fastlane_chaos_scenario(
                name="fastlane_test",
                chaos_type="cache_poisoning",
                poison_rate_percent=50,
                affected_nodes=["node_0", "node_1"],
                duration_seconds=1,
            )
            
            engine = get_chaos_engine()
            completed = await engine.run_scenario(scenario)
            
            assert completed.status == ChaosStatus.COMPLETED
            
            result = get_chaos_result(scenario.scenario_id)
            assert result is not None
        
        asyncio.run(run_test())
    
    def test_sequential_scenario_execution(self):
        """Test running multiple scenarios sequentially."""
        async def run_test():
            engine = get_chaos_engine()
            
            scenario1 = create_node_chaos_scenario(
                name="test1", chaos_type="failure", affected_nodes=["node_0"],
                duration_seconds=1, failure_rate_percent=100
            )
            scenario2 = create_node_chaos_scenario(
                name="test2", chaos_type="restart", affected_nodes=["node_1"],
                duration_seconds=1, failure_rate_percent=100
            )
            
            completed1 = await engine.run_scenario(scenario1)
            completed2 = await engine.run_scenario(scenario2)
            
            assert completed1.status == ChaosStatus.COMPLETED
            assert completed2.status == ChaosStatus.COMPLETED
            assert completed1.scenario_id != completed2.scenario_id
        
        asyncio.run(run_test())
    
    def test_chaos_result_has_metrics(self):
        """Test that completed scenarios produce result metrics."""
        async def run_test():
            scenario = create_node_chaos_scenario(
                name="metric_test", chaos_type="failure", affected_nodes=["node_0"],
                duration_seconds=1, failure_rate_percent=100
            )
            
            engine = get_chaos_engine()
            completed = await engine.run_scenario(scenario)
            
            result = get_chaos_result(scenario.scenario_id)
            assert result.total_events >= 0
            assert result.successful_events >= 0
            assert result.failed_events >= 0
        
        asyncio.run(run_test())
    
    def test_node_chaos_status_transitions(self):
        """Test node chaos status transitions."""
        async def run_test():
            scenario = create_node_chaos_scenario(
                name="status_test", chaos_type="failure", affected_nodes=["node_0"],
                duration_seconds=1
            )
            
            from chorais.chaos.chaos_adapter import add_chaos_scenario, get_chaos_scenario
            add_chaos_scenario(scenario)
            
            initial = get_chaos_scenario(scenario.scenario_id)
            assert initial.status == ChaosStatus.CREATED
            
            engine = get_chaos_engine()
            completed = await engine.run_scenario(scenario)
            
            assert completed.status == ChaosStatus.COMPLETED
        
        asyncio.run(run_test())
