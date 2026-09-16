"""Request and response contracts (Pydantic models) for distributed endpoints.

Defines:
- ExecutionRequest/Response for remote execution
- RegistryRequest/Response for registry operations
- GovernanceRequest/Response for governance evaluation
- ProvenanceRequest/Response for provenance tracking
- RoutingRequest/Response for routing operations
- SafetyRequest/Response for safety evaluation
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from datetime import datetime
from pydantic import BaseModel, Field


# ============================================================================
# Base Request/Response Models
# ============================================================================


class DistributedBaseRequest(BaseModel):
    """Base request model for all distributed endpoints."""

    request_id: str = Field(default_factory=lambda: str(__import__('uuid').uuid4()), description="Unique request ID")
    caller_id: str = Field(description="Caller identity")
    caller_roles: List[str] = Field(default_factory=list, description="Caller roles")
    timestamp_utc: str = Field(default_factory=lambda: datetime.utcnow().isoformat(), description="Request timestamp")

    class Config:
        frozen = True


class DistributedBaseResponse(BaseModel):
    """Base response model for all distributed endpoints."""

    request_id: str = Field(description="Original request ID")
    status: str = Field(description="Response status")
    errors: List[Dict[str, Any]] = Field(default_factory=list, description="Errors encountered")
    execution_time_ms: int = Field(default=0, description="Execution time in milliseconds")
    provenance_id: Optional[str] = Field(None, description="Provenance chain ID")


# ============================================================================
# Execution Request/Response
# ============================================================================


class ExecutionRequest(DistributedBaseRequest):
    """Request model for remote execution.

    Attributes:
        operation_type: Type of operation (execution, registry, etc.)
        execution_plan: Execution plan details (dict)
        schema_version: Schema version for validation
        retry_count: Number of retries
        allow_degraded_mode: Allow degraded execution
        fallback_plan: Optional fallback plan
    """

    operation_type: str = Field(default="execution", description="Operation type")
    execution_plan: Dict[str, Any] = Field(default_factory=dict, description="Execution plan")
    schema_version: str = Field(default="1.0.0", description="Schema version")
    retry_count: int = Field(default=0, description="Retry count")
    allow_degraded_mode: bool = Field(default=False, description="Allow degraded mode")
    fallback_plan: Optional[Dict[str, Any]] = Field(None, description="Fallback plan")


class ExecutionResponse(DistributedBaseResponse):
    """Response model for remote execution.

    Attributes:
        results: Execution results (dict)
        routing_plan_id: Routing plan ID used
        partial_results: Partial results (if status=partial)
        governance_decisions: Governance decisions
    """

    results: Dict[str, Any] = Field(default_factory=dict, description="Execution results")
    routing_plan_id: Optional[str] = Field(None, description="Routing plan ID")
    partial_results: Optional[Dict[str, Any]] = Field(None, description="Partial results")
    governance_decisions: Dict[str, Any] = Field(default_factory=dict, description="Governance decisions")


# ============================================================================
# Registry Request/Response
# ============================================================================


class RegistryRequest(DistributedBaseRequest):
    """Request model for registry operations.

    Attributes:
        operation: Type of registry operation (query_nodes, query_entries, mutate)
        filter_params: Filter parameters for query
        mutation_payload: Mutation payload (for mutate operations)
    """

    operation: str = Field(description="Registry operation type")
    filter_params: Dict[str, Any] = Field(default_factory=dict, description="Filter parameters")
    mutation_payload: Optional[Dict[str, Any]] = Field(None, description="Mutation payload")


class RegistryResponse(DistributedBaseResponse):
    """Response model for registry operations.

    Attributes:
        nodes: Registry node entries
        entries: Registry entries
        mutation_result: Mutation result (for mutate operations)
        schema_versions: Schema versions of returned entries
    """

    nodes: List[Dict[str, Any]] = Field(default_factory=list, description="Registry nodes")
    entries: List[Dict[str, Any]] = Field(default_factory=list, description="Registry entries")
    mutation_result: Optional[Dict[str, Any]] = Field(None, description="Mutation result")
    schema_versions: Dict[str, str] = Field(default_factory=dict, description="Schema versions")


# ============================================================================
# Governance Request/Response
# ============================================================================


class GovernanceRequest(DistributedBaseRequest):
    """Request model for governance operations.

    Attributes:
        proposed_operation: Proposed operation details
        context: Governance evaluation context
        policies_to_check: Specific policies to check (optional)
    """

    proposed_operation: Dict[str, Any] = Field(description="Proposed operation")
    context: Dict[str, Any] = Field(default_factory=dict, description="Governance context")
    policies_to_check: List[str] = Field(default_factory=list, description="Policies to check")


class GovernanceResponse(DistributedBaseResponse):
    """Response model for governance operations.

    Attributes:
        approved: Whether operation is approved
        decisions: Individual policy decisions
        reasons: Reasons for decisions
        required_approvals: Required approvals (if any)
    """

    approved: bool = Field(description="Operation approved")
    decisions: Dict[str, str] = Field(default_factory=dict, description="Policy decisions")
    reasons: List[str] = Field(default_factory=list, description="Decision reasons")
    required_approvals: List[str] = Field(default_factory=list, description="Required approvals")


# ============================================================================
# Provenance Request/Response
# ============================================================================


class ProvenanceRequest(DistributedBaseRequest):
    """Request model for provenance operations.

    Attributes:
        operation: Type of provenance operation (get_events, get_chain, replay)
        provenance_id: Provenance chain ID (for get_chain, replay)
        schema_type: Filter by schema type (for get_events)
        include_signatures: Include cryptographic signatures
    """

    operation: str = Field(description="Provenance operation type")
    provenance_id: Optional[str] = Field(None, description="Provenance chain ID")
    schema_type: Optional[str] = Field(None, description="Schema type filter")
    include_signatures: bool = Field(default=False, description="Include signatures")


class ProvenanceResponse(DistributedBaseResponse):
    """Response model for provenance operations.

    Attributes:
        events: Provenance events
        chain_id: Provenance chain ID
        replayable_envelope: Replayable envelope (for replay operation)
        integrity_verified: Whether integrity was verified
    """

    events: List[Dict[str, Any]] = Field(default_factory=list, description="Provenance events")
    chain_id: Optional[str] = Field(None, description="Provenance chain ID")
    replayable_envelope: Optional[Dict[str, Any]] = Field(None, description="Replayable envelope")
    integrity_verified: bool = Field(default=False, description="Integrity verified")


# ============================================================================
# Routing Request/Response
# ============================================================================


class RoutingRequest(DistributedBaseRequest):
    """Request model for routing operations.

    Attributes:
        operation: Type of routing operation (get_nodes, get_plan)
        source_partition: Source partition (for get_plan)
        target_partition: Target partition (for get_plan)
        query_params: Query parameters
    """

    operation: str = Field(description="Routing operation type")
    source_partition: Optional[str] = Field(None, description="Source partition")
    target_partition: Optional[str] = Field(None, description="Target partition")
    query_params: Dict[str, Any] = Field(default_factory=dict, description="Query parameters")


class RoutingResponse(DistributedBaseResponse):
    """Response model for routing operations.

    Attributes:
        nodes: Available routing nodes
        plan: Routing plan (for get_plan operation)
        schema_metadata: Schema metadata for nodes/plan
    """

    nodes: List[Dict[str, Any]] = Field(default_factory=list, description="Routing nodes")
    plan: Optional[Dict[str, Any]] = Field(None, description="Routing plan")
    schema_metadata: Dict[str, Any] = Field(default_factory=dict, description="Schema metadata")


# ============================================================================
# Safety Request/Response
# ============================================================================


class SafetyRequest(DistributedBaseRequest):
    """Request model for safety operations.

    Attributes:
        operation: Type of safety operation (evaluate_posture, evaluate_trust, evaluate_combined)
        target_node: Target node ID
        operation_context: Operation context for safety evaluation
        threshold_scores: Minimum required scores
    """

    operation: str = Field(description="Safety operation type")
    target_node: Optional[str] = Field(None, description="Target node ID")
    operation_context: Dict[str, Any] = Field(default_factory=dict, description="Operation context")
    threshold_scores: Dict[str, float] = Field(default_factory=dict, description="Threshold scores")


class SafetyResponse(DistributedBaseResponse):
    """Response model for safety operations.

    Attributes:
        posture: Safety posture evaluation
        trust: Trust-rank evaluation
        combined_decision: Combined safety decision
        safe_to_execute: Whether it's safe to execute
        risk_factors: Identified risk factors
    """

    posture: Optional[Dict[str, Any]] = Field(None, description="Posture evaluation")
    trust: Optional[Dict[str, Any]] = Field(None, description="Trust evaluation")
    combined_decision: Dict[str, Any] = Field(default_factory=dict, description="Combined decision")
    safe_to_execute: bool = Field(default=True, description="Safe to execute")
    risk_factors: List[str] = Field(default_factory=list, description="Risk factors")
    error_count: int = Field(default=0, description="Number of errors encountered")
