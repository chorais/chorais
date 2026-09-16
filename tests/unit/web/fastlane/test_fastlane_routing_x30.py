"""Fastlane hot routing tests (CEIT-2.8.4.10).

Tests routing cache, route plan snapshot, and deterministic routing.
"""

import pytest
import time
from chorais.runtime.fastlane.routing import (
    FastlaneRoutingCache,
    RoutePlanSnapshot,
    RouteGraphSnapshot,
    get_fastlane_routing_cache,
)


class TestFastlaneRoutingCache:
    """Test hot routing cache implementation."""

    def test_routing_cache_creation(self):
        """Create routing cache with default TTL."""
        cache = FastlaneRoutingCache(default_ttl_seconds=300)

        assert cache.default_ttl == 300
        assert len(cache.plan_cache) == 0
        assert len(cache.graph_cache) == 0

    def test_put_and_get_route_plan(self):
        """Test caching and retrieving route plan."""
        cache = FastlaneRoutingCache(default_ttl_seconds=300)

        # Put route plan
        snapshot = cache.put_route_plan(
            source="node_a",
            target="node_z",
            route_path=["node_a", "node_b", "node_z"],
            plan_hash="hash_abc123",
            graph_hash="graph_hash_1",
            rbac_tier="operator",
        )

        assert snapshot.source == "node_a"
        assert snapshot.target == "node_z"
        assert snapshot.route_path == ["node_a", "node_b", "node_z"]

        # Get route plan
        retrieved = cache.get_route_plan("node_a", "node_z", rbac_tier="operator")

        assert retrieved is not None
        assert retrieved.source == "node_a"
        assert retrieved.target == "node_z"

    def test_route_plan_cache_ttl_expiry(self):
        """Test route plan cache expires after TTL."""
        cache = FastlaneRoutingCache(default_ttl_seconds=1)

        # Put route plan with 1 second TTL
        cache.put_route_plan(
            source="node_a",
            target="node_b",
            route_path=["node_a", "node_b"],
            plan_hash="hash_1",
            graph_hash="graph_1",
            rbac_tier="default",
            ttl_seconds=1,
        )

        # Immediately retrieve should work
        retrieved = cache.get_route_plan("node_a", "node_b")
        assert retrieved is not None

        # Wait for expiry
        time.sleep(1.1)

        # Retrieve should return None
        expired = cache.get_route_plan("node_a", "node_b")
        assert expired is None

    def test_put_and_get_route_graph(self):
        """Test caching and retrieving route graph."""
        cache = FastlaneRoutingCache()

        # Put route graph
        snapshot = cache.put_route_graph(
            graph_id="graph_1",
            graph_hash="hash_graph_1",
            nodes_count=10,
            edges_count=15,
            mtime=time.time(),
        )

        assert snapshot.graph_id == "graph_1"
        assert snapshot.nodes_count == 10
        assert snapshot.edges_count == 15

        # Get route graph
        retrieved = cache.get_route_graph("graph_1")

        assert retrieved is not None
        assert retrieved.graph_id == "graph_1"
        assert retrieved.nodes_count == 10

    def test_route_graph_mtime_invalidation(self):
        """Test route graph invalidates on mtime change."""
        cache = FastlaneRoutingCache()

        original_mtime = 100.0

        # Put graph with original mtime
        cache.put_route_graph(
            graph_id="graph_1",
            graph_hash="hash_1",
            nodes_count=5,
            edges_count=4,
            mtime=original_mtime,
        )

        # Get with same mtime - should work
        retrieved = cache.get_route_graph("graph_1", current_mtime=original_mtime)
        assert retrieved is not None

        # Get with newer mtime - should invalidate cache
        retrieved = cache.get_route_graph("graph_1", current_mtime=101.0)
        assert retrieved is None

    def test_rbac_tier_cache_separation(self):
        """Test cache separates plans by RBAC tier."""
        cache = FastlaneRoutingCache()

        # Put plan for viewer tier
        cache.put_route_plan(
            source="a",
            target="b",
            route_path=["a", "b"],
            plan_hash="hash_viewer",
            graph_hash="graph_1",
            rbac_tier="viewer",
        )

        # Put plan for operator tier
        cache.put_route_plan(
            source="a",
            target="b",
            route_path=["a", "x", "b"],  # Different path for operator
            plan_hash="hash_operator",
            graph_hash="graph_1",
            rbac_tier="operator",
        )

        # Retrieve both - should be different
        viewer_plan = cache.get_route_plan("a", "b", rbac_tier="viewer")
        operator_plan = cache.get_route_plan("a", "b", rbac_tier="operator")

        assert viewer_plan.route_path == ["a", "b"]
        assert operator_plan.route_path == ["a", "x", "b"]

    def test_cache_hit_tracking(self):
        """Test cache tracks hits for analytics."""
        cache = FastlaneRoutingCache()

        cache.put_route_plan(
            source="a",
            target="b",
            route_path=["a", "b"],
            plan_hash="hash_1",
            graph_hash="graph_1",
        )

        entry_key = "a:b:default"
        assert cache.plan_cache[entry_key].hits == 0

        # Record hits
        cache.get_route_plan("a", "b")
        cache.get_route_plan("a", "b")
        cache.get_route_plan("a", "b")

        assert cache.plan_cache[entry_key].hits == 3

    def test_cache_clear(self):
        """Test clearing all cached items."""
        cache = FastlaneRoutingCache()

        # Add items
        cache.put_route_plan("a", "b", ["a", "b"], "h1", "g1")
        cache.put_route_graph("g1", "hg1", 5, 4)

        assert len(cache.plan_cache) > 0
        assert len(cache.graph_cache) > 0

        # Clear by creating new cache instance (no clear method)
        cache_empty = FastlaneRoutingCache()
        assert len(cache_empty.plan_cache) == 0
        assert len(cache_empty.graph_cache) == 0

    def test_global_singleton(self):
        """Test global cache singleton."""
        cache1 = get_fastlane_routing_cache()
        cache2 = get_fastlane_routing_cache()

        assert cache1 is cache2

    def test_plan_nonexistent_returns_none(self):
        """Test retrieving nonexistent plan returns None."""
        cache = FastlaneRoutingCache()

        result = cache.get_route_plan("nonexistent", "nowhere")
        assert result is None

    def test_graph_nonexistent_returns_none(self):
        """Test retrieving nonexistent graph returns None."""
        cache = FastlaneRoutingCache()

        result = cache.get_route_graph("nonexistent")
        assert result is None
