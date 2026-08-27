"""Fastlane hot provenance cache (CEIT-2.8.4.10).

Caches pre-computed provenance chain entries to avoid repeated:
- Provenance chain rebuilding
- O(n log n) sorting by timestamp
- Chain integrity validation
- Provenance event querying
"""

import time
from dataclasses import dataclass, field
from typing import Dict, Optional, List
from datetime import datetime, timezone


@dataclass
class ProvenanceChainEntry:
    """Single entry in a provenance chain."""

    entry_id: str
    provenance_id: str  # Links to parent chain
    event_type: str  # e.g., "certificate_issued", "routing_plan_executed"
    actor: str  # Who/what caused this event
    timestamp_utc: str  # ISO format
    event_data: Dict = field(default_factory=dict)  # Event metadata


@dataclass
class ProvenanceChainSnapshot:
    """Snapshot of a complete provenance chain."""

    chain_id: str  # Root provenance ID
    chain_entries: List[ProvenanceChainEntry]  # Entries in chronological order
    chain_length: int
    chain_hash: str  # Hash of entire ordered chain
    integrity_valid: bool  # Whether chain passes continuity checks
    captured_at: str  # ISO format
    ttl_seconds: int = 600  # Default 10-minute TTL (chains are long-lived)


@dataclass
class FastlaneProvenanceCacheEntry:
    """Single cache entry for provenance chain."""

    entry_key: str  # chain_id
    chain_snapshot: ProvenanceChainSnapshot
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


class FastlaneProvenanceCache:
    """Centralized hot provenance cache with TTL invalidation."""

    def __init__(self, default_ttl_seconds: int = 600):
        """Initialize cache.
        
        Args:
            default_ttl_seconds: Default TTL for provenance chains (10 min)
        """
        self.default_ttl = default_ttl_seconds
        self.chain_cache: Dict[str, FastlaneProvenanceCacheEntry] = {}
        self.actor_chain_index: Dict[str, List[str]] = {}  # actor -> [chain_ids]

    def put_provenance_chain(
        self,
        chain_id: str,
        chain_entries: List[ProvenanceChainEntry],
        chain_hash: str,
        integrity_valid: bool = True,
        ttl_seconds: Optional[int] = None,
    ) -> ProvenanceChainSnapshot:
        """Cache a complete provenance chain.
        
        Args:
            chain_id: Root provenance ID
            chain_entries: Ordered list of provenance entries
            chain_hash: Hash of entire chain
            integrity_valid: Whether chain passes continuity checks
            ttl_seconds: Custom TTL or use default
            
        Returns:
            Cached ProvenanceChainSnapshot
        """
        ttl = ttl_seconds or self.default_ttl

        snapshot = ProvenanceChainSnapshot(
            chain_id=chain_id,
            chain_entries=chain_entries,
            chain_length=len(chain_entries),
            chain_hash=chain_hash,
            integrity_valid=integrity_valid,
            captured_at=datetime.now(timezone.utc).isoformat(),
            ttl_seconds=ttl,
        )

        cache_entry = FastlaneProvenanceCacheEntry(
            entry_key=chain_id,
            chain_snapshot=snapshot,
            cached_at=time.time(),
        )

        self.chain_cache[chain_id] = cache_entry

        # Index by actor
        for entry in chain_entries:
            if entry.actor not in self.actor_chain_index:
                self.actor_chain_index[entry.actor] = []
            if chain_id not in self.actor_chain_index[entry.actor]:
                self.actor_chain_index[entry.actor].append(chain_id)

        return snapshot

    def get_provenance_chain(
        self, chain_id: str
    ) -> Optional[ProvenanceChainSnapshot]:
        """Retrieve cached provenance chain.
        
        Args:
            chain_id: Root provenance ID
            
        Returns:
            Cached ProvenanceChainSnapshot or None if expired/missing
        """
        if chain_id not in self.chain_cache:
            return None

        entry = self.chain_cache[chain_id]

        if entry.is_expired(entry.chain_snapshot.ttl_seconds):
            self._remove_chain(chain_id)
            return None

        entry.record_hit()
        return entry.chain_snapshot

    def get_chains_by_actor(self, actor: str) -> List[ProvenanceChainSnapshot]:
        """Get all cached chains involving an actor.
        
        Args:
            actor: Actor identifier
            
        Returns:
            List of ProvenanceChainSnapshots
        """
        if actor not in self.actor_chain_index:
            return []

        chain_ids = self.actor_chain_index[actor]
        valid_chains = []

        for chain_id in chain_ids[:]:
            snapshot = self.get_provenance_chain(chain_id)
            if snapshot is None:
                chain_ids.remove(chain_id)
            else:
                valid_chains.append(snapshot)

        return valid_chains

    def append_entry_to_chain(
        self,
        chain_id: str,
        entry: ProvenanceChainEntry,
    ) -> bool:
        """Append an entry to a cached chain.
        
        Args:
            chain_id: Root provenance ID
            entry: ProvenanceChainEntry to append
            
        Returns:
            True if appended, False if chain not found or expired
        """
        snapshot = self.get_provenance_chain(chain_id)
        if snapshot is None:
            return False

        # Append to chain
        snapshot.chain_entries.append(entry)
        snapshot.chain_length = len(snapshot.chain_entries)

        # Update actor index
        if entry.actor not in self.actor_chain_index:
            self.actor_chain_index[entry.actor] = []
        if chain_id not in self.actor_chain_index[entry.actor]:
            self.actor_chain_index[entry.actor].append(chain_id)

        return True

    def _remove_chain(self, chain_id: str) -> None:
        """Internal: remove chain from indexes.
        
        Args:
            chain_id: Root provenance ID
        """
        if chain_id not in self.chain_cache:
            return

        snapshot = self.chain_cache[chain_id].chain_snapshot
        del self.chain_cache[chain_id]

        # Remove from actor indexes
        for entry in snapshot.chain_entries:
            if entry.actor in self.actor_chain_index:
                try:
                    self.actor_chain_index[entry.actor].remove(chain_id)
                except ValueError:
                    pass

    def invalidate_chain(self, chain_id: str) -> None:
        """Explicitly invalidate a provenance chain.
        
        Args:
            chain_id: Root provenance ID
        """
        self._remove_chain(chain_id)

    def invalidate_chains_by_actor(self, actor: str) -> int:
        """Invalidate all chains involving an actor.
        
        Args:
            actor: Actor identifier
            
        Returns:
            Number of chains invalidated
        """
        if actor not in self.actor_chain_index:
            return 0

        chain_ids = self.actor_chain_index[actor][:]
        count = 0

        for chain_id in chain_ids:
            if chain_id in self.chain_cache:
                self._remove_chain(chain_id)
                count += 1

        del self.actor_chain_index[actor]
        return count

    def clear_all(self) -> None:
        """Clear all cached data."""
        self.chain_cache.clear()
        self.actor_chain_index.clear()

    def stats(self) -> Dict:
        """Get cache statistics."""
        total_hits = sum(entry.hits for entry in self.chain_cache.values())
        total_entries = sum(
            entry.chain_snapshot.chain_length for entry in self.chain_cache.values()
        )
        return {
            "cached_chains": len(self.chain_cache),
            "total_entries_cached": total_entries,
            "indexed_actors": len(self.actor_chain_index),
            "total_hits": total_hits,
            "avg_hits_per_chain": (total_hits / len(self.chain_cache) if self.chain_cache else 0),
            "avg_entries_per_chain": (
                total_entries / len(self.chain_cache) if self.chain_cache else 0
            ),
        }


# Global singleton
_fastlane_provenance_cache: Optional[FastlaneProvenanceCache] = None


def get_fastlane_provenance_cache() -> FastlaneProvenanceCache:
    """Get or create global fastlane provenance cache."""
    global _fastlane_provenance_cache
    if _fastlane_provenance_cache is None:
        _fastlane_provenance_cache = FastlaneProvenanceCache()
    return _fastlane_provenance_cache


def reset_fastlane_provenance_cache() -> None:
    """Reset global fastlane provenance cache (test isolation)."""
    global _fastlane_provenance_cache
    _fastlane_provenance_cache = None
