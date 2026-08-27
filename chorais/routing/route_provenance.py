"""
Route Provenance for CEIT‑2.7.1 Distributed Routing.

Seals provenance chains into envelopes.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Optional

from chorais.routing.route_planner import RoutePlan


@dataclass(frozen=True, slots=True)
class ProvenanceLineage:
    """A provenance lineage entry."""
    
    lineage_id: str
    """Unique lineage identifier."""
    
    operation_type: str
    """Operation that produced this lineage."""
    
    input_hash: str
    """SHA256 hash of inputs."""
    
    output_hash: str
    """SHA256 hash of outputs."""
    
    timestamp_utc: str
    """UTC timestamp of operation."""
    
    partition_id: str
    """Partition this lineage applies to."""
    
    metadata: dict[str, Any] = field(default_factory=dict)
    """Additional lineage metadata."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "lineage_id": self.lineage_id,
            "operation_type": self.operation_type,
            "input_hash": self.input_hash,
            "output_hash": self.output_hash,
            "timestamp_utc": self.timestamp_utc,
            "partition_id": self.partition_id,
            "metadata": self.metadata,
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
class ProvenanceBundle:
    """Immutable provenance bundle for a route execution."""
    
    route_id: str
    """Route this bundle provenance-seals."""
    
    lineages: tuple[ProvenanceLineage, ...] = field(default_factory=tuple)
    """Ordered provenance lineages (immutable)."""
    
    bundle_hash: str = ""
    """SHA256 hash of canonical bundle."""
    
    integrity_violations: int = 0
    """Count of integrity violations detected."""
    
    all_lineages_consistent: bool = True
    """Whether all lineages are consistent across partitions."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "route_id": self.route_id,
            "lineages": [l.to_canonical_dict() for l in self.lineages],
            "integrity_violations": self.integrity_violations,
            "all_lineages_consistent": self.all_lineages_consistent,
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
        """Verify bundle integrity against expected hash."""
        return self.canonical_hash() == expected_hash


class RouteProvenanceSealer:
    """Seals provenance into envelopes."""
    
    def __init__(self, provenance_strictness: str = "strict"):
        """
        Initialize provenance sealer.
        
        Args:
            provenance_strictness: Level of provenance checking (strict/moderate/relaxed)
        """
        self.provenance_strictness = provenance_strictness
    
    def seal_provenance(
        self,
        route_plan: RoutePlan,
        execution_traces: list[dict[str, Any]],
    ) -> ProvenanceBundle:
        """
        Seal provenance into a bundle.
        
        Args:
            route_plan: RoutePlan being sealed
            execution_traces: Execution traces from partitions
        
        Returns:
            ProvenanceBundle
        """
        lineages: list[ProvenanceLineage] = []
        integrity_violations = 0
        
        # Extract lineages from execution traces
        for i, trace in enumerate(execution_traces):
            partition_id = route_plan.nodes[i].partition_id if i < len(route_plan.nodes) else f"partition-{i}"
            
            # Extract operations from trace
            operations = trace.get("operations", [])
            for op in operations:
                lineage = ProvenanceLineage(
                    lineage_id=op.get("operation_id", f"op-{i}-{len(lineages)}"),
                    operation_type=op.get("type", "unknown"),
                    input_hash=op.get("input_hash", ""),
                    output_hash=op.get("output_hash", ""),
                    timestamp_utc=op.get("timestamp_utc", ""),
                    partition_id=partition_id,
                    metadata=op.get("metadata", {}),
                )
                lineages.append(lineage)
        
        # Check lineage consistency
        if len(lineages) > 0:
            # Group lineages by operation type
            lineage_groups: dict[str, list[ProvenanceLineage]] = {}
            for lineage in lineages:
                key = lineage.operation_type
                if key not in lineage_groups:
                    lineage_groups[key] = []
                lineage_groups[key].append(lineage)
            
            # Check consistency within groups
            for op_type, op_lineages in lineage_groups.items():
                if len(op_lineages) > 1:
                    first_hash = op_lineages[0].output_hash
                    for lineage in op_lineages[1:]:
                        if lineage.output_hash != first_hash:
                            integrity_violations += 1
        
        lineages_tuple = tuple(lineages)
        all_consistent = integrity_violations == 0
        
        bundle = ProvenanceBundle(
            route_id=route_plan.route_id,
            lineages=lineages_tuple,
            integrity_violations=integrity_violations,
            all_lineages_consistent=all_consistent,
        )
        
        # Set the bundle hash
        bundle_dict = {
            "route_id": route_plan.route_id,
            "lineages": [l.to_canonical_dict() for l in lineages_tuple],
            "integrity_violations": integrity_violations,
            "all_lineages_consistent": all_consistent,
        }
        canonical = json.dumps(bundle_dict, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        bundle_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        
        # Set hash on frozen object
        object.__setattr__(bundle, "bundle_hash", bundle_hash)
        
        return bundle
    
    def validate_provenance(
        self,
        bundle: ProvenanceBundle,
        route_provenance_constraints: list[str],
    ) -> tuple[bool, list[str]]:
        """
        Validate provenance bundle against constraints.
        
        Args:
            bundle: ProvenanceBundle to validate
            route_provenance_constraints: Constraints to check
        
        Returns:
            (is_valid, error_list)
        """
        errors: list[str] = []
        
        if self.provenance_strictness == "strict":
            if bundle.integrity_violations > 0 and "allow_lineage_divergence" not in route_provenance_constraints:
                errors.append(f"Provenance integrity violations: {bundle.integrity_violations}")
            
            if not bundle.all_lineages_consistent:
                errors.append("Provenance lineages not consistent across partitions")
        
        # Check constraints
        for constraint in route_provenance_constraints:
            if constraint == "require_all_lineages_identical" and not bundle.all_lineages_consistent:
                errors.append("Constraint violated: require_all_lineages_identical")
            elif constraint == "allow_integrity_violations" and bundle.integrity_violations > 0:
                # This is allowed, no error
                pass
        
        return len(errors) == 0, errors
    
    def detect_provenance_drift(
        self,
        bundles: list[ProvenanceBundle],
    ) -> tuple[bool, int]:
        """
        Detect provenance drift across bundles.
        
        Args:
            bundles: List of provenance bundles
        
        Returns:
            (no_drift, drift_count)
        """
        if len(bundles) <= 1:
            return True, 0
        
        first_hash = bundles[0].canonical_hash()
        drift_count = 0
        
        for bundle in bundles[1:]:
            if bundle.canonical_hash() != first_hash:
                drift_count += 1
        
        return drift_count == 0, drift_count


def create_provenance_bundle(
    route_id: str,
    lineages: list[ProvenanceLineage],
) -> ProvenanceBundle:
    """
    Create a provenance bundle from lineages.
    
    Args:
        route_id: Route ID
        lineages: List of lineages
    
    Returns:
        ProvenanceBundle
    """
    lineages_tuple = tuple(lineages)
    
    # Check consistency
    integrity_violations = 0
    if len(lineages) > 1:
        # Group by operation type
        groups: dict[str, list[ProvenanceLineage]] = {}
        for lineage in lineages:
            key = lineage.operation_type
            if key not in groups:
                groups[key] = []
            groups[key].append(lineage)
        
        for op_lineages in groups.values():
            if len(op_lineages) > 1:
                first_hash = op_lineages[0].output_hash
                for lineage in op_lineages[1:]:
                    if lineage.output_hash != first_hash:
                        integrity_violations += 1
    
    all_consistent = integrity_violations == 0
    
    bundle = ProvenanceBundle(
        route_id=route_id,
        lineages=lineages_tuple,
        integrity_violations=integrity_violations,
        all_lineages_consistent=all_consistent,
    )
    
    # Set bundle hash
    bundle_dict = {
        "route_id": route_id,
        "lineages": [l.to_canonical_dict() for l in lineages_tuple],
        "integrity_violations": integrity_violations,
        "all_lineages_consistent": all_consistent,
    }
    canonical = json.dumps(bundle_dict, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    bundle_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    
    object.__setattr__(bundle, "bundle_hash", bundle_hash)
    
    return bundle
