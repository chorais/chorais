"""
Registry Inspector for CEIT‑2.8.0.

Inspects local and distributed registry state, consistency, and governance.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Mapping, Optional


@dataclass(frozen=True, slots=True)
class RegistryEntry:
    """Single registry entry."""
    
    key: str
    """Entry key."""
    
    partition_id: str
    """Partition ID."""
    
    value: Mapping[str, Any]
    """Entry value."""
    
    trust_rank: float = 1.0
    """Trust rank (0.0-1.0)."""
    
    consistency_token: str = ""
    """Consistency token."""
    
    governance_posture: str = "unknown"
    """Governance posture applied."""
    
    provenance_hash: str = ""
    """Provenance hash."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "key": self.key,
            "partition_id": self.partition_id,
            "value": dict(self.value),
            "trust_rank": self.trust_rank,
            "consistency_token": self.consistency_token,
            "governance_posture": self.governance_posture,
            "provenance_hash": self.provenance_hash,
        }


@dataclass(frozen=True, slots=True)
class RegistryPartitionInfo:
    """Information about a registry partition."""
    
    partition_id: str
    """Partition ID."""
    
    entry_count: int = 0
    """Number of entries."""
    
    consistency_status: str = "unknown"
    """Consistency status."""
    
    conflict_resolution_strategy: str = "first-write-wins"
    """Conflict resolution strategy."""
    
    last_update_time: str = ""
    """Last update timestamp."""
    
    entries: dict[str, RegistryEntry] = None
    """Partition entries."""
    
    def __post_init__(self):
        """Post-init hook."""
        if self.entries is None:
            object.__setattr__(self, "entries", {})
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "partition_id": self.partition_id,
            "entry_count": self.entry_count,
            "consistency_status": self.consistency_status,
            "conflict_resolution_strategy": self.conflict_resolution_strategy,
            "last_update_time": self.last_update_time,
        }


@dataclass(frozen=True, slots=True)
class DistributedRegistryTopology:
    """Distributed registry topology information."""
    
    node_id: str
    """Node ID."""
    
    peer_nodes: list[str] = None
    """Peer node IDs."""
    
    replication_factor: int = 1
    """Replication factor."""
    
    consistency_level: str = "eventual"
    """Consistency level."""
    
    def __post_init__(self):
        """Post-init hook."""
        if self.peer_nodes is None:
            object.__setattr__(self, "peer_nodes", [])
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "node_id": self.node_id,
            "peer_nodes": self.peer_nodes,
            "replication_factor": self.replication_factor,
            "consistency_level": self.consistency_level,
        }


class RegistryInspector:
    """Inspector for registry state."""
    
    def __init__(self, registry_state: Optional[Mapping[str, Any]] = None):
        """
        Initialize inspector.
        
        Args:
            registry_state: Optional registry state dictionary
        """
        self.registry_state = registry_state or {}
    
    def inspect_local_registry(self) -> Mapping[str, Any]:
        """
        Inspect local registry.
        
        Returns:
            Local registry inspection
        """
        partitions = self.registry_state.get("partitions", {})
        
        partition_infos = {}
        total_entries = 0
        
        for partition_id, partition_data in partitions.items():
            entries = partition_data.get("entries", {})
            total_entries += len(entries)
            
            partition_infos[partition_id] = {
                "partition_id": partition_id,
                "entry_count": len(entries),
                "consistency_status": partition_data.get("consistency_status", "unknown"),
                "conflict_resolution_strategy": partition_data.get("conflict_resolution_strategy", "first-write-wins"),
                "last_update_time": partition_data.get("last_update_time", ""),
            }
        
        return {
            "registry_type": "local",
            "partition_count": len(partitions),
            "total_entries": total_entries,
            "partitions": partition_infos,
        }
    
    def inspect_distributed_registry(self) -> Mapping[str, Any]:
        """
        Inspect distributed registry topology.
        
        Returns:
            Distributed registry inspection
        """
        distributed = self.registry_state.get("distributed_registry", {})
        
        topology = distributed.get("topology", {})
        current_node = distributed.get("current_node", "unknown")
        
        return {
            "registry_type": "distributed",
            "current_node": current_node,
            "topology": topology,
            "nodes": distributed.get("nodes", []),
            "replication_factor": distributed.get("replication_factor", 1),
            "consistency_level": distributed.get("consistency_level", "eventual"),
        }
    
    def inspect_entry(self, key: str, partition_id: Optional[str] = None) -> Mapping[str, Any]:
        """
        Inspect a single registry entry.
        
        Args:
            key: Entry key
            partition_id: Optional partition ID (uses first partition if not specified)
            
        Returns:
            Entry inspection
        """
        partitions = self.registry_state.get("partitions", {})
        
        if partition_id:
            if partition_id not in partitions:
                return {"error": f"Partition not found: {partition_id}"}
            partition_data = partitions[partition_id]
        else:
            if not partitions:
                return {"error": "No partitions found"}
            partition_id, partition_data = next(iter(partitions.items()))
        
        entries = partition_data.get("entries", {})
        if key not in entries:
            return {"error": f"Entry not found: {key}"}
        
        entry = entries[key]
        
        return {
            "key": key,
            "partition_id": partition_id,
            "value": entry.get("value", {}),
            "trust_rank": entry.get("trust_rank", 1.0),
            "consistency_token": entry.get("consistency_token", ""),
            "governance_posture": entry.get("governance_posture", "unknown"),
            "provenance_hash": entry.get("provenance_hash", ""),
            "last_update": entry.get("last_update", ""),
        }
    
    def check_consistency(self) -> Mapping[str, Any]:
        """
        Check registry consistency.
        
        Returns:
            Consistency report
        """
        partitions = self.registry_state.get("partitions", {})
        
        consistency_issues = []
        all_tokens = {}
        
        # Check for consistency token mismatches
        for partition_id, partition_data in partitions.items():
            token = partition_data.get("consistency_token", "")
            entries = partition_data.get("entries", {})
            
            for key, entry in entries.items():
                entry_token = entry.get("consistency_token", "")
                
                if key not in all_tokens:
                    all_tokens[key] = set()
                all_tokens[key].add(entry_token)
        
        # Detect divergence
        for key, tokens in all_tokens.items():
            if len(tokens) > 1:
                consistency_issues.append({
                    "type": "token_mismatch",
                    "key": key,
                    "tokens": list(tokens),
                })
        
        is_consistent = len(consistency_issues) == 0
        
        return {
            "is_consistent": is_consistent,
            "issue_count": len(consistency_issues),
            "issues": consistency_issues,
            "partitions_checked": len(partitions),
        }
    
    def show_trust_ranks(self) -> Mapping[str, Any]:
        """
        Show trust ranks across registry entries.
        
        Returns:
            Trust rank summary
        """
        partitions = self.registry_state.get("partitions", {})
        
        trust_by_partition = {}
        min_trust = 1.0
        avg_trust = 0.0
        total_entries = 0
        
        for partition_id, partition_data in partitions.items():
            entries = partition_data.get("entries", {})
            partition_trusts = []
            
            for key, entry in entries.items():
                trust = entry.get("trust_rank", 1.0)
                partition_trusts.append(trust)
                min_trust = min(min_trust, trust)
                total_entries += 1
            
            if partition_trusts:
                avg_trust += sum(partition_trusts)
                trust_by_partition[partition_id] = {
                    "min": min(partition_trusts),
                    "avg": sum(partition_trusts) / len(partition_trusts),
                    "max": max(partition_trusts),
                    "count": len(partition_trusts),
                }
        
        if total_entries > 0:
            avg_trust /= total_entries
        
        return {
            "min_trust": min_trust,
            "avg_trust": avg_trust,
            "max_trust": 1.0,
            "by_partition": trust_by_partition,
            "total_entries": total_entries,
        }
    
    def show_governance_postures(self) -> Mapping[str, Any]:
        """
        Show governance postures applied.
        
        Returns:
            Governance posture summary
        """
        partitions = self.registry_state.get("partitions", {})
        
        posture_counts = {}
        
        for partition_id, partition_data in partitions.items():
            entries = partition_data.get("entries", {})
            
            for key, entry in entries.items():
                posture = entry.get("governance_posture", "unknown")
                posture_counts[posture] = posture_counts.get(posture, 0) + 1
        
        return {
            "by_posture": posture_counts,
            "total_entries": sum(posture_counts.values()),
        }
    
    def show_conflict_strategies(self) -> Mapping[str, Any]:
        """
        Show conflict resolution strategies.
        
        Returns:
            Conflict strategy summary
        """
        partitions = self.registry_state.get("partitions", {})
        
        strategies = {}
        
        for partition_id, partition_data in partitions.items():
            strategy = partition_data.get("conflict_resolution_strategy", "first-write-wins")
            if strategy not in strategies:
                strategies[strategy] = []
            strategies[strategy].append(partition_id)
        
        return {
            "by_strategy": strategies,
            "partition_count": len(partitions),
        }
