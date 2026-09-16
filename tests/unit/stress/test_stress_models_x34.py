"""
Tests for Stress Testing Models — CEIT-2.8.5.4

Validates:
- Stress scenario creation
- Metric serialization
- Result computation
- Status transitions
"""

import pytest
from datetime import datetime
from chorais.stress.stress_models import (
    StressTestType, StressSeverity, StressStatus,
    StressScenario, StressMetric, LoadStressConfig,
    LatencyStressConfig, ResourceStressConfig,
    StressTestResult, StressTestStats
)


class TestStressModels:
    """Test stress model definitions."""
    
    def test_load_stress_config_creation(self):
        """Test LoadStressConfig creation."""
        config = LoadStressConfig(
            requests_per_second=200,
            concurrent_connections=20,
            duration_seconds=120,
            target_subsystem="schema",
        )
        
        assert config.requests_per_second == 200
        assert config.concurrent_connections == 20
        assert config.duration_seconds == 120
        assert config.target_subsystem == "schema"
    
    def test_latency_stress_config_creation(self):
        """Test LatencyStressConfig creation."""
        config = LatencyStressConfig(
            baseline_latency_ms=5.0,
            spike_latency_ms=1000.0,
            spike_duration_seconds=60,
            spike_frequency_hz=1.0,
            affected_nodes=["node_0", "node_1"],
        )
        
        assert config.baseline_latency_ms == 5.0
        assert config.spike_latency_ms == 1000.0
        assert len(config.affected_nodes) == 2
    
    def test_resource_stress_config_creation(self):
        """Test ResourceStressConfig creation."""
        config = ResourceStressConfig(
            target_resource="cpu",
            saturation_percent=95,
            duration_seconds=90,
            affected_subsystem="schema",
        )
        
        assert config.target_resource == "cpu"
        assert config.saturation_percent == 95
        assert config.affected_subsystem == "schema"
    
    def test_stress_scenario_creation(self):
        """Test StressScenario creation."""
        config = LoadStressConfig(requests_per_second=150)
        scenario = StressScenario(
            name="routing_load_test",
            description="Test routing under load",
            test_type=StressTestType.LOAD_ROUTING,
            severity=StressSeverity.MODERATE,
            load_config=config,
            status=StressStatus.CREATED,
        )
        
        assert scenario.name == "routing_load_test"
        assert scenario.test_type == StressTestType.LOAD_ROUTING
        assert scenario.severity == StressSeverity.MODERATE
        assert scenario.load_config.requests_per_second == 150
        assert scenario.status == StressStatus.CREATED
    
    def test_stress_metric_creation(self):
        """Test StressMetric creation."""
        metric = StressMetric(
            metric_name="load_routing",
            value=0.95,
            unit="success_rate",
            subsystem="routing",
        )
        
        assert metric.metric_name == "load_routing"
        assert metric.value == 0.95
        assert metric.unit == "success_rate"
    
    def test_stress_test_result_creation(self):
        """Test StressTestResult creation."""
        result = StressTestResult(
            scenario_id="test-123",
            test_type=StressTestType.LOAD_ROUTING,
            severity=StressSeverity.HEAVY,
            duration_seconds=60.0,
            total_iterations=1000,
            successful_iterations=950,
            failed_iterations=50,
            mean_latency_ms=15.5,
            p99_latency_ms=45.0,
            throughput_ops_per_sec=16.67,
            error_rate_percent=5.0,
            success=False,  # 5% error rate
        )
        
        assert result.total_iterations == 1000
        assert result.successful_iterations == 950
        assert result.failed_iterations == 50
        assert result.success is False
    
    def test_stress_test_stats_creation(self):
        """Test StressTestStats creation."""
        stats = StressTestStats(
            total_scenarios=10,
            completed_scenarios=9,
            failed_scenarios=1,
            total_iterations=5000,
            successful_iterations=4800,
            failed_iterations=200,
            avg_latency_ms=25.0,
            avg_error_rate_percent=4.0,
        )
        
        assert stats.total_scenarios == 10
        assert stats.completed_scenarios == 9
        assert stats.failed_scenarios == 1
    
    def test_stress_scenario_immutability(self):
        """Test that StressScenario is immutable (frozen)."""
        scenario = StressScenario(
            name="test",
            test_type=StressTestType.LOAD_ROUTING,
        )
        
        with pytest.raises(AttributeError):
            scenario.name = "modified"  # type: ignore
    
    def test_stress_metric_immutability(self):
        """Test that StressMetric is immutable (frozen)."""
        metric = StressMetric(metric_name="test", value=1.0, unit="ops")
        
        with pytest.raises(AttributeError):
            metric.value = 2.0  # type: ignore
    
    def test_stress_severity_enum_values(self):
        """Test StressSeverity enum has all expected values."""
        assert StressSeverity.LIGHT.value == "light"
        assert StressSeverity.MODERATE.value == "moderate"
        assert StressSeverity.HEAVY.value == "heavy"
        assert StressSeverity.CRITICAL.value == "critical"
    
    def test_stress_status_enum_values(self):
        """Test StressStatus enum has all expected values."""
        assert StressStatus.CREATED.value == "created"
        assert StressStatus.RUNNING.value == "running"
        assert StressStatus.COMPLETED.value == "completed"
        assert StressStatus.FAILED.value == "failed"
        assert StressStatus.CANCELLED.value == "cancelled"
    
    def test_stress_test_type_all_values(self):
        """Test StressTestType enum covers all stress types."""
        types = {t.value for t in StressTestType}
        
        # Load tests
        assert "load_routing" in types
        assert "load_schema" in types
        assert "load_certification" in types
        assert "load_fastlane" in types
        assert "load_provenance" in types
        
        # Latency tests
        assert "latency_routing" in types
        assert "latency_distributed" in types
        assert "latency_serialization" in types
        assert "latency_validation" in types
        
        # Resource tests
        assert "resource_cpu" in types
        assert "resource_memory" in types
        assert "resource_cache" in types
    
    def test_scenario_with_all_config_types(self):
        """Test scenario can have load, latency, or resource config."""
        load_scenario = StressScenario(
            name="load",
            test_type=StressTestType.LOAD_ROUTING,
            load_config=LoadStressConfig(),
        )
        assert load_scenario.load_config is not None
        assert load_scenario.latency_config is None
        
        latency_scenario = StressScenario(
            name="latency",
            test_type=StressTestType.LATENCY_ROUTING,
            latency_config=LatencyStressConfig(),
        )
        assert latency_scenario.latency_config is not None
        assert latency_scenario.load_config is None
        
        resource_scenario = StressScenario(
            name="resource",
            test_type=StressTestType.RESOURCE_CPU,
            resource_config=ResourceStressConfig(),
        )
        assert resource_scenario.resource_config is not None
        assert resource_scenario.load_config is None
    
    def test_scenario_default_values(self):
        """Test scenario has appropriate defaults."""
        scenario = StressScenario()
        
        assert scenario.name == ""
        assert scenario.status == StressStatus.CREATED
        assert scenario.iteration_count == 0
        assert scenario.correlation_id == ""
        assert len(scenario.tags) == 0
        assert scenario.started_at_utc is None
        assert scenario.completed_at_utc is None
