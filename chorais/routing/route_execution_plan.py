"""
Route Execution Plan for CEIT‑2.7.1 Distributed Routing.

Builds execution plans from selected routes.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Literal, Optional
from datetime import datetime

from chorais.routing.route_planner import RoutePlan


@dataclass(frozen=True, slots=True)
class ExecutionPhase:
    """A single execution phase."""
    
    phase_name: Literal[
        "DISPATCH",
        "PERSONA",
        "SCENA",
        "CLUSTER",
        "ASSEMBLY",
        "REGISTRY",
        "GOVERNANCE",
        "PROVENANCE",
    ] = "DISPATCH"
    """Phase name."""
    
    phase_index: int = 0
    """Canonical phase index."""
    
    partition_id: str = ""
    """Partition this phase executes on."""
    
    payload: dict[str, Any] = field(default_factory=dict)
    """Phase-specific payload."""
    
    timeout_seconds: float = 30.0
    """Phase timeout."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "phase_name": self.phase_name,
            "phase_index": self.phase_index,
            "partition_id": self.partition_id,
            "payload": self.payload,
            "timeout_seconds": self.timeout_seconds,
        }
    
    def canonical_hash(self) -> str:
        """Compute SHA256 hash."""
        canonical = json.dumps(
            self.to_canonical_dict(),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=True,
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class RouteExecutionPlan:
    """Deterministic execution plan for a route.

    Renamed from ``ExecutionPlan`` (RET-1 L2/R3) after the retired
    ``scena.compiled.ExecutionPlan`` family was removed — the routing
    plan now owns the unambiguous name.
    """
    
    plan_id: str
    """Unique execution plan identifier."""
    
    route_id: str
    """Source route ID."""
    
    phases: tuple[ExecutionPhase, ...] = field(default_factory=tuple)
    """Ordered execution phases (immutable)."""
    
    partition_count: int = 1
    """Total partition count."""
    
    execution_mode: Literal["sequential", "parallel", "hybrid"] = "sequential"
    """How partitions execute."""
    
    determinism_gates_enabled: bool = True
    """Enable determinism gates."""
    
    replay_equivalence_enabled: bool = True
    """Enable replay equivalence checking."""
    
    governance_sealing_enabled: bool = True
    """Enable governance sealing."""
    
    provenance_sealing_enabled: bool = True
    """Enable provenance sealing."""
    
    envelope_sealing_enabled: bool = True
    """Enable envelope sealing."""
    
    created_at_utc: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    """UTC timestamp of plan creation."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "plan_id": self.plan_id,
            "route_id": self.route_id,
            "phases": [p.to_canonical_dict() for p in self.phases],
            "partition_count": self.partition_count,
            "execution_mode": self.execution_mode,
            "determinism_gates_enabled": self.determinism_gates_enabled,
            "replay_equivalence_enabled": self.replay_equivalence_enabled,
            "governance_sealing_enabled": self.governance_sealing_enabled,
            "provenance_sealing_enabled": self.provenance_sealing_enabled,
            "envelope_sealing_enabled": self.envelope_sealing_enabled,
        }
    
    def canonical_hash(self) -> str:
        """Compute SHA256 hash."""
        canonical = json.dumps(
            self.to_canonical_dict(),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=True,
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    
    def validate(self) -> tuple[bool, list[str]]:
        """Validate execution plan."""
        errors: list[str] = []
        
        if not self.plan_id:
            errors.append("plan_id cannot be empty")
        
        if not self.route_id:
            errors.append("route_id cannot be empty")
        
        if self.partition_count <= 0:
            errors.append(f"partition_count must be > 0, got {self.partition_count}")
        
        if len(self.phases) == 0:
            errors.append("phases cannot be empty")
        
        # Verify phase indices are sequential
        for i, phase in enumerate(self.phases):
            if phase.phase_index != i:
                errors.append(f"Phase at position {i} has index {phase.phase_index}, expected {i}")
        
        return len(errors) == 0, errors


class RouteExecutionPlanBuilder:
    """Builds deterministic execution plans."""
    
    def __init__(self):
        """Initialize builder."""
        self.plan_id: str = ""
        self.route_id: str = ""
        self.phases: list[ExecutionPhase] = []
        self.partition_count: int = 1
        self.execution_mode: str = "sequential"
        self.determinism_gates_enabled: bool = True
        self.replay_equivalence_enabled: bool = True
        self.governance_sealing_enabled: bool = True
        self.provenance_sealing_enabled: bool = True
        self.envelope_sealing_enabled: bool = True
    
    def with_plan_id(self, plan_id: str) -> RouteExecutionPlanBuilder:
        """Set plan ID."""
        self.plan_id = plan_id
        return self
    
    def with_route_id(self, route_id: str) -> RouteExecutionPlanBuilder:
        """Set route ID."""
        self.route_id = route_id
        return self
    
    def with_partition_count(self, partition_count: int) -> RouteExecutionPlanBuilder:
        """Set partition count."""
        self.partition_count = partition_count
        return self
    
    def with_execution_mode(self, execution_mode: str) -> RouteExecutionPlanBuilder:
        """Set execution mode."""
        self.execution_mode = execution_mode
        return self
    
    def enable_determinism_gates(self, enabled: bool = True) -> RouteExecutionPlanBuilder:
        """Enable/disable determinism gates."""
        self.determinism_gates_enabled = enabled
        return self
    
    def enable_replay_equivalence(self, enabled: bool = True) -> RouteExecutionPlanBuilder:
        """Enable/disable replay equivalence."""
        self.replay_equivalence_enabled = enabled
        return self
    
    def enable_governance_sealing(self, enabled: bool = True) -> RouteExecutionPlanBuilder:
        """Enable/disable governance sealing."""
        self.governance_sealing_enabled = enabled
        return self
    
    def enable_provenance_sealing(self, enabled: bool = True) -> RouteExecutionPlanBuilder:
        """Enable/disable provenance sealing."""
        self.provenance_sealing_enabled = enabled
        return self
    
    def enable_envelope_sealing(self, enabled: bool = True) -> RouteExecutionPlanBuilder:
        """Enable/disable envelope sealing."""
        self.envelope_sealing_enabled = enabled
        return self
    
    def add_phase(
        self,
        phase_name: str,
        partition_id: str = "",
        payload: Optional[dict[str, Any]] = None,
        timeout_seconds: float = 30.0,
    ) -> RouteExecutionPlanBuilder:
        """Add a phase to the execution plan."""
        phase_index = len(self.phases)
        phase = ExecutionPhase(
            phase_name=phase_name,  # type: ignore
            phase_index=phase_index,
            partition_id=partition_id,
            payload=payload or {},
            timeout_seconds=timeout_seconds,
        )
        self.phases.append(phase)
        return self
    
    def build(self) -> RouteExecutionPlan:
        """Build the execution plan."""
        phases_tuple = tuple(self.phases)
        
        return RouteExecutionPlan(
            plan_id=self.plan_id,
            route_id=self.route_id,
            phases=phases_tuple,
            partition_count=self.partition_count,
            execution_mode=self.execution_mode,  # type: ignore
            determinism_gates_enabled=self.determinism_gates_enabled,
            replay_equivalence_enabled=self.replay_equivalence_enabled,
            governance_sealing_enabled=self.governance_sealing_enabled,
            provenance_sealing_enabled=self.provenance_sealing_enabled,
            envelope_sealing_enabled=self.envelope_sealing_enabled,
        )


def build_execution_plan(
    route_plan: RoutePlan,
    execution_mode: str = "sequential",
    enable_determinism_gates: bool = True,
    enable_replay_equivalence: bool = True,
    enable_governance_sealing: bool = True,
    enable_provenance_sealing: bool = True,
    enable_envelope_sealing: bool = True,
) -> RouteExecutionPlan:
    """
    Build an execution plan from a route plan.
    
    Standard 8-phase execution:
    1. DISPATCH - Initial dispatch
    2. PERSONA - Persona execution
    3. SCENA - Scena execution
    4. CLUSTER - Cluster execution
    5. ASSEMBLY - Assembly/union of results
    6. REGISTRY - Registry update
    7. GOVERNANCE - Governance decision
    8. PROVENANCE - Provenance sealing
    
    Args:
        route_plan: RoutePlan to convert
        execution_mode: How partitions execute
        enable_determinism_gates: Enable determinism gates
        enable_replay_equivalence: Enable replay checking
        enable_governance_sealing: Enable governance sealing
        enable_provenance_sealing: Enable provenance sealing
        enable_envelope_sealing: Enable envelope sealing
    
    Returns:
        RouteExecutionPlan
    """
    builder = RouteExecutionPlanBuilder()
    
    # Generate plan ID from route
    plan_id = f"plan-{route_plan.route_id}"
    builder.with_plan_id(plan_id)
    builder.with_route_id(route_plan.route_id)
    builder.with_partition_count(route_plan.partition_count)
    builder.with_execution_mode(execution_mode)
    
    # Set feature flags
    builder.enable_determinism_gates(enable_determinism_gates)
    builder.enable_replay_equivalence(enable_replay_equivalence)
    builder.enable_governance_sealing(enable_governance_sealing)
    builder.enable_provenance_sealing(enable_provenance_sealing)
    builder.enable_envelope_sealing(enable_envelope_sealing)
    
    # Add standard phases
    phase_index = 0
    
    # Phase 0: DISPATCH
    builder.add_phase(
        "DISPATCH",
        partition_id="coordinator",
        payload={
            "route_id": route_plan.route_id,
            "partition_count": route_plan.partition_count,
        },
    )
    phase_index += 1
    
    # Phases 1-3: PERSONA, SCENA, CLUSTER for each partition
    for node in route_plan.nodes:
        # PERSONA
        builder.add_phase(
            "PERSONA",
            partition_id=node.partition_id,
            payload={
                "persona_ir": route_plan.persona_ir,
                "capabilities": sorted(node.capabilities),
            },
        )
        
        # SCENA
        builder.add_phase(
            "SCENA",
            partition_id=node.partition_id,
            payload={
                "scena_ir": route_plan.scena_ir,
                "cluster_id": node.cluster_id,
            },
        )
        
        # CLUSTER
        builder.add_phase(
            "CLUSTER",
            partition_id=node.partition_id,
            payload={
                "topology": route_plan.cluster_topology,
                "node_index": node.node_index,
            },
        )
    
    # Phase: ASSEMBLY (coordinator only)
    builder.add_phase(
        "ASSEMBLY",
        partition_id="coordinator",
        payload={
            "partition_count": route_plan.partition_count,
        },
    )
    
    # Phase: REGISTRY (coordinator only)
    builder.add_phase(
        "REGISTRY",
        partition_id="coordinator",
        payload={
            "registry_constraints": list(route_plan.registry_constraints),
        },
    )
    
    # Phase: GOVERNANCE (coordinator only)
    builder.add_phase(
        "GOVERNANCE",
        partition_id="coordinator",
        payload={
            "governance_constraints": list(route_plan.governance_constraints),
        },
    )
    
    # Phase: PROVENANCE (coordinator only)
    builder.add_phase(
        "PROVENANCE",
        partition_id="coordinator",
        payload={
            "provenance_constraints": list(route_plan.provenance_constraints),
        },
    )
    
    return builder.build()
