"""
Mesh Stress Testing REST Endpoints — CEIT-2.8.5.4

Provides REST API for:
- Creating stress test scenarios
- Running stress tests
- Querying results
- Managing stress test state
"""

from fastapi import APIRouter, HTTPException, Depends, Body
from typing import List, Optional
import asyncio

from chorais.web.security.envelope import SecurityEnvelopeRequest
from chorais.web.rbac.enforcer import enforce_permission

from chorais.stress.stress_models import (
    StressTestType, StressSeverity, StressStatus,
    StressScenario, StressTestResult, StressTestStats
)
from chorais.stress.stress_adapter import (
    create_load_stress_scenario, create_latency_stress_scenario,
    create_resource_stress_scenario,
    get_all_stress_scenarios, get_stress_scenario, get_stress_result,
    get_all_stress_results, compute_stress_stats,
    clear_stress_scenarios, reset_stress_store
)
from chorais.stress.mesh_stress_engine import get_stress_engine


router = APIRouter(prefix="/api/mesh/stress", tags=["mesh-stress"])


# ==============================================================================
# SCENARIO CREATION ENDPOINTS
# ==============================================================================

@router.post("/scenarios/load")
async def create_load_scenario(
    name: str = Body(...),
    description: str = Body(""),
    subsystem: str = Body("routing"),
    requests_per_second: int = Body(100),
    concurrent_connections: int = Body(10),
    duration_seconds: int = Body(60),
    severity: StressSeverity = Body(StressSeverity.MODERATE),
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Create a load stress test scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = create_load_stress_scenario(
        name=name,
        description=description,
        subsystem=subsystem,
        requests_per_second=requests_per_second,
        concurrent_connections=concurrent_connections,
        duration_seconds=duration_seconds,
        severity=severity,
    )
    
    from chorais.stress.stress_adapter import add_stress_scenario
    add_stress_scenario(scenario)
    
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "test_type": scenario.test_type.value,
        "severity": scenario.severity.value,
        "status": scenario.status.value,
    }


@router.post("/scenarios/latency")
async def create_latency_scenario(
    name: str = Body(...),
    description: str = Body(""),
    subsystem: str = Body("routing"),
    baseline_latency_ms: float = Body(10.0),
    spike_latency_ms: float = Body(500.0),
    spike_duration_seconds: int = Body(30),
    spike_frequency_hz: float = Body(0.5),
    affected_nodes: List[str] = Body(default_factory=list),
    severity: StressSeverity = Body(StressSeverity.MODERATE),
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Create a latency stress test scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = create_latency_stress_scenario(
        name=name,
        description=description,
        subsystem=subsystem,
        baseline_latency_ms=baseline_latency_ms,
        spike_latency_ms=spike_latency_ms,
        spike_duration_seconds=spike_duration_seconds,
        spike_frequency_hz=spike_frequency_hz,
        affected_nodes=affected_nodes,
        severity=severity,
    )
    
    from chorais.stress.stress_adapter import add_stress_scenario
    add_stress_scenario(scenario)
    
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "test_type": scenario.test_type.value,
        "severity": scenario.severity.value,
        "status": scenario.status.value,
    }


@router.post("/scenarios/resource")
async def create_resource_scenario(
    name: str = Body(...),
    description: str = Body(""),
    resource_type: str = Body("memory"),
    subsystem: str = Body("fastlane"),
    saturation_percent: int = Body(90),
    duration_seconds: int = Body(60),
    ramp_up_seconds: int = Body(10),
    severity: StressSeverity = Body(StressSeverity.HEAVY),
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Create a resource stress test scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = create_resource_stress_scenario(
        name=name,
        description=description,
        resource_type=resource_type,
        subsystem=subsystem,
        saturation_percent=saturation_percent,
        duration_seconds=duration_seconds,
        ramp_up_seconds=ramp_up_seconds,
        severity=severity,
    )
    
    from chorais.stress.stress_adapter import add_stress_scenario
    add_stress_scenario(scenario)
    
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "test_type": scenario.test_type.value,
        "severity": scenario.severity.value,
        "status": scenario.status.value,
    }


# ==============================================================================
# SCENARIO EXECUTION ENDPOINTS
# ==============================================================================

@router.post("/scenarios/{scenario_id}/run")
async def run_scenario(
    scenario_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Run a stress test scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = get_stress_scenario(scenario_id)
    if not scenario:
        raise HTTPException(status_code=404, detail=f"Scenario {scenario_id} not found")
    
    engine = get_stress_engine()
    completed = await engine.run_scenario(scenario)
    
    result = get_stress_result(scenario_id)
    
    return {
        "scenario_id": completed.scenario_id,
        "name": completed.name,
        "status": completed.status.value,
        "completed_at_utc": completed.completed_at_utc.isoformat() if completed.completed_at_utc else None,
        "iterations": completed.iteration_count,
        "result": {
            "success": result.success if result else False,
            "total_iterations": result.total_iterations if result else 0,
            "successful_iterations": result.successful_iterations if result else 0,
            "failed_iterations": result.failed_iterations if result else 0,
            "duration_seconds": result.duration_seconds if result else 0.0,
            "error_rate_percent": result.error_rate_percent if result else 0.0,
            "mean_latency_ms": result.mean_latency_ms if result else 0.0,
            "p99_latency_ms": result.p99_latency_ms if result else 0.0,
        } if result else None,
    }


# ==============================================================================
# QUERY ENDPOINTS
# ==============================================================================

@router.get("/scenarios")
async def list_scenarios(
    status: Optional[str] = None,
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """List all stress test scenarios."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenarios = get_all_stress_scenarios()
    
    if status:
        status_enum = StressStatus[status.upper()]
        scenarios = [s for s in scenarios if s.status == status_enum]
    
    return {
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


@router.get("/scenarios/{scenario_id}")
async def get_scenario_details(
    scenario_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Get details of a stress test scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = get_stress_scenario(scenario_id)
    if not scenario:
        raise HTTPException(status_code=404, detail=f"Scenario {scenario_id} not found")
    
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "description": scenario.description,
        "test_type": scenario.test_type.value,
        "severity": scenario.severity.value,
        "status": scenario.status.value,
        "created_at_utc": scenario.created_at_utc.isoformat(),
        "started_at_utc": scenario.started_at_utc.isoformat() if scenario.started_at_utc else None,
        "completed_at_utc": scenario.completed_at_utc.isoformat() if scenario.completed_at_utc else None,
        "iteration_count": scenario.iteration_count,
        "load_config": {
            "requests_per_second": scenario.load_config.requests_per_second,
            "concurrent_connections": scenario.load_config.concurrent_connections,
            "duration_seconds": scenario.load_config.duration_seconds,
            "target_subsystem": scenario.load_config.target_subsystem,
        } if scenario.load_config else None,
        "latency_config": {
            "baseline_latency_ms": scenario.latency_config.baseline_latency_ms,
            "spike_latency_ms": scenario.latency_config.spike_latency_ms,
            "spike_duration_seconds": scenario.latency_config.spike_duration_seconds,
            "spike_frequency_hz": scenario.latency_config.spike_frequency_hz,
            "affected_nodes": scenario.latency_config.affected_nodes,
            "affected_subsystem": scenario.latency_config.affected_subsystem,
        } if scenario.latency_config else None,
        "resource_config": {
            "target_resource": scenario.resource_config.target_resource,
            "saturation_percent": scenario.resource_config.saturation_percent,
            "duration_seconds": scenario.resource_config.duration_seconds,
            "affected_subsystem": scenario.resource_config.affected_subsystem,
            "ramp_up_seconds": scenario.resource_config.ramp_up_seconds,
        } if scenario.resource_config else None,
    }


@router.get("/results")
async def list_results(
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """List all stress test results."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    results = get_all_stress_results()
    
    return {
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


@router.get("/results/{scenario_id}")
async def get_result_details(
    scenario_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Get details of a stress test result."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    result = get_stress_result(scenario_id)
    if not result:
        raise HTTPException(status_code=404, detail=f"Result {scenario_id} not found")
    
    return {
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


@router.get("/stats")
async def get_stats(
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Get aggregate stress test statistics."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    stats = compute_stress_stats()
    
    return {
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


# ==============================================================================
# MANAGEMENT ENDPOINTS
# ==============================================================================

@router.delete("/scenarios")
async def delete_all_scenarios(
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Delete all stress scenarios."""
    if envelope:
        enforce_permission(envelope, "ADMIN_ACTION")
    
    clear_stress_scenarios()
    return {"status": "cleared"}


@router.delete("/reset")
async def reset_stress_engine(
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Reset all stress testing state."""
    if envelope:
        enforce_permission(envelope, "ADMIN_ACTION")
    
    reset_stress_store()
    return {"status": "reset"}
