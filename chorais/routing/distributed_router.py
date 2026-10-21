"""
Distributed Router for CEIT‑2.7.1 Distributed Routing.

Master orchestrator for route planning, scoring, selection, and execution planning.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Literal, Optional
from datetime import datetime

from chorais.routing.route_planner import RoutePlan, build_route_plan
from chorais.routing.route_scorer import RouteScorer, RouteScoreReport, score_route_plan
from chorais.routing.route_governance import RouteGovernanceValidator, GovernanceChain, create_governance_chain, GovernanceDecision
from chorais.routing.route_provenance import RouteProvenanceSealer, ProvenanceBundle, create_provenance_bundle, ProvenanceLineage
from chorais.routing.route_registry_bridge import RouteRegistryBridge, RegistryConsistencyReport, create_registry_consistency_report
from chorais.routing.route_execution_plan import RouteExecutionPlan, build_execution_plan


@dataclass(frozen=True, slots=True)
class RoutingDecision:
    """Final routing decision."""
    
    route_id: str
    """Selected route ID."""
    
    execution_plan: RouteExecutionPlan = field(default_factory=lambda: RouteExecutionPlan(plan_id="", route_id=""))
    """Execution plan for this route."""
    
    route_score: float = 0.90
    """Combined score (0.0-1.0)."""
    
    governance_approval: bool = True
    """Whether governance approved this route."""
    
    registry_consistent: bool = True
    """Whether registry is consistent."""
    
    provenance_sealed: bool = True
    """Whether provenance is sealed."""
    
    envelope_hash: str = ""
    """SHA256 hash of sealed envelope."""
    
    routing_timestamp_utc: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    """UTC timestamp of routing decision."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "route_id": self.route_id,
            "execution_plan": self.execution_plan.to_canonical_dict(),
            "route_score": self.route_score,
            "governance_approval": self.governance_approval,
            "registry_consistent": self.registry_consistent,
            "provenance_sealed": self.provenance_sealed,
            "envelope_hash": self.envelope_hash,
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


class DistributedRouter:
    """Master distributed router orchestrator."""
    
    def __init__(
        self,
        governance_posture: Literal["strict", "permissive", "audit-only"] = "strict",
        registry_conflict_strategy: Literal["first-write-wins", "last-write-wins", "consensus-required", "abort"] = "consensus-required",
        provenance_strictness: Literal["strict", "moderate", "relaxed"] = "strict",
        determinism_confidence_threshold: float = 0.95,
    ):
        """
        Initialize distributed router.
        
        Args:
            governance_posture: Governance enforcement posture
            registry_conflict_strategy: Registry conflict resolution strategy
            provenance_strictness: Provenance checking strictness
            determinism_confidence_threshold: Min confidence for determinism gates
        """
        self.governance_posture = governance_posture
        self.registry_conflict_strategy = registry_conflict_strategy
        self.provenance_strictness = provenance_strictness
        self.determinism_confidence_threshold = determinism_confidence_threshold
        
        # Component validators/sealers
        self.governance_validator = RouteGovernanceValidator(governance_posture)
        self.registry_bridge = RouteRegistryBridge(registry_conflict_strategy)
        self.provenance_sealer = RouteProvenanceSealer(provenance_strictness)
        self.route_scorer = RouteScorer()
    
    def route_execution(
        self,
        scena_ir: dict[str, Any],
        persona_ir: dict[str, Any],
        cluster_state: dict[str, Any],
        registry_state: dict[str, Any],
        partition_count: int = 1,
    ) -> RoutingDecision:
        """
        Execute full routing pipeline: plan → score → select → approve → seal.
        
        Args:
            scena_ir: Scena IR specification
            persona_ir: Persona IR specification
            cluster_state: Cluster state
            registry_state: Registry state
            partition_count: Number of partitions
        
        Returns:
            RoutingDecision
        """
        # Step 1: Build route plan
        route_plan = build_route_plan(
            scena_ir=scena_ir,
            persona_ir=persona_ir,
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=partition_count,
        )
        
        # Step 2: Validate route plan
        is_valid, errors = route_plan.validate()
        route_is_valid = is_valid or self.governance_posture != "strict"
        
        # Step 3: Score route plan
        route_score_report = self._score_route(route_plan, registry_state)
        
        # Check determinism threshold
        score_is_valid = (
            route_score_report.combined_score >= self.determinism_confidence_threshold
            or self.governance_posture != "strict"
        )
        
        # Step 4: Validate governance
        governance_chains = self._build_governance_chains(route_plan)
        governance_valid, gov_errors = self.governance_validator.validate_route_governance(
            route_plan, governance_chains
        )
        
        governance_is_valid = (
            governance_valid or self.governance_posture != "strict"
        )
        
        # Step 5: Check registry consistency
        registry_report = self.registry_bridge.check_registry_consistency(
            route_plan, registry_state
        )
        
        registry_valid, reg_errors = self.registry_bridge.validate_registry_constraints(
            route_plan, registry_report
        )
        
        # Step 6: Seal provenance
        execution_traces = registry_state.get("execution_traces", [])
        provenance_bundle = self.provenance_sealer.seal_provenance(
            route_plan, execution_traces
        )
        
        provenance_valid, prov_errors = self.provenance_sealer.validate_provenance(
            provenance_bundle, list(route_plan.provenance_constraints)
        )
        
        # Step 7: Build execution plan
        execution_plan = build_execution_plan(
            route_plan=route_plan,
            execution_mode="sequential",
            enable_determinism_gates=True,
            enable_replay_equivalence=True,
            enable_governance_sealing=governance_valid,
            enable_provenance_sealing=provenance_valid,
            enable_envelope_sealing=True,
        )
        
        # Create routing decision
        # Determine final approval status
        final_approval = route_is_valid and score_is_valid and governance_is_valid and governance_valid
        
        # Build envelope data for all cases (even rejections)
        envelope_data = {
            "route_id": route_plan.route_id,
            "execution_plan": execution_plan.to_canonical_dict(),
            "governance_chain": governance_chains[0].to_canonical_dict() if governance_chains else {},
            "provenance_bundle": provenance_bundle.to_canonical_dict(),
            "registry_report": registry_report.to_canonical_dict(),
            "routing_decision": {
                "governance_approval": final_approval,
                "registry_consistent": registry_report.consistency_achieved,
                "provenance_sealed": provenance_valid,
            }
        }
        envelope_canonical = json.dumps(
            envelope_data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=True,
        )
        envelope_hash = hashlib.sha256(envelope_canonical.encode()).hexdigest()
        
        return RoutingDecision(
            route_id=route_plan.route_id,
            execution_plan=execution_plan,
            route_score=route_score_report.combined_score,
            governance_approval=final_approval,
            registry_consistent=registry_report.consistency_achieved,
            provenance_sealed=provenance_valid,
            envelope_hash=envelope_hash,
        )
    
    def _score_route(
        self,
        route_plan: RoutePlan,
        registry_state: dict[str, Any],
    ) -> RouteScoreReport:
        """Score a route plan."""
        # Extract governance/registry/provenance state for scoring
        determinism_gates_passed = registry_state.get("determinism_gates_passed", 0)
        governance_consistent = registry_state.get("governance_consistent", True)
        provenance_consistent = registry_state.get("provenance_consistent", True)
        registry_consistent = registry_state.get("registry_consistent", True)
        
        return score_route_plan(
            route_plan,
            determinism_gates_passed=determinism_gates_passed,
            partition_count=route_plan.partition_count,
            governance_decisions_consistent=governance_consistent,
            provenance_lineages_consistent=provenance_consistent,
            registry_consistent=registry_consistent,
        )
    
    def _build_governance_chains(
        self,
        route_plan: RoutePlan,
    ) -> list[GovernanceChain]:
        """Build governance chains for a route plan."""
        chains: list[GovernanceChain] = []
        
        # Create one chain per partition
        for node in route_plan.nodes:
            decisions: list[GovernanceDecision] = []
            
            # Create governance decisions
            for constraint in route_plan.governance_constraints:
                decision = GovernanceDecision(
                    decision_id=f"gov-{node.partition_id}-{len(decisions)}",
                    decision_type="route_plan",
                    posture=self.governance_posture,  # type: ignore
                    approved=True,
                    partition_id=node.partition_id,
                    timestamp_utc=datetime.utcnow().isoformat() + "Z",
                )
                decisions.append(decision)
            
            chain = create_governance_chain(
                route_id=route_plan.route_id,
                decisions=decisions,
            )
            chains.append(chain)
        
        return chains
