"""Mesh adapter bridging backend subsystems (CEIT-2.8.5.1).

Converts between mesh metadata and routing, schema, certification, fastlane,
and provenance formats.
"""

from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Tuple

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
    ProvenanceEntry,
    ProvenanceSummary,
    RoutingEdge,
    RoutingPlan,
    SchemaMetadata,
    create_mesh_node,
    create_mesh_topology,
)


class MeshAdapter:
    """Unified adapter for mesh↔subsystem data conversion."""

    @staticmethod
    def mesh_node_from_distributed(
        node_data: Mapping[str, Any],
        *,
        certification_metadata: Optional[Dict[str, Any]] = None,
        fastlane_metadata: Optional[Dict[str, Any]] = None,
        provenance_metadata: Optional[Dict[str, Any]] = None,
        routing_metadata: Optional[Dict[str, Any]] = None,
    ) -> MeshNode:
        """Convert distributed node data to mesh node."""
        node = create_mesh_node(
            node_id=str(node_data.get("node_id", "")),
            node_name=str(node_data.get("node_name", "")),
            node_health=NodeHealth(node_data.get("node_health", "unknown")),
            node_posture=NodePosture(node_data.get("node_posture", "open")),
            node_trust_rank=NodeTrustRank(node_data.get("node_trust_rank", "medium")),
            node_host=str(node_data.get("node_host", "")),
            node_port=int(node_data.get("node_port", 0)),
        )

        # Parse capabilities
        capabilities = []
        for cap in node_data.get("capabilities", []):
            capabilities.append(
                NodeCapability(
                    capability_id=str(cap.get("capability_id", "")),
                    capability_name=str(cap.get("capability_name", "")),
                    capability_version=str(cap.get("capability_version", "")),
                    provider_id=cap.get("provider_id"),
                )
            )

        # Parse routing
        edges_out = []
        if routing_metadata:
            for edge in routing_metadata.get("edges_outbound", []):
                edges_out.append(
                    RoutingEdge(
                        source_node_id=str(edge.get("source", "")),
                        target_node_id=str(edge.get("target", "")),
                        edge_weight=float(edge.get("weight", 1.0)),
                        edge_type=str(edge.get("type", "direct")),
                        edge_metadata=dict(edge.get("metadata", {})),
                    )
                )

        # Parse certification
        certification = None
        if certification_metadata:
            certification = CertificationMetadata(
                certificate_id=str(certification_metadata.get("certificate_id", "")),
                issuer_id=str(certification_metadata.get("issuer_id", "")),
                subject_id=str(certification_metadata.get("subject_id", "")),
                status=CertificationStatus(
                    certification_metadata.get("status", "active")
                ),
                issued_at=str(certification_metadata.get("issued_at", "")),
                expires_at=str(certification_metadata.get("expires_at", "")),
                chain_length=int(certification_metadata.get("chain_length", 0)),
                chain_hash=str(certification_metadata.get("chain_hash", "")),
            )

        # Parse fastlane
        fastlane = None
        if fastlane_metadata:
            fastlane = FastlaneMetadata(
                cache_status=FastlaneStatus(fastlane_metadata.get("cache_status", "cold")),
                routing_cache_size=int(fastlane_metadata.get("routing_cache_size", 0)),
                schema_cache_size=int(fastlane_metadata.get("schema_cache_size", 0)),
                envelope_cache_size=int(fastlane_metadata.get("envelope_cache_size", 0)),
                certification_cache_size=int(
                    fastlane_metadata.get("certification_cache_size", 0)
                ),
                plugin_metadata_cache_size=int(
                    fastlane_metadata.get("plugin_metadata_cache_size", 0)
                ),
                provenance_cache_size=int(
                    fastlane_metadata.get("provenance_cache_size", 0)
                ),
                cache_hit_rate=float(fastlane_metadata.get("cache_hit_rate", 0.0)),
                last_cache_update=str(fastlane_metadata.get("last_cache_update", "")),
            )

        # Parse provenance
        provenance = None
        if provenance_metadata:
            provenance = ProvenanceSummary(
                chain_id=str(provenance_metadata.get("chain_id", "")),
                chain_length=int(provenance_metadata.get("chain_length", 0)),
                earliest_entry=provenance_metadata.get("earliest_entry"),
                latest_entry=provenance_metadata.get("latest_entry"),
                entry_types=frozenset(provenance_metadata.get("entry_types", [])),
                chain_hash=str(provenance_metadata.get("chain_hash", "")),
            )

        # Reconstruct node with all metadata
        return MeshNode(
            node_id=node.node_id,
            node_name=node.node_name,
            node_health=node.node_health,
            node_posture=node.node_posture,
            node_trust_rank=node.node_trust_rank,
            node_capabilities=tuple(capabilities),
            node_schema_version=node_data.get("schema_version"),
            node_certification=certification,
            node_fastlane=fastlane,
            routing_edges_outbound=tuple(edges_out),
            node_host=node.node_host,
            node_port=node.node_port,
            node_labels=dict(node_data.get("labels", {})),
            last_heartbeat=str(node_data.get("last_heartbeat", "")),
            created_at=node.created_at,
            updated_at=str(node_data.get("updated_at", node.updated_at)),
            node_provenance=provenance,
        )

    @staticmethod
    def mesh_to_routing_format(
        mesh_node: MeshNode,
    ) -> Dict[str, Any]:
        """Convert mesh node to routing format."""
        return {
            "node_id": mesh_node.node_id,
            "edges_outbound": [
                {
                    "source": e.source_node_id,
                    "target": e.target_node_id,
                    "weight": e.edge_weight,
                    "type": e.edge_type,
                    "metadata": dict(e.edge_metadata),
                }
                for e in mesh_node.routing_edges_outbound
            ],
            "edges_inbound": [
                {
                    "source": e.source_node_id,
                    "target": e.target_node_id,
                    "weight": e.edge_weight,
                    "type": e.edge_type,
                    "metadata": dict(e.edge_metadata),
                }
                for e in mesh_node.routing_edges_inbound
            ],
            "routing_plans": [
                {
                    "plan_id": p.plan_id,
                    "source": p.source_node_id,
                    "target": p.target_node_id,
                    "path": list(p.path_nodes),
                    "rbac_tier": p.rbac_tier,
                }
                for p in mesh_node.routing_plan_cache
            ],
        }

    @staticmethod
    def mesh_to_certification_format(
        mesh_node: MeshNode,
    ) -> Dict[str, Any]:
        """Convert mesh node to certification format."""
        if not mesh_node.node_certification:
            return {
                "node_id": mesh_node.node_id,
                "certification": None,
            }

        return {
            "node_id": mesh_node.node_id,
            "certification": {
                "certificate_id": mesh_node.node_certification.certificate_id,
                "issuer": mesh_node.node_certification.issuer_id,
                "subject": mesh_node.node_certification.subject_id,
                "status": mesh_node.node_certification.status.value,
                "issued_at": mesh_node.node_certification.issued_at,
                "expires_at": mesh_node.node_certification.expires_at,
                "chain_length": mesh_node.node_certification.chain_length,
                "chain_hash": mesh_node.node_certification.chain_hash,
            },
        }

    @staticmethod
    def mesh_to_fastlane_format(
        mesh_node: MeshNode,
    ) -> Dict[str, Any]:
        """Convert mesh node to Fastlane cache format."""
        if not mesh_node.node_fastlane:
            return {
                "node_id": mesh_node.node_id,
                "fastlane": None,
            }

        return {
            "node_id": mesh_node.node_id,
            "fastlane": {
                "cache_status": mesh_node.node_fastlane.cache_status.value,
                "routing_cache_size": mesh_node.node_fastlane.routing_cache_size,
                "schema_cache_size": mesh_node.node_fastlane.schema_cache_size,
                "envelope_cache_size": mesh_node.node_fastlane.envelope_cache_size,
                "certification_cache_size": mesh_node.node_fastlane.certification_cache_size,
                "plugin_metadata_cache_size": mesh_node.node_fastlane.plugin_metadata_cache_size,
                "provenance_cache_size": mesh_node.node_fastlane.provenance_cache_size,
                "cache_hit_rate": mesh_node.node_fastlane.cache_hit_rate,
                "last_cache_update": mesh_node.node_fastlane.last_cache_update,
            },
        }

    @staticmethod
    def mesh_to_provenance_format(
        mesh_node: MeshNode,
    ) -> Dict[str, Any]:
        """Convert mesh node to provenance format."""
        if not mesh_node.node_provenance:
            return {
                "node_id": mesh_node.node_id,
                "provenance": None,
            }

        return {
            "node_id": mesh_node.node_id,
            "provenance": {
                "chain_id": mesh_node.node_provenance.chain_id,
                "chain_length": mesh_node.node_provenance.chain_length,
                "earliest_entry": mesh_node.node_provenance.earliest_entry,
                "latest_entry": mesh_node.node_provenance.latest_entry,
                "entry_types": sorted(mesh_node.node_provenance.entry_types),
                "chain_hash": mesh_node.node_provenance.chain_hash,
            },
        }

    @staticmethod
    def mesh_to_schema_format(
        mesh_node: MeshNode,
    ) -> Dict[str, Any]:
        """Convert mesh node to schema format."""
        return {
            "node_id": mesh_node.node_id,
            "schema_version": mesh_node.node_schema_version,
            "capabilities": [
                {
                    "capability_id": c.capability_id,
                    "capability_name": c.capability_name,
                    "capability_version": c.capability_version,
                    "provider_id": c.provider_id,
                }
                for c in mesh_node.node_capabilities
            ],
        }

    @staticmethod
    def enforcement_context_from_mesh(
        mesh_node: MeshNode,
    ) -> Dict[str, Any]:
        """Extract enforcement context from mesh node for RBAC/security."""
        return {
            "node_id": mesh_node.node_id,
            "node_posture": mesh_node.node_posture.value,
            "node_trust_rank": mesh_node.node_trust_rank.value,
            "certification_status": (
                mesh_node.node_certification.status.value
                if mesh_node.node_certification
                else None
            ),
            "certification_active": (
                mesh_node.node_certification.status == CertificationStatus.ACTIVE
                if mesh_node.node_certification
                else False
            ),
            "health_status": mesh_node.node_health.value,
        }

    @staticmethod
    def topology_to_routing_graph(
        topology: MeshTopology,
    ) -> Dict[str, Any]:
        """Convert mesh topology to routing graph format."""
        nodes_dict = {}
        edges = []

        for node in topology.nodes:
            nodes_dict[node.node_id] = {
                "id": node.node_id,
                "name": node.node_name,
                "health": node.node_health.value,
                "posture": node.node_posture.value,
                "trust": node.node_trust_rank.value,
            }

            for edge in node.routing_edges_outbound:
                edges.append(
                    {
                        "source": edge.source_node_id,
                        "target": edge.target_node_id,
                        "weight": edge.edge_weight,
                        "type": edge.edge_type,
                    }
                )

        return {
            "topology_id": topology.topology_id,
            "nodes": nodes_dict,
            "edges": edges,
            "captured_at": topology.captured_at,
            "topology_hash": topology.compute_hash(),
        }


# Global adapter instance
_mesh_adapter = MeshAdapter()


def get_mesh_adapter() -> MeshAdapter:
    """Get global mesh adapter instance."""
    return _mesh_adapter
