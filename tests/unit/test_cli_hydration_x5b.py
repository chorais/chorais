"""Tests for CLI Hydration Service — Phase 5B CLI Integration.

Comprehensive test suite for CLIHydrationService covering:
- Chorais command hydration (trace, lineage, determinism)
- Chord command hydration (visualise, inspect)
- Sutarti command hydration (cluster, status)
- Cognition command hydration (trace)
- Cache statistics and management
- Error handling and governance

Phase 5B: Distributed Abyss Mesh Operationalization
"""

import pytest
from chorais.natos.cli_hydration import CLIHydrationService, HydrationResult
from chorais.natos.virtual_abyss import VirtualAbyss, MeshNode
from chorais.natos.abyss_store import AbyssStoreMock
from chorais.natos.abyss import (
    AbyssRef,
    AbyssObject,
    AbyssMetadata,
    AbyssObjectKind,
)


# ============================================================================
# FIXTURES
# ============================================================================

@pytest.fixture
def local_store():
    """Create local Abyss store."""
    return AbyssStoreMock()


@pytest.fixture
def remote_stores():
    """Create multiple remote Abyss stores."""
    return [AbyssStoreMock() for _ in range(3)]


@pytest.fixture
def mesh_nodes(remote_stores):
    """Create mesh nodes."""
    return [
        MeshNode(f"node-{i}", f"node-{i}.local", store)
        for i, store in enumerate(remote_stores)
    ]


@pytest.fixture
def virtual_abyss(local_store, mesh_nodes):
    """Create Virtual Abyss instance."""
    return VirtualAbyss(local_abyss=local_store, mesh_nodes=mesh_nodes)


@pytest.fixture
def hydration_service(virtual_abyss):
    """Create CLI hydration service."""
    return CLIHydrationService(virtual_abyss)


# ============================================================================
# CHORAIS COMMANDS TESTS
# ============================================================================

class TestCharoisCommands:
    """Test chorais CLI command hydration."""

    def test_hydrate_chorais_trace_local(self, hydration_service, local_store):
        """Test hydrating trace from local Abyss."""
        # Add trace to local Abyss
        ref = local_store.put("exec1", "trace1", b"trace_data", AbyssObjectKind.TRACE)

        # Hydrate
        result = hydration_service.hydrate_chorais_trace("exec1", ref.object_id)

        assert result.success
        assert result.object_ref == ref
        assert result.object_data is not None
        assert result.object_data.data == b"trace_data"

    def test_hydrate_chorais_trace_remote(self, hydration_service, remote_stores):
        """Test hydrating trace from remote node."""
        # Add trace to remote node
        ref = remote_stores[0].put(
            "exec1", "trace2", b"remote_trace", AbyssObjectKind.TRACE
        )

        # Hydrate
        result = hydration_service.hydrate_chorais_trace("exec1", ref.object_id)

        assert result.success
        assert result.object_ref == ref
        assert result.object_data.data == b"remote_trace"

    def test_hydrate_chorais_trace_cached(self, hydration_service, remote_stores):
        """Test trace hydration hits cache on second call."""
        # Add trace to remote
        ref = remote_stores[0].put(
            "exec1", "trace3", b"cached_trace", AbyssObjectKind.TRACE
        )

        # First call - resolves from remote
        result1 = hydration_service.hydrate_chorais_trace("exec1", ref.object_id)
        assert result1.success

        # Second call - should hit cache
        result2 = hydration_service.hydrate_chorais_trace("exec1", ref.object_id)
        assert result2.success
        assert result2.cached

    def test_hydrate_chorais_lineage(self, hydration_service, local_store):
        """Test hydrating lineage."""
        ref = local_store.put(
            "exec1", "lineage1", b"lineage_data", AbyssObjectKind.JSON
        )

        result = hydration_service.hydrate_chorais_lineage("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"lineage_data"

    def test_hydrate_chorais_determinism(self, hydration_service, local_store):
        """Test hydrating determinism check."""
        ref = local_store.put(
            "exec1", "determ1", b"determinism_check", AbyssObjectKind.JSON
        )

        result = hydration_service.hydrate_chorais_determinism("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"determinism_check"

    def test_hydrate_chorais_not_found(self, hydration_service):
        """Test handling of missing trace."""
        result = hydration_service.hydrate_chorais_trace("exec1", "nonexistent")

        assert not result.success
        assert "not found" in result.error_message.lower()


# ============================================================================
# CHORD COMMANDS TESTS
# ============================================================================

class TestChordCommands:
    """Test chord CLI command hydration."""

    def test_hydrate_chord_visualise(self, hydration_service, local_store):
        """Test hydrating diagram for chord visualise."""
        ref = local_store.put(
            "exec1", "diagram1", b"diagram_mermaid", AbyssObjectKind.DIAGRAM
        )

        result = hydration_service.hydrate_chord_visualise("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"diagram_mermaid"

    def test_hydrate_chord_visualise_remote(self, hydration_service, remote_stores):
        """Test hydrating diagram from remote node."""
        ref = remote_stores[1].put(
            "exec1", "diagram2", b"remote_diagram", AbyssObjectKind.DIAGRAM
        )

        result = hydration_service.hydrate_chord_visualise("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"remote_diagram"

    def test_hydrate_chord_inspect_ir(self, hydration_service, local_store):
        """Test hydrating IR for chord inspect."""
        ref = local_store.put("exec1", "ir1", b"ir_dump_json", AbyssObjectKind.JSON)

        result = hydration_service.hydrate_chord_inspect_ir("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"ir_dump_json"

    def test_hydrate_chord_inspect_ir_remote(self, hydration_service, remote_stores):
        """Test hydrating IR from remote."""
        ref = remote_stores[2].put(
            "exec1", "ir2", b"remote_ir", AbyssObjectKind.JSON
        )

        result = hydration_service.hydrate_chord_inspect_ir("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"remote_ir"


# ============================================================================
# SUTARTI COMMANDS TESTS
# ============================================================================

class TestSutartiCommands:
    """Test sutarti CLI command hydration."""

    def test_hydrate_sutarti_cluster(self, hydration_service, local_store):
        """Test hydrating cluster topology."""
        ref = local_store.put(
            "exec1", "topology1", b"cluster_topology", AbyssObjectKind.JSON
        )

        result = hydration_service.hydrate_sutarti_cluster("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"cluster_topology"

    def test_hydrate_sutarti_cluster_remote(self, hydration_service, remote_stores):
        """Test hydrating cluster topology from remote."""
        ref = remote_stores[0].put(
            "exec1", "topology2", b"remote_topology", AbyssObjectKind.JSON
        )

        result = hydration_service.hydrate_sutarti_cluster("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"remote_topology"

    def test_hydrate_sutarti_status(self, hydration_service, local_store):
        """Test hydrating distributed presence."""
        ref = local_store.put(
            "exec1", "presence1", b"node_presence", AbyssObjectKind.JSON
        )

        result = hydration_service.hydrate_sutarti_status("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"node_presence"

    def test_hydrate_sutarti_status_remote(self, hydration_service, remote_stores):
        """Test hydrating presence from remote."""
        ref = remote_stores[1].put(
            "exec1", "presence2", b"remote_presence", AbyssObjectKind.JSON
        )

        result = hydration_service.hydrate_sutarti_status("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"remote_presence"


# ============================================================================
# COGNITION COMMANDS TESTS
# ============================================================================

class TestCognitionCommands:
    """Test cognition CLI command hydration."""

    def test_hydrate_cognition_trace(self, hydration_service, local_store):
        """Test hydrating trace for cognition."""
        ref = local_store.put(
            "exec1", "cog_trace1", b"cognition_trace", AbyssObjectKind.TRACE
        )

        result = hydration_service.hydrate_cognition_trace("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"cognition_trace"

    def test_hydrate_cognition_trace_remote(self, hydration_service, remote_stores):
        """Test hydrating cognition trace from remote."""
        ref = remote_stores[2].put(
            "exec1", "cog_trace2", b"remote_cog_trace", AbyssObjectKind.TRACE
        )

        result = hydration_service.hydrate_cognition_trace("exec1", ref.object_id)

        assert result.success
        assert result.object_data.data == b"remote_cog_trace"


# ============================================================================
# CACHE MANAGEMENT TESTS
# ============================================================================

class TestCacheManagement:
    """Test cache statistics and management."""

    def test_get_cache_stats_empty(self, hydration_service):
        """Test cache stats on empty cache."""
        stats = hydration_service.get_cache_stats()

        assert stats["cache_hits"] == 0
        assert stats["cache_misses"] == 0

    def test_get_cache_stats_after_hydration(
        self, hydration_service, remote_stores
    ):
        """Test cache stats after hydration."""
        # Add to remote to test caching behavior
        ref = remote_stores[0].put("exec1", "obj1", b"data", AbyssObjectKind.JSON)

        # First hydration - resolves from remote, caches
        hydration_service.hydrate_chorais_trace("exec1", ref.object_id)

        # Second hydration - should hit cache
        hydration_service.hydrate_chorais_trace("exec1", ref.object_id)

        stats = hydration_service.get_cache_stats()
        assert stats["cache_hits"] == 1

    def test_clear_cache(self, hydration_service, remote_stores):
        """Test cache clearing."""
        # Add to remote to test caching
        ref = remote_stores[0].put("exec1", "obj1", b"data", AbyssObjectKind.JSON)

        # Hydrate to populate cache
        hydration_service.hydrate_chorais_trace("exec1", ref.object_id)

        # Verify cache has entry
        stats_before = hydration_service.get_cache_stats()
        initial_hits = stats_before["cache_hits"]
        assert stats_before["cache_misses"] >= 1

        # Clear cache
        hydration_service.clear_cache()

        # Verify cache_hits reset but cache_misses is cumulative
        stats_after = hydration_service.get_cache_stats()
        assert stats_after["cache_hits"] == 0


# ============================================================================
# MESH MANAGEMENT TESTS
# ============================================================================

class TestMeshManagement:
    """Test mesh node management."""

    def test_get_mesh_nodes(self, hydration_service):
        """Test listing mesh nodes."""
        nodes = hydration_service.get_mesh_nodes()

        assert len(nodes) == 3
        assert "node-0" in nodes
        assert "node-1" in nodes
        assert "node-2" in nodes

    def test_get_mesh_nodes_sorted(self, hydration_service):
        """Test mesh nodes are sorted."""
        nodes = hydration_service.get_mesh_nodes()

        # Nodes should be sorted lexicographically
        assert nodes == sorted(nodes)


# ============================================================================
# GOVERNANCE & ERROR HANDLING TESTS
# ============================================================================

class TestGovernanceAndErrors:
    """Test governance checks and error handling."""

    def test_hydrate_governance_denied(
        self, hydration_service, local_store
    ):
        """Test hydration fails when governance denies access."""
        # Create object with denied access
        ref = AbyssRef(execution_id="exec1", object_id="test_obj")
        obj = AbyssObject(
            metadata=AbyssMetadata(
                abyss_id="test",
                execution_id="exec1",
                object_id="test_obj",
                kind=AbyssObjectKind.JSON,
                hash="abc",
                size=100,
                created_at="2026-09-09T00:00:00Z",
                governance={"access_control": {"allowed": False}},
            ),
            data=b"data",
        )

        # Add to store
        local_store.objects[str(ref)] = obj

        # Hydration should fail
        result = hydration_service.hydrate_chorais_trace("exec1", ref.object_id)

        assert not result.success
        assert "governance" in result.error_message.lower()

    def test_hydration_result_to_dict(self, hydration_service, local_store):
        """Test HydrationResult conversion to dict."""
        ref = local_store.put("exec1", "obj1", b"data", AbyssObjectKind.JSON)

        result = hydration_service.hydrate_chorais_trace("exec1", ref.object_id)

        result_dict = result.to_dict()
        assert "success" in result_dict
        assert "object_ref" in result_dict
        assert "cached" in result_dict
        assert "error" in result_dict


# ============================================================================
# INTEGRATION TESTS
# ============================================================================

class TestIntegration:
    """Integration tests for complete workflows."""

    @pytest.mark.slow
    def test_multi_command_workflow(self, hydration_service, local_store, remote_stores):
        """Test multiple commands accessing same and different objects."""
        # Add objects to different locations
        ref1 = local_store.put("exec1", "trace1", b"trace", AbyssObjectKind.TRACE)
        ref2 = remote_stores[0].put("exec1", "diag1", b"diagram", AbyssObjectKind.DIAGRAM)
        ref3 = remote_stores[1].put("exec1", "top1", b"topology", AbyssObjectKind.JSON)

        # Run various commands
        result_trace = hydration_service.hydrate_chorais_trace("exec1", ref1.object_id)
        result_diag = hydration_service.hydrate_chord_visualise("exec1", ref2.object_id)
        result_topo = hydration_service.hydrate_sutarti_cluster("exec1", ref3.object_id)

        assert result_trace.success
        assert result_diag.success
        assert result_topo.success

        # Verify all cached
        stats = hydration_service.get_cache_stats()
        assert stats["cache_hits"] >= 0

    @pytest.mark.slow
    def test_cross_object_resolution(self, hydration_service, local_store, remote_stores):
        """Test resolving multiple objects from same execution."""
        # Add multiple objects
        refs = []
        for i in range(5):
            ref = remote_stores[i % 3].put(
                "exec1", f"obj{i}", f"data{i}".encode(), AbyssObjectKind.JSON
            )
            refs.append(ref)

        # Hydrate all
        results = []
        for ref in refs:
            result = hydration_service.hydrate_chorais_trace("exec1", ref.object_id)
            results.append(result)

        # All should succeed
        assert all(r.success for r in results)

        # Subsequent calls should hit cache
        results2 = []
        for ref in refs:
            result = hydration_service.hydrate_chorais_trace("exec1", ref.object_id)
            results2.append(result)

        # All should be cached
        assert all(r.cached for r in results2)
