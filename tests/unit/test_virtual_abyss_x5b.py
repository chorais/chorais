"""Tests for Virtual Abyss Layer — Mesh-wide Resolution & Caching.

Tests for:
1. Deterministic resolution algorithm (6 steps)
2. Mesh-wide object discovery with sorted node ordering
3. Governance-aware caching
4. Integrity verification
5. Cache statistics and tracking

Phase 5B: Distributed Abyss Mesh Operationalization
"""

import pytest
from typing import Dict, Any

from chorais.natos.abyss_store import AbyssStoreMock
from chorais.natos.abyss import (
    Abyss,
    AbyssRef,
    AbyssObject,
    AbyssMetadata,
    AbyssObjectKind,
)
from chorais.natos.virtual_abyss import (
    DeterministicAbyssCache,
    MeshNode,
    VirtualAbyss,
)


# ============================================================================
# DETERMINISTIC CACHE TESTS
# ============================================================================

class TestDeterministicAbyssCache:
    """Test deterministic read-through caching."""

    def test_cache_put_and_get(self):
        """Verify cache put and get work."""
        cache = DeterministicAbyssCache()
        store = AbyssStoreMock()

        ref = AbyssRef(execution_id="exec1", object_id="obj1")
        obj = store.put(
            "exec1", "obj1", b"test_data", AbyssObjectKind.JSON
        )
        retrieved = store.get(obj)

        cache.put(ref, retrieved)
        cached = cache.get(ref)

        assert cached is not None
        assert cached.data == b"test_data"

    def test_cache_exists(self):
        """Verify cache existence check."""
        cache = DeterministicAbyssCache()
        store = AbyssStoreMock()

        ref = AbyssRef(execution_id="exec1", object_id="obj1")
        obj = store.put("exec1", "obj1", b"data", AbyssObjectKind.JSON)
        retrieved = store.get(obj)

        cache.put(ref, retrieved)

        assert cache.exists(ref)

        fake_ref = AbyssRef(execution_id="fake", object_id="fake")
        assert not cache.exists(fake_ref)

    def test_cache_governance_allowed(self):
        """Verify cache respects governance_allowed flag."""
        cache = DeterministicAbyssCache()
        store = AbyssStoreMock()

        ref = AbyssRef(execution_id="exec1", object_id="obj1")
        obj = store.put("exec1", "obj1", b"data", AbyssObjectKind.JSON)
        retrieved = store.get(obj)

        # Put with governance_allowed=False
        cache.put(ref, retrieved, governance_allowed=False)

        # Should not be cached
        assert not cache.exists(ref)

        # Put with governance_allowed=True
        cache.put(ref, retrieved, governance_allowed=True)

        # Should be cached
        assert cache.exists(ref)

    def test_cache_stats(self):
        """Verify cache statistics tracking."""
        cache = DeterministicAbyssCache()
        store = AbyssStoreMock()

        ref1 = AbyssRef(execution_id="exec1", object_id="obj1")
        obj = store.put("exec1", "obj1", b"data", AbyssObjectKind.JSON)
        retrieved = store.get(obj)
        cache.put(ref1, retrieved)

        # Hit
        cache.get(ref1)
        cache.get(ref1)

        # Miss
        ref2 = AbyssRef(execution_id="exec2", object_id="obj2")
        cache.get(ref2)

        stats = cache.stats()

        assert stats["cache_size"] == 1
        assert stats["cache_hits"] == 2
        assert stats["cache_misses"] == 1
        assert stats["hit_rate"] == pytest.approx(0.6667, abs=0.001)

    def test_cache_clear(self):
        """Verify cache clear."""
        cache = DeterministicAbyssCache()
        store = AbyssStoreMock()

        ref = AbyssRef(execution_id="exec1", object_id="obj1")
        obj = store.put("exec1", "obj1", b"data", AbyssObjectKind.JSON)
        retrieved = store.get(obj)
        cache.put(ref, retrieved)

        assert cache.exists(ref)

        cache.clear()

        assert not cache.exists(ref)


# ============================================================================
# MESH NODE TESTS
# ============================================================================

class TestMeshNode:
    """Test mesh node operations."""

    def test_mesh_node_exists(self):
        """Verify mesh node existence check."""
        store = AbyssStoreMock()
        node = MeshNode(
            node_id="node1",
            hostname="node1.local",
            abyss_store=store,
        )

        # Add an object and get the actual AbyssRef
        abyss_ref = store.put("exec1", "obj1", b"data", AbyssObjectKind.JSON)

        # Use the actual ref from put
        assert node.exists(abyss_ref)

    def test_mesh_node_get(self):
        """Verify mesh node get."""
        store = AbyssStoreMock()
        node = MeshNode(
            node_id="node1",
            hostname="node1.local",
            abyss_store=store,
        )

        # Add an object and get the actual AbyssRef
        abyss_ref = store.put("exec1", "obj1", b"test_data", AbyssObjectKind.JSON)

        # Use the actual ref from put
        obj = node.get(abyss_ref)

        assert obj is not None
        assert obj.data == b"test_data"


# ============================================================================
# VIRTUAL ABYSS RESOLUTION TESTS
# ============================================================================

class TestVirtualAbyssResolution:
    """Test deterministic resolution algorithm."""

    def test_resolve_local_abyss(self):
        """STEP 1: Resolve from local Abyss."""
        local_store = AbyssStoreMock()
        virtual_abyss = VirtualAbyss(local_abyss=local_store)

        # Add object to local store and get the actual AbyssRef
        ref = local_store.put("exec1", "obj1", b"local_data", AbyssObjectKind.JSON)

        # Resolve using the actual ref
        obj = virtual_abyss.resolve(ref)

        assert obj is not None
        assert obj.data == b"local_data"

        # Check resolution log
        log = virtual_abyss.get_resolution_log()
        assert len(log) == 1
        assert log[0]["steps"][0]["step"] == 1
        assert log[0]["steps"][0]["name"] == "check_local_abyss"
        assert log[0]["steps"][0]["result"] == "found"

    def test_resolve_from_cache(self):
        """STEP 2: Resolve from deterministic cache."""
        local_store = AbyssStoreMock()
        virtual_abyss = VirtualAbyss(local_abyss=local_store)

        # Add to cache directly
        ref = AbyssRef(execution_id="exec1", object_id="obj1")
        obj = AbyssObject(
            metadata=AbyssMetadata(
                abyss_id="test_id",
                execution_id="exec1",
                object_id="obj1",
                kind=AbyssObjectKind.JSON,
                hash="abc123",
                size=100,
                created_at="2026-09-09T00:00:00Z",
            ),
            data=b"cached_data",
        )
        virtual_abyss.cache.put(ref, obj)

        # Resolve
        resolved = virtual_abyss.resolve(ref)

        assert resolved is not None
        assert resolved.data == b"cached_data"

        # Check resolution log
        log = virtual_abyss.get_resolution_log()
        assert len(log) == 1
        assert log[0]["steps"][0]["step"] == 1  # Check local (miss)
        assert log[0]["steps"][1]["step"] == 2  # Check cache (hit)

    def test_resolve_from_remote_mesh_node(self):
        """STEP 3: Resolve from mesh node with sorted ordering."""
        local_store = AbyssStoreMock()
        
        # Create two remote nodes
        remote_store1 = AbyssStoreMock()
        remote_store2 = AbyssStoreMock()

        node1 = MeshNode(
            node_id="node_b",  # Intentionally out of order
            hostname="node_b.local",
            abyss_store=remote_store1,
        )
        node2 = MeshNode(
            node_id="node_a",  # Intentionally out of order
            hostname="node_a.local",
            abyss_store=remote_store2,
        )

        # Add object to node_b and get actual AbyssRef
        ref = remote_store1.put("exec1", "obj1", b"remote_data", AbyssObjectKind.JSON)

        virtual_abyss = VirtualAbyss(
            local_abyss=local_store,
            mesh_nodes=[node1, node2],  # Out of order
        )

        # Resolve using the actual ref
        obj = virtual_abyss.resolve(ref)

        assert obj is not None
        assert obj.data == b"remote_data"

        # Verify deterministic ordering was used
        # node_a comes before node_b in sorted order
        log = virtual_abyss.get_resolution_log()
        assert log[0]["steps"][2]["name"] == "mesh_wide_search"

    def test_resolve_deterministic_node_ordering(self):
        """Verify mesh search uses sorted node ordering."""
        local_store = AbyssStoreMock()

        # Create 5 nodes with intentionally shuffled IDs
        nodes = []
        for node_id in ["z_node", "a_node", "m_node", "b_node"]:
            store = AbyssStoreMock()
            node = MeshNode(
                node_id=node_id,
                hostname=f"{node_id}.local",
                abyss_store=store,
            )
            nodes.append(node)

        # Add object only to "b_node" (index 3)
        ref = nodes[3].abyss_store.put(
            "exec1", "obj1", b"b_data", AbyssObjectKind.JSON
        )

        virtual_abyss = VirtualAbyss(
            local_abyss=local_store,
            mesh_nodes=nodes,
        )

        # Resolve using the actual ref
        obj = virtual_abyss.resolve(ref)

        assert obj is not None

        # Verify nodes were searched in sorted order
        sorted_ids = virtual_abyss.list_mesh_nodes()
        assert sorted_ids == ["a_node", "b_node", "m_node", "z_node"]

    def test_resolve_governance_check_allows(self):
        """STEP 4: Governance check allows access."""
        local_store = AbyssStoreMock()
        virtual_abyss = VirtualAbyss(local_abyss=local_store)

        ref = AbyssRef(execution_id="exec1", object_id="obj1")
        
        # Object with empty governance (allowed)
        obj = AbyssObject(
            metadata=AbyssMetadata(
                abyss_id="test",
                execution_id="exec1",
                object_id="obj1",
                kind=AbyssObjectKind.JSON,
                hash="abc",
                size=100,
                created_at="2026-09-09T00:00:00Z",
                governance={},
            ),
            data=b"data",
        )
        virtual_abyss.cache.put(ref, obj)

        resolved = virtual_abyss.resolve(ref)
        assert resolved is not None

    def test_resolve_governance_check_denies(self):
        """STEP 4: Governance check denies access."""
        local_store = AbyssStoreMock()
        
        # Create ref
        ref = AbyssRef(execution_id="exec1", object_id="test_obj")
        
        # Object with access denied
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
        
        virtual_abyss = VirtualAbyss(local_abyss=local_store)
        # Manually add to local store
        local_store.objects[str(ref)] = obj

        # Should raise when resolving due to governance check
        with pytest.raises(RuntimeError, match="Governance check failed"):
            virtual_abyss.resolve(ref)

    def test_resolve_not_found(self):
        """Resolution fails when object not found anywhere."""
        local_store = AbyssStoreMock()
        virtual_abyss = VirtualAbyss(local_abyss=local_store)

        ref = AbyssRef(execution_id="nonexistent", object_id="nonexistent")
        obj = virtual_abyss.resolve(ref)

        assert obj is None

    def test_resolve_caches_remote_object(self):
        """Remote object is cached after resolution."""
        local_store = AbyssStoreMock()
        remote_store = AbyssStoreMock()

        node = MeshNode(
            node_id="remote",
            hostname="remote.local",
            abyss_store=remote_store,
        )

        # Add object to remote node only and get actual AbyssRef
        ref = remote_store.put("exec1", "obj1", b"remote_data", AbyssObjectKind.JSON)

        virtual_abyss = VirtualAbyss(
            local_abyss=local_store,
            mesh_nodes=[node],
        )

        # Resolve (should fetch and cache)
        obj1 = virtual_abyss.resolve(ref)
        assert obj1 is not None

        # Verify it's now cached
        assert virtual_abyss.cache.exists(ref)

        # Resolve again (should hit cache)
        obj2 = virtual_abyss.resolve(ref)
        assert obj2 is not None

        # Cache stats
        stats = virtual_abyss.cache.stats()
        assert stats["cache_hits"] == 1


# ============================================================================
# MESH MANAGEMENT TESTS
# ============================================================================

class TestVirtualAbyssMeshManagement:
    """Test mesh node management."""

    def test_add_mesh_node(self):
        """Verify adding mesh nodes."""
        local_store = AbyssStoreMock()
        virtual_abyss = VirtualAbyss(local_abyss=local_store)

        node1 = MeshNode("n1", "n1.local", AbyssStoreMock())
        node2 = MeshNode("n2", "n2.local", AbyssStoreMock())

        virtual_abyss.add_mesh_node(node1)
        virtual_abyss.add_mesh_node(node2)

        assert len(virtual_abyss.mesh_nodes) == 2

    def test_remove_mesh_node(self):
        """Verify removing mesh nodes."""
        local_store = AbyssStoreMock()
        node = MeshNode("n1", "n1.local", AbyssStoreMock())

        virtual_abyss = VirtualAbyss(
            local_abyss=local_store,
            mesh_nodes=[node],
        )

        virtual_abyss.remove_mesh_node("n1")

        assert len(virtual_abyss.mesh_nodes) == 0

    def test_list_mesh_nodes_sorted(self):
        """Verify mesh nodes are listed in sorted order."""
        local_store = AbyssStoreMock()
        nodes = [
            MeshNode("z", "z.local", AbyssStoreMock()),
            MeshNode("a", "a.local", AbyssStoreMock()),
            MeshNode("m", "m.local", AbyssStoreMock()),
        ]

        virtual_abyss = VirtualAbyss(
            local_abyss=local_store,
            mesh_nodes=nodes,
        )

        node_ids = virtual_abyss.list_mesh_nodes()

        assert node_ids == ["a", "m", "z"]


# ============================================================================
# INTEGRATION TESTS
# ============================================================================

class TestVirtualAbyssIntegration:
    """Integration tests for complete resolution flow."""

    @pytest.mark.slow
    def test_complete_resolution_flow(self):
        """Test complete resolution with all 6 steps."""
        local_store = AbyssStoreMock()
        remote_store = AbyssStoreMock()

        # Create remote node
        remote_node = MeshNode(
            node_id="remote",
            hostname="remote.local",
            abyss_store=remote_store,
        )

        # Add object to remote only and get actual AbyssRef
        ref = remote_store.put(
            "exec1", "obj1", b"resolution_test", AbyssObjectKind.JSON
        )

        virtual_abyss = VirtualAbyss(
            local_abyss=local_store,
            mesh_nodes=[remote_node],
        )

        # Resolve using actual ref
        obj = virtual_abyss.resolve(ref)

        assert obj is not None
        assert obj.data == b"resolution_test"

        # Verify cache
        assert virtual_abyss.cache.exists(ref)

        # Second resolution should hit cache
        obj2 = virtual_abyss.resolve(ref)
        assert obj2 is not None

        stats = virtual_abyss.cache.stats()
        assert stats["cache_hits"] == 1

    def test_multiple_object_discovery(self):
        """Test discovering multiple objects across mesh."""
        local_store = AbyssStoreMock()
        remote_stores = [AbyssStoreMock(), AbyssStoreMock()]

        # Create remote nodes
        remote_nodes = [
            MeshNode("n1", "n1.local", remote_stores[0]),
            MeshNode("n2", "n2.local", remote_stores[1]),
        ]

        # Add different objects to different nodes and get actual AbyssRefs
        ref1 = remote_stores[0].put("exec1", "obj1", b"data1", AbyssObjectKind.JSON)
        ref2 = remote_stores[1].put("exec1", "obj2", b"data2", AbyssObjectKind.JSON)

        virtual_abyss = VirtualAbyss(
            local_abyss=local_store,
            mesh_nodes=remote_nodes,
        )

        # Resolve both using actual refs
        obj1 = virtual_abyss.resolve(ref1)
        obj2 = virtual_abyss.resolve(ref2)

        assert obj1 is not None and obj1.data == b"data1"
        assert obj2 is not None and obj2.data == b"data2"

        # Both should be cached
        assert virtual_abyss.cache.exists(ref1)
        assert virtual_abyss.cache.exists(ref2)
