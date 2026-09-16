"""
Tests for Stress Adapter — CEIT-2.8.5.4

Validates:
- Factory function creation
- Store operations
- Result computation
- Statistics aggregation
"""

import pytest
import asyncio
from datetime import datetime, timedelta
from chorais.stress.stress_models import (
    StressTestType, StressSeverity, StressStatus,
    StressScenario, StressMetric, LoadStressConfig,
)
from chorais.stress.stress_adapter import (
    create_load_stress_scenario, create_latency_stress_scenario,
    create_resource_stress_scenario,
    add_stress_scenario, get_stress_scenario, get_all_stress_scenarios,
    get_active_stress_scenarios, update_stress_scenario,
    record_stress_metric, get_stress_metrics, clear_stress_metrics,
    add_stress_result, get_stress_result, get_all_stress_results,
    compute_stress_result, compute_stress_stats,
    reset_stress_store,
)


class TestStressAdapter:
    """Test stress adapter factory functions and store operations."""
    
    def setup_method(self):
        """Reset store before each test."""
        reset_stress_store()
    
    def test_create_load_stress_scenario_factory(self):
        """Test load stress scenario factory."""
        scenario = create_load_stress_scenario(
            name="routing_load",
            description="Load test routing",
            subsystem="routing",
            requests_per_second=200,
            concurrent_connections=25,
            duration_seconds=120,
            severity=StressSeverity.HEAVY,
        )
        
        assert scenario.name == "routing_load"
        assert scenario.test_type == StressTestType.LOAD_ROUTING
        assert scenario.severity == StressSeverity.HEAVY
        assert scenario.load_config.requests_per_second == 200
        assert scenario.load_config.duration_seconds == 120
    
    def test_create_latency_stress_scenario_factory(self):
        """Test latency stress scenario factory."""
        scenario = create_latency_stress_scenario(
            name="routing_latency",
            description="Latency spike test",
            subsystem="routing",
            baseline_latency_ms=5.0,
            spike_latency_ms=800.0,
            affected_nodes=["node_0", "node_1", "node_2"],
            severity=StressSeverity.CRITICAL,
        )
        
        assert scenario.name == "routing_latency"
        assert scenario.test_type == StressTestType.LATENCY_ROUTING
        assert scenario.severity == StressSeverity.CRITICAL
        assert len(scenario.latency_config.affected_nodes) == 3
        assert scenario.latency_config.spike_latency_ms == 800.0
    
    def test_create_resource_stress_scenario_factory(self):
        """Test resource stress scenario factory."""
        scenario = create_resource_stress_scenario(
            name="fastlane_cache_stress",
            description="Cache exhaustion test",
            resource_type="cache",
            subsystem="fastlane",
            saturation_percent=95,
            duration_seconds=90,
            ramp_up_seconds=15,
            severity=StressSeverity.CRITICAL,
        )
        
        assert scenario.name == "fastlane_cache_stress"
        assert scenario.test_type == StressTestType.RESOURCE_CACHE
        assert scenario.resource_config.saturation_percent == 95
        assert scenario.resource_config.affected_subsystem == "fastlane"
    
    def test_add_and_get_stress_scenario(self):
        """Test adding and retrieving stress scenarios."""
        scenario = create_load_stress_scenario(
            name="test",
            description="test",
            subsystem="routing",
        )
        
        add_stress_scenario(scenario)
        retrieved = get_stress_scenario(scenario.scenario_id)
        
        assert retrieved is not None
        assert retrieved.scenario_id == scenario.scenario_id
        assert retrieved.name == "test"
    
    def test_get_nonexistent_scenario(self):
        """Test getting non-existent scenario returns None."""
        result = get_stress_scenario("nonexistent")
        assert result is None
    
    def test_get_all_stress_scenarios(self):
        """Test getting all stress scenarios."""
        scenario1 = create_load_stress_scenario("test1", "test", "routing")
        scenario2 = create_latency_stress_scenario("test2", "test", "routing")
        scenario3 = create_resource_stress_scenario("test3", "test", "cpu", "schema")
        
        add_stress_scenario(scenario1)
        add_stress_scenario(scenario2)
        add_stress_scenario(scenario3)
        
        all_scenarios = get_all_stress_scenarios()
        assert len(all_scenarios) == 3
    
    def test_update_stress_scenario(self):
        """Test updating a stress scenario."""
        scenario = create_load_stress_scenario("test", "test", "routing")
        add_stress_scenario(scenario)
        
        # Create updated version with different status
        from chorais.stress.stress_models import StressScenario
        updated = StressScenario(
            **{**scenario.__dict__, 'status': StressStatus.RUNNING}
        )
        update_stress_scenario(updated)
        
        retrieved = get_stress_scenario(scenario.scenario_id)
        assert retrieved.status == StressStatus.RUNNING
    
    def test_get_active_stress_scenarios(self):
        """Test getting only active scenarios."""
        scenario1 = create_load_stress_scenario("test1", "test", "routing")
        scenario2 = create_load_stress_scenario("test2", "test", "routing")
        
        add_stress_scenario(scenario1)
        add_stress_scenario(scenario2)
        
        # Mark first as running
        from chorais.stress.stress_models import StressScenario
        running = StressScenario(
            **{**scenario1.__dict__, 'status': StressStatus.RUNNING}
        )
        update_stress_scenario(running)
        
        active = get_active_stress_scenarios()
        assert len(active) == 1
        assert active[0].scenario_id == scenario1.scenario_id
    
    @pytest.mark.asyncio
    async def test_record_and_get_stress_metrics(self):
        """Test recording and retrieving stress metrics."""
        metric1 = StressMetric(
            metric_name="load_routing",
            value=0.95,
            unit="success_rate",
            subsystem="routing",
        )
        metric2 = StressMetric(
            metric_name="load_routing",
            value=0.98,
            unit="success_rate",
            subsystem="routing",
        )
        
        await record_stress_metric(metric1)
        await record_stress_metric(metric2)
        
        metrics = get_stress_metrics(limit=10)
        assert len(metrics) == 2
    
    def test_get_stress_metrics_with_limit(self):
        """Test getting metrics respects limit."""
        asyncio.run(self._record_multiple_metrics(20))
        
        metrics = get_stress_metrics(limit=10)
        assert len(metrics) == 10
    
    async def _record_multiple_metrics(self, count: int):
        """Helper to record multiple metrics."""
        for i in range(count):
            metric = StressMetric(
                metric_name=f"metric_{i}",
                value=float(i),
                unit="ops",
            )
            await record_stress_metric(metric)
    
    def test_clear_stress_metrics(self):
        """Test clearing stress metrics."""
        asyncio.run(self._record_multiple_metrics(5))
        
        metrics = get_stress_metrics(limit=10)
        assert len(metrics) == 5
        
        clear_stress_metrics()
        metrics = get_stress_metrics(limit=10)
        assert len(metrics) == 0
    
    def test_add_and_get_stress_result(self):
        """Test adding and retrieving stress results."""
        scenario = create_load_stress_scenario("test", "test", "routing")
        
        result = compute_stress_result(
            scenario,
            successful_iterations=100,
            failed_iterations=5,
            latencies_ms=[10.0, 15.0, 12.0, 20.0],
            throughput_ops_per_sec=35.0,
            error_rate_percent=4.76,
        )
        
        add_stress_result(result)
        retrieved = get_stress_result(result.scenario_id)
        
        assert retrieved is not None
        assert retrieved.scenario_id == result.scenario_id
        assert retrieved.successful_iterations == 100
    
    def test_get_all_stress_results(self):
        """Test getting all stress results."""
        scenario1 = create_load_stress_scenario("test1", "test", "routing")
        scenario2 = create_load_stress_scenario("test2", "test", "routing")
        
        result1 = compute_stress_result(scenario1, 100, 5)
        result2 = compute_stress_result(scenario2, 200, 10)
        
        add_stress_result(result1)
        add_stress_result(result2)
        
        all_results = get_all_stress_results()
        assert len(all_results) == 2
    
    def test_compute_stress_result_success(self):
        """Test computing successful stress result."""
        scenario = create_load_stress_scenario("test", "test", "routing")
        
        result = compute_stress_result(
            scenario,
            successful_iterations=1000,
            failed_iterations=0,
            latencies_ms=[10.0, 12.0, 11.0] * 333,
            throughput_ops_per_sec=100.0,
            error_rate_percent=0.0,
        )
        
        assert result.success is True
        assert result.total_iterations == 1000
        assert result.error_rate_percent == 0.0
    
    def test_compute_stress_result_failure(self):
        """Test computing failed stress result."""
        scenario = create_load_stress_scenario("test", "test", "routing")
        
        result = compute_stress_result(
            scenario,
            successful_iterations=800,
            failed_iterations=200,
            latencies_ms=[10.0] * 800,
            throughput_ops_per_sec=100.0,
            error_rate_percent=20.0,
        )
        
        assert result.success is False
        assert result.failed_iterations == 200
        assert result.error_rate_percent == 20.0
    
    def test_compute_stress_result_percentiles(self):
        """Test computing percentile latencies."""
        scenario = create_load_stress_scenario("test", "test", "routing")
        
        # Create ordered latencies
        latencies = list(range(1, 101))  # 1, 2, 3, ..., 100
        
        result = compute_stress_result(
            scenario,
            successful_iterations=100,
            failed_iterations=0,
            latencies_ms=latencies,
        )
        
        assert result.p50_latency_ms >= 50.0
        assert result.p99_latency_ms >= 99.0
        assert result.min_latency_ms == 1.0
        assert result.max_latency_ms == 100.0
    
    def test_compute_stress_stats_empty(self):
        """Test computing stats with no results."""
        stats = compute_stress_stats()
        
        assert stats.total_scenarios == 0
        assert stats.completed_scenarios == 0
        assert stats.total_iterations == 0
    
    def test_compute_stress_stats_aggregation(self):
        """Test computing aggregated statistics."""
        scenario1 = create_load_stress_scenario("test1", "test", "routing")
        scenario2 = create_load_stress_scenario("test2", "test", "routing")
        
        result1 = compute_stress_result(
            scenario1,
            successful_iterations=100,
            failed_iterations=10,
            latencies_ms=[20.0] * 100,
            error_rate_percent=9.1,
        )
        result2 = compute_stress_result(
            scenario2,
            successful_iterations=200,
            failed_iterations=50,
            latencies_ms=[30.0] * 200,
            error_rate_percent=20.0,
        )
        
        add_stress_result(result1)
        add_stress_result(result2)
        
        stats = compute_stress_stats()
        
        assert stats.total_scenarios == 2
        assert stats.completed_scenarios == 0  # Neither succeeded (errors > 5%)
        assert stats.failed_scenarios == 2
        assert stats.total_iterations == 360
    
    def test_reset_stress_store(self):
        """Test resetting all stress store state."""
        scenario = create_load_stress_scenario("test", "test", "routing")
        add_stress_scenario(scenario)
        
        result = compute_stress_result(scenario, 100, 0)
        add_stress_result(result)
        
        asyncio.run(record_stress_metric(StressMetric("test", 1.0, "ops")))
        
        # Verify data exists
        assert len(get_all_stress_scenarios()) > 0
        assert len(get_all_stress_results()) > 0
        
        # Reset
        reset_stress_store()
        
        # Verify cleared
        assert len(get_all_stress_scenarios()) == 0
        assert len(get_all_stress_results()) == 0
        assert len(get_stress_metrics()) == 0
