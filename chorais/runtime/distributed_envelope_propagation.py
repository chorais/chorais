"""CEIT-2.7.0 Distributed envelope propagation semantics.

This module defines how envelopes propagate through a distributed system,
including parent/child relationships, deterministic merge strategies,
and canonical hashing across multiple nodes.

Part of the CEIT-2.7.0 Distributed Substrate implementation.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping, Sequence

import hashlib
import json


def _canonical_timestamp() -> str:
    """Return canonical UTC timestamp."""
    return datetime.now(timezone.utc).isoformat()


def _digest(value: Any) -> str:
    """Compute canonical digest of value."""
    canonical = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


class EnvelopeMergeStrategy(str, Enum):
    """Strategy for merging envelopes from multiple partitions."""
    CANONICAL = "canonical"  # Use deterministic ordering (highest partition_id)
    UNION = "union"  # Merge all outputs
    INTERSECTION = "intersection"  # Common outputs only


class EnvelopeReconciliationStrategy(str, Enum):
    """Strategy for reconciling envelope differences."""
    DETERMINISTIC = "deterministic"  # Deterministic ordering-based reconciliation
    VOTING = "voting"  # Majority voting
    CONSENSUS = "consensus"  # All nodes must agree


@dataclass(frozen=True, slots=True)
class EnvelopePropagationPolicy:
    """Policy defining how envelopes propagate through distributed system."""
    
    cascade_parent_to_children: bool = True
    """If true, parent envelope metadata cascades to child envelopes."""
    
    merge_strategy: EnvelopeMergeStrategy = EnvelopeMergeStrategy.CANONICAL
    """Strategy for merging envelopes from multiple partitions."""
    
    reconciliation_strategy: EnvelopeReconciliationStrategy = EnvelopeReconciliationStrategy.DETERMINISTIC
    """Strategy for reconciling envelope differences."""
    
    max_propagation_depth: int = 10
    """Maximum depth of envelope propagation chain."""
    
    require_deterministic_ordering: bool = True
    """If true, fail if deterministic ordering cannot be established."""


@dataclass(frozen=True, slots=True)
class DistributedEnvelopeMetadata:
    """Metadata for envelopes in distributed execution."""
    
    node_id: str
    """Unique identifier of the node this envelope came from."""
    
    partition_id: int
    """Partition number within the node."""
    
    parent_envelope_id: str | None = None
    """ID of parent envelope (None for root)."""
    
    child_envelope_ids: frozenset[str] = field(default_factory=frozenset)
    """IDs of child envelopes."""
    
    distributed_at: str = field(default_factory=_canonical_timestamp)
    """UTC timestamp when envelope was distributed."""
    
    propagation_depth: int = 0
    """Depth in propagation chain."""
    
    merge_evidence: dict[str, Any] = field(default_factory=dict)
    """Evidence of merging if this envelope is merged."""


def propagate_envelope(
    envelope: Mapping[str, Any],
    from_node: str,
    to_nodes: Sequence[str],
    policy: EnvelopePropagationPolicy,
) -> dict[str, Mapping[str, Any]]:
    """
    Propagate envelope from one node to many others.
    
    Args:
        envelope: Source envelope to propagate
        from_node: ID of originating node
        to_nodes: Sequence of destination node IDs
        policy: Propagation policy
    
    Returns:
        Dict mapping destination node ID to propagated envelope
    """
    propagated = {}
    for to_node in sorted(to_nodes):
        propagated_envelope = dict(envelope)
        
        # Add propagation metadata
        propagation_meta = {
            "from_node": from_node,
            "to_node": to_node,
            "propagation_timestamp": _canonical_timestamp(),
            "cascade_parent": policy.cascade_parent_to_children,
        }
        
        # Cascade parent metadata if requested
        if policy.cascade_parent_to_children:
            if "distributed_metadata" in envelope:
                propagation_meta["parent_metadata"] = envelope["distributed_metadata"]
        
        propagated_envelope["propagation_info"] = propagation_meta
        propagated[to_node] = propagated_envelope
    
    return propagated


def collect_propagated_envelopes(
    envelopes_by_node: dict[str, Mapping[str, Any]],
) -> dict[str, Any]:
    """
    Collect envelopes from all nodes in deterministic order.
    
    Args:
        envelopes_by_node: Dict mapping node ID to envelope
    
    Returns:
        Merged collection of envelopes sorted canonically
    """
    # Sort nodes deterministically
    sorted_nodes = sorted(envelopes_by_node.keys())
    
    collection = {
        "node_count": len(envelopes_by_node),
        "collected_at": _canonical_timestamp(),
        "envelopes": [
            {
                "node_id": node_id,
                "envelope_hash": _digest(envelopes_by_node[node_id]),
                "envelope": envelopes_by_node[node_id],
            }
            for node_id in sorted_nodes
        ],
    }
    
    return collection


def merge_distributed_envelopes(
    envelopes: Sequence[Mapping[str, Any]],
    *,
    merge_strategy: EnvelopeMergeStrategy = EnvelopeMergeStrategy.CANONICAL,
    reconciled_state_hash: str | None = None,
) -> Mapping[str, Any]:
    """
    Merge envelopes from multiple partitions deterministically.
    
    Args:
        envelopes: Sequence of envelopes to merge
        merge_strategy: Strategy for merging
        reconciled_state_hash: Hash of reconciled state (optional)
    
    Returns:
        Merged envelope with merge evidence
    """
    if not envelopes:
        return {}
    
    if merge_strategy == EnvelopeMergeStrategy.CANONICAL:
        # Sort by partition_id (descending), then by timestamp
        sorted_envelopes = sorted(
            envelopes,
            key=lambda e: (
                -(int(e.get("distributed_metadata", {}).get("partition_id", 0))),
                e.get("distributed_metadata", {}).get("distributed_at", ""),
            ),
        )
        
        merged = dict(sorted_envelopes[0])
        merged["merge_evidence"] = {
            "source_count": len(envelopes),
            "merge_strategy": "canonical",
            "selected_partition_id": sorted_envelopes[0]
                .get("distributed_metadata", {})
                .get("partition_id"),
            "all_partition_ids": [
                e.get("distributed_metadata", {}).get("partition_id")
                for e in envelopes
            ],
        }
        
        if reconciled_state_hash:
            merged["reconciled_state_hash"] = reconciled_state_hash
        
        return merged
    
    elif merge_strategy == EnvelopeMergeStrategy.UNION:
        # Collect all outputs
        merged_outputs = {}
        for env in envelopes:
            merged_outputs.update(env.get("outputs", {}))
        
        merged = dict(envelopes[0]) if envelopes else {}
        merged = dict(merged)
        merged["outputs"] = merged_outputs
        merged["merge_evidence"] = {
            "source_count": len(envelopes),
            "merge_strategy": "union",
        }
        return merged
    
    elif merge_strategy == EnvelopeMergeStrategy.INTERSECTION:
        # Find common outputs
        if not envelopes:
            return {}
        
        first_outputs = set(envelopes[0].get("outputs", {}).keys())
        common_keys = first_outputs
        
        for env in envelopes[1:]:
            common_keys &= set(env.get("outputs", {}).keys())
        
        merged_outputs = {
            key: envelopes[0].get("outputs", {})[key]
            for key in common_keys
        }
        
        merged = dict(envelopes[0])
        merged["outputs"] = merged_outputs
        merged["merge_evidence"] = {
            "source_count": len(envelopes),
            "merge_strategy": "intersection",
            "common_output_keys": len(common_keys),
        }
        return merged
    
    return dict(envelopes[0]) if envelopes else {}


def distributed_envelope_hash(
    envelopes: Sequence[Mapping[str, Any]],
) -> str:
    """
    Compute deterministic hash across distributed envelopes.
    
    Uses canonical ordering to ensure same hash regardless of arrival order.
    
    Args:
        envelopes: Sequence of envelopes to hash
    
    Returns:
        Canonical digest string
    """
    # Sort envelopes canonically
    canonical_envelopes = sorted(
        envelopes,
        key=lambda e: (
            str(e.get("distributed_metadata", {}).get("node_id", "")),
            int(e.get("distributed_metadata", {}).get("partition_id", 0)),
        ),
    )
    
    # Create canonical representation
    combined = {
        "envelope_count": len(canonical_envelopes),
        "envelopes": [
            {
                "node_id": e.get("distributed_metadata", {}).get("node_id"),
                "partition_id": e.get("distributed_metadata", {}).get("partition_id"),
                "envelope_hash": _digest(e),
            }
            for e in canonical_envelopes
        ],
    }
    
    return _digest(combined)


def validate_envelope_propagation(
    envelope: Mapping[str, Any],
    policy: EnvelopePropagationPolicy,
) -> dict[str, Any]:
    """
    Validate that an envelope meets propagation policy requirements.
    
    Args:
        envelope: Envelope to validate
        policy: Propagation policy
    
    Returns:
        Validation result with 'valid' and 'violations' keys
    """
    violations = []
    
    # Check propagation depth
    metadata = envelope.get("distributed_metadata", {})
    depth = metadata.get("propagation_depth", 0)
    
    if depth > policy.max_propagation_depth:
        violations.append(
            f"Propagation depth {depth} exceeds max {policy.max_propagation_depth}"
        )
    
    # Check deterministic ordering if required
    if policy.require_deterministic_ordering:
        if "node_id" not in metadata:
            violations.append("Missing node_id in distributed_metadata")
        if "partition_id" not in metadata:
            violations.append("Missing partition_id in distributed_metadata")
    
    return {
        "valid": len(violations) == 0,
        "violations": violations,
        "depth": depth,
        "policy": policy.merge_strategy.value,
    }
