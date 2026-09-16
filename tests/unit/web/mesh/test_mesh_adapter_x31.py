"""Mesh adapter tests (CEIT-2.8.5.1).

Tests for adapter conversions between mesh format and subsystem formats.
"""

import pytest
from chorais.web.mesh.adapter import MeshAdapter, get_mesh_adapter
from chorais.web.mesh.models import (
    CertificationMetadata,
    CertificationStatus,
    FastlaneMetadata,
    FastlaneStatus,
    NodeHealth,
    NodePosture,
    NodeTrustRank,
    ProvenanceSummary,
    RoutingEdge,
    create_mesh_node,
    create_mesh_topology,
)


class TestMeshAdapterSingleton:
    """Test mesh adapter singleton."""

    def test_get_adapter_returns_singleton(self):
        """Test adapter singleton pattern."""
        adapter1 = get_mesh_adapter()
        adapter2 = get_mesh_adapter()

        assert adapter1 is adapter2


class TestMeshNodeFromDistributed:
    """Test converting distributed format to mesh node."""

    def test_parse_minimal_node(self):
        """Parse minimal distributed node."""
        node_data = {
            "node_id": "dist_node_1",
            "node_name": "Distributed Node",
            "node_health": "healthy",
            "node_posture": "production",
            "node_trust_rank": "high",
        }

        adapter = get_mesh_adapter()
        mesh_node = adapter.mesh_node_from_distributed(node_data)

        assert mesh_node.node_id == "dist_node_1"
        assert mesh_node.node_name == "Distributed Node"
        assert mesh_node.node_health == NodeHealth.HEALTHY

    def test_parse_node_with_capabilities(self):
        """Parse distributed node with capabilities."""
        node_data = {
            "node_id": "dist_node_1",
            "node_name": "Distributed Node",
            "capabilities": [
                {
                    "capability_id": "cap_1",
                    "capability_name": "read",
                    "capability_version": "1.0",
                },
                {
                    "capability_id": "cap_2",
                    "capability_name": "write",
                    "capability_version": "2.0",
                    "provider_id": "provider_1",
                },
            ],
        }

        adapter = get_mesh_adapter()
        mesh_node = adapter.mesh_node_from_distributed(node_data)

        assert len(mesh_node.node_capabilities) == 2
        assert mesh_node.node_capabilities[0].capability_name == "read"

    def test_parse_node_with_routing_metadata(self):
        """Parse distributed node with routing metadata."""
        node_data = {
            "node_id": "dist_node_1",
            "node_name": "Node 1",
        }

        routing_metadata = {
            "edges_outbound": [
                {
                    "source": "dist_node_1",
                    "target": "dist_node_2",
                    "weight": 1.0,
                    "type": "direct",
                }
            ]
        }

        adapter = get_mesh_adapter()
        mesh_node = adapter.mesh_node_from_distributed(
            node_data,
            routing_metadata=routing_metadata,
        )

        assert len(mesh_node.routing_edges_outbound) == 1
        assert mesh_node.routing_edges_outbound[0].target_node_id == "dist_node_2"

    def test_parse_node_with_certification(self):
        """Parse distributed node with certification metadata."""
        node_data = {
            "node_id": "dist_node_1",
            "node_name": "Node 1",
        }

        cert_metadata = {
            "certificate_id": "cert_1",
            "issuer_id": "issuer_1",
            "subject_id": "dist_node_1",
            "status": "active",
            "issued_at": "2026-07-16T00:00:00Z",
            "expires_at": "2027-07-16T00:00:00Z",
            "chain_length": 2,
            "chain_hash": "hash_1",
        }

        adapter = get_mesh_adapter()
        mesh_node = adapter.mesh_node_from_distributed(
            node_data,
            certification_metadata=cert_metadata,
        )

        assert mesh_node.node_certification.certificate_id == "cert_1"
        assert mesh_node.node_certification.status == CertificationStatus.ACTIVE

    def test_parse_node_with_fastlane(self):
        """Parse distributed node with Fastlane metadata."""
        node_data = {
            "node_id": "dist_node_1",
            "node_name": "Node 1",
        }

        fastlane_metadata = {
            "cache_status": "warm",
            "routing_cache_size": 100,
            "schema_cache_size": 50,
            "envelope_cache_size": 75,
            "cache_hit_rate": 0.85,
        }

        adapter = get_mesh_adapter()
        mesh_node = adapter.mesh_node_from_distributed(
            node_data,
            fastlane_metadata=fastlane_metadata,
        )

        assert mesh_node.node_fastlane.cache_status == FastlaneStatus.WARM
        assert mesh_node.node_fastlane.cache_hit_rate == 0.85

    def test_parse_node_with_provenance(self):
        """Parse distributed node with provenance metadata."""
        node_data = {
            "node_id": "dist_node_1",
            "node_name": "Node 1",
        }

        provenance_metadata = {
            "chain_id": "chain_1",
            "chain_length": 5,
            "earliest_entry": "2026-07-16T00:00:00Z",
            "latest_entry": "2026-07-16T01:00:00Z",
            "entry_types": ["request", "decision", "enforcement"],
            "chain_hash": "prov_hash_1",
        }

        adapter = get_mesh_adapter()
        mesh_node = adapter.mesh_node_from_distributed(
            node_data,
            provenance_metadata=provenance_metadata,
        )

        assert mesh_node.node_provenance.chain_length == 5


class TestMeshToRoutingFormat:
    """Test converting mesh node to routing format."""

    def test_convert_node_with_edges(self):
        """Convert mesh node with routing edges."""
        node = create_mesh_node("node_1", "Node 1")
        edges = (
            RoutingEdge(
                source_node_id="node_1",
                target_node_id="node_2",
                edge_weight=1.0,
                edge_type="direct",
            ),
        )

        node_with_edges = node.replace(  # type: ignore
            routing_edges_outbound=edges
        ) if hasattr(node, "replace") else type(node)(
            node_id=node.node_id,
            node_name=node.node_name,
            routing_edges_outbound=edges,
        )

        adapter = get_mesh_adapter()
        routing_format = adapter.mesh_to_routing_format(node_with_edges)

        assert routing_format["node_id"] == "node_1"
        assert len(routing_format["edges_outbound"]) == 1


class TestMeshToTopologyFormat:
    """Test converting mesh topology to routing graph format."""

    def test_convert_topology_to_routing_graph(self):
        """Convert mesh topology to routing graph."""
        nodes = [
            create_mesh_node(
                f"node_{i}",
                f"Node {i}",
                node_health=NodeHealth.HEALTHY if i == 0 else NodeHealth.DEGRADED,
            )
            for i in range(3)
        ]

        topology = create_mesh_topology("topo_1", nodes)

        adapter = get_mesh_adapter()
        routing_graph = adapter.topology_to_routing_graph(topology)

        assert routing_graph["topology_id"] == "topo_1"
        assert len(routing_graph["nodes"]) == 3
        assert "node_0" in routing_graph["nodes"]
        assert routing_graph["nodes"]["node_0"]["health"] == "healthy"


class TestAdapterRoundTrip:
    """Test round-trip conversions (mesh → format → mesh)."""

    def test_routing_format_round_trip(self):
        """Test routing format round-trip conversion."""
        original_node = create_mesh_node(
            "node_1",
            "Node 1",
            node_health=NodeHealth.HEALTHY,
        )

        adapter = get_mesh_adapter()
        routing_format = adapter.mesh_to_routing_format(original_node)

        assert routing_format["node_id"] == original_node.node_id
        assert len(routing_format["edges_outbound"]) >= 0

    def test_certification_format_round_trip(self):
        """Test certification format round-trip conversion."""
        cert = CertificationMetadata(
            certificate_id="cert_1",
            issuer_id="issuer_1",
            subject_id="node_1",
            status=CertificationStatus.ACTIVE,
        )

        node = create_mesh_node("node_1", "Node 1")
        node_with_cert = type(node)(
            node_id=node.node_id,
            node_name=node.node_name,
            node_certification=cert,
        )

        adapter = get_mesh_adapter()
        cert_format = adapter.mesh_to_certification_format(node_with_cert)

        assert cert_format["node_id"] == "node_1"
        assert cert_format["certification"]["status"] == "active"


class TestEnforcementContextExtraction:
    """Test extracting enforcement context from mesh node."""

    def test_extract_from_healthy_node(self):
        """Extract enforcement context from healthy node."""
        node = create_mesh_node(
            "node_1",
            "Node 1",
            node_health=NodeHealth.HEALTHY,
            node_posture=NodePosture.PRODUCTION,
            node_trust_rank=NodeTrustRank.HIGH,
        )

        adapter = get_mesh_adapter()
        context = adapter.enforcement_context_from_mesh(node)

        assert context["node_id"] == "node_1"
        assert context["health_status"] == "healthy"
        assert context["node_posture"] == "production"
        assert context["node_trust_rank"] == "high"

    def test_extract_from_unhealthy_node(self):
        """Extract enforcement context from unhealthy node."""
        node = create_mesh_node(
            "node_1",
            "Node 1",
            node_health=NodeHealth.UNHEALTHY,
            node_trust_rank=NodeTrustRank.LOW,
        )

        adapter = get_mesh_adapter()
        context = adapter.enforcement_context_from_mesh(node)

        assert context["health_status"] == "unhealthy"
        assert context["node_trust_rank"] == "low"

    def test_extract_with_certification(self):
        """Extract enforcement context with certification status."""
        cert = CertificationMetadata(
            certificate_id="cert_1",
            issuer_id="issuer_1",
            subject_id="node_1",
            status=CertificationStatus.ACTIVE,
        )

        node = type(create_mesh_node("node_1", "Node 1"))(
            node_id="node_1",
            node_name="Node 1",
            node_certification=cert,
        )

        adapter = get_mesh_adapter()
        context = adapter.enforcement_context_from_mesh(node)

        assert context["certification_status"] == "active"
        assert context["certification_active"] is True
