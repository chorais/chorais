"""
Mesh Chaos REST Endpoints — CEIT-2.8.5.4

Provides REST API for:
- Creating chaos scenarios
- Running chaos tests
- Querying results
- Managing chaos state
"""

from fastapi import APIRouter, HTTPException, Depends, Body
from typing import List, Optional
import asyncio

from chorais.web.security.envelope import SecurityEnvelopeRequest
from chorais.web.rbac.enforcer import enforce_permission

from chorais.chaos.chaos_models import (
    ChaosScenario, ChaosTestResult, ChaosTestStats
)
from chorais.chaos.chaos_adapter import (
    create_node_chaos_scenario, create_routing_chaos_scenario,
    create_provenance_chaos_scenario, create_certification_chaos_scenario,
    create_fastlane_chaos_scenario,
    get_all_chaos_scenarios, get_chaos_scenario, get_chaos_result,
    get_all_chaos_results, compute_chaos_stats,
    clear_chaos_scenarios, reset_chaos_store
)
from chorais.chaos.mesh_chaos_engine import get_chaos_engine


router = APIRouter(prefix="/api/mesh/chaos", tags=["mesh-chaos"])


# ==============================================================================
# SCENARIO CREATION ENDPOINTS
# ==============================================================================

@router.post("/scenarios/node")
async def create_node_scenario(
    name: str = Body(...),
    description: str = Body(""),
    chaos_type: str = Body("failure"),
    affected_nodes: List[str] = Body(...),
    duration_seconds: int = Body(60),
    failure_rate_percent: int = Body(100),
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Create a node chaos scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = create_node_chaos_scenario(
        name=name,
        description=description,
        chaos_type=chaos_type,
        affected_nodes=affected_nodes,
        duration_seconds=duration_seconds,
        failure_rate_percent=failure_rate_percent,
    )
    
    from chorais.chaos.chaos_adapter import add_chaos_scenario
    add_chaos_scenario(scenario)
    
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "chaos_type": chaos_type,
        "status": scenario.status.value,
        "affected_nodes": affected_nodes,
    }


@router.post("/scenarios/routing")
async def create_routing_scenario(
    name: str = Body(...),
    description: str = Body(""),
    chaos_type: str = Body("edge_removal"),
    affected_edges: List[tuple] = Body(default_factory=list),
    corruption_rate_percent: int = Body(50),
    duration_seconds: int = Body(60),
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Create a routing chaos scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = create_routing_chaos_scenario(
        name=name,
        description=description,
        chaos_type=chaos_type,
        affected_edges=affected_edges,
        corruption_rate_percent=corruption_rate_percent,
        duration_seconds=duration_seconds,
    )
    
    from chorais.chaos.chaos_adapter import add_chaos_scenario
    add_chaos_scenario(scenario)
    
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "chaos_type": chaos_type,
        "status": scenario.status.value,
        "affected_edges": affected_edges,
    }


@router.post("/scenarios/provenance")
async def create_provenance_scenario(
    name: str = Body(...),
    description: str = Body(""),
    chaos_type: str = Body("chain_corruption"),
    affected_chains: List[str] = Body(default_factory=list),
    corruption_rate_percent: int = Body(50),
    event_storm_rate_eps: float = Body(1000.0),
    duration_seconds: int = Body(60),
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Create a provenance chaos scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = create_provenance_chaos_scenario(
        name=name,
        description=description,
        chaos_type=chaos_type,
        affected_chains=affected_chains,
        corruption_rate_percent=corruption_rate_percent,
        event_storm_rate_eps=event_storm_rate_eps,
        duration_seconds=duration_seconds,
    )
    
    from chorais.chaos.chaos_adapter import add_chaos_scenario
    add_chaos_scenario(scenario)
    
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "chaos_type": chaos_type,
        "status": scenario.status.value,
    }


@router.post("/scenarios/certification")
async def create_certification_scenario(
    name: str = Body(...),
    description: str = Body(""),
    chaos_type: str = Body("revocation_storm"),
    affected_nodes: List[str] = Body(default_factory=list),
    revocation_rate_percent: int = Body(100),
    duration_seconds: int = Body(60),
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Create a certification chaos scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = create_certification_chaos_scenario(
        name=name,
        description=description,
        chaos_type=chaos_type,
        affected_nodes=affected_nodes,
        revocation_rate_percent=revocation_rate_percent,
        duration_seconds=duration_seconds,
    )
    
    from chorais.chaos.chaos_adapter import add_chaos_scenario
    add_chaos_scenario(scenario)
    
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "chaos_type": chaos_type,
        "status": scenario.status.value,
        "affected_nodes": affected_nodes,
    }


@router.post("/scenarios/fastlane")
async def create_fastlane_scenario(
    name: str = Body(...),
    description: str = Body(""),
    chaos_type: str = Body("cache_poisoning"),
    poison_rate_percent: int = Body(50),
    affected_nodes: List[str] = Body(default_factory=list),
    duration_seconds: int = Body(60),
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Create a fastlane chaos scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = create_fastlane_chaos_scenario(
        name=name,
        description=description,
        chaos_type=chaos_type,
        poison_rate_percent=poison_rate_percent,
        affected_nodes=affected_nodes,
        duration_seconds=duration_seconds,
    )
    
    from chorais.chaos.chaos_adapter import add_chaos_scenario
    add_chaos_scenario(scenario)
    
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "chaos_type": chaos_type,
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
    """Run a chaos scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = get_chaos_scenario(scenario_id)
    if not scenario:
        raise HTTPException(status_code=404, detail=f"Scenario {scenario_id} not found")
    
    engine = get_chaos_engine()
    completed = await engine.run_scenario(scenario)
    
    result = get_chaos_result(scenario_id)
    
    return {
        "scenario_id": completed.scenario_id,
        "name": completed.name,
        "status": completed.status.value,
        "completed_at_utc": completed.completed_at_utc.isoformat() if completed.completed_at_utc else None,
        "event_count": completed.event_count,
        "result": {
            "success": result.success if result else False,
            "total_events": result.total_events if result else 0,
            "successful_events": result.successful_events if result else 0,
            "failed_events": result.failed_events if result else 0,
            "nodes_affected": result.nodes_affected if result else 0,
            "edges_affected": result.edges_affected if result else 0,
        } if result else None,
    }


# ==============================================================================
# QUERY ENDPOINTS
# ==============================================================================

@router.get("/scenarios")
async def list_scenarios(
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """List all chaos scenarios."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenarios = get_all_chaos_scenarios()
    
    return {
        "scenarios": [
            {
                "scenario_id": s.scenario_id,
                "name": s.name,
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
    """Get details of a chaos scenario."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    scenario = get_chaos_scenario(scenario_id)
    if not scenario:
        raise HTTPException(status_code=404, detail=f"Scenario {scenario_id} not found")
    
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "description": scenario.description,
        "status": scenario.status.value,
        "created_at_utc": scenario.created_at_utc.isoformat(),
        "started_at_utc": scenario.started_at_utc.isoformat() if scenario.started_at_utc else None,
        "completed_at_utc": scenario.completed_at_utc.isoformat() if scenario.completed_at_utc else None,
        "event_count": scenario.event_count,
    }


@router.get("/results")
async def list_results(
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """List all chaos test results."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    results = get_all_chaos_results()
    
    return {
        "results": [
            {
                "scenario_id": r.scenario_id,
                "name": r.name,
                "duration_seconds": r.duration_seconds,
                "total_events": r.total_events,
                "successful_events": r.successful_events,
                "failed_events": r.failed_events,
                "nodes_affected": r.nodes_affected,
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
    """Get details of a chaos test result."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    result = get_chaos_result(scenario_id)
    if not result:
        raise HTTPException(status_code=404, detail=f"Result {scenario_id} not found")
    
    return {
        "scenario_id": result.scenario_id,
        "name": result.name,
        "duration_seconds": result.duration_seconds,
        "total_events": result.total_events,
        "successful_events": result.successful_events,
        "failed_events": result.failed_events,
        "nodes_affected": result.nodes_affected,
        "edges_affected": result.edges_affected,
        "chains_affected": result.chains_affected,
        "certs_affected": result.certs_affected,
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
    """Get aggregate chaos test statistics."""
    if envelope:
        enforce_permission(envelope, "MONITOR")
    
    stats = compute_chaos_stats()
    
    return {
        "total_scenarios": stats.total_scenarios,
        "completed_scenarios": stats.completed_scenarios,
        "failed_scenarios": stats.failed_scenarios,
        "total_events": stats.total_events,
        "successful_events": stats.successful_events,
        "failed_events": stats.failed_events,
        "total_nodes_affected": stats.total_nodes_affected,
        "total_edges_affected": stats.total_edges_affected,
        "total_chains_affected": stats.total_chains_affected,
        "subsystem_failures": stats.subsystem_failures,
    }


# ==============================================================================
# MANAGEMENT ENDPOINTS
# ==============================================================================

@router.delete("/scenarios")
async def delete_all_scenarios(
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Delete all chaos scenarios."""
    if envelope:
        enforce_permission(envelope, "ADMIN_ACTION")
    
    clear_chaos_scenarios()
    return {"status": "cleared"}


@router.delete("/reset")
async def reset_chaos_engine(
    envelope: Optional[SecurityEnvelopeRequest] = None,
) -> dict:
    """Reset all chaos testing state."""
    if envelope:
        enforce_permission(envelope, "ADMIN_ACTION")
    
    reset_chaos_store()
    return {"status": "reset"}


# ==============================================================================
# EXPORTED ENDPOINT FACTORY FUNCTIONS (for test compatibility)
# ==============================================================================

def create_node_chaos_endpoint():
    """Create node chaos endpoint wrapper."""
    return create_node_scenario

def create_routing_chaos_endpoint():
    """Create routing chaos endpoint wrapper."""
    return create_routing_scenario

def create_provenance_chaos_endpoint():
    """Create provenance chaos endpoint wrapper."""
    return create_provenance_scenario

def create_certification_chaos_endpoint():
    """Create certification chaos endpoint wrapper."""
    return create_certification_scenario

def create_fastlane_chaos_endpoint():
    """Create fastlane chaos endpoint wrapper."""
    return create_fastlane_scenario

def run_chaos_endpoint():
    """Create run chaos endpoint wrapper."""
    return run_chaos_test

def get_scenarios_endpoint():
    """Create get scenarios endpoint wrapper."""
    return get_scenarios

def get_results_endpoint():
    """Create get results endpoint wrapper."""
    return get_results

def get_stats_endpoint():
    """Create get stats endpoint wrapper."""
    return get_stats

