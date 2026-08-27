"""Fastlane hot schema cache (CEIT-2.8.4.10).

Caches schema validation results to avoid repeated:
- Structural validation
- Semantic validation
- Version checking
- Compatibility matrix validation
"""

import hashlib
import json
import time
from dataclasses import dataclass, field
from typing import Dict, Optional, List
from datetime import datetime, timezone
from enum import Enum


class SchemaValidationType(str, Enum):
    """Validation type in schema cache."""
    STRUCTURAL = "structural"
    SEMANTIC = "semantic"
    VERSION = "version"
    COMPATIBILITY = "compatibility"


@dataclass
class SchemaValidationResult:
    """Result of a schema validation check."""

    validation_type: SchemaValidationType
    is_valid: bool
    error_message: Optional[str] = None
    error_code: Optional[str] = None
    metadata: Dict = field(default_factory=dict)


@dataclass
class SchemaSnapshot:
    """Snapshot of a validated schema."""

    schema_id: str
    schema_hash: str  # Deterministic hash of schema
    schema_version: str
    validation_results: List[SchemaValidationResult]
    is_fully_valid: bool
    captured_at: str  # ISO format
    ttl_seconds: int = 3600  # Default 1-hour TTL
    mtime: Optional[float] = None  # Modification time for invalidation


@dataclass
class FastlaneSchemaCacheEntry:
    """Single cache entry for schema."""

    entry_key: str  # Schema hash
    schema_snapshot: SchemaSnapshot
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


class FastlaneSchemaCache:
    """Centralized hot schema cache with TTL + mtime invalidation."""

    def __init__(self, default_ttl_seconds: int = 3600):
        """Initialize cache.
        
        Args:
            default_ttl_seconds: Default TTL for schema validations (1 hour)
        """
        self.default_ttl = default_ttl_seconds
        self.schema_cache: Dict[str, "FastlaneSchemaCacheEntry"] = {}
        self.schema_mtime_tracker: Dict[str, Optional[float]] = {}

    def put_schema(
        self,
        schema_id: str,
        schema_hash: str,
        schema_version: str,
        validation_results: List[SchemaValidationResult],
        is_fully_valid: bool,
        mtime: Optional[float] = None,
        ttl_seconds: Optional[int] = None,
    ) -> SchemaSnapshot:
        """Cache a validated schema.
        
        Args:
            schema_id: Schema identifier
            schema_hash: Deterministic hash of schema
            schema_version: Schema version string
            validation_results: List of validation results (structural, semantic, etc.)
            is_fully_valid: Whether all validations passed
            mtime: Schema modification time
            ttl_seconds: Custom TTL or use default
            
        Returns:
            Cached SchemaSnapshot
        """
        ttl = ttl_seconds or self.default_ttl

        snapshot = SchemaSnapshot(
            schema_id=schema_id,
            schema_hash=schema_hash,
            schema_version=schema_version,
            validation_results=validation_results,
            is_fully_valid=is_fully_valid,
            captured_at=datetime.now(timezone.utc).isoformat(),
            ttl_seconds=ttl,
            mtime=mtime,
        )

        cache_entry = FastlaneSchemaCacheEntry(
            entry_key=schema_hash,
            schema_snapshot=snapshot,
            cached_at=time.time(),
        )

        self.schema_cache[schema_hash] = cache_entry
        self.schema_mtime_tracker[schema_hash] = mtime
        return snapshot

    def get_schema(
        self,
        schema_hash: str,
        current_mtime: Optional[float] = None,
    ) -> Optional[SchemaSnapshot]:
        """Retrieve cached schema validation result.
        
        Args:
            schema_hash: Hash of schema
            current_mtime: Current schema mtime for invalidation check
            
        Returns:
            Cached SchemaSnapshot or None if expired/modified
        """
        if schema_hash not in self.schema_cache:
            return None

        entry = self.schema_cache[schema_hash]

        if entry.is_expired(entry.schema_snapshot.ttl_seconds):
            del self.schema_cache[schema_hash]
            return None

        # Check if schema was modified
        if current_mtime is not None:
            if entry.schema_snapshot.mtime != current_mtime:
                # Schema was modified, invalidate cache
                del self.schema_cache[schema_hash]
                return None

        entry.record_hit()
        return entry.schema_snapshot

    def put_validation_result(
        self,
        schema_hash: str,
        validation_type: SchemaValidationType,
        is_valid: bool,
        error_message: Optional[str] = None,
        error_code: Optional[str] = None,
    ) -> SchemaValidationResult:
        """Cache a single validation result without full schema cache.
        
        Args:
            schema_hash: Hash of schema being validated
            validation_type: Type of validation (structural, semantic, etc.)
            is_valid: Whether validation passed
            error_message: Optional error message
            error_code: Optional error code
            
        Returns:
            SchemaValidationResult
        """
        return SchemaValidationResult(
            validation_type=validation_type,
            is_valid=is_valid,
            error_message=error_message,
            error_code=error_code,
        )

    def invalidate_schema(self, schema_hash: str) -> None:
        """Explicitly invalidate a schema.
        
        Args:
            schema_hash: Hash of schema to invalidate
        """
        if schema_hash in self.schema_cache:
            del self.schema_cache[schema_hash]
        if schema_hash in self.schema_mtime_tracker:
            del self.schema_mtime_tracker[schema_hash]

    def clear_all(self) -> None:
        """Clear all cached data."""
        self.schema_cache.clear()
        self.schema_mtime_tracker.clear()

    def stats(self) -> Dict:
        """Get cache statistics."""
        total_hits = sum(entry.hits for entry in self.schema_cache.values())
        return {
            "cached_schemas": len(self.schema_cache),
            "total_hits": total_hits,
            "avg_hits_per_schema": (
                total_hits / len(self.schema_cache) if self.schema_cache else 0
            ),
        }


# Global singleton
_fastlane_schema_cache: Optional[FastlaneSchemaCache] = None


def get_fastlane_schema_cache() -> FastlaneSchemaCache:
    """Get or create global fastlane schema cache."""
    global _fastlane_schema_cache
    if _fastlane_schema_cache is None:
        _fastlane_schema_cache = FastlaneSchemaCache()
    return _fastlane_schema_cache


def reset_fastlane_schema_cache() -> None:
    """Reset global fastlane schema cache (test isolation)."""
    global _fastlane_schema_cache
    _fastlane_schema_cache = None
