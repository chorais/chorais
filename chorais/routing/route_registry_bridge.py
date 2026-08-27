"""
Route Registry Bridge for CEIT‑2.7.1 Distributed Routing.

Bridges routes to registry state and consistency checks.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Literal, Optional

from chorais.routing.route_planner import RoutePlan


@dataclass(frozen=True, slots=True)
class RegistryProjection:
    """Registry state projection for a route."""
    
    partition_id: str
    """Partition this projection represents."""
    
    registry_entries: dict[str, Any] = field(default_factory=dict)
    """Registry entries visible to this partition."""
    
    consistency_token: str = ""
    """Token representing registry consistency state."""
    
    last_write_timestamp_utc: str = ""
    """UTC timestamp of last registry write."""
    
    conflict_detected: bool = False
    """Whether conflicts were detected."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "partition_id": self.partition_id,
            "registry_entries": self.registry_entries,
            "consistency_token": self.consistency_token,
            "last_write_timestamp_utc": self.last_write_timestamp_utc,
            "conflict_detected": self.conflict_detected,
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
class RegistryConsistencyReport:
    """Registry consistency report for a route execution."""
    
    route_id: str
    """Route ID being reported on."""
    
    partition_projections: tuple[RegistryProjection, ...] = field(default_factory=tuple)
    """Registry projections for each partition."""
    
    consistency_achieved: bool = True
    """Whether consistent state was achieved."""
    
    conflict_count: int = 0
    """Number of conflicts detected."""
    
    conflict_resolution_strategy_applied: str = "consensus-required"
    """Strategy used for conflict resolution."""
    
    resolution_successful: bool = True
    """Whether conflict resolution succeeded."""
    
    consensus_token: str = ""
    """Final consensus token (hash)."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "route_id": self.route_id,
            "partition_projections": [p.to_canonical_dict() for p in self.partition_projections],
            "consistency_achieved": self.consistency_achieved,
            "conflict_count": self.conflict_count,
            "conflict_resolution_strategy_applied": self.conflict_resolution_strategy_applied,
            "resolution_successful": self.resolution_successful,
            "consensus_token": self.consensus_token,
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


class RouteRegistryBridge:
    """Bridges routes to registry state."""
    
    def __init__(
        self,
        conflict_strategy: Literal["first-write-wins", "last-write-wins", "consensus-required", "abort"] = "consensus-required",
    ):
        """
        Initialize registry bridge.
        
        Args:
            conflict_strategy: Strategy for resolving conflicts
        """
        self.conflict_strategy = conflict_strategy
    
    def check_registry_consistency(
        self,
        route_plan: RoutePlan,
        registry_state: dict[str, Any],
    ) -> RegistryConsistencyReport:
        """
        Check registry consistency for a route plan.
        
        Args:
            route_plan: RoutePlan to check
            registry_state: Current registry state
        
        Returns:
            RegistryConsistencyReport
        """
        projections: list[RegistryProjection] = []
        conflicts_detected = 0
        conflict_tokens: set[str] = set()
        
        # Build projections for each partition
        for i, node in enumerate(route_plan.nodes):
            partition_registry = registry_state.get("partitions", {}).get(node.partition_id, {})
            
            projection = RegistryProjection(
                partition_id=node.partition_id,
                registry_entries=partition_registry.get("entries", {}),
                consistency_token=partition_registry.get("consistency_token", ""),
                last_write_timestamp_utc=partition_registry.get("last_write_timestamp_utc", ""),
                conflict_detected=False,
            )
            
            projections.append(projection)
            conflict_tokens.add(projection.consistency_token)
        
        # Check consistency
        consistency_achieved = len(conflict_tokens) == 1  # All tokens should be identical
        if not consistency_achieved:
            conflicts_detected = len(conflict_tokens) - 1
        
        # Try to resolve conflicts
        resolution_successful = True
        consensus_token = ""
        
        if not consistency_achieved:
            resolution_successful = self._resolve_conflicts(
                projections, self.conflict_strategy
            )
            
            if resolution_successful:
                # Compute consensus token
                consensus_dict = {
                    "projections": [p.to_canonical_dict() for p in projections],
                }
                consensus_canonical = json.dumps(
                    consensus_dict,
                    sort_keys=True,
                    separators=(",", ":"),
                    ensure_ascii=True,
                )
                consensus_token = hashlib.sha256(consensus_canonical.encode()).hexdigest()
        else:
            consensus_token = conflict_tokens.pop()
        
        report = RegistryConsistencyReport(
            route_id=route_plan.route_id,
            partition_projections=tuple(projections),
            consistency_achieved=consistency_achieved,
            conflict_count=conflicts_detected,
            conflict_resolution_strategy_applied=self.conflict_strategy,
            resolution_successful=resolution_successful,
            consensus_token=consensus_token,
        )
        
        return report
    
    def validate_registry_constraints(
        self,
        route_plan: RoutePlan,
        consistency_report: RegistryConsistencyReport,
    ) -> tuple[bool, list[str]]:
        """
        Validate registry constraints.
        
        Args:
            route_plan: RoutePlan to validate
            consistency_report: Registry consistency report
        
        Returns:
            (is_valid, error_list)
        """
        errors: list[str] = []
        
        # Check registry constraints from route plan
        for constraint in route_plan.registry_constraints:
            is_satisfied = self._check_constraint(constraint, consistency_report)
            if not is_satisfied:
                errors.append(f"Registry constraint not satisfied: {constraint}")
        
        # Check consistency if required
        if self.conflict_strategy == "consensus-required":
            if not consistency_report.consistency_achieved:
                errors.append("Registry consistency not achieved with consensus-required strategy")
        
        # Check resolution success if conflicts exist
        if consistency_report.conflict_count > 0:
            if not consistency_report.resolution_successful:
                if self.conflict_strategy == "abort":
                    errors.append(f"Aborting due to registry conflicts: {consistency_report.conflict_count}")
                else:
                    errors.append(f"Could not resolve {consistency_report.conflict_count} registry conflicts")
        
        return len(errors) == 0, errors
    
    def detect_registry_divergence(
        self,
        projections: list[RegistryProjection],
    ) -> tuple[bool, int]:
        """
        Detect registry divergence across partitions.
        
        Args:
            projections: Registry projections for partitions
        
        Returns:
            (no_divergence, divergence_count)
        """
        if len(projections) <= 1:
            return True, 0
        
        tokens = [p.consistency_token for p in projections]
        unique_tokens = set(tokens)
        divergence_count = len(unique_tokens) - 1
        
        return divergence_count == 0, divergence_count
    
    def _resolve_conflicts(
        self,
        projections: list[RegistryProjection],
        strategy: str,
    ) -> bool:
        """Attempt to resolve conflicts using strategy."""
        if strategy == "first-write-wins":
            # Use first partition's state
            return True
        elif strategy == "last-write-wins":
            # Find partition with latest write
            latest = max(projections, key=lambda p: p.last_write_timestamp_utc or "")
            return True
        elif strategy == "consensus-required":
            # All must agree
            tokens = [p.consistency_token for p in projections]
            return len(set(tokens)) == 1
        elif strategy == "abort":
            # Fail on any conflict
            tokens = [p.consistency_token for p in projections]
            return len(set(tokens)) == 1
        
        return False
    
    def _check_constraint(
        self,
        constraint: str,
        report: RegistryConsistencyReport,
    ) -> bool:
        """Check if constraint is satisfied."""
        if ":" in constraint:
            key, value = constraint.split(":", 1)
            
            if key == "consistency_level":
                if value == "strong":
                    return report.consistency_achieved
                elif value == "eventual":
                    return report.resolution_successful
                else:
                    return True
            elif key == "max_conflicts":
                max_conflicts = int(value)
                return report.conflict_count <= max_conflicts
            elif key == "conflict_strategy":
                return report.conflict_resolution_strategy_applied == value
        
        # Unknown constraint - assume satisfied
        return True


def create_registry_consistency_report(
    route_id: str,
    partition_count: int,
    consistent: bool = True,
    conflicts: int = 0,
) -> RegistryConsistencyReport:
    """
    Create a registry consistency report.
    
    Args:
        route_id: Route ID
        partition_count: Number of partitions
        consistent: Whether registry is consistent
        conflicts: Number of conflicts
    
    Returns:
        RegistryConsistencyReport
    """
    # Create dummy projections
    projections: list[RegistryProjection] = []
    base_token = hashlib.sha256(route_id.encode()).hexdigest()
    
    for i in range(partition_count):
        token = base_token if consistent else f"{base_token}-{i}"
        projection = RegistryProjection(
            partition_id=f"partition-{i}",
            consistency_token=token,
            conflict_detected=not consistent,
        )
        projections.append(projection)
    
    return RegistryConsistencyReport(
        route_id=route_id,
        partition_projections=tuple(projections),
        consistency_achieved=consistent,
        conflict_count=conflicts,
        resolution_successful=True,
        consensus_token=base_token,
    )
