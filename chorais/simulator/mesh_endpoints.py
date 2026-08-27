"""Mesh simulator endpoints (CEIT-2.8.5.2).

FastAPI endpoints for controlling mesh simulation scenarios.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, HTTPException, status

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import (
    SecurityEnvelopeRequest,
    get_current_envelope,
)

from chorais.web.mesh.models import (
    get_current_mesh_topology,
    CertificationStatus,
    NodeHealth,
    NodePosture,
    NodeTrustRank,
)
from .mesh_simulator import (
    MeshSimulator,
    SimulationEvent,
    SimulationEventType,
    SimulationScenario,
    get_mesh_simulator,
    reset_mesh_simulator,
)

router = APIRouter(prefix="/api/mesh/simulator", tags=["mesh-simulator"])


@router.post("/scenarios")
async def create_scenario(
    payload: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Create new simulation scenario.
    
    Args:
        payload: Contains scenario_id, scenario_name, description
    
    Returns:
        Created scenario
    """
    enforce_permission(envelope, "write")
    
    simulator = get_mesh_simulator()
    scenario = simulator.create_scenario(
        scenario_id=payload.get("scenario_id", f"scenario_{int(1000*123)}"),
        scenario_name=payload.get("scenario_name", "Unnamed Scenario"),
        description=payload.get("description", ""),
    )
    
    return scenario.to_dict()


@router.post("/scenarios/{scenario_id}/activate")
async def activate_scenario(
    scenario_id: str,
    payload: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Activate simulation scenario.
    
    Args:
        scenario_id: Scenario ID
        payload: Contains scenario data with events
    
    Returns:
        Activated scenario
    """
    enforce_permission(envelope, "write")
    
    simulator = get_mesh_simulator()
    topology = get_current_mesh_topology()
    if not topology:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No mesh topology loaded",
        )
    
    simulator.set_topology(topology)
    
    # Create scenario with events
    events: List[SimulationEvent] = []
    for event_data in payload.get("events", []):
        event = SimulationEvent(
            event_id=event_data.get("event_id", f"event_{id(event_data)}"),
            event_type=SimulationEventType(event_data.get("event_type")),
            node_id=event_data.get("node_id"),
            timestamp_utc=event_data.get("timestamp_utc", ""),
            parameters=event_data.get("parameters", {}),
            duration_seconds=event_data.get("duration_seconds", 0),
        )
        events.append(event)
    
    scenario = simulator.create_scenario(
        scenario_id=scenario_id,
        scenario_name=payload.get("scenario_name", "Unnamed"),
        description=payload.get("description", ""),
        events=events,
    )
    
    simulator.add_scenario(scenario)
    
    return {
        "status": "activated",
        "scenario": scenario.to_dict(),
    }


@router.post("/events/health-degrade")
async def simulate_node_health_degrade(
    payload: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Simulate node health degradation.
    
    Args:
        payload: Contains node_id, target_health, duration_seconds
    
    Returns:
        Created event
    """
    enforce_permission(envelope, "write")
    
    simulator = get_mesh_simulator()
    event = simulator.apply_node_health_degradation(
        node_id=payload.get("node_id"),
        target_health=NodeHealth(payload.get("target_health", "degraded")),
        duration_seconds=int(payload.get("duration_seconds", 0)),
    )
    
    return event.to_dict()


@router.post("/events/posture-change")
async def simulate_node_posture_change(
    payload: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Simulate node posture change.
    
    Args:
        payload: Contains node_id, target_posture, duration_seconds
    
    Returns:
        Created event
    """
    enforce_permission(envelope, "write")
    
    simulator = get_mesh_simulator()
    event = simulator.apply_node_posture_change(
        node_id=payload.get("node_id"),
        target_posture=NodePosture(payload.get("target_posture", "audit")),
        duration_seconds=int(payload.get("duration_seconds", 0)),
    )
    
    return event.to_dict()


@router.post("/events/trust-rank-change")
async def simulate_node_trust_rank_change(
    payload: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Simulate node trust rank change.
    
    Args:
        payload: Contains node_id, target_rank, duration_seconds
    
    Returns:
        Created event
    """
    enforce_permission(envelope, "write")
    
    simulator = get_mesh_simulator()
    event = simulator.apply_node_trust_rank_change(
        node_id=payload.get("node_id"),
        target_rank=NodeTrustRank(payload.get("target_rank", "low")),
        duration_seconds=int(payload.get("duration_seconds", 0)),
    )
    
    return event.to_dict()


@router.post("/events/latency-spike")
async def simulate_routing_latency_spike(
    payload: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Simulate routing latency spike.
    
    Args:
        payload: Contains node_id, spike_ms, duration_seconds
    
    Returns:
        Created event
    """
    enforce_permission(envelope, "write")
    
    simulator = get_mesh_simulator()
    event = simulator.apply_routing_latency_spike(
        node_id=payload.get("node_id"),
        spike_ms=float(payload.get("spike_ms", 100.0)),
        duration_seconds=int(payload.get("duration_seconds", 60)),
    )
    
    return event.to_dict()


@router.post("/events/cert-expiry")
async def simulate_certification_expiry(
    payload: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Simulate certificate expiry.
    
    Args:
        payload: Contains node_id, cert_status, duration_seconds
    
    Returns:
        Created event
    """
    enforce_permission(envelope, "write")
    
    simulator = get_mesh_simulator()
    event = simulator.apply_certification_expiry(
        node_id=payload.get("node_id"),
        status=CertificationStatus(payload.get("cert_status", "expired")),
        duration_seconds=int(payload.get("duration_seconds", 0)),
    )
    
    return event.to_dict()


@router.post("/events/cache-invalidate")
async def simulate_cache_invalidation(
    payload: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Simulate fastlane cache invalidation.
    
    Args:
        payload: Contains node_id, cache_size, duration_seconds
    
    Returns:
        Created event
    """
    enforce_permission(envelope, "write")
    
    simulator = get_mesh_simulator()
    event = simulator.apply_fastlane_cache_invalidation(
        node_id=payload.get("node_id"),
        cache_size=int(payload.get("cache_size", 0)),
        duration_seconds=int(payload.get("duration_seconds", 300)),
    )
    
    return event.to_dict()


@router.post("/events/event-storm")
async def simulate_event_storm(
    payload: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Simulate provenance event storm.
    
    Args:
        payload: Contains node_id, event_count, duration_seconds
    
    Returns:
        Created event
    """
    enforce_permission(envelope, "write")
    
    simulator = get_mesh_simulator()
    event = simulator.apply_provenance_event_storm(
        node_id=payload.get("node_id"),
        event_count=int(payload.get("event_count", 10000)),
        duration_seconds=int(payload.get("duration_seconds", 60)),
    )
    
    return event.to_dict()


@router.get("/state")
async def get_simulation_state(
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get current simulation state.
    
    Returns:
        SimulationState
    """
    enforce_permission(envelope, "read")
    
    simulator = get_mesh_simulator()
    state = simulator.get_simulation_state()
    
    return state.to_dict()


@router.post("/scenarios/{scenario_id}/stop")
async def stop_scenario(
    scenario_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Stop active scenario.
    
    Args:
        scenario_id: Scenario ID to stop
    
    Returns:
        Confirmation
    """
    enforce_permission(envelope, "write")
    
    simulator = get_mesh_simulator()
    simulator.stop_scenario(scenario_id)
    
    return {"status": "stopped", "scenario_id": scenario_id}


@router.delete("/reset")
async def reset_simulator(
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Reset simulator to clean state.
    
    Returns:
        Confirmation
    """
    enforce_permission(envelope, "admin")
    
    reset_mesh_simulator()
    
    return {"status": "reset"}


@router.get("/event-types")
async def list_event_types(
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """List available simulation event types.
    
    Returns:
        Dict with event types
    """
    enforce_permission(envelope, "read")
    
    return {
        "event_types": [
            "node_health_degrade",
            "node_health_recover",
            "node_posture_change",
            "node_trust_rank_change",
            "node_capability_add",
            "node_capability_remove",
            "node_schema_drift",
            "node_certification_expire",
            "node_cache_invalidate",
            "routing_edge_add",
            "routing_edge_remove",
            "routing_latency_spike",
            "routing_plan_failure",
            "provenance_event_storm",
            "provenance_chain_corruption",
            "provenance_replay_delay",
            "fastlane_cache_invalidate",
            "fastlane_ttl_expire",
            "fastlane_poisoning_attempt",
        ],
    }
