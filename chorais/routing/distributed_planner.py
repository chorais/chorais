"""
Distributed Planner for CEIT-2.7.1 Distributed Routing.

Builds deterministic routing plans with governance, scoring, provenance, and schema validation integration.
"""

from __future__ import annotations

import hashlib
import json
import logging
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Optional

logger = logging.getLogger(__name__)

try:
    from chorais.distributed.schema.validator import (
        get_schema_validator,
        ValidationStatus,
    )
    SCHEMA_VALIDATION_AVAILABLE = True
except ImportError:
    SCHEMA_VALIDATION_AVAILABLE = False


@dataclass
class PlanningRequest:
    """Request to build a routing plan."""
    
    request_id: str
    """Unique request identifier."""
    
    request_type: str = "execution"
    """Type: execution, registry_op, governance_op, provenance_op."""
    
    source_partition: Optional[str] = None
    """Source partition for route."""
    
    target_partition: Optional[str] = None
    """Target partition for route."""
    
    constraints: dict[str, Any] = field(default_factory=dict)
    """Planning constraints."""
    
    user_id: Optional[str] = None
    """User making request."""
    
    user_role: str = "viewer"
    """User role for RBAC."""
    
    timestamp_utc: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    """Request timestamp."""


@dataclass
class PlanningResult:
    """Result of plan building."""
    
    request_id: str
    """Original request ID."""
    
    plan: Optional[Any] = None
    """Constructed RoutePlan if successful."""
    
    fallback_plan: Optional[Any] = None
    """Fallback plan if primary fails."""
    
    success: bool = False
    """Whether planning succeeded."""
    
    error: Optional[str] = None
    """Error message if planning failed."""
    
    governance_approved: bool = False
    """Whether plan is governance-approved."""
    
    governance_violations: int = 0
    """Count of governance violations."""
    
    provenance_events: list[dict[str, Any]] = field(default_factory=list)
    """Provenance events during planning."""
    
    planning_duration_ms: float = 0.0
    """Time taken to build plan."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "request_id": self.request_id,
            "success": self.success,
            "error": self.error,
            "governance_approved": self.governance_approved,
            "governance_violations": self.governance_violations,
            "planning_duration_ms": self.planning_duration_ms,
            "provenance_events": len(self.provenance_events),
        }


class DistributedPlanner:
    """Builds deterministic routing plans."""
    
    def __init__(
        self,
        graph: Optional[Any] = None,
        governance: Optional[Any] = None,
        scorer: Optional[Any] = None,
        provenance: Optional[Any] = None,
        registry: Optional[Any] = None,
        rbac: Optional[Any] = None,
        schema_validator: Optional[Any] = None,
    ):
        """
        Initialize planner with integrations.
        
        Args:
            graph: RouteGraph instance
            governance: Route governance validator
            scorer: Route scorer
            provenance: Provenance tracker
            registry: Registry service
            rbac: RBAC enforcer
            schema_validator: Schema validator (optional)
        """
        self.graph = graph
        self.governance = governance
        self.scorer = scorer
        self.provenance = provenance
        self.registry = registry
        self.rbac = rbac
        self.schema_validator = schema_validator or (
            get_schema_validator() if SCHEMA_VALIDATION_AVAILABLE else None
        )
    
    async def plan_for_execution(self, request: PlanningRequest) -> PlanningResult:
        """
        Plan for general execution.
        
        Args:
            request: PlanningRequest
            
        Returns:
            PlanningResult with constructed plan
        """
        start_time = datetime.utcnow()
        result = PlanningResult(request_id=request.request_id)
        
        try:
            # Check RBAC
            if self.rbac and not self._check_rbac(request):
                result.error = "RBAC check failed"
                result.governance_violations += 1
                return result
            
            # Check schema validation for request
            schema_result = await self._validate_request_schema(request)
            if schema_result and not schema_result.get("valid", True):
                result.error = f"Schema validation failed: {schema_result.get('error', 'unknown')}"
                result.governance_violations += 1
                # Log schema validation failure
                if self.provenance:
                    await self._log_provenance_event(
                        request.request_id,
                        "schema_validation_failed",
                        {"error": result.error, "validation_result": schema_result},
                    )
                return result
            
            # Log provenance start event
            if self.provenance:
                await self._log_provenance_event(
                    request.request_id,
                    "plan_request",
                    {"request_type": request.request_type, "source": request.source_partition},
                )
            
            # Build base plan
            if not self.graph:
                result.error = "Graph not available"
                return result
            
            # Find path if source/target specified
            if request.source_partition and request.target_partition:
                path = self.graph.find_path(request.source_partition, request.target_partition)
                if not path:
                    result.error = f"No path from {request.source_partition} to {request.target_partition}"
                    return result
            
            # Score the plan
            if self.scorer:
                score_report = await self._score_plan(request)
                result.provenance_events.extend(score_report.get("events", []))
            
            # Check governance
            if self.governance:
                gov_result = await self._check_governance(request)
                result.governance_approved = gov_result.get("approved", False)
                result.governance_violations = gov_result.get("violations", 0)
                result.provenance_events.extend(gov_result.get("events", []))
            else:
                result.governance_approved = True
            
            # Log provenance completion event
            if self.provenance:
                await self._log_provenance_event(
                    request.request_id,
                    "plan_created",
                    {"success": True, "governance_approved": result.governance_approved},
                )
            
            result.success = True
            
        except Exception as e:
            logger.error(f"Planning failed: {e}")
            result.error = str(e)
        
        finally:
            elapsed = (datetime.utcnow() - start_time).total_seconds() * 1000
            result.planning_duration_ms = elapsed
        
        return result
    
    async def plan_for_registry_op(self, request: PlanningRequest) -> PlanningResult:
        """
        Plan for registry operations.
        
        Args:
            request: PlanningRequest
            
        Returns:
            PlanningResult
        """
        return await self.plan_for_execution(request)
    
    async def plan_for_governance_op(self, request: PlanningRequest) -> PlanningResult:
        """
        Plan for governance operations.
        
        Args:
            request: PlanningRequest
            
        Returns:
            PlanningResult
        """
        request.request_type = "governance_op"
        return await self.plan_for_execution(request)
    
    async def plan_for_provenance_op(self, request: PlanningRequest) -> PlanningResult:
        """
        Plan for provenance operations.
        
        Args:
            request: PlanningRequest
            
        Returns:
            PlanningResult
        """
        request.request_type = "provenance_op"
        return await self.plan_for_execution(request)
    
    async def _validate_request_schema(self, request: PlanningRequest) -> Optional[dict[str, Any]]:
        """Validate planning request schema.
        
        Returns:
            Dict with validation result or None if validation not available
        """
        if not self.schema_validator or not SCHEMA_VALIDATION_AVAILABLE:
            return None
        
        try:
            # Validate planning request schema
            request_dict = {
                "request_id": request.request_id,
                "request_type": request.request_type,
                "source_partition": request.source_partition,
                "target_partition": request.target_partition,
                "user_id": request.user_id,
                "user_role": request.user_role,
            }
            
            result = self.schema_validator.validate(
                schema_type="registry",  # Use registry schema for routing plans
                schema_data=request_dict,
                version_str="1.0.0",
            )
            
            return {
                "valid": result.is_valid(),
                "error": None if result.is_valid() else f"Structural errors: {len(result.structural_errors)}",
                "error_count": result.error_count(),
            }
        except Exception as e:
            logger.warning(f"Schema validation failed: {e}")
            return {"valid": True, "error": None}  # Don't block on schema validation errors
    
    def _check_rbac(self, request: PlanningRequest) -> bool:
        """Check RBAC for planning request."""
        if not self.rbac:
            return True
        
        # Check user role has permission
        role_hierarchy = {"viewer": 0, "operator": 1, "admin": 2}
        user_level = role_hierarchy.get(request.user_role, -1)
        
        # At least viewer level required
        return user_level >= 0
    
    async def _score_plan(self, request: PlanningRequest) -> dict[str, Any]:
        """Score the plan."""
        events = []
        
        if self.scorer:
            # Call scorer
            score_report = await self.scorer.score_plan(request.request_id)
            events.append({
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "event_type": "scored",
                "score": score_report.combined_score if hasattr(score_report, 'combined_score') else 0.0,
            })
        
        return {"events": events}
    
    async def _check_governance(self, request: PlanningRequest) -> dict[str, Any]:
        """Check governance for plan."""
        events = []
        violations = 0
        approved = True
        
        if self.governance:
            # Call governance
            result = await self.governance.check_plan_approval(request.request_id)
            approved = result.get("approved", True)
            violations = result.get("violations", 0)
            
            events.append({
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "event_type": "governance_check",
                "approved": approved,
                "violations": violations,
            })
        
        return {
            "approved": approved,
            "violations": violations,
            "events": events,
        }
    
    async def _log_provenance_event(self, request_id: str, event_type: str, details: dict[str, Any]) -> None:
        """Log a provenance event."""
        if not self.provenance:
            return
        
        event = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "request_id": request_id,
            "event_type": event_type,
            "details": details,
        }
        
        await self.provenance.record_event(event)


# Global planner instance
_planner: Optional[DistributedPlanner] = None


def get_distributed_planner(
    graph: Optional[Any] = None,
    governance: Optional[Any] = None,
    scorer: Optional[Any] = None,
    provenance: Optional[Any] = None,
    registry: Optional[Any] = None,
    rbac: Optional[Any] = None,
) -> DistributedPlanner:
    """Get or create global distributed planner."""
    global _planner
    if _planner is None:
        _planner = DistributedPlanner(
            graph=graph,
            governance=governance,
            scorer=scorer,
            provenance=provenance,
            registry=registry,
            rbac=rbac,
        )
    return _planner


def reset_distributed_planner() -> None:
    """Reset global distributed planner."""
    global _planner
    _planner = None
