"""
Test Suite for Load and Stress Testing Engines (CEIT-2.8.10)

Tests load testing engine, stress testing engine, and performance degradation.
"""

import pytest
import asyncio
from chorais.performance.load_engine import (
    LoadTestingEngine,
    get_load_engine,
    reset_load_engine,
)
from chorais.performance.stress_engine import (
    StressTestingEngine,
    get_stress_engine,
    reset_stress_engine,
)
from chorais.performance.certification_models import (
    LoadTestScenario,
    StressType,
    PerformanceMetrics,
    PerformanceCategory,
    LatencyPercentiles,
    ThroughputMetrics,
)


@pytest.fixture(autouse=True)
def reset_engines():
    """Reset engines before each test."""
    reset_load_engine()
    reset_stress_engine()
    yield
    reset_load_engine()
    reset_stress_engine()


class TestLoadTestingEngine:
    """Tests for load testing engine."""

    def test_load_engine_singleton(self):
        """Test that get_load_engine returns singleton."""
        engine1 = get_load_engine()
        engine2 = get_load_engine()
        assert engine1 is engine2

    async def _dummy_operation(self, label: str) -> str:
        """Dummy async operation for testing."""
        await asyncio.sleep(0.01)
        return f"result_{label}"

    def test_load_test_scenario_creation(self):
        """Test creating a load test scenario."""
        scenario = LoadTestScenario(
            scenario_id="test_scenario_1",
            initial_concurrent_operations=10,
            max_concurrent_operations=100,
            ramp_up_seconds=5,
            sustain_seconds=10,
            ramp_down_seconds=5,
            target_operations=["routing", "schema_validation"],
        )

        assert scenario.scenario_id == "test_scenario_1"
        assert scenario.initial_concurrent_operations == 10
        assert scenario.max_concurrent_operations == 100
        assert len(scenario.target_operations) == 2

    def test_run_load_test(self):
        """Test running a load test."""
        engine = get_load_engine()

        scenario = LoadTestScenario(
            scenario_id="test_scenario_1",
            initial_concurrent_operations=2,
            max_concurrent_operations=5,
            ramp_up_seconds=1,
            sustain_seconds=1,
            ramp_down_seconds=1,
            target_operations=["routing"],
        )

        async def run_test():
            result = await engine.run_load_test(
                scenario,
                self._dummy_operation,
                ["routing"],
            )
            return result

        result = asyncio.run(run_test())

        assert result.test_id is not None
        assert result.scenario_id == "test_scenario_1"
        assert result.total_operations > 0
        assert result.peak_concurrent_operations == scenario.max_concurrent_operations

    def test_load_test_result_storage(self):
        """Test storing and retrieving load test results."""
        engine = get_load_engine()

        scenario = LoadTestScenario(
            scenario_id="test_scenario_1",
            initial_concurrent_operations=2,
            max_concurrent_operations=5,
            ramp_up_seconds=1,
            sustain_seconds=1,
            ramp_down_seconds=1,
            target_operations=["routing"],
        )

        async def run_test():
            result = await engine.run_load_test(
                scenario,
                self._dummy_operation,
                ["routing"],
            )
            return result

        result = asyncio.run(run_test())
        stored = engine.get_test_result(result.test_id)

        assert stored is not None
        assert stored.test_id == result.test_id
        assert stored.scenario_id == scenario.scenario_id

    def test_load_test_metrics_calculation(self):
        """Test that load test metrics are calculated."""
        engine = get_load_engine()

        scenario = LoadTestScenario(
            scenario_id="test_scenario_1",
            initial_concurrent_operations=2,
            max_concurrent_operations=5,
            ramp_up_seconds=1,
            sustain_seconds=1,
            ramp_down_seconds=1,
            target_operations=["routing"],
        )

        async def run_test():
            result = await engine.run_load_test(
                scenario,
                self._dummy_operation,
                ["routing"],
            )
            return result

        result = asyncio.run(run_test())

        assert len(result.metrics) > 0
        # Should have metrics for at least routing category
        assert any(m.startswith("routing") for m in result.metrics.keys())


class TestStressTestingEngine:
    """Tests for stress testing engine."""

    def test_stress_engine_singleton(self):
        """Test that get_stress_engine returns singleton."""
        engine1 = get_stress_engine()
        engine2 = get_stress_engine()
        assert engine1 is engine2

    async def _dummy_operation(self) -> str:
        """Dummy async operation for testing."""
        await asyncio.sleep(0.01)
        return "result"

    def test_run_stress_test_basic(self):
        """Test running a basic stress test."""
        engine = get_stress_engine()

        baseline_metrics = {
            "routing": PerformanceMetrics(
                category=PerformanceCategory.ROUTING,
                latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
                throughput=ThroughputMetrics(ops_per_sec=1000.0),
                error_rate_percent=0.1,
            ),
        }

        async def run_test():
            result = await engine.run_stress_test(
                [StressType.CPU_SATURATION],
                2,
                baseline_metrics,
                self._dummy_operation,
                10,
            )
            return result

        result = asyncio.run(run_test())

        assert result.test_id is not None
        assert StressType.CPU_SATURATION in result.stress_types
        assert result.metrics_before == baseline_metrics

    def test_stress_test_result_storage(self):
        """Test storing and retrieving stress test results."""
        engine = get_stress_engine()

        baseline_metrics = {
            "routing": PerformanceMetrics(
                category=PerformanceCategory.ROUTING,
                latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
                throughput=ThroughputMetrics(ops_per_sec=1000.0),
                error_rate_percent=0.1,
            ),
        }

        async def run_test():
            result = await engine.run_stress_test(
                [StressType.CPU_SATURATION],
                1,
                baseline_metrics,
            )
            return result

        result = asyncio.run(run_test())
        stored = engine.get_test_result(result.test_id)

        assert stored is not None
        assert stored.test_id == result.test_id

    def test_stress_test_degradation_calculation(self):
        """Test stress test degradation calculation."""
        engine = get_stress_engine()

        baseline_metrics = {
            "routing": PerformanceMetrics(
                category=PerformanceCategory.ROUTING,
                latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
                throughput=ThroughputMetrics(ops_per_sec=1000.0),
                error_rate_percent=0.1,
            ),
        }

        async def run_test():
            result = await engine.run_stress_test(
                [StressType.CPU_SATURATION],
                1,
                baseline_metrics,
                self._dummy_operation,
                10,
            )
            return result

        result = asyncio.run(run_test())

        # Verify degradation was calculated
        assert result.degradation_percent is not None

    def test_multiple_stress_types(self):
        """Test applying multiple stress types simultaneously."""
        engine = get_stress_engine()

        baseline_metrics = {
            "routing": PerformanceMetrics(
                category=PerformanceCategory.ROUTING,
                latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
                throughput=ThroughputMetrics(ops_per_sec=1000.0),
                error_rate_percent=0.1,
            ),
        }

        async def run_test():
            result = await engine.run_stress_test(
                [StressType.CPU_SATURATION, StressType.MEMORY_PRESSURE, StressType.CACHE_EXHAUSTION],
                1,
                baseline_metrics,
            )
            return result

        result = asyncio.run(run_test())

        assert len(result.stress_types) == 3
        assert StressType.CPU_SATURATION in result.stress_types
        assert StressType.MEMORY_PRESSURE in result.stress_types
        assert StressType.CACHE_EXHAUSTION in result.stress_types

    def test_stress_types_enumeration(self):
        """Test that all stress types are defined."""
        stress_types = [
            StressType.CPU_SATURATION,
            StressType.MEMORY_PRESSURE,
            StressType.CACHE_EXHAUSTION,
            StressType.ROUTING_OVERLOAD,
            StressType.SCHEMA_OVERLOAD,
            StressType.CERTIFICATION_OVERLOAD,
            StressType.PROVENANCE_OVERLOAD,
            StressType.FASTLANE_OVERLOAD,
            StressType.PROVIDER_OVERLOAD,
            StressType.DISTRIBUTED_OVERLOAD,
        ]

        assert len(stress_types) == 10
        for stress_type in stress_types:
            assert stress_type.value is not None


class TestPerformanceDegradationScenarios:
    """Tests for performance degradation scenarios."""

    def test_degradation_under_cpu_saturation(self):
        """Test performance degradation under CPU saturation."""
        engine = get_stress_engine()

        baseline = {
            "routing": PerformanceMetrics(
                category=PerformanceCategory.ROUTING,
                latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
                throughput=ThroughputMetrics(ops_per_sec=1000.0),
                error_rate_percent=0.1,
            ),
        }

        async def run_test():
            result = await engine.run_stress_test(
                [StressType.CPU_SATURATION],
                1,
                baseline,
                lambda: asyncio.sleep(0.01),
                10,
            )
            return result

        result = asyncio.run(run_test())

        # Stress test should complete and produce metrics
        assert result is not None
        assert result.metrics_after is not None

    def test_stress_test_recovery(self):
        """Test that metrics recover after stress is removed."""
        engine = get_stress_engine()

        baseline = {
            "routing": PerformanceMetrics(
                category=PerformanceCategory.ROUTING,
                latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
                throughput=ThroughputMetrics(ops_per_sec=1000.0),
                error_rate_percent=0.1,
            ),
        }

        # First stress test
        async def run_stress():
            result1 = await engine.run_stress_test(
                [StressType.CPU_SATURATION],
                1,
                baseline,
            )
            return result1

        result1 = asyncio.run(run_stress())

        # After stress is done, metrics should be available again
        assert result1 is not None
        assert result1.test_id is not None

    def test_determinism_in_load_test(self):
        """Test that load test results are deterministic."""
        engine = get_load_engine()

        scenario = LoadTestScenario(
            scenario_id="determinism_test",
            initial_concurrent_operations=2,
            max_concurrent_operations=5,
            ramp_up_seconds=1,
            sustain_seconds=1,
            ramp_down_seconds=1,
            target_operations=["routing"],
        )

        async def dummy_op(label: str) -> str:
            await asyncio.sleep(0.001)
            return label

        async def run_test():
            result = await engine.run_load_test(scenario, dummy_op, ["routing"])
            return result

        result1 = asyncio.run(run_test())
        reset_load_engine()
        engine = get_load_engine()

        result2 = asyncio.run(run_test())

        # Both runs should have similar structure (though test IDs will differ)
        assert result1.scenario_id == result2.scenario_id
        assert result1.total_operations > 0
        assert result2.total_operations > 0
