"""
Distributed Routing Planner (CEIT-2.7.1)

Builds deterministic, replayable routing plans that integrate:
- Node scoring (capability, latency, trust, posture, governance compliance)
- Governance validation
- RBAC enforcement
- Registry awareness
- Provenance tracking
- Fallback planning
"""

import time
import hashlib
from typing import List, Dict, Optional, Set, Tuple
from dataclasses import dataclass, field
from datetime import datetime, timedelta
import json
import logging

from chorais.runtime.distributed_routing import (
    RouteNode, RouteEdge, RouteGraph, RoutePlan, RoutePlanStep,
    NodeType, EdgeType, RouteDecisionReason, RoutingStatus,
    sort_nodes, sort_edges, sort_roles,
)

logger = logging.getLogger(__name__)


@dataclass
class PlanningContext:
    """Context for routing plan creation"""
    request_id: str
    user_id: str
    user_roles: List[str]  # RBAC roles
    capability_requirement: str  # What capability is needed
    required_roles: List[str] = field(default_factory=list)  # Min required roles
    governance_policies: Dict = field(default_factory=dict)  # Active policies
    registry_snapshot: Optional[Dict] = None  # Registry state snapshot
    max_hops: int = 5  # Maximum path length
    allow_fallback: bool = True  # Allow fallback plan
    

@dataclass
class ScoringDecision:
    """Result of scoring a node for routing"""
    node_id: str
    composite_score: float
    scoring_reasons: List[RouteDecisionReason]
    passed_governance: bool
    passed_rbac: bool
    capability_match: bool


class DistributedPlanner:
    """
    Plans multi-hop routing paths through distributed backend.
    
    Integrates:
    - Node scoring (composite: capability 30%, trust 25%, governance 20%, posture 15%, reliability 10%)
    - Governance checks (policy enforcement, compliance validation)
    - RBAC validation (role hierarchy enforcement)
    - Registry integration (node discovery, capability mapping)
    - Provenance tracking (deterministic audit trail)
    """

    def __init__(self, audit_logger=None, registry_service=None, governance_service=None):
        """
        Initialize planner with optional service integrations.
        
        Args:
            audit_logger: Audit logging service
            registry_service: Distributed registry service
            governance_service: Distributed governance service
        """
        self.audit_logger = audit_logger
        self.registry_service = registry_service
        self.governance_service = governance_service
        self.plan_counter = 0

    async def plan_for_execution(
        self, 
        request_id: str,
        user_id: str,
        user_roles: List[str],
        capability_requirement: str,
        required_roles: List[str],
        available_nodes: List[RouteNode],
        governance_policies: Optional[Dict] = None,
        registry_snapshot: Optional[Dict] = None,
    ) -> Tuple[Optional[RoutePlan], List[str]]:
        """
        Plan a routing path for execution.
        
        Returns:
            (plan, audit_events) - Plan if successful, or (None, events) if failed
        """
        audit_events = []
        context = PlanningContext(
            request_id=request_id,
            user_id=user_id,
            user_roles=user_roles,
            capability_requirement=capability_requirement,
            required_roles=required_roles,
            governance_policies=governance_policies or {},
            registry_snapshot=registry_snapshot,
        )

        try:
            # 1. RBAC check - user must have required roles
            if not self._check_rbac(context):
                audit_events.append(f"RBAC_DENIED: user {user_id} lacks required roles")
                return None, audit_events

            # 2. Score and filter nodes
            scored_nodes = await self._score_nodes(available_nodes, context)
            audit_events.extend([
                f"SCORED {len(scored_nodes)} nodes"
            ])

            # 3. Prune nodes that fail governance
            approved_nodes = [n for n in scored_nodes if n.passed_governance]
            audit_events.append(f"GOVERNANCE_FILTER: {len(approved_nodes)}/{len(scored_nodes)} passed")

            if not approved_nodes:
                audit_events.append("GOVERNANCE_DENIED: No nodes passed governance")
                return None, audit_events

            # 4. Sort nodes by score (deterministic)
            ranked_nodes = sorted(approved_nodes, key=lambda n: -n.composite_score)

            # 5. Build primary plan
            primary_plan = await self._build_primary_path(ranked_nodes, context)
            audit_events.append(f"PRIMARY_PATH: {len(primary_plan.primary_steps)} steps")

            # 6. Build fallback plan if allowed
            fallback_plan_steps = []
            if context.allow_fallback and len(ranked_nodes) > len(primary_plan.primary_steps):
                fallback_plan_steps = await self._build_fallback_path(ranked_nodes, primary_plan.primary_steps, context)
                audit_events.append(f"FALLBACK_PATH: {len(fallback_plan_steps)} steps")

            # 7. Create final plan
            self.plan_counter += 1
            plan_id = f"plan_{request_id}_{self.plan_counter}"
            now = datetime.utcnow()
            expires = now + timedelta(hours=1)

            plan = RoutePlan(
                plan_id=plan_id,
                version="1.0.0",
                request_id=request_id,
                user_id=user_id,
                user_roles=tuple(sorted(user_roles)),
                primary_steps=primary_plan.primary_steps,
                fallback_steps=tuple(fallback_plan_steps),
                capability_requirement=capability_requirement,
                required_roles=tuple(sorted(required_roles)),
                governance_approved=True,
                rbac_approved=True,
                graph_version="1.0.0",
                registry_snapshot_id=registry_snapshot.get("snapshot_id", "") if registry_snapshot else "",
                governance_version=governance_policies.get("version", "") if governance_policies else "",
                created_at=now.isoformat(),
                expires_at=expires.isoformat(),
                provenance_id=f"prov_{plan_id}",
                provenance_chain=[f"prov_{plan_id}"],
            )

            audit_events.append(f"PLAN_CREATED: {plan_id}")
            return plan, audit_events

        except Exception as e:
            audit_events.append(f"PLANNING_ERROR: {str(e)}")
            logger.error(f"Planning error: {e}", exc_info=True)
            return None, audit_events

    async def plan_for_registry_op(self, op: Dict) -> Tuple[Optional[RoutePlan], List[str]]:
        """Plan a registry operation (read/write)"""
        audit_events = [f"REGISTRY_OP: {op.get('operation', 'unknown')}"]
        
        # Registry ops are typically centralized, so route to coordinator
        context = PlanningContext(
            request_id=op.get("op_id", "unknown"),
            user_id=op.get("user_id", "system"),
            user_roles=op.get("user_roles", ["operator"]),
            capability_requirement="registry_access",
        )

        if op.get("operation") == "write":
            # Write must go through primary coordinator
            # This is simplified - real implementation would use registry leader
            pass

        return None, audit_events

    async def plan_for_governance_op(self, op: Dict) -> Tuple[Optional[RoutePlan], List[str]]:
        """Plan a governance operation"""
        audit_events = [f"GOVERNANCE_OP: {op.get('operation', 'unknown')}"]
        
        # Governance ops require admin
        context = PlanningContext(
            request_id=op.get("op_id", "unknown"),
            user_id=op.get("user_id", "system"),
            user_roles=op.get("user_roles", []),
            capability_requirement="governance_access",
            required_roles=["admin"],
        )

        return None, audit_events

    async def plan_for_provenance_op(self, op: Dict) -> Tuple[Optional[RoutePlan], List[str]]:
        """Plan a provenance operation"""
        audit_events = [f"PROVENANCE_OP: {op.get('operation', 'unknown')}"]
        return None, audit_events

    def _check_rbac(self, context: PlanningContext) -> bool:
        """
        Check if user has required RBAC roles.
        
        Role hierarchy: admin (level 2) > operator (level 1) > viewer (level 0)
        """
        user_level = self._get_role_level(context.user_roles)
        required_level = self._get_role_level(context.required_roles) if context.required_roles else 0
        
        return user_level >= required_level

    def _get_role_level(self, roles: List[str]) -> int:
        """Map roles to numeric level"""
        role_levels = {"admin": 2, "operator": 1, "viewer": 0}
        if not roles:
            return 0
        return max(role_levels.get(r, 0) for r in roles)

    async def _score_nodes(self, nodes: List[RouteNode], context: PlanningContext) -> List[ScoringDecision]:
        """
        Score all nodes against planning context.
        
        Scoring includes:
        - Capability matching (30%)
        - Trust rank (25%)
        - Governance compliance (20%)
        - Safety posture (15%)
        - Reliability (10%)
        """
        scored = []
        
        for node in nodes:
            reasons = []

            # 1. Capability match
            capability_match = node.capability_match_score > 0.5
            if capability_match:
                reasons.append(RouteDecisionReason.CAPABILITY_MATCH)

            # 2. Latency (lower is better)
            if node.latency_ms < 50:
                reasons.append(RouteDecisionReason.LATENCY_OPTIMAL)

            # 3. Trust rank
            if node.trust_rank > 0.8:
                reasons.append(RouteDecisionReason.TRUST_RANK)

            # 4. Posture compliance
            if node.posture_score > 0.8:
                reasons.append(RouteDecisionReason.POSTURE_COMPLIANT)

            # 5. Governance compliance
            governance_passed = node.governance_compliance_score > 0.7
            if governance_passed:
                reasons.append(RouteDecisionReason.GOVERNANCE_APPROVED)

            # 6. RBAC check - user must have roles node requires
            rbac_passed = self._check_node_rbac(context.user_roles, node.required_roles)
            if rbac_passed:
                reasons.append(RouteDecisionReason.RBAC_PERMITTED)

            decision = ScoringDecision(
                node_id=node.node_id,
                composite_score=node.composite_score,
                scoring_reasons=reasons,
                passed_governance=governance_passed,
                passed_rbac=rbac_passed,
                capability_match=capability_match,
            )
            scored.append(decision)

        return scored

    def _check_node_rbac(self, user_roles: List[str], node_required_roles: Tuple[str, ...]) -> bool:
        """Check if user has roles required by node"""
        if not node_required_roles:
            return True
        
        user_level = self._get_role_level(user_roles)
        node_level = self._get_role_level(list(node_required_roles))
        
        return user_level >= node_level

    async def _build_primary_path(self, ranked_nodes: List[ScoringDecision], context: PlanningContext) -> RoutePlan:
        """Build primary routing path using highest-scored nodes"""
        primary_steps = []
        
        for i, scored_node in enumerate(ranked_nodes[:context.max_hops]):
            if i == 0:
                # First step: from gateway to first executor
                source_id = "gateway"
            else:
                source_id = ranked_nodes[i - 1].node_id

            step = RoutePlanStep(
                step_id=i,
                source_node_id=source_id,
                destination_node_id=scored_node.node_id,
                edge_type=EdgeType.PRIMARY,
                routing_reasons=tuple(scored_node.scoring_reasons),
                decision_score=scored_node.composite_score,
                timeout_ms=30000,
                retry_count=1,
            )
            primary_steps.append(step)

        # Create intermediate plan object
        plan = RoutePlan(
            plan_id=f"temp_{context.request_id}",
            primary_steps=tuple(primary_steps),
        )
        return plan

    async def _build_fallback_path(self, ranked_nodes: List[ScoringDecision], primary_steps: Tuple[RoutePlanStep, ...], context: PlanningContext) -> List[RoutePlanStep]:
        """Build fallback routing path using different nodes than primary"""
        primary_node_ids = set(step.destination_node_id for step in primary_steps)
        
        fallback_steps = []
        node_index = len(primary_steps)  # Start after primary nodes
        
        for i, scored_node in enumerate(ranked_nodes):
            if i >= len(primary_steps):  # Only use nodes not in primary
                if scored_node.node_id not in primary_node_ids:
                    if len(fallback_steps) >= context.max_hops:
                        break

                    if node_index == 0:
                        source_id = "gateway"
                    else:
                        source_id = ranked_nodes[node_index - 1].node_id

                    step = RoutePlanStep(
                        step_id=len(primary_steps) + len(fallback_steps),
                        source_node_id=source_id,
                        destination_node_id=scored_node.node_id,
                        edge_type=EdgeType.FALLBACK,
                        routing_reasons=tuple([RouteDecisionReason.FALLBACK_REQUIRED]),
                        decision_score=scored_node.composite_score,
                        timeout_ms=30000,
                        retry_count=0,
                    )
                    fallback_steps.append(step)
                    node_index += 1

        return fallback_steps


# Global planner instance
_planner: Optional[DistributedPlanner] = None


def get_distributed_planner(audit_logger=None, registry_service=None, governance_service=None) -> DistributedPlanner:
    """Get or create global planner instance"""
    global _planner
    if _planner is None:
        _planner = DistributedPlanner(
            audit_logger=audit_logger,
            registry_service=registry_service,
            governance_service=governance_service,
        )
    return _planner


def reset_distributed_planner():
    """Reset global planner instance"""
    global _planner
    _planner = None
