"""Mesh-aware Presence endpoints (CEIT-2.8.5.1).

FastAPI endpoints for mesh topology, node details, routing plans, certification,
and provenance chain visualization.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import (
    SecurityEnvelopeRequest,
    get_current_envelope,
)

from .models import (
    CertificationMetadata,
    CertificationStatus,
    FastlaneMetadata,
    FastlaneStatus,
    MeshNode,
    MeshTopology,
    NodeCapability,
    NodeHealth,
    NodePosture,
    NodeTrustRank,
    ProvenanceSummary,
    RoutingEdge,
    RoutingPlan,
    create_mesh_node,
    create_mesh_topology,
    get_current_mesh_topology,
    set_current_mesh_topology,
)

router = APIRouter(prefix="/api/mesh", tags=["mesh"])

# In-memory mesh topology store (in production, backed by database)
_mesh_topology_store: Dict[str, MeshTopology] = {}


@router.get("/topology")
async def get_mesh_topology(
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get current mesh topology.
    
    Returns:
        Complete mesh topology with all nodes and edges.
    """
    if envelope:
        enforce_permission(envelope, "MONITOR")

    topology = get_current_mesh_topology()

    if not topology:
        # Return empty topology
        topology = create_mesh_topology("topology_default", [])

    return {
        "topology_id": topology.topology_id,
        "nodes": len(topology.nodes),
        "captured_at": topology.captured_at,
        "nodes": [node.to_dict() for node in topology.nodes],
    }


@router.get("/topology/{topology_id}")
async def get_topology_by_id(
    topology_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get specific mesh topology by ID."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    topology = _mesh_topology_store.get(topology_id)

    if not topology:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Topology {topology_id} not found",
        )

    return {
        "topology_id": topology.topology_id,
        "nodes": [node.to_dict() for node in topology.nodes],
        "captured_at": topology.captured_at,
        "topology_hash": topology.compute_hash(),
    }


@router.get("/nodes")
async def list_mesh_nodes(
    health: Optional[str] = Query(None),
    posture: Optional[str] = Query(None),
    trust_rank: Optional[str] = Query(None),
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """List all mesh nodes with optional filtering."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    topology = get_current_mesh_topology()

    if not topology:
        return {"nodes": [], "total": 0}

    nodes = list(topology.nodes)

    # Apply filters
    if health:
        nodes = [n for n in nodes if n.node_health.value == health]
    if posture:
        nodes = [n for n in nodes if n.node_posture.value == posture]
    if trust_rank:
        nodes = [n for n in nodes if n.node_trust_rank.value == trust_rank]

    return {
        "nodes": [node.to_dict() for node in nodes],
        "total": len(nodes),
        "filters": {
            "health": health,
            "posture": posture,
            "trust_rank": trust_rank,
        },
    }


@router.get("/nodes/{node_id}")
async def get_mesh_node(
    node_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get single mesh node details."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    topology = get_current_mesh_topology()

    if not topology:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mesh topology not available",
        )

    node = topology.get_node(node_id)

    if not node:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Node {node_id} not found",
        )

    return node.to_dict()


@router.get("/nodes/{node_id}/routing")
async def get_node_routing(
    node_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get routing edges for a node."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    topology = get_current_mesh_topology()

    if not topology:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mesh topology not available",
        )

    node = topology.get_node(node_id)

    if not node:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Node {node_id} not found",
        )

    return {
        "node_id": node_id,
        "edges_outbound": [
            {
                "source": e.source_node_id,
                "target": e.target_node_id,
                "weight": e.edge_weight,
                "type": e.edge_type,
                "metadata": dict(e.edge_metadata),
            }
            for e in node.routing_edges_outbound
        ],
        "edges_inbound": [
            {
                "source": e.source_node_id,
                "target": e.target_node_id,
                "weight": e.edge_weight,
                "type": e.edge_type,
                "metadata": dict(e.edge_metadata),
            }
            for e in node.routing_edges_inbound
        ],
        "routing_plans": [
            {
                "plan_id": p.plan_id,
                "source": p.source_node_id,
                "target": p.target_node_id,
                "path": list(p.path_nodes),
                "rbac_tier": p.rbac_tier,
            }
            for p in node.routing_plan_cache
        ],
    }


@router.get("/nodes/{node_id}/certification")
async def get_node_certification(
    node_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get certification metadata for a node."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    topology = get_current_mesh_topology()

    if not topology:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mesh topology not available",
        )

    node = topology.get_node(node_id)

    if not node:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Node {node_id} not found",
        )

    if not node.node_certification:
        return {
            "node_id": node_id,
            "certification": None,
        }

    return {
        "node_id": node_id,
        "certification": {
            "certificate_id": node.node_certification.certificate_id,
            "issuer": node.node_certification.issuer_id,
            "subject": node.node_certification.subject_id,
            "status": node.node_certification.status.value,
            "issued_at": node.node_certification.issued_at,
            "expires_at": node.node_certification.expires_at,
            "chain_length": node.node_certification.chain_length,
            "chain_hash": node.node_certification.chain_hash,
        },
    }


@router.get("/nodes/{node_id}/provenance")
async def get_node_provenance(
    node_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get provenance chain summary for a node."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    topology = get_current_mesh_topology()

    if not topology:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mesh topology not available",
        )

    node = topology.get_node(node_id)

    if not node:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Node {node_id} not found",
        )

    if not node.node_provenance:
        return {
            "node_id": node_id,
            "provenance": None,
        }

    return {
        "node_id": node_id,
        "provenance": {
            "chain_id": node.node_provenance.chain_id,
            "chain_length": node.node_provenance.chain_length,
            "earliest_entry": node.node_provenance.earliest_entry,
            "latest_entry": node.node_provenance.latest_entry,
            "entry_types": sorted(node.node_provenance.entry_types),
            "chain_hash": node.node_provenance.chain_hash,
        },
    }


@router.get("/nodes/{node_id}/fastlane")
async def get_node_fastlane(
    node_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get Fastlane cache status for a node."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    topology = get_current_mesh_topology()

    if not topology:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mesh topology not available",
        )

    node = topology.get_node(node_id)

    if not node:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Node {node_id} not found",
        )

    if not node.node_fastlane:
        return {
            "node_id": node_id,
            "fastlane": None,
        }

    return {
        "node_id": node_id,
        "fastlane": {
            "cache_status": node.node_fastlane.cache_status.value,
            "routing_cache_size": node.node_fastlane.routing_cache_size,
            "schema_cache_size": node.node_fastlane.schema_cache_size,
            "envelope_cache_size": node.node_fastlane.envelope_cache_size,
            "certification_cache_size": node.node_fastlane.certification_cache_size,
            "plugin_metadata_cache_size": node.node_fastlane.plugin_metadata_cache_size,
            "provenance_cache_size": node.node_fastlane.provenance_cache_size,
            "cache_hit_rate": node.node_fastlane.cache_hit_rate,
            "last_cache_update": node.node_fastlane.last_cache_update,
        },
    }


@router.get("/nodes/{node_id}/capabilities")
async def get_node_capabilities(
    node_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get capabilities for a node."""
    if envelope:
        enforce_permission(envelope, "MONITOR")

    topology = get_current_mesh_topology()

    if not topology:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mesh topology not available",
        )

    node = topology.get_node(node_id)

    if not node:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Node {node_id} not found",
        )

    return {
        "node_id": node_id,
        "capabilities": [
            {
                "capability_id": c.capability_id,
                "capability_name": c.capability_name,
                "capability_version": c.capability_version,
                "provider_id": c.provider_id,
            }
            for c in node.node_capabilities
        ],
        "total": len(node.node_capabilities),
    }


@router.post("/topology")
async def update_mesh_topology(
    topology_data: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Update mesh topology (admin only)."""
    if envelope:
        enforce_permission(envelope, "ADMIN_ACTION")

    # Parse topology data and update context
    nodes = []
    for node_data in topology_data.get("nodes", []):
        node = _parse_node_data(node_data)
        nodes.append(node)

    topology = create_mesh_topology(
        topology_data.get("topology_id", "topology_updated"),
        nodes,
    )

    set_current_mesh_topology(topology)
    _mesh_topology_store[topology.topology_id] = topology

    return {
        "topology_id": topology.topology_id,
        "nodes_updated": len(nodes),
        "topology_hash": topology.compute_hash(),
    }


# Helper functions

def _parse_node_data(node_data: Dict[str, Any]) -> MeshNode:
    """Parse node data into MeshNode instance."""
    node = create_mesh_node(
        node_id=node_data.get("node_id", "node_unknown"),
        node_name=node_data.get("node_name", "Unknown"),
        node_health=NodeHealth(node_data.get("node_health", "unknown")),
        node_posture=NodePosture(node_data.get("node_posture", "open")),
        node_trust_rank=NodeTrustRank(node_data.get("node_trust_rank", "medium")),
        node_host=node_data.get("node_host", ""),
        node_port=node_data.get("node_port", 0),
    )

    # Parse capabilities
    capabilities = []
    for cap_data in node_data.get("node_capabilities", []):
        cap = NodeCapability(
            capability_id=cap_data.get("capability_id", ""),
            capability_name=cap_data.get("capability_name", ""),
            capability_version=cap_data.get("capability_version", ""),
            provider_id=cap_data.get("provider_id"),
        )
        capabilities.append(cap)

    # Parse routing edges
    edges_out = []
    for edge_data in node_data.get("routing_edges_outbound", []):
        edge = RoutingEdge(
            source_node_id=edge_data.get("source_node_id", ""),
            target_node_id=edge_data.get("target_node_id", ""),
            edge_weight=float(edge_data.get("edge_weight", 1.0)),
            edge_type=edge_data.get("edge_type", "direct"),
            edge_metadata=dict(edge_data.get("edge_metadata", {})),
        )
        edges_out.append(edge)

    # Parse certification if present
    cert_data = node_data.get("node_certification")
    certification = None
    if cert_data:
        certification = CertificationMetadata(
            certificate_id=cert_data.get("certificate_id", ""),
            issuer_id=cert_data.get("issuer_id", ""),
            subject_id=cert_data.get("subject_id", ""),
            status=CertificationStatus(cert_data.get("status", "active")),
            issued_at=cert_data.get("issued_at", ""),
            expires_at=cert_data.get("expires_at", ""),
            chain_length=cert_data.get("chain_length", 0),
            chain_hash=cert_data.get("chain_hash", ""),
        )

    # Parse fastlane if present
    fastlane_data = node_data.get("node_fastlane")
    fastlane = None
    if fastlane_data:
        fastlane = FastlaneMetadata(
            cache_status=FastlaneStatus(fastlane_data.get("cache_status", "cold")),
            routing_cache_size=fastlane_data.get("routing_cache_size", 0),
            schema_cache_size=fastlane_data.get("schema_cache_size", 0),
            envelope_cache_size=fastlane_data.get("envelope_cache_size", 0),
            certification_cache_size=fastlane_data.get("certification_cache_size", 0),
            plugin_metadata_cache_size=fastlane_data.get("plugin_metadata_cache_size", 0),
            provenance_cache_size=fastlane_data.get("provenance_cache_size", 0),
            cache_hit_rate=float(fastlane_data.get("cache_hit_rate", 0.0)),
            last_cache_update=fastlane_data.get("last_cache_update", ""),
        )

    # Reconstruct node with parsed metadata
    return MeshNode(
        node_id=node.node_id,
        node_name=node.node_name,
        node_health=node.node_health,
        node_posture=node.node_posture,
        node_trust_rank=node.node_trust_rank,
        node_capabilities=tuple(capabilities),
        node_schema_version=node_data.get("node_schema_version"),
        node_certification=certification,
        node_fastlane=fastlane,
        routing_edges_outbound=tuple(edges_out),
        node_host=node.node_host,
        node_port=node.node_port,
        node_labels=dict(node_data.get("node_labels", {})),
        last_heartbeat=node_data.get("last_heartbeat", ""),
        created_at=node.created_at,
        updated_at=node_data.get("updated_at", node.updated_at),
    )
