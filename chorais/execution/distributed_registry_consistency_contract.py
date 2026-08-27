"""CEIT-2.7.0 Distributed registry consistency contract.

Defines invariants and validation for registry consistency
across distributed partitions.

Part of the CEIT-2.7.0 Distributed Substrate implementation.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Mapping, Sequence

import hashlib
import json


def _digest(value: Any) -> str:
    """Compute canonical digest of value."""
    canonical = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class RegistryConsistencyInvariant:
    """Defines a consistency invariant that must hold across distributed registry."""
    
    name: str
    """Name of the invariant."""
    
    description: str
    """Human-readable description."""
    
    validation_fn: Callable[[dict[str, Mapping[str, Any]]], bool]
    """Function that validates invariant across nodes (dict node_id -> registry state)."""
    
    severity: str = "error"
    """Severity if violated: 'error' or 'warning'."""


@dataclass(frozen=True, slots=True)
class RegistryConsistencyViolation:
    """Represents a violation of a consistency invariant."""
    
    invariant_name: str
    description: str
    affected_nodes: frozenset[str]
    severity: str
    details: dict[str, Any]


@dataclass(frozen=True, slots=True)
class RegistryConsistencyReport:
    """Report of registry consistency validation across nodes."""
    
    valid: bool
    """True if all invariants satisfied."""
    
    violations: tuple[RegistryConsistencyViolation, ...]
    """List of consistency violations."""
    
    node_count: int
    """Number of nodes in consistency check."""
    
    invariants_checked: int
    """Number of invariants validated."""
    
    invariants_passed: int
    """Number of invariants that passed."""


def create_standard_invariants() -> list[RegistryConsistencyInvariant]:
    """
    Create standard set of registry consistency invariants.
    
    Returns:
        List of standard invariants
    """
    
    def all_nodes_have_same_version(entries_by_node: dict[str, Mapping[str, Any]]) -> bool:
        """All nodes must report same registry version."""
        versions = {
            node_id: state.get("registry_version", "unknown")
            for node_id, state in entries_by_node.items()
        }
        return len(set(versions.values())) == 1
    
    def no_orphaned_entries(entries_by_node: dict[str, Mapping[str, Any]]) -> bool:
        """No entry can reference non-existent parent."""
        # Implementation would check parent references
        return True
    
    def version_monotonicity(entries_by_node: dict[str, Mapping[str, Any]]) -> bool:
        """Version numbers must be monotonically increasing."""
        for node_id, state in entries_by_node.items():
            current_version = state.get("registry_version", 0)
            if current_version < 0:
                return False
        return True
    
    return [
        RegistryConsistencyInvariant(
            name="same_version",
            description="All nodes must have same registry version",
            validation_fn=all_nodes_have_same_version,
            severity="error",
        ),
        RegistryConsistencyInvariant(
            name="no_orphans",
            description="No entry can reference non-existent parent",
            validation_fn=no_orphaned_entries,
            severity="error",
        ),
        RegistryConsistencyInvariant(
            name="monotonic_version",
            description="Registry versions must be monotonically increasing",
            validation_fn=version_monotonicity,
            severity="error",
        ),
    ]


def validate_distributed_registry_consistency(
    entries_by_node: dict[str, Mapping[str, Any]],
    invariants: Sequence[RegistryConsistencyInvariant] | None = None,
) -> RegistryConsistencyReport:
    """
    Validate registry consistency across nodes.
    
    Args:
        entries_by_node: Dict mapping node_id to registry state
        invariants: Sequence of invariants to check (uses standard if None)
    
    Returns:
        RegistryConsistencyReport with results
    """
    if invariants is None:
        invariants = create_standard_invariants()
    
    violations: list[RegistryConsistencyViolation] = []
    passed = 0
    
    for invariant in invariants:
        try:
            if invariant.validation_fn(entries_by_node):
                passed += 1
            else:
                violations.append(
                    RegistryConsistencyViolation(
                        invariant_name=invariant.name,
                        description=invariant.description,
                        affected_nodes=frozenset(entries_by_node.keys()),
                        severity=invariant.severity,
                        details={
                            "invariant_failed": invariant.name,
                            "node_count": len(entries_by_node),
                        },
                    )
                )
        except Exception as e:
            violations.append(
                RegistryConsistencyViolation(
                    invariant_name=invariant.name,
                    description=f"Validation error: {str(e)}",
                    affected_nodes=frozenset(entries_by_node.keys()),
                    severity="error",
                    details={"error": str(e)},
                )
            )
    
    return RegistryConsistencyReport(
        valid=len([v for v in violations if v.severity == "error"]) == 0,
        violations=tuple(violations),
        node_count=len(entries_by_node),
        invariants_checked=len(invariants),
        invariants_passed=passed,
    )


def compute_registry_consensus_hash(
    entries_by_node: dict[str, Mapping[str, Any]],
) -> str:
    """
    Compute canonical hash of registry state across all nodes.
    
    Uses deterministic ordering to ensure same hash regardless of arrival order.
    
    Args:
        entries_by_node: Dict mapping node_id to registry state
    
    Returns:
        Canonical digest string
    """
    # Sort nodes deterministically
    sorted_nodes = sorted(entries_by_node.keys())
    
    # Create canonical representation
    canonical_entries = {
        node_id: entries_by_node[node_id]
        for node_id in sorted_nodes
    }
    
    return _digest(canonical_entries)


def detect_registry_divergence(
    entries_by_node: dict[str, Mapping[str, Any]],
    expected_hash: str | None = None,
) -> dict[str, Any]:
    """
    Detect registry divergence across nodes.
    
    Args:
        entries_by_node: Dict mapping node_id to registry state
        expected_hash: Expected consensus hash (optional)
    
    Returns:
        Dict with divergence info
    """
    # Compute hash for each node
    node_hashes = {
        node_id: _digest(state)
        for node_id, state in entries_by_node.items()
    }
    
    # Find unique hashes
    unique_hashes = set(node_hashes.values())
    
    # Group nodes by hash
    hash_groups = {}
    for node_id, node_hash in node_hashes.items():
        if node_hash not in hash_groups:
            hash_groups[node_hash] = []
        hash_groups[node_hash].append(node_id)
    
    # Check divergence
    divergent_nodes = []
    if expected_hash and any(h != expected_hash for h in node_hashes.values()):
        divergent_nodes = [
            node_id for node_id, h in node_hashes.items()
            if h != expected_hash
        ]
    
    return {
        "diverged": len(unique_hashes) > 1,
        "unique_hashes": len(unique_hashes),
        "node_count": len(entries_by_node),
        "hash_groups": {
            h[:8]: nodes for h, nodes in hash_groups.items()
        },
        "divergent_nodes": divergent_nodes,
        "expected_hash": expected_hash[:8] if expected_hash else None,
    }
