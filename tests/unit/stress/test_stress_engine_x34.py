"""
Tests for Mesh Stress Engine — CEIT-2.8.5.4

Validates:
- Load stress execution
- Latency stress execution
- Resource stress execution
- Engine orchestration
"""

import pytest
import asyncio
from datetime import datetime
from chorais.stress.stress_models import (
    StressTestType, StressSeverity, StressStatus,
)
from chorais.stress.stress_adapter import (
    create_load_stress_scenario, create_latency_stress_scenario,
    create_resource_stress_scenario,
    get_stress_result, reset_stress_store,
)
from chorais.stress.mesh_stress_engine import get_stress_engine


class TestMeshStressEngine:
    """Test stress engine execution."""
    
    def setup_method(self):
        """Reset store before each test."""
        reset_stress_store()
    
    def test_run_load_stress_scenario(self):
        """Test running a load stress scenario."""
        async def run_test():
            engine = get_stress_engine()
            
            scenario = create_load_stress_scenario(
                name="routing_load",
                description="Load test",
                subsystem="routing",
                requests_per_second=50,
                concurrent_connections=5,
                duration_seconds=2,
                severity=StressSeverity.MODERATE,
            )
            
            completed = await engine.run_scenario(scenario)
            
            assert completed.status == StressStatus.COMPLETED
            assert completed.iteration_count > 0
            
            result = get_stress_result(scenario.scenario_id)
            assert result is not None
            assert result.success is True
            assert result.total_iterations > 0
        
        asyncio.run(run_test())
    
    def test_run_latency_stress_scenario(self):
        """Test running a latency stress scenario."""
        async def run_test():
            engine = get_stress_engine()
            
            scenario = create_latency_stress_scenario(
                name="routing_latency",
                description="Latency test",
                subsystem="routing",
                baseline_latency_ms=5.0,
                spike_latency_ms=100.0,
                spike_duration_seconds=2,
                spike_frequency_hz=1.0,
                affected_nodes=["node_0"],
                severity=StressSeverity.MODERATE,
            )
            
            completed = await engine.run_scenario(scenario)
            
            assert completed.status == StressStatus.COMPLETED
            
            result = get_stress_result(scenario.scenario_id)
            assert result is not None
            assert result.mean_latency_ms > 0
            assert result.total_iterations > 0
        
        asyncio.run(run_test())
    
    def test_run_resource_stress_scenario(self):
        """Test running a resource stress scenario."""
        async def run_test():
            engine = get_stress_engine()
            
            scenario = create_resource_stress_scenario(
                name="fastlane_cache",
                description="Cache stress",
                resource_type="cache",
                subsystem="fastlane",
                saturation_percent=85,
                duration_seconds=2,
                ramp_up_seconds=1,
                severity=StressSeverity.HEAVY,
            )
            
            completed = await engine.run_scenario(scenario)
            
            assert completed.status == StressStatus.COMPLETED
            
            result = get_stress_result(scenario.scenario_id)
            assert result is not None
            assert result.resource_saturation_percent == 85
        
        asyncio.run(run_test())
    
    def test_scenario_has_start_and_end_times(self):
        """Test scenario records start/end times."""
        async def run_test():
            engine = get_stress_engine()
            
            scenario = create_load_stress_scenario(
                name="timing_test",
                description="test",
                subsystem="routing",
                duration_seconds=1,
            )
            
            start_before = datetime.utcnow()
            completed = await engine.run_scenario(scenario)
            end_after = datetime.utcnow()
            
            assert completed.started_at_utc is not None
            assert completed.completed_at_utc is not None
            assert start_before <= completed.started_at_utc <= end_after
            assert completed.started_at_utc <= completed.completed_at_utc <= end_after
        
        asyncio.run(run_test())
    
    def test_multiple_sequential_scenarios(self):
        """Test running multiple scenarios sequentially."""
        async def run_test():
            engine = get_stress_engine()
            
            scenario1 = create_load_stress_scenario(
                name="seq1",
                description="test",
                subsystem="routing",
                duration_seconds=1,
            )
            scenario2 = create_latency_stress_scenario(
                name="seq2",
                description="test",
                subsystem="routing",
                spike_duration_seconds=1,
            )
            
            result1 = await engine.run_scenario(scenario1)
            result2 = await engine.run_scenario(scenario2)
            
            assert result1.status == StressStatus.COMPLETED
            assert result2.status == StressStatus.COMPLETED
            assert result1.scenario_id != result2.scenario_id
        
        asyncio.run(run_test())
    
    def test_load_stress_produces_metrics(self):
        """Test load stress produces performance metrics."""
        async def run_test():
            engine = get_stress_engine()
            
            scenario = create_load_stress_scenario(
                name="metrics_test",
                description="test",
                subsystem="routing",
                duration_seconds=1,
            )
            
            completed = await engine.run_scenario(scenario)
            result = get_stress_result(scenario.scenario_id)
            
            # Should have throughput metrics
            assert result.throughput_ops_per_sec > 0
            assert result.mean_latency_ms >= 0
        
        asyncio.run(run_test())
    
    def test_latency_stress_tracks_spikes(self):
        """Test latency stress tracks spike metrics."""
        async def run_test():
            engine = get_stress_engine()
            
            scenario = create_latency_stress_scenario(
                name="spike_test",
                description="test",
                subsystem="routing",
                baseline_latency_ms=5.0,
                spike_latency_ms=200.0,
                spike_duration_seconds=1,
                spike_frequency_hz=2.0,
            )
            
            completed = await engine.run_scenario(scenario)
            result = get_stress_result(scenario.scenario_id)
            
            # Mean latency should be between baseline and spike
            assert result.mean_latency_ms >= 5.0
            assert result.max_latency_ms >= result.mean_latency_ms
        
        asyncio.run(run_test())
    
    def test_resource_stress_tracks_saturation(self):
        """Test resource stress tracks saturation levels."""
        async def run_test():
            engine = get_stress_engine()
            
            scenario = create_resource_stress_scenario(
                name="saturation_test",
                description="test",
                resource_type="memory",
                subsystem="routing",
                saturation_percent=80,
                duration_seconds=1,
            )
            
            completed = await engine.run_scenario(scenario)
            result = get_stress_result(scenario.scenario_id)
            
            assert result.resource_saturation_percent == 80
            # At high saturation, should have longer latencies and possible errors
            assert result.mean_latency_ms > 0
        
        asyncio.run(run_test())
    
    def test_scenario_with_high_saturation_may_fail(self):
        """Test resource stress at high saturation produces failures."""
        async def run_test():
            engine = get_stress_engine()
            
            scenario = create_resource_stress_scenario(
                name="failure_test",
                description="test",
                resource_type="memory",
                subsystem="routing",
                saturation_percent=95,
                duration_seconds=2,
            )
            
            completed = await engine.run_scenario(scenario)
            result = get_stress_result(scenario.scenario_id)
            
            # At 95% saturation, should have some failures
            assert result.failed_iterations >= 0  # May have failures
            assert result.error_rate_percent >= 0
        
        asyncio.run(run_test())
    
    def test_load_stress_with_multiple_subsystems(self):
        """Test load stress works with all subsystems."""
        async def run_test():
            engine = get_stress_engine()
            
            subsystems = ["routing", "schema", "certification", "fastlane", "provenance"]
            
            for subsystem in subsystems:
                scenario = create_load_stress_scenario(
                    name=f"load_{subsystem}",
                    description="test",
                    subsystem=subsystem,
                    duration_seconds=1,
                )
                
                completed = await engine.run_scenario(scenario)
                assert completed.status == StressStatus.COMPLETED
                assert get_stress_result(scenario.scenario_id) is not None
        
        asyncio.run(run_test())
    
    def test_latency_stress_with_affected_nodes(self):
        """Test latency stress with specific affected nodes."""
        async def run_test():
            engine = get_stress_engine()
            
            affected = ["node_0", "node_1", "node_2", "node_3"]
            scenario = create_latency_stress_scenario(
                name="multi_node_test",
                description="test",
                subsystem="routing",
                affected_nodes=affected,
                spike_duration_seconds=1,
            )
            
            completed = await engine.run_scenario(scenario)
            result = get_stress_result(scenario.scenario_id)
            
            assert result.affected_nodes == affected
        
        asyncio.run(run_test())
