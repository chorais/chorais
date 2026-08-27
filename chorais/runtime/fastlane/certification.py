"""Fastlane hot certification cache (CEIT-2.8.4.10).

Caches certificate validation results and chain snapshots to avoid repeated:
- Certificate chain validation
- Signature verification
- Expiry checks
- Chain reconstruction
"""

import hashlib
import time
from dataclasses import dataclass
from typing import Dict, Optional, List, Tuple
from datetime import datetime, timezone


@dataclass
class CertificateValidationResult:
    """Result of certificate validation."""

    certificate_id: str
    is_valid: bool
    error_message: Optional[str] = None
    validation_timestamp: str = ""  # ISO format
    scopes_valid: Optional[list] = None  # List of scopes cert is valid for


@dataclass
class CertificateChainSnapshot:
    """Snapshot of a validated certificate chain."""

    chain_id: str  # Root certificate ID
    chain_length: int
    root_issuer: str
    chain_hash: str  # Hash of entire chain
    all_valid: bool  # Whether entire chain is valid
    captured_at: str  # ISO format
    ttl_seconds: int = 300  # Default 5-minute TTL
    mtime: Optional[float] = None  # Modification time


@dataclass
class FastlaneCertificationCacheEntry:
    """Single cache entry for certification."""

    entry_key: str  # certificate_id
    validation_result: Optional[CertificateValidationResult] = None
    chain_snapshot: Optional[CertificateChainSnapshot] = None
    cached_at: float = 0.0
    hits: int = 0
    last_hit: Optional[float] = None

    def is_expired(self, ttl_seconds: int) -> bool:
        """Check if cache entry expired."""
        return (time.time() - self.cached_at) > ttl_seconds

    def record_hit(self) -> None:
        """Record cache hit."""
        self.hits += 1
        self.last_hit = time.time()


class FastlaneCertificationCache:
    """Centralized hot certification cache with TTL + mtime invalidation."""

    def __init__(self, default_ttl_seconds: int = 300):
        """Initialize cache.
        
        Args:
            default_ttl_seconds: Default TTL for certificate validations (5 min)
        """
        self.default_ttl = default_ttl_seconds
        self.validation_cache: Dict[str, FastlaneCertificationCacheEntry] = {}
        self.chain_cache: Dict[str, CertificateChainSnapshot] = {}
        self.issuer_chain_index: Dict[str, List[str]] = {}  # issuer -> [chain_ids]

    def put_validation_result(
        self,
        certificate_id: str,
        is_valid: bool,
        error_message: Optional[str] = None,
        scopes_valid: Optional[list] = None,
        ttl_seconds: Optional[int] = None,
    ) -> CertificateValidationResult:
        """Cache a certificate validation result.
        
        Args:
            certificate_id: Certificate identifier
            is_valid: Whether certificate is valid
            error_message: Optional error message
            scopes_valid: List of scopes where cert is valid
            ttl_seconds: Custom TTL or use default
            
        Returns:
            Cached CertificateValidationResult
        """
        ttl = ttl_seconds or self.default_ttl

        result = CertificateValidationResult(
            certificate_id=certificate_id,
            is_valid=is_valid,
            error_message=error_message,
            validation_timestamp=datetime.now(timezone.utc).isoformat(),
            scopes_valid=scopes_valid or [],
        )

        cache_entry = FastlaneCertificationCacheEntry(
            entry_key=certificate_id,
            validation_result=result,
            cached_at=time.time(),
        )

        self.validation_cache[certificate_id] = cache_entry
        return result

    def get_validation_result(
        self, certificate_id: str
    ) -> Optional[CertificateValidationResult]:
        """Retrieve cached validation result.
        
        Args:
            certificate_id: Certificate identifier
            
        Returns:
            Cached CertificateValidationResult or None if expired/missing
        """
        if certificate_id not in self.validation_cache:
            return None

        entry = self.validation_cache[certificate_id]

        if entry.is_expired(self.default_ttl):
            del self.validation_cache[certificate_id]
            return None

        entry.record_hit()
        return entry.validation_result

    def put_chain_snapshot(
        self,
        chain_id: str,
        chain_length: int,
        root_issuer: str,
        chain_hash: str,
        all_valid: bool,
        mtime: Optional[float] = None,
        ttl_seconds: Optional[int] = None,
    ) -> CertificateChainSnapshot:
        """Cache a certificate chain snapshot.
        
        Args:
            chain_id: Root certificate ID
            chain_length: Length of chain
            root_issuer: Issuer of root
            chain_hash: Hash of entire chain
            all_valid: Whether all chain entries are valid
            mtime: Chain modification time
            ttl_seconds: Custom TTL or use default
            
        Returns:
            Cached CertificateChainSnapshot
        """
        ttl = ttl_seconds or self.default_ttl

        snapshot = CertificateChainSnapshot(
            chain_id=chain_id,
            chain_length=chain_length,
            root_issuer=root_issuer,
            chain_hash=chain_hash,
            all_valid=all_valid,
            captured_at=datetime.now(timezone.utc).isoformat(),
            ttl_seconds=ttl,
            mtime=mtime,
        )

        self.chain_cache[chain_id] = snapshot

        # Index by issuer
        if root_issuer not in self.issuer_chain_index:
            self.issuer_chain_index[root_issuer] = []
        self.issuer_chain_index[root_issuer].append(chain_id)

        return snapshot

    def get_chain_snapshot(
        self,
        chain_id: str,
        current_mtime: Optional[float] = None,
    ) -> Optional[CertificateChainSnapshot]:
        """Retrieve cached chain snapshot.
        
        Args:
            chain_id: Root certificate ID
            current_mtime: Current chain mtime for invalidation
            
        Returns:
            Cached CertificateChainSnapshot or None if expired/modified
        """
        if chain_id not in self.chain_cache:
            return None

        snapshot = self.chain_cache[chain_id]

        # Check modification
        if current_mtime is not None:
            if snapshot.mtime != current_mtime:
                # Chain was modified, invalidate
                self._remove_chain(chain_id)
                return None

        return snapshot

    def get_chains_for_issuer(self, issuer: str) -> list:
        """Get all cached chains for an issuer.
        
        Args:
            issuer: Issuer identifier
            
        Returns:
            List of CertificateChainSnapshots
        """
        if issuer not in self.issuer_chain_index:
            return []

        chain_ids = self.issuer_chain_index[issuer]
        valid_chains = []

        for chain_id in chain_ids[:]:
            if chain_id in self.chain_cache:
                valid_chains.append(self.chain_cache[chain_id])
            else:
                chain_ids.remove(chain_id)

        return valid_chains

    def invalidate_chains_for_issuer(self, issuer: str) -> int:
        """Invalidate all chains for an issuer.
        
        Args:
            issuer: Issuer identifier
            
        Returns:
            Number of chains invalidated
        """
        if issuer not in self.issuer_chain_index:
            return 0

        chain_ids = self.issuer_chain_index[issuer][:]
        count = 0

        for chain_id in chain_ids:
            if chain_id in self.chain_cache:
                self._remove_chain(chain_id)
                count += 1

        del self.issuer_chain_index[issuer]
        return count

    def _remove_chain(self, chain_id: str) -> None:
        """Internal: remove chain from indexes.
        
        Args:
            chain_id: Root certificate ID
        """
        if chain_id not in self.chain_cache:
            return

        snapshot = self.chain_cache[chain_id]
        del self.chain_cache[chain_id]

        # Remove from issuer index
        if snapshot.root_issuer in self.issuer_chain_index:
            try:
                self.issuer_chain_index[snapshot.root_issuer].remove(chain_id)
            except ValueError:
                pass

    def invalidate_certificate(self, certificate_id: str) -> None:
        """Invalidate certificate validation cache.
        
        Args:
            certificate_id: Certificate to invalidate
        """
        if certificate_id in self.validation_cache:
            del self.validation_cache[certificate_id]

    def clear_all(self) -> None:
        """Clear all cached data."""
        self.validation_cache.clear()
        self.chain_cache.clear()
        self.issuer_chain_index.clear()

    def stats(self) -> Dict:
        """Get cache statistics."""
        val_hits = sum(entry.hits for entry in self.validation_cache.values())
        return {
            "cached_validations": len(self.validation_cache),
            "cached_chains": len(self.chain_cache),
            "indexed_issuers": len(self.issuer_chain_index),
            "validation_hits": val_hits,
            "avg_validation_hits": (
                val_hits / len(self.validation_cache)
                if self.validation_cache
                else 0
            ),
        }


# Global singleton
_fastlane_certification_cache: Optional[FastlaneCertificationCache] = None


def get_fastlane_certification_cache() -> FastlaneCertificationCache:
    """Get or create global fastlane certification cache."""
    global _fastlane_certification_cache
    if _fastlane_certification_cache is None:
        _fastlane_certification_cache = FastlaneCertificationCache()
    return _fastlane_certification_cache


def reset_fastlane_certification_cache() -> None:
    """Reset global fastlane certification cache (test isolation)."""
    global _fastlane_certification_cache
    _fastlane_certification_cache = None
