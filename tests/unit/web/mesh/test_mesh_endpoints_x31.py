"""Mesh endpoint tests (CEIT-2.8.5.1).

Tests for FastAPI mesh endpoints.
"""

import pytest
from unittest.mock import AsyncMock, patch
from fastapi import HTTPException
from chorais.web.mesh.models import (
    NodeHealth,
    NodePosture,
    NodeTrustRank,
    create_mesh_node,
    create_mesh_topology,
    set_current_mesh_topology,
    clear_current_mesh_topology,
)
from chorais.web.mesh.endpoints import (
    get_mesh_topology,
    list_mesh_nodes,
    get_mesh_node,
    get_node_routing,
    get_node_certification,
    get_node_fastlane,
    get_node_provenance,
    get_node_capabilities,
)


class TestMeshEndpoints:
    """Test mesh FastAPI endpoints."""

    def setup_method(self):
        """Setup test fixtures."""
        clear_current_mesh_topology()

        # Create test topology
        nodes = [
            create_mesh_node(
                f"node_{i}",
                f"Node {i}",
                node_health=NodeHealth.HEALTHY if i == 0 else NodeHealth.DEGRADED,
                node_posture=NodePosture.PRODUCTION,
                node_trust_rank=NodeTrustRank.HIGH,
                node_host=f"192.168.1.{i+100}",
                node_port=8000 + i,
            )
            for i in range(3)
        ]

        self.topology = create_mesh_topology("test_topo", nodes)
        set_current_mesh_topology(self.topology)

    def teardown_method(self):
        """Clean up after tests."""
        clear_current_mesh_topology()

    @pytest.mark.asyncio
    async def test_get_mesh_topology(self):
        """Test getting mesh topology."""
        result = await get_mesh_topology(None)

        assert result["topology_id"] == "test_topo"
        assert len(result["nodes"]) == 3

    @pytest.mark.asyncio
    async def test_list_mesh_nodes_no_filter(self):
        """Test listing all nodes without filter."""
        result = await list_mesh_nodes(None, None, None, None)

        assert result["total"] == 3
        assert len(result["nodes"]) == 3

    @pytest.mark.asyncio
    async def test_list_mesh_nodes_filter_health(self):
        """Test listing nodes filtered by health."""
        result = await list_mesh_nodes("healthy", None, None, None)

        assert result["total"] == 1
        assert result["nodes"][0]["node_health"] == "healthy"

    @pytest.mark.asyncio
    async def test_list_mesh_nodes_filter_posture(self):
        """Test listing nodes filtered by posture."""
        result = await list_mesh_nodes(None, "production", None, None)

        assert result["total"] == 3
        for node in result["nodes"]:
            assert node["node_posture"] == "production"

    @pytest.mark.asyncio
    async def test_list_mesh_nodes_filter_trust(self):
        """Test listing nodes filtered by trust rank."""
        result = await list_mesh_nodes(None, None, "high", None)

        assert result["total"] == 3
        for node in result["nodes"]:
            assert node["node_trust_rank"] == "high"

    @pytest.mark.asyncio
    async def test_get_mesh_node(self):
        """Test getting single node details."""
        result = await get_mesh_node("node_0", None)

        assert result["node_id"] == "node_0"
        assert result["node_name"] == "Node 0"
        assert result["node_health"] == "healthy"

    @pytest.mark.asyncio
    async def test_get_mesh_node_not_found(self):
        """Test getting nonexistent node raises error."""
        with pytest.raises(HTTPException) as exc_info:
            await get_mesh_node("nonexistent", None)

        assert exc_info.value.status_code == 404

    @pytest.mark.asyncio
    async def test_get_node_routing(self):
        """Test getting node routing information."""
        result = await get_node_routing("node_0", None)

        assert result["node_id"] == "node_0"
        assert isinstance(result["edges_outbound"], list)
        assert isinstance(result["edges_inbound"], list)
        assert isinstance(result["routing_plans"], list)

    @pytest.mark.asyncio
    async def test_get_node_routing_not_found(self):
        """Test getting routing for nonexistent node raises error."""
        with pytest.raises(HTTPException) as exc_info:
            await get_node_routing("nonexistent", None)

        assert exc_info.value.status_code == 404

    @pytest.mark.asyncio
    async def test_get_node_certification_no_data(self):
        """Test getting certification for node without cert."""
        result = await get_node_certification("node_0", None)

        assert result["node_id"] == "node_0"
        assert result["certification"] is None

    @pytest.mark.asyncio
    async def test_get_node_fastlane_no_data(self):
        """Test getting fastlane for node without cache data."""
        result = await get_node_fastlane("node_0", None)

        assert result["node_id"] == "node_0"
        assert result["fastlane"] is None

    @pytest.mark.asyncio
    async def test_get_node_provenance_no_data(self):
        """Test getting provenance for node without provenance data."""
        result = await get_node_provenance("node_0", None)

        assert result["node_id"] == "node_0"
        assert result["provenance"] is None

    @pytest.mark.asyncio
    async def test_get_node_capabilities(self):
        """Test getting node capabilities."""
        result = await get_node_capabilities("node_0", None)

        assert result["node_id"] == "node_0"
        assert result["total"] == 0
        assert result["capabilities"] == []


class TestMeshEndpointEmpty:
    """Test mesh endpoints with empty topology."""

    def setup_method(self):
        """Setup empty topology."""
        clear_current_mesh_topology()

    def teardown_method(self):
        """Clean up after tests."""
        clear_current_mesh_topology()

    @pytest.mark.asyncio
    async def test_get_mesh_topology_empty(self):
        """Test getting empty mesh topology."""
        result = await get_mesh_topology(None)

        assert result["nodes"] == []

    @pytest.mark.asyncio
    async def test_list_mesh_nodes_empty(self):
        """Test listing nodes when topology is empty."""
        result = await list_mesh_nodes(None, None, None, None)

        assert result["total"] == 0
        assert result["nodes"] == []

    @pytest.mark.asyncio
    async def test_get_mesh_node_empty_topology(self):
        """Test getting node when topology is empty."""
        with pytest.raises(HTTPException) as exc_info:
            await get_mesh_node("node_0", None)

        assert exc_info.value.status_code == 404
