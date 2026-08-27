"""Fastlane hot routing cache (CEIT-2.8.4.10).

Caches RoutePlan and RouteGraph snapshots to avoid repeated:
- SHA-256 hashing
- Graph traversal
- Governance filtering
- Plan computation
"""

import hashlib
import json
import time
from dataclasses import dataclass, field
from typing import Dict, Optional, Tuple
from datetime import datetime, timezone


@dataclass
class RouteGraphSnapshot:
    """Snapshot of route graph at a point in time."""

    graph_id: str
    graph_hash: str
    nodes_count: int
    edges_count: int
    captured_at: str  # ISO format
    mtime: Optional[float] = None  # Modification time for invalidation


@dataclass
class RoutePlanSnapshot:
    """Snapshot of a cached route plan."""

    plan_id: str
    source: str
    target: str
    route_path: list
    plan_hash: str
    graph_hash: str  # Links to graph version
    captured_at: str  # ISO format
    ttl_seconds: int = 300  # Default 5-minute TTL
    rbac_tier: str = "default"  # RBAC tier this plan is valid for


@dataclass
class FastlaneRoutingCacheEntry:
    """Single cache entry for routing."""

    entry_key: str  # "{source}:{target}:{rbac_tier}"
    plan_snapshot: RoutePlanSnapshot
    cached_at: float  # time.time()
    hits: int = 0
    last_hit: Optional[float] = None

    def is_expired(self, ttl_seconds: int) -> bool:
        """Check if cache entry expired."""
        return (time.time() - self.cached_at) > ttl_seconds

    def record_hit(self) -> None:
        """Record cache hit."""
        self.hits += 1
        self.last_hit = time.time()


class FastlaneRoutingCache:
    """Centralized hot routing cache with TTL + mtime invalidation."""

    def __init__(self, default_ttl_seconds: int = 300):
        """Initialize cache.
        
        Args:
            default_ttl_seconds: Default TTL for route plans (5 min)
        """
        self.default_ttl = default_ttl_seconds
        self.plan_cache: Dict[str, FastlaneRoutingCacheEntry] = {}
        self.graph_cache: Dict[str, RouteGraphSnapshot] = {}
        self.graph_mtime_tracker: Dict[str, Optional[float]] = {}

    def put_route_plan(
        self,
        source: str,
        target: str,
        route_path: list,
        plan_hash: str,
        graph_hash: str,
        rbac_tier: str = "default",
        ttl_seconds: Optional[int] = None,
    ) -> RoutePlanSnapshot:
        """Cache a route plan.
        
        Args:
            source: Source node
            target: Target node
            route_path: List of nodes in path
            plan_hash: Deterministic hash of plan
            graph_hash: Hash of graph this plan was built on
            rbac_tier: RBAC tier for which plan is valid
            ttl_seconds: Custom TTL or use default
            
        Returns:
            Cached RoutePlanSnapshot
        """
        entry_key = f"{source}:{target}:{rbac_tier}"
        ttl = ttl_seconds or self.default_ttl

        snapshot = RoutePlanSnapshot(
            plan_id=plan_hash,
            source=source,
            target=target,
            route_path=route_path,
            plan_hash=plan_hash,
            graph_hash=graph_hash,
            captured_at=datetime.now(timezone.utc).isoformat(),
            ttl_seconds=ttl,
            rbac_tier=rbac_tier,
        )

        cache_entry = FastlaneRoutingCacheEntry(
            entry_key=entry_key,
            plan_snapshot=snapshot,
            cached_at=time.time(),
        )

        self.plan_cache[entry_key] = cache_entry
        return snapshot

    def get_route_plan(
        self,
        source: str,
        target: str,
        rbac_tier: str = "default",
    ) -> Optional[RoutePlanSnapshot]:
        """Retrieve cached route plan.
        
        Args:
            source: Source node
            target: Target node
            rbac_tier: RBAC tier
            
        Returns:
            Cached RoutePlanSnapshot or None if expired/missing
        """
        entry_key = f"{source}:{target}:{rbac_tier}"

        if entry_key not in self.plan_cache:
            return None

        entry = self.plan_cache[entry_key]

        if entry.is_expired(entry.plan_snapshot.ttl_seconds):
            del self.plan_cache[entry_key]
            return None

        entry.record_hit()
        return entry.plan_snapshot

    def put_route_graph(
        self,
        graph_id: str,
        graph_hash: str,
        nodes_count: int,
        edges_count: int,
        mtime: Optional[float] = None,
    ) -> RouteGraphSnapshot:
        """Cache a route graph snapshot.
        
        Args:
            graph_id: Graph identifier
            graph_hash: Deterministic hash of graph
            nodes_count: Number of nodes
            edges_count: Number of edges
            mtime: Graph modification time for invalidation
            
        Returns:
            Cached RouteGraphSnapshot
        """
        snapshot = RouteGraphSnapshot(
            graph_id=graph_id,
            graph_hash=graph_hash,
            nodes_count=nodes_count,
            edges_count=edges_count,
            captured_at=datetime.now(timezone.utc).isoformat(),
            mtime=mtime,
        )

        self.graph_cache[graph_id] = snapshot
        self.graph_mtime_tracker[graph_id] = mtime
        return snapshot

    def get_route_graph(
        self,
        graph_id: str,
        current_mtime: Optional[float] = None,
    ) -> Optional[RouteGraphSnapshot]:
        """Retrieve cached route graph.
        
        Args:
            graph_id: Graph identifier
            current_mtime: Current graph mtime for invalidation check
            
        Returns:
            Cached RouteGraphSnapshot or None if expired/modified
        """
        if graph_id not in self.graph_cache:
            return None

        snapshot = self.graph_cache[graph_id]

        # Check if graph was modified
        if current_mtime is not None:
            if snapshot.mtime != current_mtime:
                # Graph was modified, invalidate cache
                del self.graph_cache[graph_id]
                del self.graph_mtime_tracker[graph_id]
                return None

        return snapshot

    def invalidate_route_plans_for_graph(self, graph_hash: str) -> int:
        """Invalidate all route plans built on a specific graph.
        
        Args:
            graph_hash: Hash of modified graph
            
        Returns:
            Number of cache entries invalidated
        """
        to_remove = [
            key
            for key, entry in self.plan_cache.items()
            if entry.plan_snapshot.graph_hash == graph_hash
        ]

        for key in to_remove:
            del self.plan_cache[key]

        return len(to_remove)

    def invalidate_graph(self, graph_id: str) -> None:
        """Explicitly invalidate a route graph.
        
        Args:
            graph_id: Graph identifier
        """
        if graph_id in self.graph_cache:
            del self.graph_cache[graph_id]
        if graph_id in self.graph_mtime_tracker:
            del self.graph_mtime_tracker[graph_id]

    def clear_all(self) -> None:
        """Clear all cached data."""
        self.plan_cache.clear()
        self.graph_cache.clear()
        self.graph_mtime_tracker.clear()

    def stats(self) -> Dict:
        """Get cache statistics."""
        total_hits = sum(entry.hits for entry in self.plan_cache.values())
        return {
            "cached_plans": len(self.plan_cache),
            "cached_graphs": len(self.graph_cache),
            "total_hits": total_hits,
            "avg_hits_per_plan": (
                total_hits / len(self.plan_cache) if self.plan_cache else 0
            ),
        }


# Global singleton
_fastlane_routing_cache: Optional[FastlaneRoutingCache] = None


def get_fastlane_routing_cache() -> FastlaneRoutingCache:
    """Get or create global fastlane routing cache."""
    global _fastlane_routing_cache
    if _fastlane_routing_cache is None:
        _fastlane_routing_cache = FastlaneRoutingCache()
    return _fastlane_routing_cache


def reset_fastlane_routing_cache() -> None:
    """Reset global fastlane routing cache (test isolation)."""
    global _fastlane_routing_cache
    _fastlane_routing_cache = None
