"""Phase 8B.3 Distributed Mesh Versioning Tests.

Comprehensive test suite for mesh layer versioning integration covering:
- Mesh-wide version negotiation
- Version-aware governance metadata
- Version-aware endpoint coordination
- Version-aware routing
- Deterministic version propagation
"""

import pytest
from uuid import uuid4
from datetime import datetime, timezone

from chorais.distributed.versioning import (
    NodeVersionCapability,
    MeshVersionNegotiation,
    MeshVersionNegotiator,
    VersionedGovernanceMetadata,
    VersionedEndpointMetadata,
    route_by_version,
    validate_version_compatibility,
)


# ============================================================================
# TEST: NODE VERSION CAPABILITIES
# ============================================================================

class TestNodeVersionCapability:
    """Test NodeVersionCapability creation and operations."""

    def test_create_default(self):
        """Create node with default versions."""
        node = NodeVersionCapability(node_id="node_1")
        
        assert node.node_id == "node_1"
        assert 1 in node.supported_versions
        assert 2 in node.supported_versions

    def test_create_custom_versions(self):
        """Create node with custom versions."""
        node = NodeVersionCapability(
            node_id="node_2",
            supported_versions=[1]  # Only v1
        )
        
        assert node.supported_versions == [1]

    def test_can_support(self):
        """Check if node supports version."""
        node = NodeVersionCapability(
            node_id="node_1",
            supported_versions=[1, 2]
        )
        
        assert node.can_support(1) is True
        assert node.can_support(2) is True
        assert node.can_support(3) is False

    def test_common_versions(self):
        """Compute common versions with another node."""
        node1 = NodeVersionCapability(
            node_id="node_1",
            supported_versions=[1, 2]
        )
        node2 = NodeVersionCapability(
            node_id="node_2",
            supported_versions=[2, 3]
        )
        
        common = node1.common_versions(node2)
        
        assert common == {2}

    def test_common_versions_none(self):
        """Common versions can be empty."""
        node1 = NodeVersionCapability(
            node_id="node_1",
            supported_versions=[1]
        )
        node2 = NodeVersionCapability(
            node_id="node_2",
            supported_versions=[3]
        )
        
        common = node1.common_versions(node2)
        
        assert common == set()


# ============================================================================
# TEST: MESH VERSION NEGOTIATION
# ============================================================================

class TestMeshVersionNegotiation:
    """Test MeshVersionNegotiation recording."""

    def test_create_negotiation(self):
        """Create negotiation record."""
        negotiation = MeshVersionNegotiation(
            negotiation_id="neg_123",
            timestamp="2026-01-01T00:00:00Z",
            initiator_node="node_1",
            peer_nodes=["node_2", "node_3"],
            selected_version=2,
        )
        
        assert negotiation.negotiation_id == "neg_123"
        assert negotiation.selected_version == 2
        assert negotiation.success is True

    def test_negotiation_to_dict(self):
        """Convert negotiation to dict."""
        negotiation = MeshVersionNegotiation(
            negotiation_id="neg_123",
            timestamp="2026-01-01T00:00:00Z",
            initiator_node="node_1",
            peer_nodes=["node_3", "node_2"],  # Unsorted
            common_versions=[1, 2],
            selected_version=2,
        )
        
        result = negotiation.to_dict()
        
        # Dict should have deterministic sorted peer_nodes
        assert result["peer_nodes"] == ["node_2", "node_3"]
        assert result["common_versions"] == [1, 2]


# ============================================================================
# TEST: MESH VERSION NEGOTIATOR
# ============================================================================

class TestMeshVersionNegotiator:
    """Test mesh-wide version negotiation."""

    def test_register_node(self):
        """Register node capabilities."""
        negotiator = MeshVersionNegotiator()
        node = NodeVersionCapability(node_id="node_1")
        
        negotiator.register_node(node)
        
        assert "node_1" in negotiator.node_capabilities

    def test_negotiate_single_peer_v1_v1(self):
        """Negotiate with single peer, both v1."""
        negotiator = MeshVersionNegotiator()
        node1 = NodeVersionCapability(node_id="node_1", supported_versions=[1])
        node2 = NodeVersionCapability(node_id="node_2", supported_versions=[1])
        
        negotiator.register_node(node1)
        negotiator.register_node(node2)
        
        result = negotiator.negotiate_mesh_version("node_1", ["node_2"])
        
        assert result.selected_version == 1
        assert result.success is True

    def test_negotiate_multiple_peers_common_v2(self):
        """Negotiate with multiple peers, common v2."""
        negotiator = MeshVersionNegotiator()
        node1 = NodeVersionCapability(node_id="node_1", supported_versions=[1, 2])
        node2 = NodeVersionCapability(node_id="node_2", supported_versions=[2])
        node3 = NodeVersionCapability(node_id="node_3", supported_versions=[1, 2])
        
        negotiator.register_node(node1)
        negotiator.register_node(node2)
        negotiator.register_node(node3)
        
        result = negotiator.negotiate_mesh_version("node_1", ["node_2", "node_3"])
        
        # Common: {2}
        assert result.selected_version == 2
        assert result.success is True

    def test_negotiate_no_common_version(self):
        """Negotiate with no common version."""
        negotiator = MeshVersionNegotiator()
        node1 = NodeVersionCapability(node_id="node_1", supported_versions=[1])
        node2 = NodeVersionCapability(node_id="node_2", supported_versions=[2])
        
        negotiator.register_node(node1)
        negotiator.register_node(node2)
        
        result = negotiator.negotiate_mesh_version("node_1", ["node_2"])
        
        # No common, fallback to v1
        assert result.selected_version == 1
        assert result.success is True

    def test_negotiate_missing_peer(self):
        """Negotiate with missing peer info."""
        negotiator = MeshVersionNegotiator()
        node1 = NodeVersionCapability(node_id="node_1")
        
        negotiator.register_node(node1)
        # node_2 not registered
        
        result = negotiator.negotiate_mesh_version(
            "node_1",
            ["node_2"],
            require_all_peers=True,
        )
        
        assert result.success is False
        assert "Missing capabilities" in result.error_message

    def test_negotiate_deterministic(self):
        """Negotiation is deterministic."""
        results = []
        
        for _ in range(5):
            negotiator = MeshVersionNegotiator()
            node1 = NodeVersionCapability(node_id="node_1", supported_versions=[1, 2])
            node2 = NodeVersionCapability(node_id="node_2", supported_versions=[2])
            node3 = NodeVersionCapability(node_id="node_3", supported_versions=[1, 2])
            
            negotiator.register_node(node1)
            negotiator.register_node(node2)
            negotiator.register_node(node3)
            
            result = negotiator.negotiate_mesh_version(
                "node_1",
                ["node_2", "node_3"],
            )
            results.append(result.selected_version)
        
        # All results identical
        assert len(set(results)) == 1
        assert results[0] == 2

    def test_negotiate_history_recorded(self):
        """Negotiation history is recorded."""
        negotiator = MeshVersionNegotiator()
        node1 = NodeVersionCapability(node_id="node_1")
        node2 = NodeVersionCapability(node_id="node_2")
        
        negotiator.register_node(node1)
        negotiator.register_node(node2)
        
        negotiator.negotiate_mesh_version("node_1", ["node_2"])
        
        assert len(negotiator.negotiation_history) == 1


# ============================================================================
# TEST: VERSIONED GOVERNANCE METADATA
# ============================================================================

class TestVersionedGovernanceMetadata:
    """Test governance metadata with version awareness."""

    def test_create_metadata(self):
        """Create governance metadata."""
        metadata = VersionedGovernanceMetadata(
            execution_id="exec_123",
            envelope_version=2,
        )
        
        assert metadata.execution_id == "exec_123"
        assert metadata.envelope_version == 2
        assert metadata.version_compliance_status == "compliant"

    def test_add_log_entry(self):
        """Add negotiation log entry."""
        metadata = VersionedGovernanceMetadata(execution_id="exec_123")
        
        metadata.add_negotiation_log_entry("Negotiation started")
        metadata.add_negotiation_log_entry("Version 2 agreed")
        
        assert len(metadata.version_negotiation_log) == 2

    def test_set_deprecation_warning(self):
        """Set deprecation warning."""
        metadata = VersionedGovernanceMetadata(
            execution_id="exec_123",
            envelope_version=1,
            version_compliance_status="deprecated",
            deprecation_warning="v1 is deprecated, upgrade to v2",
        )
        
        assert metadata.version_compliance_status == "deprecated"
        assert "deprecated" in metadata.deprecation_warning

    def test_metadata_to_dict(self):
        """Convert metadata to dict."""
        metadata = VersionedGovernanceMetadata(
            execution_id="exec_123",
            envelope_version=2,
        )
        metadata.add_negotiation_log_entry("Test entry")
        
        result = metadata.to_dict()
        
        assert result["execution_id"] == "exec_123"
        assert result["envelope_version"] == 2
        assert len(result["version_negotiation_log"]) == 1


# ============================================================================
# TEST: VERSIONED ENDPOINT METADATA
# ============================================================================

class TestVersionedEndpointMetadata:
    """Test endpoint metadata with version support."""

    def test_create_endpoint(self):
        """Create endpoint metadata."""
        endpoint = VersionedEndpointMetadata(
            endpoint_id="ep_1",
            endpoint_type="execution",
        )
        
        assert endpoint.endpoint_id == "ep_1"
        assert endpoint.current_version == 1

    def test_negotiate_version_with_peer(self):
        """Negotiate version with peer endpoint."""
        endpoint = VersionedEndpointMetadata(
            endpoint_id="ep_1",
            supported_versions=[1, 2],
        )
        
        negotiated = endpoint.negotiate_version([1, 2, 3])
        
        # Should select minimum for compatibility
        assert negotiated == 1

    def test_negotiate_version_single_option(self):
        """Negotiate when only one common version."""
        endpoint = VersionedEndpointMetadata(
            endpoint_id="ep_1",
            supported_versions=[1, 2],
        )
        
        negotiated = endpoint.negotiate_version([2])
        
        assert negotiated == 2

    def test_negotiate_version_no_common(self):
        """Negotiate with no common version."""
        endpoint = VersionedEndpointMetadata(
            endpoint_id="ep_1",
            supported_versions=[1],
        )
        
        negotiated = endpoint.negotiate_version([3, 4])
        
        # Default fallback to v1
        assert negotiated == 1

    def test_endpoint_to_dict(self):
        """Convert endpoint to dict."""
        endpoint = VersionedEndpointMetadata(
            endpoint_id="ep_1",
            endpoint_type="governance",
            supported_versions=[1, 2],
        )
        
        result = endpoint.to_dict()
        
        assert result["endpoint_id"] == "ep_1"
        assert result["endpoint_type"] == "governance"
        assert sorted(result["supported_versions"]) == [1, 2]


# ============================================================================
# TEST: VERSION-AWARE ROUTING
# ============================================================================

class TestVersionAwareRouting:
    """Test version-aware message routing."""

    def test_route_exact_version_match(self):
        """Route with exact version match."""
        routes = {
            1: "handler_v1",
            2: "handler_v2",
        }
        
        handler = route_by_version({}, 2, routes)
        
        assert handler == "handler_v2"

    def test_route_fallback_to_lower_version(self):
        """Route falls back to lower version."""
        routes = {
            1: "handler_v1",
        }
        
        handler = route_by_version({}, 2, routes)
        
        # Should fall back to v1
        assert handler == "handler_v1"

    def test_route_defaults_to_v1(self):
        """Route defaults to v1."""
        routes = {
            1: "handler_default",
        }
        
        handler = route_by_version({}, 3, routes)
        
        assert handler == "handler_default"

    def test_route_no_handler(self):
        """Route with no matching handler."""
        routes = {}
        
        handler = route_by_version({}, 1, routes)
        
        # Should return "default_handler"
        assert handler == "default_handler"

    def test_route_with_message(self):
        """Route includes message parameter."""
        routes = {
            1: "handler_v1",
            2: "handler_v2",
        }
        message = {"data": "test", "id": "123"}
        
        handler = route_by_version(message, 1, routes)
        
        assert handler == "handler_v1"


# ============================================================================
# TEST: VERSION COMPATIBILITY VALIDATION
# ============================================================================

class TestVersionCompatibilityValidation:
    """Test version compatibility checking."""

    def test_validate_required_exact_match(self):
        """Validate with exact required version."""
        valid, msg = validate_version_compatibility(2, required_version=2)
        
        assert valid is True
        assert msg is None

    def test_validate_required_mismatch(self):
        """Validate fails on required version mismatch."""
        valid, msg = validate_version_compatibility(1, required_version=2)
        
        assert valid is False
        assert "Version mismatch" in msg

    def test_validate_in_range(self):
        """Validate version in range."""
        valid, msg = validate_version_compatibility(2, min_version=1, max_version=3)
        
        assert valid is True

    def test_validate_below_min(self):
        """Validate fails below minimum."""
        valid, msg = validate_version_compatibility(1, min_version=2, max_version=3)
        
        assert valid is False
        assert "out of range" in msg

    def test_validate_above_max(self):
        """Validate fails above maximum."""
        valid, msg = validate_version_compatibility(4, min_version=1, max_version=3)
        
        assert valid is False
        assert "out of range" in msg

    def test_validate_at_boundaries(self):
        """Validate at exact boundaries."""
        valid, _ = validate_version_compatibility(1, min_version=1, max_version=2)
        assert valid is True
        
        valid, _ = validate_version_compatibility(2, min_version=1, max_version=2)
        assert valid is True


# ============================================================================
# TEST: INTEGRATION
# ============================================================================

class TestPhase8BMeshIntegration:
    """Integration tests for Phase 8B mesh versioning."""

    def test_full_mesh_negotiation(self):
        """Full mesh-wide negotiation workflow."""
        # Setup negotiator
        negotiator = MeshVersionNegotiator()
        
        # Register nodes
        for i in range(3):
            node = NodeVersionCapability(
                node_id=f"node_{i}",
                supported_versions=[1, 2],
            )
            negotiator.register_node(node)
        
        # Negotiate
        result = negotiator.negotiate_mesh_version(
            "node_0",
            ["node_1", "node_2"],
        )
        
        assert result.success is True
        assert result.selected_version == 2
        assert len(result.common_versions) == 2

    def test_governance_and_endpoint_coordination(self):
        """Governance metadata with endpoint coordination."""
        # Create governance metadata
        gov = VersionedGovernanceMetadata(
            execution_id="exec_123",
            envelope_version=2,
        )
        
        # Create endpoints
        ep1 = VersionedEndpointMetadata(endpoint_id="ep_1")
        ep2 = VersionedEndpointMetadata(endpoint_id="ep_2")
        
        # Negotiate versions
        v1 = ep1.negotiate_version([1, 2])
        v2 = ep2.negotiate_version([1, 2])
        
        # Both should agree
        assert v1 == v2
        assert v1 == 1  # Minimum for compatibility

    def test_version_routing_with_negotiation(self):
        """Routing integrated with version negotiation."""
        # Negotiate version
        negotiator = MeshVersionNegotiator()
        node1 = NodeVersionCapability(node_id="node_1", supported_versions=[1, 2])
        node2 = NodeVersionCapability(node_id="node_2", supported_versions=[2])
        
        negotiator.register_node(node1)
        negotiator.register_node(node2)
        
        result = negotiator.negotiate_mesh_version("node_1", ["node_2"])
        negotiated_version = result.selected_version
        
        # Route based on negotiated version
        routes = {
            1: "handler_v1",
            2: "handler_v2",
        }
        
        handler = route_by_version({}, negotiated_version, routes)
        
        assert handler == "handler_v2"

    def test_mesh_consistency_across_peers(self):
        """Mesh maintains version consistency."""
        # Create multiple negotiators (simulating mesh nodes)
        negotiators = []
        
        for i in range(3):
            negotiator = MeshVersionNegotiator()
            
            # Each node registers all capabilities
            for j in range(3):
                node = NodeVersionCapability(
                    node_id=f"node_{j}",
                    supported_versions=[1, 2],
                )
                negotiator.register_node(node)
            
            negotiators.append(negotiator)
        
        # All negotiators should reach same result
        results = []
        for negotiator in negotiators:
            result = negotiator.negotiate_mesh_version(
                "node_0",
                ["node_1", "node_2"],
            )
            results.append(result.selected_version)
        
        # All results identical (deterministic)
        assert len(set(results)) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
