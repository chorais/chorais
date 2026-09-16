"""Phase 8B.3 Distributed Mesh Versioning Integration.

Adds version-aware distributed mesh coordination including:
- Mesh-wide version negotiation
- Version-aware endpoint coordination
- Version-aware governance metadata
- Version-aware routing
- Deterministic version propagation
"""

from dataclasses import dataclass, field
from typing import Optional, Dict, List, Any, Set
from datetime import datetime, timezone

from chorais.natos.versioning_enforcement import (
    negotiate_envelope_version,
    get_version_enforcer,
)


@dataclass(frozen=True)
class NodeVersionCapability:
    """Represents version capabilities of a mesh node."""
    
    node_id: str
    supported_versions: List[int] = field(default_factory=lambda: [1, 2])
    preferred_version: int = 1
    
    def can_support(self, version: int) -> bool:
        """Check if node supports a specific version."""
        return version in self.supported_versions
    
    def common_versions(self, other: "NodeVersionCapability") -> Set[int]:
        """Compute common supported versions with another node."""
        return set(self.supported_versions).intersection(other.supported_versions)


@dataclass
class MeshVersionNegotiation:
    """Records mesh-wide version negotiation result."""
    
    negotiation_id: str
    timestamp: str
    initiator_node: str
    peer_nodes: List[str]
    peer_capabilities: Dict[str, NodeVersionCapability] = field(default_factory=dict)
    selected_version: int = 1
    common_versions: List[int] = field(default_factory=list)
    negotiation_method: str = "intersection_max"  # intersection_max, fallback, etc.
    success: bool = True
    error_message: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        return {
            "negotiation_id": self.negotiation_id,
            "timestamp": self.timestamp,
            "initiator_node": self.initiator_node,
            "peer_nodes": sorted(self.peer_nodes),  # Deterministic
            "peer_capabilities": {
                node: {
                    "node_id": cap.node_id,
                    "supported_versions": sorted(cap.supported_versions),
                    "preferred_version": cap.preferred_version,
                }
                for node, cap in self.peer_capabilities.items()
            },
            "selected_version": self.selected_version,
            "common_versions": sorted(self.common_versions),
            "negotiation_method": self.negotiation_method,
            "success": self.success,
            "error_message": self.error_message,
        }


class MeshVersionNegotiator:
    """Negotiates versions across mesh nodes deterministically.
    
    Algorithm:
    1. Collect all peer version capabilities
    2. Compute intersection of supported versions
    3. Select highest common version
    4. Fall back to v1 if no intersection
    """
    
    def __init__(self):
        """Initialize negotiator."""
        self.node_capabilities: Dict[str, NodeVersionCapability] = {}
        self.negotiation_history: List[MeshVersionNegotiation] = []
    
    def register_node(self, capability: NodeVersionCapability) -> None:
        """Register a node's version capabilities."""
        self.node_capabilities[capability.node_id] = capability
    
    def negotiate_mesh_version(
        self,
        initiator_node: str,
        peer_nodes: List[str],
        require_all_peers: bool = True,
    ) -> MeshVersionNegotiation:
        """Negotiate version across mesh nodes.
        
        Args:
            initiator_node: Node initiating negotiation
            peer_nodes: List of peer nodes to negotiate with
            require_all_peers: If True, all peers must participate
            
        Returns:
            MeshVersionNegotiation with result
        """
        from uuid import uuid4
        
        negotiation_id = str(uuid4())
        timestamp = datetime.now(timezone.utc).isoformat()
        
        # Collect peer capabilities
        peer_capabilities = {}
        available_peers = []
        
        for peer in peer_nodes:
            if peer in self.node_capabilities:
                peer_capabilities[peer] = self.node_capabilities[peer]
                available_peers.append(peer)
        
        # Check if we have enough peers
        if require_all_peers and len(available_peers) < len(peer_nodes):
            result = MeshVersionNegotiation(
                negotiation_id=negotiation_id,
                timestamp=timestamp,
                initiator_node=initiator_node,
                peer_nodes=peer_nodes,
                peer_capabilities=peer_capabilities,
                selected_version=1,  # Fallback
                success=False,
                error_message=f"Missing capabilities for {len(peer_nodes) - len(available_peers)} peers",
            )
            self.negotiation_history.append(result)
            return result
        
        # Compute common versions including initiator (deterministic)
        if not available_peers:
            # No peers available, default to v1
            common = set([1])
        else:
            # Start with initiator's versions
            if initiator_node in self.node_capabilities:
                common = set(self.node_capabilities[initiator_node].supported_versions)
            else:
                # Initiator not in registry, assume supports all
                common = set([1, 2])
            
            # Intersect with all peers
            for peer in available_peers:
                peer_versions = set(peer_capabilities[peer].supported_versions)
                common = common.intersection(peer_versions)
        
        # Select highest common version (deterministic)
        selected = max(common) if common else 1
        common_list = sorted(common) if common else [1]
        
        result = MeshVersionNegotiation(
            negotiation_id=negotiation_id,
            timestamp=timestamp,
            initiator_node=initiator_node,
            peer_nodes=sorted(peer_nodes),  # Deterministic
            peer_capabilities=peer_capabilities,
            selected_version=selected,
            common_versions=common_list,
            negotiation_method="intersection_max",
            success=True,
        )
        
        self.negotiation_history.append(result)
        return result


# ============================================================================
# PHASE 8B.3: VERSION-AWARE GOVERNANCE METADATA
# ============================================================================

@dataclass
class VersionedGovernanceMetadata:
    """Governance metadata with version awareness."""
    
    execution_id: str
    envelope_version: int = 1
    namespace: str = "exec"
    version_compliance_status: str = "compliant"  # compliant, deprecated, error
    deprecation_warning: Optional[str] = None
    version_negotiation_log: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    def add_negotiation_log_entry(self, entry: str) -> None:
        """Add entry to version negotiation log."""
        self.version_negotiation_log.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "execution_id": self.execution_id,
            "envelope_version": self.envelope_version,
            "namespace": self.namespace,
            "version_compliance_status": self.version_compliance_status,
            "deprecation_warning": self.deprecation_warning,
            "version_negotiation_log": self.version_negotiation_log,
            "created_at": self.created_at,
        }


# ============================================================================
# PHASE 8B.3: VERSION-AWARE ENDPOINT COORDINATION
# ============================================================================

@dataclass
class VersionedEndpointMetadata:
    """Endpoint metadata with version support."""
    
    endpoint_id: str
    endpoint_type: str = "generic"  # governance, execution, routing, etc.
    supported_versions: List[int] = field(default_factory=lambda: [1, 2])
    current_version: int = 1
    negotiated_version: Optional[int] = None
    last_negotiation: Optional[str] = None
    
    def negotiate_version(
        self,
        peer_versions: List[int],
    ) -> int:
        """Negotiate version with peer endpoint.
        
        Args:
            peer_versions: Versions supported by peer
            
        Returns:
            Negotiated version (minimum for compatibility)
        """
        # Compute intersection
        common = set(self.supported_versions).intersection(peer_versions)
        
        # Select minimum for maximum compatibility (deterministic)
        negotiated = min(common) if common else 1
        self.negotiated_version = negotiated
        self.last_negotiation = datetime.now(timezone.utc).isoformat()
        
        return negotiated
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "endpoint_id": self.endpoint_id,
            "endpoint_type": self.endpoint_type,
            "supported_versions": sorted(self.supported_versions),
            "current_version": self.current_version,
            "negotiated_version": self.negotiated_version,
            "last_negotiation": self.last_negotiation,
        }


# ============================================================================
# PHASE 8B.3: VERSION-AWARE ROUTING
# ============================================================================

def route_by_version(
    message: Dict[str, Any],
    version: int,
    available_routes: Dict[int, str],
) -> str:
    """Route message based on version.
    
    Args:
        message: Message to route
        version: Envelope version
        available_routes: Map of version -> route_handler
        
    Returns:
        Selected route handler
    """
    # Try exact version match first
    if version in available_routes:
        return available_routes[version]
    
    # Fallback to lower version (backward compatibility)
    if version > 1:
        for v in range(version - 1, 0, -1):
            if v in available_routes:
                return available_routes[v]
    
    # Default to v1
    return available_routes.get(1, "default_handler")


def validate_version_compatibility(
    version: int,
    required_version: Optional[int] = None,
    min_version: int = 1,
    max_version: int = 2,
) -> tuple[bool, Optional[str]]:
    """Validate version compatibility.
    
    Args:
        version: Version to validate
        required_version: Specific required version (or None for range)
        min_version: Minimum acceptable version
        max_version: Maximum acceptable version
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if required_version is not None:
        if version != required_version:
            return (
                False,
                f"Version mismatch: expected {required_version}, got {version}",
            )
    
    if version < min_version or version > max_version:
        return (
            False,
            f"Version {version} out of range [{min_version}, {max_version}]",
        )
    
    return True, None


__all__ = [
    "NodeVersionCapability",
    "MeshVersionNegotiation",
    "MeshVersionNegotiator",
    "VersionedGovernanceMetadata",
    "VersionedEndpointMetadata",
    "route_by_version",
    "validate_version_compatibility",
]
