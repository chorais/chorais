"""
Routing Endpoints for CEIT-2.7.1 Distributed Routing.

FastAPI endpoints for routing operations with RBAC, governance, and audit logging.
"""

from __future__ import annotations

import logging
from typing import Optional, Any
from datetime import datetime

from fastapi import APIRouter, Request, HTTPException, Depends
from pydantic import BaseModel, Field

from chorais.routing.distributed_planner import (
    get_distributed_planner, PlanningRequest, PlanningResult
)
from chorais.routing.distributed_scheduler import (
    get_distributed_scheduler, SchedulerConfig
)
from chorais.routing.route_graph import RouteGraph, RouteEdge
from chorais.web.security.audit import get_audit_logger

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/distributed", tags=["distributed_routing"])


# ==================== Request/Response Models ====================

class NodeInfo(BaseModel):
    """Information about a node."""
    
    partition_id: str = Field(..., description="Partition ID")
    node_index: int = Field(..., description="Node index")
    capabilities: list[str] = Field(default_factory=list, description="Node capabilities")
    cluster_id: Optional[str] = Field(None, description="Cluster ID")


class EdgeInfo(BaseModel):
    """Information about an edge."""
    
    source_partition: str = Field(..., description="Source partition")
    target_partition: str = Field(..., description="Target partition")
    latency_ms: float = Field(default=0.0, description="Latency in ms")
    reliability_score: float = Field(default=1.0, description="Reliability score")
    trust_rank: float = Field(default=0.5, description="Trust rank")


class PlanRequest(BaseModel):
    """Request to plan a route."""
    
    source_partition: Optional[str] = Field(None, description="Source partition")
    target_partition: Optional[str] = Field(None, description="Target partition")
    request_type: str = Field("execution", description="Request type")
    constraints: dict[str, Any] = Field(default_factory=dict, description="Constraints")


class ExecutionRequest(BaseModel):
    """Request to execute a plan."""
    
    plan_id: str = Field(..., description="Plan ID to execute")
    enable_fallback: bool = Field(True, description="Enable fallback plans")


class NodesResponse(BaseModel):
    """Response with nodes."""
    
    nodes: list[NodeInfo] = Field(default_factory=list, description="List of nodes")
    total_count: int = Field(0, description="Total node count")


class PlanResponse(BaseModel):
    """Response with plan."""
    
    success: bool = Field(..., description="Planning success")
    plan_id: Optional[str] = Field(None, description="Plan ID")
    error: Optional[str] = Field(None, description="Error if failed")
    governance_approved: bool = Field(False, description="Governance approval status")
    planning_duration_ms: float = Field(0.0, description="Planning duration in ms")


class ExecutionResponse(BaseModel):
    """Response with execution results."""
    
    execution_id: str = Field(..., description="Execution ID")
    success: bool = Field(..., description="Execution success")
    results_count: int = Field(0, description="Number of results")
    success_rate: float = Field(0.0, description="Success rate (0.0-1.0)")


class ProvenanceEvent(BaseModel):
    """A provenance event."""
    
    timestamp: str = Field(..., description="Event timestamp")
    event_type: str = Field(..., description="Event type")
    details: dict[str, Any] = Field(default_factory=dict, description="Event details")


class ProvenanceResponse(BaseModel):
    """Response with provenance."""
    
    request_id: str = Field(..., description="Request ID")
    events: list[ProvenanceEvent] = Field(default_factory=list, description="Provenance events")
    event_count: int = Field(0, description="Event count")


# ==================== Dependency Injection ====================

async def get_user_roles_from_request(request: Request) -> list[str]:
    """Extract user roles from request."""
    # In real implementation, extract from session/token
    roles = getattr(request.state, "user_roles", ["viewer"])
    return roles if isinstance(roles, list) else ["viewer"]


def require_operator_role(roles: list[str] = Depends(get_user_roles_from_request)) -> list[str]:
    """Require operator role."""
    role_hierarchy = {"viewer": 0, "operator": 1, "admin": 2}
    user_level = max(role_hierarchy.get(r, -1) for r in roles)
    
    if user_level < 1:  # operator = 1
        raise HTTPException(status_code=403, detail="Insufficient permissions")
    
    return roles


# ==================== Endpoints ====================

@router.get("/nodes", response_model=NodesResponse)
async def list_nodes(
    request: Request,
    roles: list[str] = Depends(get_user_roles_from_request),
) -> NodesResponse:
    """
    Get list of all nodes in the distributed system.
    
    Returns:
        NodesResponse with node list
    """
    try:
        # Get audit logger
        audit_logger = get_audit_logger()
        user_id = getattr(request.state, "user_id", None)
        session_id = getattr(request.state, "session_id", None)
        ip_address = request.client.host if request.client else "unknown"
        
        # Log access
        audit_logger.plugin_access(
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=request.headers.get("user-agent"),
            plugin_name="distributed_routing",
            component="nodes_list",
            success=True,
            details={"roles": roles},
        )
        
        # In real implementation, fetch from graph/registry
        # For now, return empty list
        return NodesResponse(nodes=[], total_count=0)
    
    except Exception as e:
        logger.error(f"Failed to list nodes: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/plan", response_model=PlanResponse)
async def create_plan(
    request: Request,
    plan_req: PlanRequest,
    roles: list[str] = Depends(require_operator_role),
) -> PlanResponse:
    """
    Create a routing plan.
    
    Args:
        request: HTTP request
        plan_req: Planning request
        roles: User roles (requires operator+)
        
    Returns:
        PlanResponse with plan details
    """
    try:
        user_id = getattr(request.state, "user_id", None)
        session_id = getattr(request.state, "session_id", None)
        ip_address = request.client.host if request.client else "unknown"
        
        # Log planning request
        audit_logger = get_audit_logger()
        audit_logger.plugin_access(
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=request.headers.get("user-agent"),
            plugin_name="distributed_routing",
            component="plan_creation",
            success=True,
            details={
                "source": plan_req.source_partition,
                "target": plan_req.target_partition,
            },
        )
        
        # Get planner
        planner = get_distributed_planner()
        
        # Create planning request
        planning_request = PlanningRequest(
            request_id=f"plan_{datetime.utcnow().timestamp()}",
            request_type=plan_req.request_type,
            source_partition=plan_req.source_partition,
            target_partition=plan_req.target_partition,
            constraints=plan_req.constraints,
            user_id=user_id,
            user_role=roles[0] if roles else "viewer",
        )
        
        # Plan
        result = await planner.plan_for_execution(planning_request)
        
        return PlanResponse(
            success=result.success,
            plan_id=result.request_id if result.success else None,
            error=result.error,
            governance_approved=result.governance_approved,
            planning_duration_ms=result.planning_duration_ms,
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to create plan: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/execute", response_model=ExecutionResponse)
async def execute_plan(
    request: Request,
    exec_req: ExecutionRequest,
    roles: list[str] = Depends(require_operator_role),
) -> ExecutionResponse:
    """
    Execute a routing plan.
    
    Args:
        request: HTTP request
        exec_req: Execution request
        roles: User roles (requires operator+)
        
    Returns:
        ExecutionResponse with results
    """
    try:
        user_id = getattr(request.state, "user_id", None)
        session_id = getattr(request.state, "session_id", None)
        ip_address = request.client.host if request.client else "unknown"
        
        # Log execution request
        audit_logger = get_audit_logger()
        audit_logger.plugin_access(
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=request.headers.get("user-agent"),
            plugin_name="distributed_routing",
            component="plan_execution",
            success=True,
            details={
                "plan_id": exec_req.plan_id,
                "fallback_enabled": exec_req.enable_fallback,
            },
        )
        
        # Get scheduler
        scheduler = get_distributed_scheduler()
        
        # In real implementation, would fetch plan and execute
        # For now, return success with 0 results
        status = scheduler.get_execution_status()
        
        return ExecutionResponse(
            execution_id=f"exec_{datetime.utcnow().timestamp()}",
            success=True,
            results_count=0,
            success_rate=status.get("success_rate", 0.0),
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to execute plan: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/provenance", response_model=ProvenanceResponse)
async def get_provenance(
    request: Request,
    request_id: str,
    roles: list[str] = Depends(get_user_roles_from_request),
) -> ProvenanceResponse:
    """
    Get provenance for a routing operation.
    
    Args:
        request: HTTP request
        request_id: Request ID
        roles: User roles
        
    Returns:
        ProvenanceResponse with events
    """
    try:
        user_id = getattr(request.state, "user_id", None)
        session_id = getattr(request.state, "session_id", None)
        ip_address = request.client.host if request.client else "unknown"
        
        # Log provenance access
        audit_logger = get_audit_logger()
        audit_logger.plugin_access(
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address,
            user_agent=request.headers.get("user-agent"),
            plugin_name="distributed_routing",
            component="provenance_retrieval",
            success=True,
            details={"request_id": request_id},
        )
        
        # In real implementation, fetch from provenance store
        # For now, return empty list
        return ProvenanceResponse(
            request_id=request_id,
            events=[],
            event_count=0,
        )
    
    except Exception as e:
        logger.error(f"Failed to get provenance: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/status")
async def get_status(request: Request) -> dict[str, Any]:
    """
    Get distributed routing system status.
    
    Returns:
        Status dictionary
    """
    try:
        scheduler = get_distributed_scheduler()
        status = scheduler.get_execution_status()
        
        return {
            "status": "operational",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "execution_stats": status,
        }
    
    except Exception as e:
        logger.error(f"Failed to get status: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
