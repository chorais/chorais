"""
Distributed registry tier for Sutarti mesh.

Implements two-tier registry model:
- Tier 1: Local registry (per node) - authoritative for local objects
- Tier 2: Distributed registry (mesh-wide) - canonical mesh-wide state

Propagation is governance-aware:
- Local → Distributed: Only export_allowed=true objects
- Distributed → Local: Merge with deterministic conflict resolution
"""

from __future__ import annotations

import json
import hashlib
from dataclasses import dataclass, field, asdict
from typing import Any, Literal
from datetime import datetime

from ..provider.governance import GovernanceMetadata, filter_object_for_export, ConflictPolicy


@dataclass
class RegistryPropagationEvent:
    """Record of a registry propagation event."""
    timestamp: str
    source_node_id: str
    operation: Literal["export", "import", "merge"]
    family: str
    entry_id: str
    version: str
    governance_metadata: dict[str, Any]
    content_hash: str
    conflict_detected: bool = False
    conflict_resolution: str | None = None
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to deterministic dictionary."""
        return {k: getattr(self, k) for k in sorted(self.__dataclass_fields__.keys())}


@dataclass
class DistributedRegistrySnapshot:
    """
    Snapshot of distributed registry state.
    
    Used for:
    - Sync between nodes
    - Verification of convergence
    - Rollback
    """
    snapshot_timestamp: str
    node_id: str
    entries: dict[str, dict[str, list[dict[str, Any]]]] = field(default_factory=dict)
    """families -> entry_ids -> list of versioned claims"""
    
    propagation_history: list[RegistryPropagationEvent] = field(default_factory=list)
    """History of propagation events"""
    
    content_hash: str = ""
    """SHA256 hash of entire snapshot for verification"""
    
    def compute_hash(self) -> str:
        """Compute deterministic hash of snapshot content."""
        # Sort everything for determinism
        sorted_entries = {}
        for family in sorted(self.entries.keys()):
            sorted_entries[family] = {}
            for entry_id in sorted(self.entries[family].keys()):
                # Sort the claims list
                claims = sorted(
                    self.entries[family][entry_id],
                    key=lambda x: json.dumps(x, sort_keys=True)
                )
                sorted_entries[family][entry_id] = claims
        
        content = {
            "entries": sorted_entries,
            "timestamp": self.snapshot_timestamp,
        }
        json_str = json.dumps(content, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(json_str.encode()).hexdigest()
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to deterministic dictionary."""
        return {
            "snapshot_timestamp": self.snapshot_timestamp,
            "node_id": self.node_id,
            "entries": self.entries,
            "propagation_history": [e.to_dict() for e in self.propagation_history],
            "content_hash": self.content_hash,
        }
    
    def to_json(self) -> str:
        """Convert to deterministic JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))


class DistributedRegistryTier:
    """
    Distributed registry tier - shared across mesh nodes.
    
    This is an EXTENSION LAYER over the existing Sutarti local registry.
    It does NOT replace the local registry; it complements it.
    """
    
    def __init__(self, node_id: str, local_registry_hub: Any):
        """
        Initialize distributed registry.
        
        Args:
            node_id: Unique identifier for this node
            local_registry_hub: Reference to local RegistryHubRuntime
        """
        self.node_id = node_id
        self.local_registry_hub = local_registry_hub
        
        # Distributed state (shared across mesh via network)
        self.distributed_entries: dict[str, dict[str, list[dict[str, Any]]]] = {}
        """families -> entry_ids -> list of versioned claims (synchronized across mesh)"""
        
        # Propagation tracking
        self.propagation_log: list[RegistryPropagationEvent] = []
        self.last_sync_timestamp: str | None = None
        # AL3-WP-2 (DEMO-AL:3, B-3/R-08): node_id -> content_hash of the last
        # snapshot merged from that peer. Previously this stored snapshot
        # TIMESTAMPS while get_convergence_status compared them against the
        # local content hash — a comparison that could never be meaningful.
        self.peer_sync_state: dict[str, str] = {}  # node_id -> peer content_hash
        
    def export_local_to_distributed(self, family: str, entry_id: str, governance: GovernanceMetadata) -> bool:
        """
        Export a local registry object to distributed registry if allowed.
        
        Returns True if exported, False if skipped due to governance.
        """
        if not governance.export_allowed:
            return False
        
        # Load from local registry
        try:
            local_obj = self.local_registry_hub.lookup(
                family=family,
                entry_id=entry_id,
            )
        except Exception:
            return False
        
        # Filter according to governance
        filtered = filter_object_for_export(local_obj, governance)
        if filtered is None:
            return False
        
        # Add to distributed registry
        if family not in self.distributed_entries:
            self.distributed_entries[family] = {}
        if entry_id not in self.distributed_entries[family]:
            self.distributed_entries[family][entry_id] = []
        
        # Compute content hash
        obj_json = json.dumps(filtered, sort_keys=True, separators=(',', ':'))
        content_hash = hashlib.sha256(obj_json.encode()).hexdigest()
        
        # Add versioned claim
        self.distributed_entries[family][entry_id].append({
            **filtered,
            "_governance": governance.to_dict(),
            "_content_hash": content_hash,
            "_exported_at": datetime.utcnow().isoformat(),
            "_source_node": self.node_id,
        })
        
        # Log propagation event
        event = RegistryPropagationEvent(
            timestamp=datetime.utcnow().isoformat(),
            source_node_id=self.node_id,
            operation="export",
            family=family,
            entry_id=entry_id,
            version=local_obj.get("version", "unknown"),
            governance_metadata=governance.to_dict(),
            content_hash=content_hash,
        )
        self.propagation_log.append(event)
        
        return True
    
    def import_distributed_to_local(
        self,
        family: str,
        entry_id: str,
        conflict_policy: ConflictPolicy = ConflictPolicy.LAST_WRITE_WINS,
    ) -> dict[str, Any] | None:
        """
        Import a distributed registry object to local registry with conflict resolution.
        
        Returns the merged/selected object, or None if import failed.
        """
        if family not in self.distributed_entries:
            return None
        if entry_id not in self.distributed_entries[family]:
            return None
        
        versions = self.distributed_entries[family][entry_id]
        if not versions:
            return None
        
        # Apply conflict resolution
        selected = self._resolve_conflict(versions, conflict_policy)
        
        # Log import event
        event = RegistryPropagationEvent(
            timestamp=datetime.utcnow().isoformat(),
            source_node_id=self.node_id,
            operation="import",
            family=family,
            entry_id=entry_id,
            version=selected.get("version", "unknown"),
            governance_metadata=selected.get("_governance", {}),
            content_hash=selected.get("_content_hash", ""),
            conflict_detected=len(versions) > 1,
            conflict_resolution=conflict_policy.value,
        )
        self.propagation_log.append(event)
        
        return selected
    
    def merge_snapshot(self, peer_snapshot: DistributedRegistrySnapshot) -> int:
        """
        Merge a snapshot from a peer node with deterministic semantics.
        
        Returns number of entries merged.
        """
        merged_count = 0
        
        for family, entries in peer_snapshot.entries.items():
            if family not in self.distributed_entries:
                self.distributed_entries[family] = {}
            
            for entry_id, peer_versions in entries.items():
                if entry_id not in self.distributed_entries[family]:
                    self.distributed_entries[family][entry_id] = []
                
                # Merge versions with deterministic ordering
                local_versions = self.distributed_entries[family][entry_id]
                merged = self._merge_versions(local_versions, peer_versions)
                
                if merged != local_versions:
                    self.distributed_entries[family][entry_id] = merged
                    merged_count += 1
        
        # AL3-WP-2 (DEMO-AL:3, B-3/R-08): record the peer's actual content
        # hash and the snapshot's own timestamp — real producers for
        # convergence comparison and last_sync. No fabricated values.
        self.peer_sync_state[peer_snapshot.node_id] = peer_snapshot.content_hash
        self.last_sync_timestamp = peer_snapshot.snapshot_timestamp
        return merged_count
    
    def create_snapshot(self) -> DistributedRegistrySnapshot:
        """Create a snapshot of current distributed registry state."""
        snapshot = DistributedRegistrySnapshot(
            snapshot_timestamp=datetime.utcnow().isoformat(),
            node_id=self.node_id,
            entries=self.distributed_entries,
            propagation_history=self.propagation_log[-100:],  # Keep last 100 events
        )
        snapshot.content_hash = snapshot.compute_hash()
        return snapshot
    
    def get_convergence_status(self) -> dict[str, Any]:
        """
        Check if all nodes have converged to same distributed registry state.

        AL3-WP-2 (DEMO-AL:3, B-3/R-08): ``converged`` compares recorded peer
        content hashes against the local hash. With no peer evidence recorded
        it reports ``None`` (unknown) — never the vacuous ``True`` the
        previous no-evidence comparison produced. Every hash in
        ``peer_hashes`` originates from a snapshot actually merged from that
        peer; ``last_sync`` is the most recent merged snapshot's timestamp
        (previously declared but never written).
        """
        current_hash = self.create_snapshot().content_hash

        if not self.peer_sync_state:
            converged: bool | None = None  # no peer evidence — unknown
        else:
            converged = all(
                peer_hash == current_hash
                for peer_hash in self.peer_sync_state.values()
            )

        return {
            "converged": converged,
            "local_hash": current_hash,
            "peer_hashes": self.peer_sync_state,
            "last_sync": self.last_sync_timestamp,
            "propagation_events": len(self.propagation_log),
        }
    
    @staticmethod
    def _resolve_conflict(
        versions: list[dict[str, Any]],
        policy: ConflictPolicy,
    ) -> dict[str, Any]:
        """Resolve conflict between multiple versions using specified policy."""
        if not versions:
            return {}
        
        if policy == ConflictPolicy.LAST_WRITE_WINS:
            # Use timestamp to determine latest
            def get_timestamp(v):
                ts = v.get("_exported_at") or v.get("_updated_at") or "1970-01-01"
                return ts
            return max(versions, key=get_timestamp)
        
        elif policy == ConflictPolicy.MERGE:
            # Merge all non-conflicting fields
            result = {}
            for version in versions:
                for key, value in version.items():
                    if not key.startswith("_"):
                        # Non-private fields can be merged
                        if key not in result:
                            result[key] = value
            return result
        
        else:  # REJECT
            # Return only if all versions are identical
            if all(v == versions[0] for v in versions):
                return versions[0]
            return {}
    
    @staticmethod
    def _merge_versions(
        local_versions: list[dict[str, Any]],
        peer_versions: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """
        Merge local and peer versions with deterministic ordering.
        
        Deduplicates by content hash and sorts for determinism.
        """
        # Combine and deduplicate by content hash
        seen_hashes = set()
        merged = []
        
        for v in local_versions + peer_versions:
            content_hash = v.get("_content_hash", "")
            if content_hash and content_hash not in seen_hashes:
                merged.append(v)
                seen_hashes.add(content_hash)
        
        # Sort by timestamp for determinism
        merged.sort(
            key=lambda v: v.get("_exported_at") or v.get("_updated_at") or "1970-01-01"
        )
        
        return merged
