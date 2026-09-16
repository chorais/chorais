"""Mesh Propagation with Version Tracking — Phase 8B.9 Implementation.

Manages version context propagation through distributed mesh execution,
tracking execution paths and version negotiation across nodes.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional, Set, Tuple
from enum import Enum
from datetime import datetime, timezone
import json
import hashlib


# ============================================================================
# MESH EXECUTION TYPES
# ============================================================================

class PropagationMode(str, Enum):
    """Version propagation mode."""
    STRICT = "strict"      # All nodes must support exact version
    COMPATIBLE = "compatible"  # Use minimum common version
    NEGOTIATE = "negotiate"    # Nodes negotiate version
    FALLBACK = "fallback"   # Try newer, fall back to older


@dataclass(frozen=True)
class VersionRequirement:
    """Version requirement for a node."""
    minimum: int
    maximum: int
    preferred: int
    
    def is_satisfied(self, version: int) -> bool:
        """Check if version satisfies requirement."""
        return self.minimum <= version <= self.maximum
    
    def negotiate(self, other: "VersionRequirement") -> Optional[int]:
        """Negotiate with another requirement.
        
        Returns:
            Agreed version or None if no overlap
        """
        # Find overlapping range
        min_overlap = max(self.minimum, other.minimum)
        max_overlap = min(self.maximum, other.maximum)
        
        if min_overlap > max_overlap:
            return None  # No overlap
        
        # Choose within overlapping range based on preference
        if self.preferred in range(min_overlap, max_overlap + 1):
            return self.preferred
        elif other.preferred in range(min_overlap, max_overlap + 1):
            return other.preferred
        else:
            # No preference in range, use minimum for determinism
            return min_overlap


# ============================================================================
# MESH NODE TRACKING
# ============================================================================

@dataclass
class MeshNode:
    """Node in the execution mesh.
    
    Tracks version capabilities and execution context.
    """
    node_id: str
    node_type: str  # "producer" | "consumer" | "router"
    envelope_version: int
    namespace: str
    version_requirement: VersionRequirement
    capabilities: Set[str] = field(default_factory=set)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "node_id": self.node_id,
            "node_type": self.node_type,
            "envelope_version": self.envelope_version,
            "namespace": self.namespace,
            "version_requirement": {
                "minimum": self.version_requirement.minimum,
                "maximum": self.version_requirement.maximum,
                "preferred": self.version_requirement.preferred,
            },
            "capabilities": list(self.capabilities),
            "metadata": self.metadata,
        }


@dataclass
class MeshEdge:
    """Edge in the execution mesh.
    
    Connects two nodes with version negotiation state.
    """
    source_id: str
    target_id: str
    negotiated_version: int
    propagation_mode: PropagationMode
    data_size: int = 0
    latency_ms: float = 0.0
    status: str = "active"  # "active" | "degraded" | "failed"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "source_id": self.source_id,
            "target_id": self.target_id,
            "negotiated_version": self.negotiated_version,
            "propagation_mode": self.propagation_mode.value,
            "data_size": self.data_size,
            "latency_ms": self.latency_ms,
            "status": self.status,
        }


# ============================================================================
# MESH PROPAGATION TRACKER
# ============================================================================

class MeshPropagationTracker:
    """Tracks version context propagation through mesh.
    
    Manages:
    - Node registration and version capabilities
    - Edge creation with version negotiation
    - Propagation path tracking
    - Version mismatch detection
    """
    
    def __init__(self):
        """Initialize mesh propagation tracker."""
        self.nodes: Dict[str, MeshNode] = {}
        self.edges: Dict[str, MeshEdge] = {}
        self.paths: List[List[str]] = []
        self.mismatches: List[Dict[str, Any]] = []
    
    def register_node(self, node: MeshNode) -> None:
        """Register a node in the mesh.
        
        Args:
            node: MeshNode instance
        """
        self.nodes[node.node_id] = node
    
    def create_edge(
        self,
        source_id: str,
        target_id: str,
        propagation_mode: PropagationMode = PropagationMode.COMPATIBLE,
    ) -> MeshEdge:
        """Create edge between nodes with version negotiation.
        
        Args:
            source_id: Source node ID
            target_id: Target node ID
            propagation_mode: Propagation mode
            
        Returns:
            MeshEdge with negotiated version
            
        Raises:
            ValueError: If nodes not found or version conflict
        """
        source = self.nodes.get(source_id)
        target = self.nodes.get(target_id)
        
        if not source or not target:
            raise ValueError(f"Node not found: {source_id} or {target_id}")
        
        # Negotiate version
        negotiated_version = self._negotiate_version(
            source, target, propagation_mode
        )
        
        if negotiated_version is None:
            self.mismatches.append({
                "source": source_id,
                "target": target_id,
                "source_version": source.envelope_version,
                "target_version": target.envelope_version,
                "source_requirement": {
                    "min": source.version_requirement.minimum,
                    "max": source.version_requirement.maximum,
                },
                "target_requirement": {
                    "min": target.version_requirement.minimum,
                    "max": target.version_requirement.maximum,
                },
                "timestamp": datetime.now(timezone.utc).isoformat(),
            })
            
            if propagation_mode == PropagationMode.STRICT:
                raise ValueError(
                    f"Version conflict between {source_id} and {target_id}"
                )
            
            # Fall back to source version
            negotiated_version = source.envelope_version
        
        edge_id = f"{source_id}-{target_id}"
        edge = MeshEdge(
            source_id=source_id,
            target_id=target_id,
            negotiated_version=negotiated_version,
            propagation_mode=propagation_mode,
        )
        
        self.edges[edge_id] = edge
        
        return edge
    
    def _negotiate_version(
        self,
        source: MeshNode,
        target: MeshNode,
        mode: PropagationMode,
    ) -> Optional[int]:
        """Negotiate version between nodes.
        
        Args:
            source: Source node
            target: Target node
            mode: Propagation mode
            
        Returns:
            Negotiated version or None
        """
        if mode == PropagationMode.STRICT:
            # Both must support exact version
            if source.envelope_version == target.envelope_version:
                return source.envelope_version
            return None
        
        elif mode == PropagationMode.COMPATIBLE:
            # Use minimum common version (maximum compatibility)
            negotiated = source.version_requirement.negotiate(target.version_requirement)
            return negotiated
        
        elif mode == PropagationMode.NEGOTIATE:
            # Let nodes negotiate
            negotiated = source.version_requirement.negotiate(target.version_requirement)
            return negotiated
        
        elif mode == PropagationMode.FALLBACK:
            # Try preferred, fall back to minimum
            if source.version_requirement.is_satisfied(target.envelope_version):
                return target.envelope_version
            elif target.version_requirement.is_satisfied(source.envelope_version):
                return source.envelope_version
            else:
                return max(
                    source.version_requirement.minimum,
                    target.version_requirement.minimum,
                )
        
        return None
    
    def trace_path(self, start_id: str, end_id: str) -> List[str]:
        """Trace execution path from start to end node.
        
        Args:
            start_id: Start node ID
            end_id: End node ID
            
        Returns:
            Path as list of node IDs
        """
        # Simple BFS path finding
        from collections import deque
        
        visited = set()
        queue = deque([(start_id, [start_id])])
        
        while queue:
            current, path = queue.popleft()
            
            if current == end_id:
                return path
            
            if current in visited:
                continue
            
            visited.add(current)
            
            # Find edges from current
            for edge_id, edge in self.edges.items():
                if edge.source_id == current and edge.target_id not in visited:
                    queue.append((edge.target_id, path + [edge.target_id]))
        
        return []
    
    def get_path_versions(self, path: List[str]) -> List[int]:
        """Get version at each node in path.
        
        Args:
            path: Path as list of node IDs
            
        Returns:
            List of versions at each node
        """
        versions = []
        
        for i in range(len(path) - 1):
            source_id = path[i]
            target_id = path[i + 1]
            edge_id = f"{source_id}-{target_id}"
            
            if edge_id in self.edges:
                edge = self.edges[edge_id]
                versions.append(edge.negotiated_version)
            else:
                # No edge, use node version
                node = self.nodes.get(target_id)
                if node:
                    versions.append(node.envelope_version)
        
        return versions
    
    def verify_consistency(self) -> Dict[str, Any]:
        """Verify version consistency across mesh.
        
        Returns:
            Consistency report
        """
        issues = []
        
        # Check for version mismatches on edges
        for edge_id, edge in self.edges.items():
            source = self.nodes.get(edge.source_id)
            target = self.nodes.get(edge.target_id)
            
            if source and target:
                # Check if negotiated version is actually supported
                if not source.version_requirement.is_satisfied(edge.negotiated_version):
                    issues.append({
                        "type": "source_not_compliant",
                        "edge": edge_id,
                        "version": edge.negotiated_version,
                    })
                
                if not target.version_requirement.is_satisfied(edge.negotiated_version):
                    issues.append({
                        "type": "target_not_compliant",
                        "edge": edge_id,
                        "version": edge.negotiated_version,
                    })
        
        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "mesh_size": {
                "nodes": len(self.nodes),
                "edges": len(self.edges),
            },
            "mismatches": len(self.mismatches),
            "issues": len(issues),
            "issues_list": issues[:20],  # Limit to first 20
            "status": "consistent" if not issues else "inconsistent",
        }
    
    def get_mesh_state(self) -> Dict[str, Any]:
        """Get complete mesh state.
        
        Returns:
            Mesh state dict
        """
        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "nodes": {nid: node.to_dict() for nid, node in self.nodes.items()},
            "edges": {eid: edge.to_dict() for eid, edge in self.edges.items()},
            "mismatches": self.mismatches,
            "consistency": self.verify_consistency(),
        }


# ============================================================================
# DISTRIBUTED EXECUTION COORDINATOR
# ============================================================================

class DistributedExecutionCoordinator:
    """Coordinates distributed execution across mesh.
    
    Manages:
    - Execution plan generation
    - Version propagation scheduling
    - Error recovery
    """
    
    def __init__(self):
        """Initialize coordinator."""
        self.propagation_tracker = MeshPropagationTracker()
        self.execution_plans: Dict[str, List[str]] = {}
    
    def plan_execution(
        self,
        start_node: str,
        operations: List[str],
        end_node: str,
    ) -> List[str]:
        """Plan execution across mesh.
        
        Args:
            start_node: Starting node ID
            operations: Operations to execute
            end_node: Ending node ID
            
        Returns:
            Execution plan as list of node IDs
        """
        # Simple linear plan
        path = self.propagation_tracker.trace_path(start_node, end_node)
        
        if not path:
            path = [start_node] + [f"op_{i}" for i in range(len(operations))] + [end_node]
        
        plan_id = hashlib.sha256(
            f"{start_node}-{len(operations)}-{end_node}".encode()
        ).hexdigest()[:16]
        
        self.execution_plans[plan_id] = path
        
        return path
    
    def get_state(self) -> Dict[str, Any]:
        """Get coordinator state.
        
        Returns:
            State dict
        """
        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "mesh_state": self.propagation_tracker.get_mesh_state(),
            "execution_plans": len(self.execution_plans),
        }


# Global instances
_tracker = None
_coordinator = None


def get_mesh_propagation_tracker() -> MeshPropagationTracker:
    """Get global mesh propagation tracker.
    
    Returns:
        MeshPropagationTracker instance
    """
    global _tracker
    
    if _tracker is None:
        _tracker = MeshPropagationTracker()
    
    return _tracker


def get_distributed_execution_coordinator() -> DistributedExecutionCoordinator:
    """Get global distributed execution coordinator.
    
    Returns:
        DistributedExecutionCoordinator instance
    """
    global _coordinator
    
    if _coordinator is None:
        _coordinator = DistributedExecutionCoordinator()
    
    return _coordinator
