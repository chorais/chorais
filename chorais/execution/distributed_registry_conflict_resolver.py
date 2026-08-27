"""CEIT-2.7.0 Distributed registry conflict resolution.

Implements conflict resolution strategies for handling inconsistencies
in distributed registry entries.

Part of the CEIT-2.7.0 Distributed Substrate implementation.
"""

from __future__ import annotations

from enum import Enum
from typing import Any, Mapping, Sequence

import hashlib
import json


def _digest(value: Any) -> str:
    """Compute canonical digest of value."""
    canonical = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


class ConflictResolutionStrategy(str, Enum):
    """Strategy for resolving registry conflicts."""
    
    LAST_WRITE_WINS = "last_write_wins"
    """Use entry with highest timestamp."""
    
    HIGHEST_VERSION = "highest_version"
    """Use entry with highest version number."""
    
    MAJORITY_VOTE = "majority_vote"
    """Use entry chosen by majority of nodes."""
    
    CONSENSUS = "consensus"
    """Require consensus; fail if not achievable."""
    
    CANONICAL_ORDERING = "canonical_ordering"
    """Use deterministic ordering (node_id, partition_id)."""


class ConflictResolutionResult(str, Enum):
    """Outcome of conflict resolution."""
    
    RESOLVED = "resolved"
    """Conflict successfully resolved."""
    
    UNRESOLVABLE = "unresolvable"
    """Conflict cannot be resolved (no strategy worked)."""
    
    REQUIRES_QUORUM = "requires_quorum"
    """Conflict requires quorum decision."""


def resolve_registry_conflict(
    entries: dict[str, Any],
    *,
    strategy: ConflictResolutionStrategy = ConflictResolutionStrategy.CANONICAL_ORDERING,
) -> tuple[Any, ConflictResolutionResult]:
    """
    Resolve conflict between registry entries.
    
    Args:
        entries: Dict mapping node_id to entry
        strategy: Conflict resolution strategy
    
    Returns:
        Tuple of (resolved_entry, resolution_result)
    """
    if not entries:
        return {}, ConflictResolutionResult.UNRESOLVABLE
    
    if len(entries) == 1:
        return next(iter(entries.values())), ConflictResolutionResult.RESOLVED
    
    if strategy == ConflictResolutionStrategy.LAST_WRITE_WINS:
        return _resolve_last_write_wins(entries)
    
    elif strategy == ConflictResolutionStrategy.HIGHEST_VERSION:
        return _resolve_highest_version(entries)
    
    elif strategy == ConflictResolutionStrategy.MAJORITY_VOTE:
        return _resolve_majority_vote(entries)
    
    elif strategy == ConflictResolutionStrategy.CONSENSUS:
        return _resolve_consensus(entries)
    
    elif strategy == ConflictResolutionStrategy.CANONICAL_ORDERING:
        return _resolve_canonical_ordering(entries)
    
    return {}, ConflictResolutionResult.UNRESOLVABLE


def _resolve_last_write_wins(
    entries: dict[str, Any],
) -> tuple[Any, ConflictResolutionResult]:
    """Resolve by selecting entry with highest timestamp."""
    if not entries:
        return {}, ConflictResolutionResult.UNRESOLVABLE
    
    # Sort by timestamp descending
    sorted_entries = sorted(
        entries.items(),
        key=lambda item: (
            item[1].get("timestamp", ""),
            item[0],  # node_id as tiebreaker
        ),
        reverse=True,
    )
    
    resolved = sorted_entries[0][1]
    return resolved, ConflictResolutionResult.RESOLVED


def _resolve_highest_version(
    entries: dict[str, Any],
) -> tuple[Any, ConflictResolutionResult]:
    """Resolve by selecting entry with highest version."""
    if not entries:
        return {}, ConflictResolutionResult.UNRESOLVABLE
    
    # Sort by version descending
    sorted_entries = sorted(
        entries.items(),
        key=lambda item: (
            int(item[1].get("version", 0)),
            item[0],  # node_id as tiebreaker
        ),
        reverse=True,
    )
    
    resolved = sorted_entries[0][1]
    return resolved, ConflictResolutionResult.RESOLVED


def _resolve_majority_vote(
    entries: dict[str, Any],
) -> tuple[Any, ConflictResolutionResult]:
    """Resolve by selecting entry with majority support."""
    if not entries:
        return {}, ConflictResolutionResult.UNRESOLVABLE
    
    # Group entries by hash
    hash_groups: dict[str, list[tuple[str, Any]]] = {}
    for node_id, entry in entries.items():
        entry_hash = _digest(entry)
        if entry_hash not in hash_groups:
            hash_groups[entry_hash] = []
        hash_groups[entry_hash].append((node_id, entry))
    
    # Find group with most entries
    largest_group = max(
        hash_groups.values(),
        key=len,
        default=[],
    )
    
    if not largest_group:
        return {}, ConflictResolutionResult.UNRESOLVABLE
    
    # Check if it's a true majority (>50%)
    majority_threshold = len(entries) / 2.0
    if len(largest_group) > majority_threshold:
        # Return canonical entry from group
        return largest_group[0][1], ConflictResolutionResult.RESOLVED
    else:
        # No clear majority
        return {}, ConflictResolutionResult.REQUIRES_QUORUM


def _resolve_consensus(
    entries: dict[str, Any],
) -> tuple[Any, ConflictResolutionResult]:
    """Resolve by requiring all entries to be identical."""
    if not entries:
        return {}, ConflictResolutionResult.UNRESOLVABLE
    
    # Check if all entries are identical
    first_entry = next(iter(entries.values()))
    first_hash = _digest(first_entry)
    
    all_identical = all(
        _digest(entry) == first_hash
        for entry in entries.values()
    )
    
    if all_identical:
        return first_entry, ConflictResolutionResult.RESOLVED
    else:
        return {}, ConflictResolutionResult.UNRESOLVABLE


def _resolve_canonical_ordering(
    entries: dict[str, Any],
) -> tuple[Any, ConflictResolutionResult]:
    """Resolve by selecting entry via deterministic ordering."""
    if not entries:
        return {}, ConflictResolutionResult.UNRESOLVABLE
    
    # Sort by node_id, then by partition_id
    sorted_entries = sorted(
        entries.items(),
        key=lambda item: (
            item[0],  # node_id
            int(item[1].get("partition_id", 0)),  # partition_id
        ),
    )
    
    # Take last one (highest node_id/partition_id)
    resolved = sorted_entries[-1][1]
    return resolved, ConflictResolutionResult.RESOLVED


def apply_conflict_resolution(
    conflicting_entries: dict[str, Any],
    *,
    strategy: ConflictResolutionStrategy = ConflictResolutionStrategy.CANONICAL_ORDERING,
) -> dict[str, Any]:
    """
    Apply conflict resolution to get single resolved entry.
    
    Args:
        conflicting_entries: Dict mapping node_id to conflicting entry
        strategy: Resolution strategy to use
    
    Returns:
        Resolved entry with conflict metadata
    """
    resolved, result = resolve_registry_conflict(
        conflicting_entries,
        strategy=strategy,
    )
    
    # Add conflict metadata
    resolved_with_metadata = dict(resolved) if isinstance(resolved, dict) else {"value": resolved}
    resolved_with_metadata["_conflict_resolution"] = {
        "strategy": strategy.value,
        "result": result.value,
        "conflicting_node_count": len(conflicting_entries),
        "conflicting_nodes": sorted(conflicting_entries.keys()),
    }
    
    return resolved_with_metadata


def detect_resolvable_conflicts(
    entries_by_node: dict[str, Mapping[str, Any]],
) -> dict[str, list[str]]:
    """
    Detect which entries have resolvable conflicts.
    
    Args:
        entries_by_node: Dict mapping node_id to full registry state
    
    Returns:
        Dict mapping entry_key to list of conflicting node_ids
    """
    conflicts = {}
    
    # Get all keys across all nodes
    all_keys = set()
    for state in entries_by_node.values():
        all_keys.update(state.keys())
    
    # Check each key
    for key in all_keys:
        if key.startswith("_"):
            continue  # Skip metadata keys
        
        values_by_node = {}
        for node_id, state in entries_by_node.items():
            if key in state:
                values_by_node[node_id] = state[key]
        
        # Check if values differ
        if len(values_by_node) > 1:
            unique_hashes = set(_digest(v) for v in values_by_node.values())
            if len(unique_hashes) > 1:
                conflicts[key] = sorted(values_by_node.keys())
    
    return conflicts
