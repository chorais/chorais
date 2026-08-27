"""
Mesh Stress Adapter — CEIT-2.8.5.4

Factory functions and global store for:
- Creating stress test scenarios
- Managing stress test state
- Recording stress metrics
- Computing stress test results
"""

from datetime import datetime, timedelta
from typing import Dict, List, Optional
import asyncio

from chorais.stress.stress_models import (
    StressTestType, StressSeverity, StressStatus,
    StressScenario, StressMetric, LoadStressConfig,
    LatencyStressConfig, ResourceStressConfig,
    StressTestResult, StressTestStats
)

# Global store for active stress scenarios
_stress_scenarios: Dict[str, StressScenario] = {}
_stress_results: Dict[str, StressTestResult] = {}
_stress_metrics: List[StressMetric] = []
_metrics_lock = asyncio.Lock()


# ==============================================================================
# SCENARIO FACTORY FUNCTIONS
# ==============================================================================

def create_load_stress_scenario(
    name: str,
    description: str,
    subsystem: str,  # routing, schema, certification, fastlane, provenance
    requests_per_second: int = 100,
    concurrent_connections: int = 10,
    duration_seconds: int = 60,
    severity: StressSeverity = StressSeverity.MODERATE,
    tags: Optional[Dict[str, str]] = None,
) -> StressScenario:
    """Create a load stress test scenario."""
    test_type = StressTestType(f"load_{subsystem}")
    
    return StressScenario(
        name=name,
        description=description,
        test_type=test_type,
        severity=severity,
        load_config=LoadStressConfig(
            requests_per_second=requests_per_second,
            concurrent_connections=concurrent_connections,
            duration_seconds=duration_seconds,
            target_subsystem=subsystem,
        ),
        tags=tags or {},
    )


def create_latency_stress_scenario(
    name: str,
    description: str,
    subsystem: str,  # routing, serialization, validation
    baseline_latency_ms: float = 10.0,
    spike_latency_ms: float = 500.0,
    spike_duration_seconds: int = 30,
    spike_frequency_hz: float = 0.5,
    affected_nodes: Optional[List[str]] = None,
    severity: StressSeverity = StressSeverity.MODERATE,
    tags: Optional[Dict[str, str]] = None,
) -> StressScenario:
    """Create a latency stress test scenario."""
    test_type = StressTestType(f"latency_{subsystem}")
    
    return StressScenario(
        name=name,
        description=description,
        test_type=test_type,
        severity=severity,
        latency_config=LatencyStressConfig(
            baseline_latency_ms=baseline_latency_ms,
            spike_latency_ms=spike_latency_ms,
            spike_duration_seconds=spike_duration_seconds,
            spike_frequency_hz=spike_frequency_hz,
            affected_nodes=affected_nodes or [],
            affected_subsystem=subsystem,
        ),
        tags=tags or {},
    )


def create_resource_stress_scenario(
    name: str,
    description: str,
    resource_type: str,  # cpu, memory, cache
    subsystem: str,  # fastlane (cache), schema (cpu), routing (memory)
    saturation_percent: int = 90,
    duration_seconds: int = 60,
    ramp_up_seconds: int = 10,
    severity: StressSeverity = StressSeverity.HEAVY,
    tags: Optional[Dict[str, str]] = None,
) -> StressScenario:
    """Create a resource stress test scenario."""
    test_type = StressTestType(f"resource_{resource_type}")
    
    return StressScenario(
        name=name,
        description=description,
        test_type=test_type,
        severity=severity,
        resource_config=ResourceStressConfig(
            target_resource=resource_type,
            saturation_percent=saturation_percent,
            duration_seconds=duration_seconds,
            affected_subsystem=subsystem,
            ramp_up_seconds=ramp_up_seconds,
        ),
        tags=tags or {},
    )


# ==============================================================================
# STORE MANAGEMENT
# ==============================================================================

def add_stress_scenario(scenario: StressScenario) -> None:
    """Add a stress scenario to the global store."""
    _stress_scenarios[scenario.scenario_id] = scenario


def get_stress_scenario(scenario_id: str) -> Optional[StressScenario]:
    """Get a stress scenario by ID."""
    return _stress_scenarios.get(scenario_id)


def get_all_stress_scenarios() -> List[StressScenario]:
    """Get all stress scenarios."""
    return list(_stress_scenarios.values())


def get_active_stress_scenarios() -> List[StressScenario]:
    """Get only active (running) stress scenarios."""
    return [s for s in _stress_scenarios.values() if s.status == StressStatus.RUNNING]


def update_stress_scenario(scenario: StressScenario) -> None:
    """Update an existing scenario (replaces full object due to frozen dataclass)."""
    _stress_scenarios[scenario.scenario_id] = scenario


async def record_stress_metric(metric: StressMetric) -> None:
    """Record a stress test metric."""
    async with _metrics_lock:
        _stress_metrics.append(metric)
        # Keep metrics circular buffer at 10K
        if len(_stress_metrics) > 10000:
            _stress_metrics.pop(0)


def get_stress_metrics(scenario_id: Optional[str] = None, limit: int = 100) -> List[StressMetric]:
    """Get stress metrics, optionally filtered by scenario."""
    if scenario_id:
        metrics = [m for m in _stress_metrics if hasattr(m, 'scenario_id') and m.scenario_id == scenario_id]
    else:
        metrics = _stress_metrics[-limit:]
    return metrics


def clear_stress_metrics() -> None:
    """Clear all stress metrics."""
    global _stress_metrics
    _stress_metrics.clear()


def add_stress_result(result: StressTestResult) -> None:
    """Add a completed stress test result."""
    _stress_results[result.scenario_id] = result


def get_stress_result(scenario_id: str) -> Optional[StressTestResult]:
    """Get a stress test result."""
    return _stress_results.get(scenario_id)


def get_all_stress_results() -> List[StressTestResult]:
    """Get all stress test results."""
    return list(_stress_results.values())


# ==============================================================================
# RESULT COMPUTATION
# ==============================================================================

def compute_stress_result(
    scenario: StressScenario,
    successful_iterations: int,
    failed_iterations: int,
    latencies_ms: Optional[List[float]] = None,
    throughput_ops_per_sec: float = 0.0,
    error_rate_percent: float = 0.0,
    resource_saturation_percent: float = 0.0,
    affected_nodes: Optional[List[str]] = None,
) -> StressTestResult:
    """Compute stress test result from scenario and execution data."""
    
    start_time = scenario.started_at_utc or scenario.created_at_utc
    end_time = scenario.completed_at_utc or datetime.utcnow()
    duration = (end_time - start_time).total_seconds()
    
    latencies = latencies_ms or []
    latencies_sorted = sorted(latencies)
    
    def percentile(data: List[float], p: float) -> float:
        if not data:
            return 0.0
        idx = int(len(data) * p / 100)
        return data[min(idx, len(data) - 1)]
    
    return StressTestResult(
        scenario_id=scenario.scenario_id,
        test_type=scenario.test_type,
        severity=scenario.severity,
        
        duration_seconds=duration,
        total_iterations=successful_iterations + failed_iterations,
        successful_iterations=successful_iterations,
        failed_iterations=failed_iterations,
        
        min_latency_ms=min(latencies) if latencies else 0.0,
        max_latency_ms=max(latencies) if latencies else 0.0,
        mean_latency_ms=sum(latencies) / len(latencies) if latencies else 0.0,
        p50_latency_ms=percentile(latencies_sorted, 50),
        p99_latency_ms=percentile(latencies_sorted, 99),
        
        throughput_ops_per_sec=throughput_ops_per_sec,
        error_rate_percent=error_rate_percent,
        resource_saturation_percent=resource_saturation_percent,
        
        success=failed_iterations == 0 and error_rate_percent < 5.0,
        failure_reason="" if failed_iterations == 0 else f"{failed_iterations} iterations failed",
        affected_nodes=affected_nodes or [],
        affected_subsystems=[scenario.test_type.value.split("_")[1]],
        
        completed_at_utc=end_time,
    )


def compute_stress_stats() -> StressTestStats:
    """Compute aggregate stress test statistics."""
    results = get_all_stress_results()
    
    if not results:
        return StressTestStats()
    
    subsystem_failures: Dict[str, int] = {}
    total_latencies = []
    
    for result in results:
        for subsystem in result.affected_subsystems:
            subsystem_failures[subsystem] = subsystem_failures.get(subsystem, 0) + (1 if not result.success else 0)
        if result.max_latency_ms > 0:
            total_latencies.append(result.mean_latency_ms)
    
    return StressTestStats(
        total_scenarios=len(results),
        completed_scenarios=len([r for r in results if r.success]),
        failed_scenarios=len([r for r in results if not r.success]),
        
        total_iterations=sum(r.total_iterations for r in results),
        successful_iterations=sum(r.successful_iterations for r in results),
        failed_iterations=sum(r.failed_iterations for r in results),
        
        avg_latency_ms=sum(total_latencies) / len(total_latencies) if total_latencies else 0.0,
        max_latency_ms=max((r.max_latency_ms for r in results), default=0.0),
        avg_throughput_ops_per_sec=sum(r.throughput_ops_per_sec for r in results) / len(results) if results else 0.0,
        avg_error_rate_percent=sum(r.error_rate_percent for r in results) / len(results) if results else 0.0,
        
        subsystem_failures=subsystem_failures,
    )


# ==============================================================================
# CLEANUP
# ==============================================================================

def clear_stress_scenarios() -> None:
    """Clear all stress scenarios."""
    global _stress_scenarios
    _stress_scenarios.clear()


def reset_stress_store() -> None:
    """Reset all stress testing state."""
    global _stress_scenarios, _stress_results, _stress_metrics
    _stress_scenarios.clear()
    _stress_results.clear()
    _stress_metrics.clear()
