"""Fastlane hot envelope cache (CEIT-2.8.4.10).

Caches pre-serialized deterministic envelopes to avoid repeated:
- JSON serialization
- SHA-256 hashing
- Deterministic key ordering
- Governance context encoding
"""

import hashlib
import json
import time
from dataclasses import dataclass
from typing import Dict, Optional
from datetime import datetime, timezone


@dataclass
class EnvelopeSnapshot:
    """Snapshot of a serialized and hashed envelope."""

    envelope_id: str  # request_id or response_id
    envelope_type: str  # "request" or "response"
    envelope_json: str  # Pre-serialized deterministic JSON
    envelope_hash: str  # Pre-computed SHA-256
    captured_at: str  # ISO format
    ttl_seconds: int = 60  # Default 1-minute TTL (short-lived)
    user_id: Optional[str] = None  # For RBAC filtering
    session_id: Optional[str] = None  # For session binding
    roles: Optional[list] = None  # Cached roles


@dataclass
class FastlaneEnvelopeCacheEntry:
    """Single cache entry for envelope."""

    entry_key: str  # envelope_id
    envelope_snapshot: EnvelopeSnapshot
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


class FastlaneEnvelopeCache:
    """Centralized hot envelope cache with TTL invalidation."""

    def __init__(self, default_ttl_seconds: int = 60):
        """Initialize cache.
        
        Args:
            default_ttl_seconds: Default TTL for envelopes (1 min)
        """
        self.default_ttl = default_ttl_seconds
        self.envelope_cache: Dict[str, FastlaneEnvelopeCacheEntry] = {}
        self.user_envelope_index: Dict[str, list] = {}  # user_id -> [envelope_ids]
        self.session_envelope_index: Dict[str, list] = {}  # session_id -> [envelope_ids]

    def put_request_envelope(
        self,
        request_id: str,
        envelope_json: str,
        envelope_hash: str,
        user_id: Optional[str] = None,
        session_id: Optional[str] = None,
        roles: Optional[list] = None,
        ttl_seconds: Optional[int] = None,
    ) -> EnvelopeSnapshot:
        """Cache a request envelope.
        
        Args:
            request_id: Request identifier
            envelope_json: Pre-serialized deterministic JSON
            envelope_hash: Pre-computed SHA-256 hash
            user_id: User ID for filtering
            session_id: Session ID for binding
            roles: User roles
            ttl_seconds: Custom TTL or use default
            
        Returns:
            Cached EnvelopeSnapshot
        """
        return self._put_envelope(
            envelope_id=request_id,
            envelope_type="request",
            envelope_json=envelope_json,
            envelope_hash=envelope_hash,
            user_id=user_id,
            session_id=session_id,
            roles=roles,
            ttl_seconds=ttl_seconds,
        )

    def put_response_envelope(
        self,
        response_id: str,
        envelope_json: str,
        envelope_hash: str,
        user_id: Optional[str] = None,
        session_id: Optional[str] = None,
        roles: Optional[list] = None,
        ttl_seconds: Optional[int] = None,
    ) -> EnvelopeSnapshot:
        """Cache a response envelope.
        
        Args:
            response_id: Response identifier
            envelope_json: Pre-serialized deterministic JSON
            envelope_hash: Pre-computed SHA-256 hash
            user_id: User ID for filtering
            session_id: Session ID for binding
            roles: User roles
            ttl_seconds: Custom TTL or use default
            
        Returns:
            Cached EnvelopeSnapshot
        """
        return self._put_envelope(
            envelope_id=response_id,
            envelope_type="response",
            envelope_json=envelope_json,
            envelope_hash=envelope_hash,
            user_id=user_id,
            session_id=session_id,
            roles=roles,
            ttl_seconds=ttl_seconds,
        )

    def _put_envelope(
        self,
        envelope_id: str,
        envelope_type: str,
        envelope_json: str,
        envelope_hash: str,
        user_id: Optional[str] = None,
        session_id: Optional[str] = None,
        roles: Optional[list] = None,
        ttl_seconds: Optional[int] = None,
    ) -> EnvelopeSnapshot:
        """Internal: cache an envelope with metadata.
        
        Args:
            envelope_id: Unique envelope identifier
            envelope_type: "request" or "response"
            envelope_json: Pre-serialized JSON
            envelope_hash: Pre-computed hash
            user_id: Optional user ID
            session_id: Optional session ID
            roles: Optional roles list
            ttl_seconds: Custom TTL
            
        Returns:
            Cached EnvelopeSnapshot
        """
        ttl = ttl_seconds or self.default_ttl

        snapshot = EnvelopeSnapshot(
            envelope_id=envelope_id,
            envelope_type=envelope_type,
            envelope_json=envelope_json,
            envelope_hash=envelope_hash,
            captured_at=datetime.now(timezone.utc).isoformat(),
            ttl_seconds=ttl,
            user_id=user_id,
            session_id=session_id,
            roles=roles or [],
        )

        cache_entry = FastlaneEnvelopeCacheEntry(
            entry_key=envelope_id,
            envelope_snapshot=snapshot,
            cached_at=time.time(),
        )

        self.envelope_cache[envelope_id] = cache_entry

        # Update indexes
        if user_id:
            if user_id not in self.user_envelope_index:
                self.user_envelope_index[user_id] = []
            self.user_envelope_index[user_id].append(envelope_id)

        if session_id:
            if session_id not in self.session_envelope_index:
                self.session_envelope_index[session_id] = []
            self.session_envelope_index[session_id].append(envelope_id)

        return snapshot

    def get_envelope(self, envelope_id: str) -> Optional[EnvelopeSnapshot]:
        """Retrieve cached envelope.
        
        Args:
            envelope_id: Envelope identifier
            
        Returns:
            Cached EnvelopeSnapshot or None if expired/missing
        """
        if envelope_id not in self.envelope_cache:
            return None

        entry = self.envelope_cache[envelope_id]

        if entry.is_expired(entry.envelope_snapshot.ttl_seconds):
            self._remove_envelope(envelope_id)
            return None

        entry.record_hit()
        return entry.envelope_snapshot

    def get_envelopes_for_user(self, user_id: str) -> list:
        """Get all cached envelopes for a user.
        
        Args:
            user_id: User identifier
            
        Returns:
            List of valid EnvelopeSnapshots
        """
        if user_id not in self.user_envelope_index:
            return []

        envelope_ids = self.user_envelope_index[user_id]
        valid_envelopes = []

        for envelope_id in envelope_ids[:]:  # Copy to avoid mutation during iteration
            snapshot = self.get_envelope(envelope_id)
            if snapshot is None:
                # Remove expired envelope from index
                envelope_ids.remove(envelope_id)
            else:
                valid_envelopes.append(snapshot)

        return valid_envelopes

    def get_envelopes_for_session(self, session_id: str) -> list:
        """Get all cached envelopes for a session.
        
        Args:
            session_id: Session identifier
            
        Returns:
            List of valid EnvelopeSnapshots
        """
        if session_id not in self.session_envelope_index:
            return []

        envelope_ids = self.session_envelope_index[session_id]
        valid_envelopes = []

        for envelope_id in envelope_ids[:]:  # Copy to avoid mutation
            snapshot = self.get_envelope(envelope_id)
            if snapshot is None:
                envelope_ids.remove(envelope_id)
            else:
                valid_envelopes.append(snapshot)

        return valid_envelopes

    def _remove_envelope(self, envelope_id: str) -> None:
        """Internal: remove envelope from all indexes.
        
        Args:
            envelope_id: Envelope to remove
        """
        if envelope_id not in self.envelope_cache:
            return

        snapshot = self.envelope_cache[envelope_id]

        # Remove from cache
        del self.envelope_cache[envelope_id]

        # Remove from user index
        if snapshot.user_id and snapshot.user_id in self.user_envelope_index:
            try:
                self.user_envelope_index[snapshot.user_id].remove(envelope_id)
            except ValueError:
                pass

        # Remove from session index
        if snapshot.session_id and snapshot.session_id in self.session_envelope_index:
            try:
                self.session_envelope_index[snapshot.session_id].remove(envelope_id)
            except ValueError:
                pass

    def invalidate_user_envelopes(self, user_id: str) -> int:
        """Invalidate all envelopes for a user.
        
        Args:
            user_id: User identifier
            
        Returns:
            Number of envelopes invalidated
        """
        if user_id not in self.user_envelope_index:
            return 0

        envelope_ids = self.user_envelope_index[user_id][:]
        count = 0

        for envelope_id in envelope_ids:
            if envelope_id in self.envelope_cache:
                self._remove_envelope(envelope_id)
                count += 1

        del self.user_envelope_index[user_id]
        return count

    def invalidate_session_envelopes(self, session_id: str) -> int:
        """Invalidate all envelopes for a session.
        
        Args:
            session_id: Session identifier
            
        Returns:
            Number of envelopes invalidated
        """
        if session_id not in self.session_envelope_index:
            return 0

        envelope_ids = self.session_envelope_index[session_id][:]
        count = 0

        for envelope_id in envelope_ids:
            if envelope_id in self.envelope_cache:
                self._remove_envelope(envelope_id)
                count += 1

        del self.session_envelope_index[session_id]
        return count

    def clear_all(self) -> None:
        """Clear all cached data."""
        self.envelope_cache.clear()
        self.user_envelope_index.clear()
        self.session_envelope_index.clear()

    def stats(self) -> Dict:
        """Get cache statistics."""
        total_hits = sum(entry.hits for entry in self.envelope_cache.values())
        return {
            "cached_envelopes": len(self.envelope_cache),
            "indexed_users": len(self.user_envelope_index),
            "indexed_sessions": len(self.session_envelope_index),
            "total_hits": total_hits,
            "avg_hits_per_envelope": (
                total_hits / len(self.envelope_cache)
                if self.envelope_cache
                else 0
            ),
        }


# Global singleton
_fastlane_envelope_cache: Optional[FastlaneEnvelopeCache] = None


def get_fastlane_envelope_cache() -> FastlaneEnvelopeCache:
    """Get or create global fastlane envelope cache."""
    global _fastlane_envelope_cache
    if _fastlane_envelope_cache is None:
        _fastlane_envelope_cache = FastlaneEnvelopeCache()
    return _fastlane_envelope_cache


def reset_fastlane_envelope_cache() -> None:
    """Reset global fastlane envelope cache (test isolation)."""
    global _fastlane_envelope_cache
    _fastlane_envelope_cache = None
