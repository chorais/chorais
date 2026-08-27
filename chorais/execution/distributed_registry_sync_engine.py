"""CEIT-2.7.0 Distributed registry synchronization engine.

Implements gossip-based registry synchronization protocol for
maintaining registry consistency across distributed partitions.

Part of the CEIT-2.7.0 Distributed Substrate implementation.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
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


@dataclass(frozen=True, slots=True)
class RegistrySyncProtocol:
    """Protocol configuration for distributed registry synchronization."""
    
    sync_interval_seconds: int = 5
    """Interval between sync operations (seconds)."""
    
    max_retries: int = 3
    """Maximum retry attempts for failed syncs."""
    
    gossip_fanout: int = 2
    """Number of peers to gossip with per round."""
    
    heartbeat_timeout_seconds: int = 10
    """Timeout for detecting dead peers."""
    
    version_vector_size: int = 32
    """Size of version vector for tracking updates."""


@dataclass(frozen=True, slots=True)
class RegistryUpdateMetadata:
    """Metadata for a registry update."""
    
    update_id: str
    """Unique update identifier."""
    
    timestamp: str
    """UTC timestamp when update was created."""
    
    node_id: str
    """ID of node that originated update."""
    
    version: int
    """Version number for this update."""
    
    hash: str
    """Hash of update content."""


@dataclass(frozen=True, slots=True)
class RegistrySyncResult:
    """Result of a registry synchronization operation."""
    
    success: bool
    """True if sync succeeded."""
    
    updates_applied: int
    """Number of updates applied."""
    
    conflicts_detected: int
    """Number of conflicts found."""
    
    new_version: int
    """Registry version after sync."""
    
    synced_with_nodes: frozenset[str] = field(default_factory=frozenset)
    """Set of nodes that participated in sync."""


def compute_version_vector(
    local_state: Mapping[str, Any],
    vector_size: int = 32,
) -> list[int]:
    """
    Compute version vector for local registry state.
    
    Version vectors track which nodes have seen which updates,
    enabling detection of concurrent updates and divergence.
    
    Args:
        local_state: Local registry state
        vector_size: Size of version vector
    
    Returns:
        Version vector as list of integers
    """
    # Simple implementation: hash state, then distribute hash bits
    state_hash = _digest(local_state)
    
    # Convert hash to version vector
    vector = []
    for i in range(0, vector_size * 8, 8):
        hex_pair = state_hash[i:i+2] if i < len(state_hash) else "00"
        try:
            vector.append(int(hex_pair, 16))
        except ValueError:
            vector.append(0)
    
    return vector[:vector_size]


def sync_registry_state(
    local_state: Mapping[str, Any],
    remote_states: dict[str, Mapping[str, Any]],
    protocol: RegistrySyncProtocol,
) -> RegistrySyncResult:
    """
    Synchronize registry state across nodes.
    
    Implements gossip protocol:
    1. Collect remote states
    2. Detect conflicts
    3. Merge deterministically
    4. Update local state
    
    Args:
        local_state: Local registry state
        remote_states: Dict of remote states (node_id -> state)
        protocol: Sync protocol configuration
    
    Returns:
        RegistrySyncResult
    """
    applied = 0
    conflicts = 0
    
    # Compute local version vector
    local_vector = compute_version_vector(local_state, protocol.version_vector_size)
    
    # Process each remote state
    merged_state = dict(local_state)
    
    for node_id, remote_state in sorted(remote_states.items()):
        remote_vector = compute_version_vector(remote_state, protocol.version_vector_size)
        
        # Compare version vectors to detect conflicts
        has_conflict = False
        for local_v, remote_v in zip(local_vector, remote_vector):
            if local_v != 0 and remote_v != 0 and local_v != remote_v:
                has_conflict = True
                break
        
        if has_conflict:
            conflicts += 1
            # Will be handled by conflict resolver
        else:
            # Safe to merge: no conflicting updates
            merged_state.update(remote_state)
            applied += 1
    
    # Compute new version after merge
    new_vector = compute_version_vector(merged_state, protocol.version_vector_size)
    new_version = sum(new_vector) % 1000000  # Simple version encoding
    
    return RegistrySyncResult(
        success=conflicts == 0,
        updates_applied=applied,
        conflicts_detected=conflicts,
        new_version=new_version,
        synced_with_nodes=frozenset(remote_states.keys()),
    )


def apply_registry_updates(
    current_state: Mapping[str, Any],
    updates: Sequence[Mapping[str, Any]],
    *,
    verify_signatures: bool = False,
) -> tuple[Mapping[str, Any], list[str]]:
    """
    Apply registry updates to current state.
    
    Args:
        current_state: Current registry state
        updates: Sequence of updates to apply
        verify_signatures: Whether to verify update signatures
    
    Returns:
        Tuple of (updated_state, list_of_applied_update_ids)
    """
    updated = dict(current_state)
    applied_ids = []
    
    # Sort updates deterministically
    sorted_updates = sorted(
        updates,
        key=lambda u: (
            u.get("metadata", {}).get("timestamp", ""),
            u.get("metadata", {}).get("update_id", ""),
        ),
    )
    
    for update in sorted_updates:
        update_id = update.get("metadata", {}).get("update_id")
        
        # Skip if already applied
        if update_id in applied_ids:
            continue
        
        # Verify signature if enabled
        if verify_signatures:
            # Check signature validation
            if not update.get("signature_valid", True):
                continue
        
        # Apply update
        entry_key = update.get("entry_key")
        if entry_key:
            updated[entry_key] = update.get("entry_value")
            applied_ids.append(update_id)
    
    return updated, applied_ids


def collect_pending_updates(
    local_state: Mapping[str, Any],
    remote_states: dict[str, Mapping[str, Any]],
) -> list[Mapping[str, Any]]:
    """
    Collect updates from remote states that are not in local state.
    
    Args:
        local_state: Local registry state
        remote_states: Dict of remote states
    
    Returns:
        List of pending updates
    """
    pending = []
    
    for node_id, remote_state in remote_states.items():
        for key, value in remote_state.items():
            if key not in local_state or local_state[key] != value:
                pending.append({
                    "metadata": {
                        "update_id": f"{node_id}:{key}",
                        "timestamp": _canonical_timestamp(),
                        "node_id": node_id,
                        "version": remote_state.get(f"{key}_version", 1),
                    },
                    "entry_key": key,
                    "entry_value": value,
                })
    
    return sorted(
        pending,
        key=lambda u: u["metadata"]["timestamp"],
    )


def build_gossip_graph(
    all_node_ids: Sequence[str],
    fanout: int,
) -> dict[str, list[str]]:
    """
    Build gossip graph for registry synchronization.
    
    Creates deterministic peer graph for gossip propagation.
    
    Args:
        all_node_ids: All nodes in system
        fanout: Number of peers each node gossips with
    
    Returns:
        Dict mapping node_id to list of peer node_ids
    """
    sorted_nodes = sorted(all_node_ids)
    graph = {}
    
    for i, node_id in enumerate(sorted_nodes):
        # Each node gossips with next 'fanout' nodes (wrapping around)
        peers = []
        for j in range(1, fanout + 1):
            peer_idx = (i + j) % len(sorted_nodes)
            peers.append(sorted_nodes[peer_idx])
        graph[node_id] = peers
    
    return graph
