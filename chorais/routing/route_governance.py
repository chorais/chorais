"""
Route Governance for CEIT‑2.7.1 Distributed Routing.

Validates routes against governance constraints and decision chains.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Literal

from chorais.routing.route_planner import RoutePlan


@dataclass(frozen=True, slots=True)
class GovernanceDecision:
    """A single governance decision in a route."""
    
    decision_id: str
    """Unique decision identifier."""
    
    decision_type: Literal["route_plan", "route_execution", "governance_sealing", "provenance_sealing"] = "route_plan"
    """Type of governance decision."""
    
    posture: Literal["strict", "permissive", "audit-only"] = "strict"
    """Governance posture."""
    
    approved: bool = True
    """Whether decision was approved."""
    
    rationale: str = ""
    """Decision rationale."""
    
    partition_id: str = ""
    """Partition this decision applies to."""
    
    timestamp_utc: str = ""
    """UTC timestamp of decision."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "decision_id": self.decision_id,
            "decision_type": self.decision_type,
            "posture": self.posture,
            "approved": self.approved,
            "rationale": self.rationale,
            "partition_id": self.partition_id,
            "timestamp_utc": self.timestamp_utc,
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
class GovernanceChain:
    """Immutable governance decision chain for a route."""
    
    route_id: str
    """Route this chain governs."""
    
    decisions: tuple[GovernanceDecision, ...] = field(default_factory=tuple)
    """Ordered governance decisions (immutable)."""
    
    chain_hash: str = ""
    """SHA256 hash of canonical chain."""
    
    all_approved: bool = True
    """Whether all decisions were approved."""
    
    tamper_detected: bool = False
    """Whether tamper/modification was detected."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "route_id": self.route_id,
            "decisions": [d.to_canonical_dict() for d in self.decisions],
            "all_approved": self.all_approved,
        }
    
    def canonical_hash(self) -> str:
        """Compute SHA256 hash of canonical representation."""
        canonical = json.dumps(
            self.to_canonical_dict(),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=True,
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    
    def validate_integrity(self, expected_hash: str) -> bool:
        """Verify chain integrity against expected hash."""
        return self.canonical_hash() == expected_hash


class RouteGovernanceValidator:
    """Validates routes against governance constraints."""
    
    def __init__(self, governance_posture: Literal["strict", "permissive", "audit-only"] = "strict"):
        """
        Initialize governance validator.
        
        Args:
            governance_posture: Enforcement posture
        """
        self.governance_posture = governance_posture
    
    def validate_route_governance(
        self,
        route_plan: RoutePlan,
        governance_chains: list[GovernanceChain],
    ) -> tuple[bool, list[str]]:
        """
        Validate route against governance constraints.
        
        Args:
            route_plan: RoutePlan to validate
            governance_chains: Governance decision chains for validation
        
        Returns:
            (is_valid, error_list)
        """
        errors: list[str] = []
        
        # Check governance constraints from route plan
        for constraint in route_plan.governance_constraints:
            is_satisfied = self._check_constraint(constraint, route_plan, governance_chains)
            if not is_satisfied and self.governance_posture == "strict":
                errors.append(f"Governance constraint not satisfied: {constraint}")
        
        # Check all governance decisions are approved (for strict posture)
        if self.governance_posture == "strict":
            for chain in governance_chains:
                if not chain.all_approved:
                    errors.append(f"Governance chain {chain.route_id}: not all decisions approved")
                if chain.tamper_detected:
                    errors.append(f"Governance chain {chain.route_id}: tampering detected")
        
        # Check governance chain integrity
        for chain in governance_chains:
            # Verify chain hash matches expectations (determinism check)
            expected_hash = chain.canonical_hash()
            if chain.chain_hash and chain.chain_hash != expected_hash:
                if self.governance_posture == "strict":
                    errors.append(f"Governance chain {chain.route_id}: hash mismatch (tampering detected)")
                else:
                    # Just log for audit-only
                    pass
        
        # Verify partition count matches
        if len(governance_chains) > 0:
            chain_partition_count = len(set(d.partition_id for chain in governance_chains for d in chain.decisions))
            if route_plan.partition_count > 1 and chain_partition_count != route_plan.partition_count:
                if self.governance_posture == "strict":
                    errors.append(f"Governance chain partition count ({chain_partition_count}) doesn't match route ({route_plan.partition_count})")
        
        return len(errors) == 0, errors
    
    def check_governance_drift(
        self,
        governance_chains: list[GovernanceChain],
    ) -> tuple[bool, int]:
        """
        Check for governance drift across chains.
        
        Args:
            governance_chains: List of governance chains
        
        Returns:
            (no_drift, drift_count)
        """
        if len(governance_chains) == 0:
            return True, 0
        
        # Get canonical hash of first chain
        if len(governance_chains) == 1:
            return True, 0
        
        first_hash = governance_chains[0].canonical_hash()
        drift_count = 0
        
        for chain in governance_chains[1:]:
            if chain.canonical_hash() != first_hash:
                drift_count += 1
        
        return drift_count == 0, drift_count
    
    def _check_constraint(
        self,
        constraint: str,
        route_plan: RoutePlan,
        governance_chains: list[GovernanceChain],
    ) -> bool:
        """Check if a governance constraint is satisfied."""
        # Parse constraint (format: "key:value" or "key")
        if ":" in constraint:
            key, value = constraint.split(":", 1)
            
            if key == "require_all_approved":
                return all(chain.all_approved for chain in governance_chains)
            elif key == "no_tampering":
                return not any(chain.tamper_detected for chain in governance_chains)
            elif key == "partition_count":
                expected_count = int(value)
                return route_plan.partition_count == expected_count
            elif key == "governance_posture":
                return self.governance_posture == value
        
        # Unknown constraint - assume satisfied
        return True


def create_governance_chain(
    route_id: str,
    decisions: list[GovernanceDecision],
) -> GovernanceChain:
    """
    Create a governance chain from decisions.
    
    Args:
        route_id: Route ID
        decisions: List of decisions
    
    Returns:
        GovernanceChain
    """
    decisions_tuple = tuple(decisions)
    all_approved = all(d.approved for d in decisions)
    
    chain = GovernanceChain(
        route_id=route_id,
        decisions=decisions_tuple,
        all_approved=all_approved,
    )
    
    # Set the chain hash after creation
    chain_dict = {
        "route_id": route_id,
        "decisions": [d.to_canonical_dict() for d in decisions],
        "all_approved": all_approved,
    }
    canonical = json.dumps(chain_dict, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    chain_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    
    # Return with hash set (using object.__setattr__ on frozen dataclass)
    object.__setattr__(chain, "chain_hash", chain_hash)
    
    return chain
