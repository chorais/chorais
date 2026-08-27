"""
Route Graph for CEIT-2.7.1 Distributed Routing.

Represents the complete distributed topology as a DAG with edges, scoring, and governance.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Optional
from datetime import datetime


@dataclass(frozen=True, slots=True)
class RouteEdge:
    """An edge between two nodes in a route graph."""
    
    edge_id: str
    """Unique edge identifier."""
    
    source_partition: str
    """Source partition ID."""
    
    source_node_index: int
    """Source node index in partition."""
    
    target_partition: str
    """Target partition ID."""
    
    target_node_index: int
    """Target node index in partition."""
    
    latency_ms: float = 0.0
    """Estimated latency in milliseconds."""
    
    reliability_score: float = 1.0
    """Reliability score (0.0-1.0)."""
    
    bandwidth_mbps: float = 1000.0
    """Available bandwidth in Mbps."""
    
    trust_rank: float = 0.5
    """Trust rank score (0.0-1.0)."""
    
    capability_match: float = 1.0
    """Capability match score (0.0-1.0)."""
    
    governance_approved: bool = True
    """Whether edge is governance-approved."""
    
    metadata: dict[str, Any] = field(default_factory=dict)
    """Additional edge metadata."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "edge_id": self.edge_id,
            "source_partition": self.source_partition,
            "source_node_index": self.source_node_index,
            "target_partition": self.target_partition,
            "target_node_index": self.target_node_index,
            "latency_ms": self.latency_ms,
            "reliability_score": self.reliability_score,
            "bandwidth_mbps": self.bandwidth_mbps,
            "trust_rank": self.trust_rank,
            "capability_match": self.capability_match,
            "governance_approved": self.governance_approved,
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
    
    def weighted_cost(self, weights: Optional[dict[str, float]] = None) -> float:
        """
        Compute weighted edge cost.
        
        Lower cost = better edge.
        """
        if weights is None:
            weights = {
                "latency": 0.3,
                "reliability": 0.3,
                "bandwidth": 0.1,
                "trust": 0.2,
                "capability": 0.1,
            }
        
        # Normalize scores
        latency_cost = self.latency_ms / 1000.0  # milliseconds to seconds
        reliability_cost = 1.0 - self.reliability_score
        bandwidth_cost = 1.0 / max(self.bandwidth_mbps, 1.0)
        trust_cost = 1.0 - self.trust_rank
        capability_cost = 1.0 - self.capability_match
        
        total = (
            weights.get("latency", 0.3) * min(latency_cost, 1.0)
            + weights.get("reliability", 0.3) * reliability_cost
            + weights.get("bandwidth", 0.1) * min(bandwidth_cost, 1.0)
            + weights.get("trust", 0.2) * trust_cost
            + weights.get("capability", 0.1) * capability_cost
        )
        
        return total


@dataclass(frozen=True, slots=True)
class RouteGraph:
    """A complete distributed routing graph."""
    
    graph_id: str
    """Unique graph identifier."""
    
    nodes: tuple[Any, ...] = field(default_factory=tuple)
    """All RouteNode objects (frozen tuple)."""
    
    edges: frozenset[RouteEdge] = field(default_factory=frozenset)
    """All RouteEdge objects (frozen set)."""
    
    partition_count: int = 1
    """Total number of partitions."""
    
    cluster_topology: dict[str, Any] = field(default_factory=dict)
    """Cluster topology metadata."""
    
    registry_snapshot: dict[str, Any] = field(default_factory=dict)
    """Point-in-time registry snapshot."""
    
    governance_snapshot: dict[str, Any] = field(default_factory=dict)
    """Point-in-time governance snapshot."""
    
    provenance_snapshot: dict[str, Any] = field(default_factory=dict)
    """Point-in-time provenance snapshot."""
    
    created_at_utc: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    """UTC timestamp of graph creation."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical dict."""
        return {
            "graph_id": self.graph_id,
            "node_count": len(self.nodes),
            "edge_count": len(self.edges),
            "partition_count": self.partition_count,
            "cluster_topology": self.cluster_topology,
            "created_at_utc": self.created_at_utc,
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
    
    def find_path(
        self,
        source_partition: str,
        target_partition: str,
        max_hops: int = 10,
    ) -> Optional[list[RouteEdge]]:
        """
        Find shortest path between partitions using Dijkstra's algorithm.
        
        Args:
            source_partition: Source partition ID
            target_partition: Target partition ID
            max_hops: Maximum hops allowed
            
        Returns:
            List of edges forming path, or None if no path exists
        """
        import heapq
        
        # Build adjacency map for efficient lookup
        adjacency = {}
        for edge in self.edges:
            key = (edge.source_partition, edge.target_partition)
            if key not in adjacency:
                adjacency[key] = []
            adjacency[key].append(edge)
        
        # Dijkstra's algorithm
        visited = set()
        heap = [(0.0, source_partition, [])]  # (cost, partition, path)
        
        while heap:
            cost, current, path = heapq.heappop(heap)
            
            if current in visited:
                continue
            
            visited.add(current)
            
            if current == target_partition:
                return path
            
            if len(path) >= max_hops:
                continue
            
            # Explore neighbors
            for edge in self.edges:
                if edge.source_partition == current and edge.target_partition not in visited:
                    new_cost = cost + edge.weighted_cost()
                    new_path = path + [edge]
                    heapq.heappush(heap, (new_cost, edge.target_partition, new_path))
        
        return None
    
    def get_edges_for_partition(self, partition_id: str) -> list[RouteEdge]:
        """Get all edges connected to a partition."""
        return [e for e in self.edges if e.source_partition == partition_id or e.target_partition == partition_id]
    
    def get_outgoing_edges(self, partition_id: str) -> list[RouteEdge]:
        """Get all outgoing edges from a partition."""
        return [e for e in self.edges if e.source_partition == partition_id]
    
    def get_incoming_edges(self, partition_id: str) -> list[RouteEdge]:
        """Get all incoming edges to a partition."""
        return [e for e in self.edges if e.target_partition == partition_id]
