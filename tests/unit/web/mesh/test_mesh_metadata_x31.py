"""Mesh metadata model tests (CEIT-2.8.5.1).

Tests for mesh node, topology, and metadata structures.
"""

import pytest
from chorais.web.mesh.models import (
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
    create_mesh_node,
    create_mesh_topology,
)


class TestMeshNodeCreation:
    """Test mesh node creation and serialization."""

    def test_create_node_with_defaults(self):
        """Create mesh node with default values."""
        node = create_mesh_node(
            node_id="node_1",
            node_name="Node 1",
        )

        assert node.node_id == "node_1"
        assert node.node_name == "Node 1"
        assert node.node_health == NodeHealth.UNKNOWN
        assert node.node_posture == NodePosture.OPEN
        assert node.node_trust_rank == NodeTrustRank.MEDIUM

    def test_create_node_with_explicit_values(self):
        """Create mesh node with explicit parameters."""
        node = create_mesh_node(
            node_id="node_2",
            node_name="Node 2",
            node_health=NodeHealth.HEALTHY,
            node_posture=NodePosture.PRODUCTION,
            node_trust_rank=NodeTrustRank.HIGH,
            node_host="192.168.1.100",
            node_port=8080,
        )

        assert node.node_id == "node_2"
        assert node.node_health == NodeHealth.HEALTHY
        assert node.node_posture == NodePosture.PRODUCTION
        assert node.node_trust_rank == NodeTrustRank.HIGH
        assert node.node_host == "192.168.1.100"
        assert node.node_port == 8080

    def test_node_to_dict_serialization(self):
        """Test node serialization to dict."""
        node = create_mesh_node(
            node_id="node_1",
            node_name="Node 1",
            node_health=NodeHealth.HEALTHY,
        )

        node_dict = node.to_dict(include_hash=False)

        assert node_dict["node_id"] == "node_1"
        assert node_dict["node_name"] == "Node 1"
        assert node_dict["node_health"] == "healthy"
        assert "deterministic_hash" not in node_dict

    def test_node_deterministic_hash(self):
        """Test node produces consistent hash."""
        # Use fixed node IDs to ensure determinism
        node1 = MeshNode(
            node_id="node_fixed_1",
            node_name="Node 1",
            created_at="2026-07-16T00:00:00Z",
            updated_at="2026-07-16T00:00:00Z",
        )
        node2 = MeshNode(
            node_id="node_fixed_1",
            node_name="Node 1",
            created_at="2026-07-16T00:00:00Z",
            updated_at="2026-07-16T00:00:00Z",
        )

        hash1 = node1.compute_hash()
        hash2 = node2.compute_hash()

        assert hash1 == hash2

    def test_node_with_capabilities(self):
        """Test node with capabilities."""
        capabilities = (
            NodeCapability(
                capability_id="cap_1",
                capability_name="read",
                capability_version="1.0",
            ),
            NodeCapability(
                capability_id="cap_2",
                capability_name="write",
                capability_version="2.0",
                provider_id="provider_1",
            ),
        )

        node = MeshNode(
            node_id="node_1",
            node_name="Node 1",
            node_capabilities=capabilities,
        )

        assert len(node.node_capabilities) == 2
        assert node.node_capabilities[0].capability_name == "read"
        assert node.node_capabilities[1].provider_id == "provider_1"

    def test_node_with_routing_edges(self):
        """Test node with routing edges."""
        edges = (
            RoutingEdge(
                source_node_id="node_1",
                target_node_id="node_2",
                edge_weight=1.0,
                edge_type="direct",
            ),
            RoutingEdge(
                source_node_id="node_1",
                target_node_id="node_3",
                edge_weight=0.5,
                edge_type="fallback",
            ),
        )

        node = MeshNode(
            node_id="node_1",
            node_name="Node 1",
            routing_edges_outbound=edges,
        )

        assert len(node.routing_edges_outbound) == 2
        assert node.routing_edges_outbound[0].target_node_id == "node_2"
        assert node.routing_edges_outbound[1].edge_type == "fallback"

    def test_node_with_certification(self):
        """Test node with certification metadata."""
        cert = CertificationMetadata(
            certificate_id="cert_1",
            issuer_id="issuer_1",
            subject_id="node_1",
            status=CertificationStatus.ACTIVE,
            issued_at="2026-07-16T00:00:00Z",
            expires_at="2027-07-16T00:00:00Z",
            chain_length=2,
            chain_hash="hash_1",
        )

        node = MeshNode(
            node_id="node_1",
            node_name="Node 1",
            node_certification=cert,
        )

        assert node.node_certification.certificate_id == "cert_1"
        assert node.node_certification.status == CertificationStatus.ACTIVE

    def test_node_with_fastlane_metadata(self):
        """Test node with Fastlane cache status."""
        fastlane = FastlaneMetadata(
            cache_status=FastlaneStatus.WARM,
            routing_cache_size=100,
            schema_cache_size=50,
            envelope_cache_size=75,
            cache_hit_rate=0.85,
        )

        node = MeshNode(
            node_id="node_1",
            node_name="Node 1",
            node_fastlane=fastlane,
        )

        assert node.node_fastlane.cache_status == FastlaneStatus.WARM
        assert node.node_fastlane.cache_hit_rate == 0.85

    def test_node_with_provenance(self):
        """Test node with provenance summary."""
        provenance = ProvenanceSummary(
            chain_id="chain_1",
            chain_length=5,
            earliest_entry="2026-07-16T00:00:00Z",
            latest_entry="2026-07-16T01:00:00Z",
            entry_types=frozenset(["request", "decision", "enforcement"]),
            chain_hash="prov_hash_1",
        )

        node = MeshNode(
            node_id="node_1",
            node_name="Node 1",
            node_provenance=provenance,
        )

        assert node.node_provenance.chain_length == 5
        assert "request" in node.node_provenance.entry_types

    def test_node_immutability(self):
        """Test that mesh node is frozen (immutable)."""
        node = create_mesh_node("node_1", "Node 1")

        with pytest.raises(Exception):  # FrozenInstanceError or AttributeError
            node.node_name = "Changed"  # type: ignore


class TestMeshTopology:
    """Test mesh topology operations."""

    def test_create_topology_empty(self):
        """Create empty mesh topology."""
        topology = create_mesh_topology("topo_1", [])

        assert topology.topology_id == "topo_1"
        assert len(topology.nodes) == 0

    def test_create_topology_with_nodes(self):
        """Create topology with multiple nodes."""
        nodes = [
            create_mesh_node(f"node_{i}", f"Node {i}") for i in range(3)
        ]

        topology = create_mesh_topology("topo_1", nodes)

        assert len(topology.nodes) == 3
        assert topology.get_node("node_0") is not None
        assert topology.get_node("node_1").node_name == "Node 1"

    def test_topology_node_lookup(self):
        """Test node lookup in topology."""
        nodes = [create_mesh_node(f"node_{i}", f"Node {i}") for i in range(2)]
        topology = create_mesh_topology("topo_1", nodes)

        found = topology.get_node("node_1")
        assert found is not None
        assert found.node_id == "node_1"

    def test_topology_missing_node_lookup(self):
        """Test lookup of nonexistent node returns None."""
        nodes = [create_mesh_node("node_1", "Node 1")]
        topology = create_mesh_topology("topo_1", nodes)

        not_found = topology.get_node("node_999")
        assert not_found is None

    def test_topology_deterministic_hash(self):
        """Test topology produces deterministic hash."""
        # Use fixed node data to ensure determinism
        nodes1 = [
            MeshNode(
                node_id=f"node_{i}",
                node_name=f"Node {i}",
                created_at="2026-07-16T00:00:00Z",
                updated_at="2026-07-16T00:00:00Z",
            )
            for i in range(2)
        ]
        nodes2 = [
            MeshNode(
                node_id=f"node_{i}",
                node_name=f"Node {i}",
                created_at="2026-07-16T00:00:00Z",
                updated_at="2026-07-16T00:00:00Z",
            )
            for i in range(2)
        ]

        topo1 = create_mesh_topology("topo_1", nodes1)
        topo2 = create_mesh_topology("topo_1", nodes2)

        hash1 = topo1.compute_hash()
        hash2 = topo2.compute_hash()

        assert hash1 == hash2

    def test_topology_hash_changes_with_nodes(self):
        """Test topology hash changes when nodes differ."""
        nodes1 = [create_mesh_node("node_1", "Node 1")]
        nodes2 = [
            create_mesh_node("node_1", "Node 1"),
            create_mesh_node("node_2", "Node 2"),
        ]

        topo1 = create_mesh_topology("topo_1", nodes1)
        topo2 = create_mesh_topology("topo_1", nodes2)

        assert topo1.compute_hash() != topo2.compute_hash()


class TestNodeHealthStatusTransitions:
    """Test node health status transitions."""

    @pytest.mark.parametrize(
        "health_status",
        [
            NodeHealth.HEALTHY,
            NodeHealth.DEGRADED,
            NodeHealth.UNHEALTHY,
            NodeHealth.UNKNOWN,
        ],
    )
    def test_all_health_statuses(self, health_status):
        """Test all health status values."""
        node = create_mesh_node(
            "node_1",
            "Node 1",
            node_health=health_status,
        )

        assert node.node_health == health_status


class TestNodePostureValues:
    """Test node posture values."""

    @pytest.mark.parametrize(
        "posture",
        [
            NodePosture.PRODUCTION,
            NodePosture.STAGING,
            NodePosture.RESTRICTED,
            NodePosture.AUDIT,
            NodePosture.OPEN,
        ],
    )
    def test_all_posture_values(self, posture):
        """Test all posture values."""
        node = create_mesh_node(
            "node_1",
            "Node 1",
            node_posture=posture,
        )

        assert node.node_posture == posture


class TestNodeTrustRanks:
    """Test node trust rank values."""

    @pytest.mark.parametrize(
        "trust_rank",
        [
            NodeTrustRank.UNTRUSTED,
            NodeTrustRank.LOW,
            NodeTrustRank.MEDIUM,
            NodeTrustRank.HIGH,
        ],
    )
    def test_all_trust_ranks(self, trust_rank):
        """Test all trust rank values."""
        node = create_mesh_node(
            "node_1",
            "Node 1",
            node_trust_rank=trust_rank,
        )

        assert node.node_trust_rank == trust_rank


class TestMeshNodeEdgeCases:
    """Test edge cases in mesh node operations."""

    def test_node_with_empty_capabilities(self):
        """Test node with empty capabilities list."""
        node = MeshNode(
            node_id="node_1",
            node_name="Node 1",
            node_capabilities=(),
        )

        assert len(node.node_capabilities) == 0

    def test_node_with_zero_port(self):
        """Test node with zero port (sentinel value)."""
        node = create_mesh_node(
            "node_1",
            "Node 1",
            node_port=0,
        )

        assert node.node_port == 0

    def test_node_with_high_port_number(self):
        """Test node with high port number."""
        node = create_mesh_node(
            "node_1",
            "Node 1",
            node_port=65535,
        )

        assert node.node_port == 65535

    def test_topology_with_many_nodes(self):
        """Test topology with large node count."""
        nodes = [create_mesh_node(f"node_{i}", f"Node {i}") for i in range(100)]
        topology = create_mesh_topology("topo_large", nodes)

        assert len(topology.nodes) == 100
        assert topology.get_node("node_0") is not None
        assert topology.get_node("node_99") is not None
