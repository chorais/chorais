"""
Distributed Routing Layer (CEIT-2.7.1)

Core routing primitives for distributed backend:
- RouteNode: Frozen dataclass representing a node in the routing graph
- RouteEdge: Frozen dataclass representing connection between nodes
- RouteGraph: Immutable routing graph with deterministic ordering
- RoutePlan: Frozen multi-hop routing plan with provenance

All primitives are:
- JSON-serializable
- Deterministic (canonical ordering)
- Replayable (monotonic timestamps, integrity hashing)
- Auditable (provenance tracking)
"""

import json
import hashlib
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Any, Set, Tuple
from enum import Enum
from datetime import datetime
import time


class NodeType(str, Enum):
    """Node types in distributed routing"""
    COORDINATOR = "coordinator"
    EXECUTOR = "executor"
    GATEWAY = "gateway"
    CACHE = "cache"
    WITNESS = "witness"
    BOOTSTRAP = "bootstrap"


class EdgeType(str, Enum):
    """Edge types representing connection semantics"""
    PRIMARY = "primary"  # Direct execution path
    FALLBACK = "fallback"  # Backup path if primary fails
    DELEGATION = "delegation"  # Request forwarded to another node
    CACHE_HIT = "cache_hit"  # Response from cache
    GOVERNANCE_CHECK = "governance_check"  # Governance verification


class RouteDecisionReason(str, Enum):
    """Reasons for routing decisions"""
    CAPABILITY_MATCH = "capability_match"
    LATENCY_OPTIMAL = "latency_optimal"
    TRUST_RANK = "trust_rank"
    POSTURE_COMPLIANT = "posture_compliant"
    GOVERNANCE_APPROVED = "governance_approved"
    RBAC_PERMITTED = "rbac_permitted"
    REGISTRY_AVAILABLE = "registry_available"
    FALLBACK_REQUIRED = "fallback_required"
    PARTITION_RECOVERY = "partition_recovery"


class RoutingStatus(str, Enum):
    """Status of routing execution"""
    PENDING = "pending"
    EXECUTING = "executing"
    SUCCESS = "success"
    FALLBACK = "fallback"
    FAILED = "failed"
    GOVERNANCE_DENIED = "governance_denied"
    RBAC_DENIED = "rbac_denied"


@dataclass(frozen=True)
class RouteNode:
    """
    Immutable node in distributed routing graph.
    
    Represents a physical or logical node capable of executing workloads.
    """
    node_id: str  # Unique node identifier
    node_type: NodeType  # Type of node
    hostname: str  # Hostname or IP
    port: int  # Listen port
    region: str  # Geographic region
    zone: str  # Availability zone
    
    # Scoring inputs
    latency_ms: float  # Network latency to this node (milliseconds)
    reliability_score: float  # 0-1.0: historical reliability
    trust_rank: float  # 0-1.0: trust rank score
    posture_score: float  # 0-1.0: safety posture compliance
    capability_match_score: float  # 0-1.0: capability match to request
    governance_compliance_score: float  # 0-1.0: governance policy compliance
    
    # Metadata
    capabilities: Tuple[str, ...] = field(default_factory=tuple)  # Sorted capabilities
    required_roles: Tuple[str, ...] = field(default_factory=tuple)  # Sorted RBAC roles
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    # Timestamps
    discovered_at: str = ""  # ISO timestamp when node was discovered
    heartbeat_at: str = ""  # ISO timestamp of last heartbeat
    
    def __post_init__(self):
        """Validate node consistency"""
        if not (0 <= self.reliability_score <= 1.0):
            raise ValueError(f"reliability_score must be 0-1.0, got {self.reliability_score}")
        if not (0 <= self.trust_rank <= 1.0):
            raise ValueError(f"trust_rank must be 0-1.0, got {self.trust_rank}")
        if not (0 <= self.posture_score <= 1.0):
            raise ValueError(f"posture_score must be 0-1.0, got {self.posture_score}")
        if not (0 <= self.capability_match_score <= 1.0):
            raise ValueError(f"capability_match_score must be 0-1.0, got {self.capability_match_score}")
        if not (0 <= self.governance_compliance_score <= 1.0):
            raise ValueError(f"governance_compliance_score must be 0-1.0, got {self.governance_compliance_score}")

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary (preserves ordering)"""
        return asdict(self)

    def to_json(self) -> str:
        """Serialize to JSON with deterministic ordering"""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))

    def get_integrity_hash(self) -> str:
        """Get SHA-256 integrity hash"""
        return hashlib.sha256(self.to_json().encode()).hexdigest()

    @property
    def composite_score(self) -> float:
        """
        Compute composite routing score.
        
        Weights:
        - Capability match: 30% (most important)
        - Trust rank: 25%
        - Governance compliance: 20%
        - Posture: 15%
        - Reliability: 10%
        """
        return (
            0.30 * self.capability_match_score +
            0.25 * self.trust_rank +
            0.20 * self.governance_compliance_score +
            0.15 * self.posture_score +
            0.10 * self.reliability_score
        )


@dataclass(frozen=True)
class RouteEdge:
    """
    Immutable edge in distributed routing graph.
    
    Represents a connection between two nodes with metadata about the path.
    """
    source_id: str  # Source node ID
    destination_id: str  # Destination node ID
    edge_type: EdgeType  # Type of connection
    
    # Edge metadata
    latency_ms: float  # Edge latency (milliseconds)
    throughput_mbps: float  # Edge throughput (Mbps)
    reliability_score: float  # 0-1.0: edge reliability
    
    # Decision metadata
    decision_reason: RouteDecisionReason  # Why this edge was chosen
    decision_score: float  # 0-1.0: confidence score for this decision
    
    # Fallback information
    is_fallback: bool = False  # True if this is a fallback edge
    fallback_reason: Optional[str] = None  # Why fallback is needed
    
    # Metadata
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    # Timestamps
    created_at: str = ""  # ISO timestamp when edge was created
    
    def __post_init__(self):
        """Validate edge consistency"""
        if not (0 <= self.reliability_score <= 1.0):
            raise ValueError(f"reliability_score must be 0-1.0, got {self.reliability_score}")
        if not (0 <= self.decision_score <= 1.0):
            raise ValueError(f"decision_score must be 0-1.0, got {self.decision_score}")

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary"""
        return asdict(self)

    def to_json(self) -> str:
        """Serialize to JSON with deterministic ordering"""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))

    def get_integrity_hash(self) -> str:
        """Get SHA-256 integrity hash"""
        return hashlib.sha256(self.to_json().encode()).hexdigest()


@dataclass(frozen=True)
class RouteGraph:
    """
    Immutable distributed routing graph.
    
    Represents the complete snapshot of available nodes and connections.
    """
    graph_id: str  # Unique graph identifier
    version: str  # Semantic version
    
    # Nodes and edges (stored as sorted lists for determinism)
    nodes: Tuple[RouteNode, ...] = field(default_factory=tuple)
    edges: Tuple[RouteEdge, ...] = field(default_factory=tuple)
    
    # Metadata
    nodes_by_id: Dict[str, RouteNode] = field(default_factory=dict, repr=False)
    edges_by_source: Dict[str, List[RouteEdge]] = field(default_factory=dict, repr=False)
    
    # Registry integration
    registry_snapshot_id: str = ""  # ID of registry snapshot used
    registry_timestamp: str = ""  # When registry was snapshotted
    
    # Governance and RBAC
    governance_version: str = ""  # Governance policy version
    rbac_version: str = ""  # RBAC policy version
    
    # Timestamps
    created_at: str = ""  # ISO timestamp
    expires_at: str = ""  # When this graph snapshot expires
    
    # Provenance
    provenance_id: str = ""  # Provenance event ID for graph creation
    
    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary (minimal, excludes computed indexes)"""
        return {
            "graph_id": self.graph_id,
            "version": self.version,
            "nodes": [n.to_dict() for n in sorted(self.nodes, key=lambda n: n.node_id)],
            "edges": [e.to_dict() for e in sorted(self.edges, key=lambda e: (e.source_id, e.destination_id))],
            "registry_snapshot_id": self.registry_snapshot_id,
            "registry_timestamp": self.registry_timestamp,
            "governance_version": self.governance_version,
            "rbac_version": self.rbac_version,
            "created_at": self.created_at,
            "expires_at": self.expires_at,
            "provenance_id": self.provenance_id,
        }

    def to_json(self) -> str:
        """Serialize to JSON with deterministic ordering"""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))

    def get_integrity_hash(self) -> str:
        """Get SHA-256 integrity hash"""
        return hashlib.sha256(self.to_json().encode()).hexdigest()

    def get_node(self, node_id: str) -> Optional[RouteNode]:
        """Get node by ID (O(1) lookup)"""
        return self.nodes_by_id.get(node_id)

    def get_outgoing_edges(self, node_id: str) -> List[RouteEdge]:
        """Get all outgoing edges from a node"""
        return self.edges_by_source.get(node_id, [])

    def is_expired(self) -> bool:
        """Check if graph snapshot has expired"""
        if not self.expires_at:
            return False
        try:
            expires = datetime.fromisoformat(self.expires_at)
            return datetime.utcnow() > expires
        except (ValueError, TypeError):
            return False


@dataclass(frozen=True)
class RoutePlanStep:
    """
    Single step in a routing plan.
    
    Represents one hop in the multi-hop execution plan.
    """
    step_id: int  # Sequential step number (0-indexed)
    source_node_id: str  # Source node for this step
    destination_node_id: str  # Target node for this step
    edge_type: EdgeType  # Type of connection
    
    # Decision metadata
    routing_reasons: Tuple[RouteDecisionReason, ...] = field(default_factory=tuple)
    decision_score: float = 0.0  # Composite routing score
    
    # Execution metadata
    timeout_ms: int = 30000  # Timeout for this step
    retry_count: int = 0  # Number of retries allowed
    
    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary"""
        return asdict(self)


@dataclass(frozen=True)
class RoutePlan:
    """
    Complete multi-hop routing plan for a request.
    
    Frozen, immutable, JSON-serializable, and replayable.
    """
    plan_id: str  # Unique plan identifier
    version: str = "1.0.0"  # Plan version
    
    # Request context
    request_id: str = ""  # Original request ID
    user_id: str = ""  # User making request
    user_roles: Tuple[str, ...] = field(default_factory=tuple)  # User's RBAC roles (sorted)
    
    # Primary plan (primary path)
    primary_steps: Tuple[RoutePlanStep, ...] = field(default_factory=tuple)
    
    # Fallback plan (if primary fails)
    fallback_steps: Tuple[RoutePlanStep, ...] = field(default_factory=tuple)
    
    # Metadata
    capability_requirement: str = ""  # Capability needed
    required_roles: Tuple[str, ...] = field(default_factory=tuple)  # Required roles (sorted)
    
    # Governance and RBAC
    governance_approved: bool = False  # Governance pre-check passed
    rbac_approved: bool = False  # RBAC pre-check passed
    
    # Routing metadata
    graph_version: str = ""  # Routing graph version used
    registry_snapshot_id: str = ""  # Registry snapshot ID
    governance_version: str = ""  # Governance version
    
    # Timestamps
    created_at: str = ""  # ISO timestamp
    expires_at: str = ""  # When plan expires
    
    # Provenance
    provenance_id: str = ""  # Provenance event ID for plan creation
    provenance_chain: List[str] = field(default_factory=list)  # Chain of provenance events
    
    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary"""
        return {
            "plan_id": self.plan_id,
            "version": self.version,
            "request_id": self.request_id,
            "user_id": self.user_id,
            "user_roles": list(self.user_roles),
            "primary_steps": [s.to_dict() for s in self.primary_steps],
            "fallback_steps": [s.to_dict() for s in self.fallback_steps],
            "capability_requirement": self.capability_requirement,
            "required_roles": list(self.required_roles),
            "governance_approved": self.governance_approved,
            "rbac_approved": self.rbac_approved,
            "graph_version": self.graph_version,
            "registry_snapshot_id": self.registry_snapshot_id,
            "governance_version": self.governance_version,
            "created_at": self.created_at,
            "expires_at": self.expires_at,
            "provenance_id": self.provenance_id,
            "provenance_chain": self.provenance_chain,
        }

    def to_json(self) -> str:
        """Serialize to JSON with deterministic ordering"""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))

    def get_integrity_hash(self) -> str:
        """Get SHA-256 integrity hash"""
        return hashlib.sha256(self.to_json().encode()).hexdigest()

    def is_expired(self) -> bool:
        """Check if plan has expired"""
        if not self.expires_at:
            return False
        try:
            expires = datetime.fromisoformat(self.expires_at)
            return datetime.utcnow() > expires
        except (ValueError, TypeError):
            return False

    def get_primary_path_length(self) -> int:
        """Get length of primary routing path"""
        return len(self.primary_steps)

    def get_fallback_path_length(self) -> int:
        """Get length of fallback routing path"""
        return len(self.fallback_steps)

    def has_fallback(self) -> bool:
        """Check if fallback plan is defined"""
        return len(self.fallback_steps) > 0


# Helper functions for deterministic ordering

def sort_nodes(nodes: List[RouteNode]) -> List[RouteNode]:
    """Sort nodes deterministically by node_id"""
    return sorted(nodes, key=lambda n: n.node_id)


def sort_edges(edges: List[RouteEdge]) -> List[RouteEdge]:
    """Sort edges deterministically"""
    return sorted(edges, key=lambda e: (e.source_id, e.destination_id, e.edge_type))


def sort_roles(roles: List[str]) -> Tuple[str, ...]:
    """Sort RBAC roles deterministically"""
    return tuple(sorted(roles))
