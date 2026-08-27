"""
Governance Denial Endpoints — CEIT-2.8.9
REST API for governance denial simulation.
"""

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel
from typing import List, Optional

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import get_current_envelope, SecurityEnvelopeRequest

from chorais.runtime.chaos.governance_denial import get_denial_simulator


router = APIRouter(prefix="/api/chaos/governance-denial", tags=["governance_denial"])


class RBACDenialRequest(BaseModel):
    """Request to create RBAC denial."""
    affected_operations: List[str]
    affected_nodes: List[str]
    duration_seconds: int
    denial_rate_percent: int = 100


class TrustRankCollapseRequest(BaseModel):
    """Request to create trust rank collapse."""
    affected_nodes: List[str]
    duration_seconds: int


class ComplianceViolationStormRequest(BaseModel):
    """Request to create compliance violation storm."""
    affected_operations: List[str]
    affected_nodes: List[str]
    duration_seconds: int
    violation_rate_percent: int = 50


class OperationCheckRequest(BaseModel):
    """Request to check if operation is allowed."""
    operation: str
    node_id: Optional[str] = None


@router.post("/rbac", status_code=status.HTTP_201_CREATED)
async def create_rbac_denial(
    request: RBACDenialRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Create RBAC denial scenario."""
    enforce_permission(envelope, "chaos:denial:write")
    
    simulator = get_denial_simulator()
    denial = simulator.create_rbac_denial(
        affected_operations=request.affected_operations,
        affected_nodes=request.affected_nodes,
        duration_seconds=request.duration_seconds,
        denial_rate_percent=request.denial_rate_percent,
    )
    
    return {
        "denial_id": denial.denial_id,
        "denial_type": "rbac_denial",
        "affected_operations": denial.affected_operations,
        "affected_nodes": denial.affected_nodes,
        "denial_rate_percent": denial.denial_rate_percent,
        "duration_seconds": denial.duration_seconds,
    }


@router.post("/trust-rank-collapse", status_code=status.HTTP_201_CREATED)
async def create_trust_rank_collapse(
    request: TrustRankCollapseRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Create trust rank collapse scenario."""
    enforce_permission(envelope, "chaos:denial:write")
    
    simulator = get_denial_simulator()
    denial = simulator.create_trust_rank_collapse(
        affected_nodes=request.affected_nodes,
        duration_seconds=request.duration_seconds,
    )
    
    return {
        "denial_id": denial.denial_id,
        "denial_type": "trust_rank_collapse",
        "affected_nodes": denial.affected_nodes,
        "duration_seconds": denial.duration_seconds,
    }


@router.post("/compliance-storm", status_code=status.HTTP_201_CREATED)
async def create_compliance_violation_storm(
    request: ComplianceViolationStormRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Create compliance violation storm scenario."""
    enforce_permission(envelope, "chaos:denial:write")
    
    simulator = get_denial_simulator()
    denial = simulator.create_compliance_violation_storm(
        affected_operations=request.affected_operations,
        affected_nodes=request.affected_nodes,
        duration_seconds=request.duration_seconds,
        violation_rate_percent=request.violation_rate_percent,
    )
    
    return {
        "denial_id": denial.denial_id,
        "denial_type": "compliance_violation_storm",
        "affected_operations": denial.affected_operations,
        "affected_nodes": denial.affected_nodes,
        "violation_rate_percent": denial.denial_rate_percent,
        "duration_seconds": denial.duration_seconds,
    }


@router.post("/{denial_id}/activate")
async def activate_denial(
    denial_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Activate denial scenario."""
    enforce_permission(envelope, "chaos:denial:write")
    
    simulator = get_denial_simulator()
    event = await simulator.activate_denial(denial_id)
    
    return {
        "denial_id": denial_id,
        "event_id": event.event_id,
        "status": "active",
        "affected_operations": event.affected_operations,
        "affected_nodes": event.affected_nodes,
        "timestamp_utc": event.timestamp_utc,
    }


@router.post("/{denial_id}/resolve")
async def resolve_denial(
    denial_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Begin resolving denial scenario."""
    enforce_permission(envelope, "chaos:denial:write")
    
    simulator = get_denial_simulator()
    event, recovery = await simulator.resolve_denial(denial_id)
    
    return {
        "denial_id": denial_id,
        "event_id": event.event_id,
        "status": "resolving",
        "total_denials_issued": event.total_denials_issued,
        "recovery_start_time": recovery.recovery_start_time,
    }


@router.post("/{denial_id}/complete-resolution")
async def complete_resolution(
    denial_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Complete denial resolution."""
    enforce_permission(envelope, "chaos:denial:write")
    
    simulator = get_denial_simulator()
    event = await simulator.complete_resolution(denial_id)
    
    return {
        "denial_id": denial_id,
        "event_id": event.event_id,
        "status": "resolved",
        "timestamp_utc": event.timestamp_utc,
    }


@router.post("/check-operation")
async def check_operation_allowed(
    request: OperationCheckRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Check if operation is allowed under current denials."""
    enforce_permission(envelope, "chaos:denial:read")
    
    simulator = get_denial_simulator()
    allowed, violation = await simulator.check_operation_allowed(
        operation=request.operation,
        node_id=request.node_id,
    )
    
    response = {
        "operation": request.operation,
        "node_id": request.node_id,
        "allowed": allowed,
    }
    
    if violation:
        response["violation"] = {
            "violation_id": violation.violation_id,
            "denial_id": violation.denial_id,
            "violation_type": violation.violation_type,
            "reason": violation.reason,
        }
    
    return response


@router.get("/active")
async def list_active_denials(
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """List all active denial scenarios."""
    enforce_permission(envelope, "chaos:denial:read")
    
    simulator = get_denial_simulator()
    denials = await simulator.list_active_denials()
    
    return {
        "denials": [
            {
                "denial_id": d.denial_id,
                "denial_type": d.denial_type,
                "affected_operations": d.affected_operations,
                "affected_nodes": d.affected_nodes,
                "denial_rate_percent": d.denial_rate_percent,
                "duration_seconds": d.duration_seconds,
            }
            for d in denials
        ],
        "total_count": len(denials),
    }
