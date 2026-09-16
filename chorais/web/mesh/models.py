"""Mesh-aware Presence UI data models (CEIT-2.8.5.1).

Unified mesh metadata representing distributed system topology, health,
trust, and capabilities.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, FrozenSet, List, Mapping, Optional


class NodeHealth(str, Enum):
    """Node health status."""

    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


class NodePosture(str, Enum):
    """Node security posture."""

    PRODUCTION = "production"
    STAGING = "staging"
    RESTRICTED = "restricted"
    AUDIT = "audit"
    OPEN = "open"


class NodeTrustRank(str, Enum):
    """Node trust ranking."""

    UNTRUSTED = "untrusted"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class CertificationStatus(str, Enum):
    """Certification status."""

    ISSUED = "issued"
    ACTIVE = "active"
    REVOKED = "revoked"
    EXPIRED = "expired"
    SUSPENDED = "suspended"


class FastlaneStatus(str, Enum):
    """Fastlane cache status."""

    WARM = "warm"
    COLD = "cold"
    DEGRADED = "degraded"


@dataclass(frozen=True)
class NodeCapability:
    """Single node capability."""

    capability_id: str
    capability_name: str
    capability_version: str
    provider_id: Optional[str] = None


@dataclass(frozen=True)
class RoutingEdge:
    """Single directed edge in routing graph."""

    source_node_id: str
    target_node_id: str
    edge_weight: float = 1.0
    edge_type: str = "direct"  # direct, fallback, conditional
    edge_metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RoutingPlan:
    """Cached routing plan for source→target."""

    plan_id: str
    source_node_id: str
    target_node_id: str
    path_nodes: tuple[str, ...] = ()  # Ordered path through graph
    plan_hash: str = ""
    graph_hash: str = ""
    ttl_seconds: int = 300
    rbac_tier: str = "default"
    created_at: str = ""


@dataclass(frozen=True)
class CertificationMetadata:
    """Certification chain metadata for node."""

    certificate_id: str
    issuer_id: str
    subject_id: str
    status: CertificationStatus = CertificationStatus.ACTIVE
    issued_at: str = ""
    expires_at: str = ""
    chain_length: int = 0  # Depth in certificate chain
    chain_hash: str = ""


@dataclass(frozen=True)
class FastlaneMetadata:
    """Fastlane cache status for node."""

    cache_status: FastlaneStatus = FastlaneStatus.COLD
    routing_cache_size: int = 0
    schema_cache_size: int = 0
    envelope_cache_size: int = 0
    certification_cache_size: int = 0
    plugin_metadata_cache_size: int = 0
    provenance_cache_size: int = 0
    cache_hit_rate: float = 0.0
    last_cache_update: str = ""


@dataclass(frozen=True)
class ProvenanceEntry:
    """Single entry in provenance chain."""

    entry_id: str
    entry_type: str  # request, response, decision, enforcement
    timestamp_utc: str
    actor_id: Optional[str] = None
    action: Optional[str] = None
    details: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ProvenanceSummary:
    """Summarized provenance chain."""

    chain_id: str
    chain_length: int = 0
    earliest_entry: Optional[str] = None
    latest_entry: Optional[str] = None
    entry_types: FrozenSet[str] = field(default_factory=frozenset)
    chain_hash: str = ""


@dataclass(frozen=True)
class SchemaMetadata:
    """Schema version and compatibility info."""

    schema_version: str
    schema_hash: str
    compatible_versions: tuple[str, ...] = ()
    last_updated: str = ""


@dataclass(frozen=True)
class MeshNode:
    """Complete mesh node metadata."""

    node_id: str
    node_name: str
    node_health: NodeHealth = NodeHealth.UNKNOWN
    node_posture: NodePosture = NodePosture.OPEN
    node_trust_rank: NodeTrustRank = NodeTrustRank.MEDIUM

    # Metadata
    node_capabilities: tuple[NodeCapability, ...] = ()
    node_schema_version: Optional[str] = None
    node_certification: Optional[CertificationMetadata] = None
    node_fastlane: Optional[FastlaneMetadata] = None

    # Routing & topology
    routing_edges_outbound: tuple[RoutingEdge, ...] = ()  # Edges FROM this node
    routing_edges_inbound: tuple[RoutingEdge, ...] = ()  # Edges TO this node
    routing_plan_cache: tuple[RoutingPlan, ...] = ()

    # Audit trails
    node_provenance: Optional[ProvenanceSummary] = None

    # Metadata
    node_host: str = ""
    node_port: int = 0
    node_labels: Dict[str, str] = field(default_factory=dict)
    last_heartbeat: str = ""
    created_at: str = ""
    updated_at: str = ""

    def to_dict(self, include_hash: bool = True) -> Dict[str, Any]:
        """Serialize to deterministic dict."""
        result = {
            "node_id": self.node_id,
            "node_name": self.node_name,
            "node_health": self.node_health.value,
            "node_posture": self.node_posture.value,
            "node_trust_rank": self.node_trust_rank.value,
            "node_capabilities": [
                {
                    "capability_id": c.capability_id,
                    "capability_name": c.capability_name,
                    "capability_version": c.capability_version,
                    "provider_id": c.provider_id,
                }
                for c in self.node_capabilities
            ],
            "node_schema_version": self.node_schema_version,
            "node_certification": (
                {
                    "certificate_id": self.node_certification.certificate_id,
                    "issuer_id": self.node_certification.issuer_id,
                    "subject_id": self.node_certification.subject_id,
                    "status": self.node_certification.status.value,
                    "issued_at": self.node_certification.issued_at,
                    "expires_at": self.node_certification.expires_at,
                    "chain_length": self.node_certification.chain_length,
                    "chain_hash": self.node_certification.chain_hash,
                }
                if self.node_certification
                else None
            ),
            "node_fastlane": (
                {
                    "cache_status": self.node_fastlane.cache_status.value,
                    "routing_cache_size": self.node_fastlane.routing_cache_size,
                    "schema_cache_size": self.node_fastlane.schema_cache_size,
                    "envelope_cache_size": self.node_fastlane.envelope_cache_size,
                    "certification_cache_size": self.node_fastlane.certification_cache_size,
                    "plugin_metadata_cache_size": self.node_fastlane.plugin_metadata_cache_size,
                    "provenance_cache_size": self.node_fastlane.provenance_cache_size,
                    "cache_hit_rate": self.node_fastlane.cache_hit_rate,
                    "last_cache_update": self.node_fastlane.last_cache_update,
                }
                if self.node_fastlane
                else None
            ),
            "routing_edges_outbound": [
                {
                    "source_node_id": e.source_node_id,
                    "target_node_id": e.target_node_id,
                    "edge_weight": e.edge_weight,
                    "edge_type": e.edge_type,
                    "edge_metadata": dict(e.edge_metadata),
                }
                for e in self.routing_edges_outbound
            ],
            "routing_edges_inbound": [
                {
                    "source_node_id": e.source_node_id,
                    "target_node_id": e.target_node_id,
                    "edge_weight": e.edge_weight,
                    "edge_type": e.edge_type,
                    "edge_metadata": dict(e.edge_metadata),
                }
                for e in self.routing_edges_inbound
            ],
            "node_provenance": (
                {
                    "chain_id": self.node_provenance.chain_id,
                    "chain_length": self.node_provenance.chain_length,
                    "earliest_entry": self.node_provenance.earliest_entry,
                    "latest_entry": self.node_provenance.latest_entry,
                    "entry_types": sorted(self.node_provenance.entry_types),
                    "chain_hash": self.node_provenance.chain_hash,
                }
                if self.node_provenance
                else None
            ),
            "node_host": self.node_host,
            "node_port": self.node_port,
            "node_labels": dict(self.node_labels),
            "last_heartbeat": self.last_heartbeat,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

        if include_hash:
            result["deterministic_hash"] = self.compute_hash()

        return result

    def compute_hash(self) -> str:
        """Compute deterministic hash of mesh node."""
        payload = json.dumps(
            self.to_dict(include_hash=False),
            sort_keys=True,
            separators=(",", ":"),
            default=str,
        )
        return hashlib.sha256(payload.encode()).hexdigest()


@dataclass(frozen=True)
class MeshTopology:
    """Complete mesh topology snapshot."""

    topology_id: str
    nodes: tuple[MeshNode, ...] = ()
    nodes_by_id: Mapping[str, MeshNode] = field(default_factory=dict)
    captured_at: str = ""
    topology_hash: str = ""

    def compute_hash(self) -> str:
        """Compute deterministic hash of topology."""
        node_hashes = sorted(node.compute_hash() for node in self.nodes)
        payload = json.dumps(
            {"nodes": node_hashes, "topology_id": self.topology_id},
            sort_keys=True,
            separators=(",", ":"),
        )
        return hashlib.sha256(payload.encode()).hexdigest()

    def get_node(self, node_id: str) -> Optional[MeshNode]:
        """Get node by ID."""
        if isinstance(self.nodes_by_id, dict):
            return self.nodes_by_id.get(node_id)
        return None


# Global mesh context (for middleware/context management)
_current_mesh_context: Optional[MeshTopology] = None


def get_current_mesh_topology() -> Optional[MeshTopology]:
    """Get current mesh topology from context."""
    return _current_mesh_context


def set_current_mesh_topology(topology: MeshTopology) -> None:
    """Set current mesh topology in context."""
    global _current_mesh_context
    _current_mesh_context = topology


def clear_current_mesh_topology() -> None:
    """Clear current mesh topology from context."""
    global _current_mesh_context
    _current_mesh_context = None


def create_mesh_node(
    node_id: str,
    node_name: str,
    *,
    node_health: NodeHealth = NodeHealth.UNKNOWN,
    node_posture: NodePosture = NodePosture.OPEN,
    node_trust_rank: NodeTrustRank = NodeTrustRank.MEDIUM,
    node_host: str = "",
    node_port: int = 0,
) -> MeshNode:
    """Factory function to create mesh node with defaults."""
    return MeshNode(
        node_id=node_id,
        node_name=node_name,
        node_health=node_health,
        node_posture=node_posture,
        node_trust_rank=node_trust_rank,
        node_host=node_host,
        node_port=node_port,
        created_at=datetime.now(timezone.utc).isoformat(),
        updated_at=datetime.now(timezone.utc).isoformat(),
    )


def create_mesh_topology(
    topology_id: str,
    nodes: List[MeshNode],
) -> MeshTopology:
    """Factory function to create mesh topology."""
    nodes_by_id = {node.node_id: node for node in nodes}
    return MeshTopology(
        topology_id=topology_id,
        nodes=tuple(nodes),
        nodes_by_id=nodes_by_id,
        captured_at=datetime.now(timezone.utc).isoformat(),
        topology_hash="",  # Will be computed on first access
    )
