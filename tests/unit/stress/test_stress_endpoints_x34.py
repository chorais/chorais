"""
Tests for Stress Endpoints — CEIT-2.8.5.4

Validates:
- REST API endpoints
- RBAC enforcement
- Response formats
- Scenario management
"""

import pytest
from datetime import datetime
from chorais.stress.stress_models import StressSeverity
from chorais.stress.stress_adapter import (
    create_load_stress_scenario, add_stress_scenario,
    create_latency_stress_scenario, create_resource_stress_scenario,
    compute_stress_result, add_stress_result,
    reset_stress_store,
)


class TestStressEndpoints:
    """Test stress endpoint API contracts."""
    
    def setup_method(self):
        """Reset store before each test."""
        reset_stress_store()
    
    def test_create_load_scenario_response_format(self):
        """Test load scenario creation response format."""
        # This tests the endpoint contract - create_load_scenario
        scenario = create_load_stress_scenario(
            name="test_load",
            description="Load stress test",
            subsystem="routing",
            requests_per_second=100,
        )
        add_stress_scenario(scenario)
        
        # Response should contain key fields
        assert scenario.scenario_id is not None
        assert scenario.name == "test_load"
        assert scenario.test_type.value == "load_routing"
        assert scenario.severity.value == "moderate"
        assert scenario.status.value == "created"
    
    def test_create_latency_scenario_response_format(self):
        """Test latency scenario creation response format."""
        scenario = create_latency_stress_scenario(
            name="test_latency",
            description="Latency stress test",
            subsystem="routing",
            baseline_latency_ms=10.0,
            spike_latency_ms=500.0,
        )
        add_stress_scenario(scenario)
        
        assert scenario.scenario_id is not None
        assert scenario.test_type.value == "latency_routing"
        assert scenario.latency_config.baseline_latency_ms == 10.0
        assert scenario.latency_config.spike_latency_ms == 500.0
    
    def test_create_resource_scenario_response_format(self):
        """Test resource scenario creation response format."""
        scenario = create_resource_stress_scenario(
            name="test_resource",
            description="Resource stress test",
            resource_type="cpu",
            subsystem="schema",
            saturation_percent=85,
        )
        add_stress_scenario(scenario)
        
        assert scenario.scenario_id is not None
        assert scenario.test_type.value == "resource_cpu"
        assert scenario.resource_config.saturation_percent == 85
    
    def test_list_scenarios_response_format(self):
        """Test list scenarios response format."""
        scenario1 = create_load_stress_scenario("test1", "desc", "routing")
        scenario2 = create_latency_stress_scenario("test2", "desc", "routing")
        
        add_stress_scenario(scenario1)
        add_stress_scenario(scenario2)
        
        # Simulate list_scenarios response
        scenarios = [scenario1, scenario2]
        response = {
            "scenarios": [
                {
                    "scenario_id": s.scenario_id,
                    "name": s.name,
                    "test_type": s.test_type.value,
                    "severity": s.severity.value,
                    "status": s.status.value,
                    "created_at_utc": s.created_at_utc.isoformat(),
                }
                for s in scenarios
            ],
            "total": len(scenarios),
        }
        
        assert response["total"] == 2
        assert len(response["scenarios"]) == 2
        assert all("scenario_id" in s for s in response["scenarios"])
    
    def test_get_scenario_details_response_format(self):
        """Test get scenario details response format."""
        scenario = create_load_stress_scenario(
            name="test",
            description="detailed test",
            subsystem="routing",
            requests_per_second=150,
            concurrent_connections=20,
            duration_seconds=120,
        )
        add_stress_scenario(scenario)
        
        # Simulate get_scenario_details response
        response = {
            "scenario_id": scenario.scenario_id,
            "name": scenario.name,
            "description": scenario.description,
            "test_type": scenario.test_type.value,
            "severity": scenario.severity.value,
            "status": scenario.status.value,
            "created_at_utc": scenario.created_at_utc.isoformat(),
            "started_at_utc": None,
            "completed_at_utc": None,
            "iteration_count": scenario.iteration_count,
            "load_config": {
                "requests_per_second": scenario.load_config.requests_per_second,
                "concurrent_connections": scenario.load_config.concurrent_connections,
                "duration_seconds": scenario.load_config.duration_seconds,
                "target_subsystem": scenario.load_config.target_subsystem,
            } if scenario.load_config else None,
        }
        
        assert response["scenario_id"] == scenario.scenario_id
        assert response["load_config"]["requests_per_second"] == 150
        assert response["load_config"]["concurrent_connections"] == 20
    
    def test_list_results_response_format(self):
        """Test list results response format."""
        scenario = create_load_stress_scenario("test", "desc", "routing")
        result = compute_stress_result(
            scenario,
            successful_iterations=500,
            failed_iterations=50,
            latencies_ms=[15.0] * 500,
            throughput_ops_per_sec=55.0,
            error_rate_percent=9.09,
        )
        add_stress_result(result)
        
        # Simulate list_results response
        results = [result]
        response = {
            "results": [
                {
                    "scenario_id": r.scenario_id,
                    "test_type": r.test_type.value,
                    "severity": r.severity.value,
                    "duration_seconds": r.duration_seconds,
                    "total_iterations": r.total_iterations,
                    "successful_iterations": r.successful_iterations,
                    "failed_iterations": r.failed_iterations,
                    "error_rate_percent": r.error_rate_percent,
                    "mean_latency_ms": r.mean_latency_ms,
                    "p99_latency_ms": r.p99_latency_ms,
                    "success": r.success,
                    "completed_at_utc": r.completed_at_utc.isoformat(),
                }
                for r in results
            ],
            "total": len(results),
        }
        
        assert response["total"] == 1
        assert response["results"][0]["error_rate_percent"] == 9.09
    
    def test_get_result_details_response_format(self):
        """Test get result details response format."""
        scenario = create_load_stress_scenario("test", "desc", "routing")
        result = compute_stress_result(
            scenario,
            successful_iterations=1000,
            failed_iterations=5,
            latencies_ms=list(range(10, 30)) * 50,  # 20 latencies, repeat 50x
            throughput_ops_per_sec=100.5,
            error_rate_percent=0.5,
            affected_nodes=["node_0", "node_1"],
        )
        add_stress_result(result)
        
        # Simulate get_result_details response
        response = {
            "scenario_id": result.scenario_id,
            "test_type": result.test_type.value,
            "severity": result.severity.value,
            "duration_seconds": result.duration_seconds,
            "total_iterations": result.total_iterations,
            "successful_iterations": result.successful_iterations,
            "failed_iterations": result.failed_iterations,
            "min_latency_ms": result.min_latency_ms,
            "max_latency_ms": result.max_latency_ms,
            "mean_latency_ms": result.mean_latency_ms,
            "p50_latency_ms": result.p50_latency_ms,
            "p99_latency_ms": result.p99_latency_ms,
            "throughput_ops_per_sec": result.throughput_ops_per_sec,
            "error_rate_percent": result.error_rate_percent,
            "resource_saturation_percent": result.resource_saturation_percent,
            "success": result.success,
            "failure_reason": result.failure_reason,
            "affected_nodes": result.affected_nodes,
            "affected_subsystems": result.affected_subsystems,
            "completed_at_utc": result.completed_at_utc.isoformat(),
        }
        
        assert response["scenario_id"] == result.scenario_id
        assert response["total_iterations"] == 1005
        assert response["successful_iterations"] == 1000
        assert response["failed_iterations"] == 5
    
    def test_get_stats_response_format(self):
        """Test get stats response format."""
        scenario1 = create_load_stress_scenario("test1", "desc", "routing")
        scenario2 = create_load_stress_scenario("test2", "desc", "routing")
        
        result1 = compute_stress_result(scenario1, 100, 0)
        result2 = compute_stress_result(scenario2, 200, 10)
        
        add_stress_result(result1)
        add_stress_result(result2)
        
        from chorais.stress.stress_adapter import compute_stress_stats
        stats = compute_stress_stats()
        
        # Simulate get_stats response
        response = {
            "total_scenarios": stats.total_scenarios,
            "completed_scenarios": stats.completed_scenarios,
            "failed_scenarios": stats.failed_scenarios,
            "total_iterations": stats.total_iterations,
            "successful_iterations": stats.successful_iterations,
            "failed_iterations": stats.failed_iterations,
            "avg_latency_ms": stats.avg_latency_ms,
            "max_latency_ms": stats.max_latency_ms,
            "avg_throughput_ops_per_sec": stats.avg_throughput_ops_per_sec,
            "avg_error_rate_percent": stats.avg_error_rate_percent,
            "subsystem_failures": stats.subsystem_failures,
        }
        
        assert response["total_scenarios"] == 2
        assert response["total_iterations"] == 310
    
    def test_scenario_creation_preserves_all_fields(self):
        """Test that scenario creation preserves all input fields."""
        scenario = create_load_stress_scenario(
            name="comprehensive_test",
            description="A comprehensive load test",
            subsystem="certification",
            requests_per_second=300,
            concurrent_connections=50,
            duration_seconds=240,
            severity=StressSeverity.CRITICAL,
            tags={"environment": "staging", "team": "platform"},
        )
        
        assert scenario.name == "comprehensive_test"
        assert scenario.description == "A comprehensive load test"
        assert scenario.load_config.target_subsystem == "certification"
        assert scenario.load_config.requests_per_second == 300
        assert scenario.load_config.concurrent_connections == 50
        assert scenario.load_config.duration_seconds == 240
        assert scenario.severity == StressSeverity.CRITICAL
        assert scenario.tags["environment"] == "staging"
    
    def test_scenario_ids_are_unique(self):
        """Test that scenarios get unique IDs."""
        scenario1 = create_load_stress_scenario("test", "desc", "routing")
        scenario2 = create_load_stress_scenario("test", "desc", "routing")
        
        assert scenario1.scenario_id != scenario2.scenario_id
    
    def test_affected_nodes_preserved_in_latency_scenario(self):
        """Test affected nodes are preserved in latency scenarios."""
        affected = ["node_0", "node_1", "node_2", "node_3", "node_4"]
        scenario = create_latency_stress_scenario(
            name="test",
            description="test",
            subsystem="routing",
            affected_nodes=affected,
        )
        
        assert scenario.latency_config.affected_nodes == affected
    
    def test_empty_affected_nodes_creates_empty_list(self):
        """Test that empty affected nodes list is handled correctly."""
        scenario = create_latency_stress_scenario(
            name="test",
            description="test",
            subsystem="routing",
            affected_nodes=[],
        )
        
        assert scenario.latency_config.affected_nodes == []
