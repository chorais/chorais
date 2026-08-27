"""Fastlane hot plugin metadata cache (CEIT-2.8.4.10).

Caches plugin manifest and metadata snapshots to avoid repeated:
- File I/O
- YAML parsing
- Pydantic validation
- Metadata extraction
"""

import time
from dataclasses import dataclass, field
from typing import Dict, Optional, Any
from datetime import datetime, timezone


@dataclass
class PluginManifestSnapshot:
    """Snapshot of a parsed plugin manifest."""

    plugin_name: str
    manifest_hash: str  # Hash of YAML content
    manifest_data: Dict[str, Any]  # Parsed manifest
    ui_metadata: Dict[str, Any]  # Extracted UI metadata
    live_channel_metadata: Dict[str, Any]  # Live channel config
    captured_at: str  # ISO format
    ttl_seconds: int = 3600  # Default 1-hour TTL
    mtime: Optional[float] = None  # Modification time of source file
    file_path: Optional[str] = None  # Path to source file


@dataclass
class FastlanePluginMetadataCacheEntry:
    """Single cache entry for plugin metadata."""

    entry_key: str  # plugin_name
    manifest_snapshot: PluginManifestSnapshot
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


class FastlanePluginMetadataCache:
    """Centralized hot plugin metadata cache with TTL + mtime invalidation."""

    def __init__(self, default_ttl_seconds: int = 3600):
        """Initialize cache.
        
        Args:
            default_ttl_seconds: Default TTL for plugin metadata (1 hour)
        """
        self.default_ttl = default_ttl_seconds
        self.metadata_cache: Dict[str, FastlanePluginMetadataCacheEntry] = {}
        self.mtime_tracker: Dict[str, Optional[float]] = {}

    def put_plugin_manifest(
        self,
        plugin_name: str,
        manifest_hash: str,
        manifest_data: Dict[str, Any],
        ui_metadata: Dict[str, Any],
        live_channel_metadata: Dict[str, Any],
        mtime: Optional[float] = None,
        file_path: Optional[str] = None,
        ttl_seconds: Optional[int] = None,
    ) -> PluginManifestSnapshot:
        """Cache a plugin manifest snapshot.
        
        Args:
            plugin_name: Plugin name
            manifest_hash: Hash of YAML content
            manifest_data: Parsed manifest dictionary
            ui_metadata: Extracted UI metadata
            live_channel_metadata: Live channel configuration
            mtime: File modification time
            file_path: Path to source file
            ttl_seconds: Custom TTL or use default
            
        Returns:
            Cached PluginManifestSnapshot
        """
        ttl = ttl_seconds or self.default_ttl

        snapshot = PluginManifestSnapshot(
            plugin_name=plugin_name,
            manifest_hash=manifest_hash,
            manifest_data=manifest_data,
            ui_metadata=ui_metadata,
            live_channel_metadata=live_channel_metadata,
            captured_at=datetime.now(timezone.utc).isoformat(),
            ttl_seconds=ttl,
            mtime=mtime,
            file_path=file_path,
        )

        cache_entry = FastlanePluginMetadataCacheEntry(
            entry_key=plugin_name,
            manifest_snapshot=snapshot,
            cached_at=time.time(),
        )

        self.metadata_cache[plugin_name] = cache_entry
        self.mtime_tracker[plugin_name] = mtime
        return snapshot

    def get_plugin_manifest(
        self,
        plugin_name: str,
        current_mtime: Optional[float] = None,
    ) -> Optional[PluginManifestSnapshot]:
        """Retrieve cached plugin manifest.
        
        Args:
            plugin_name: Plugin name
            current_mtime: Current file mtime for invalidation
            
        Returns:
            Cached PluginManifestSnapshot or None if expired/modified
        """
        if plugin_name not in self.metadata_cache:
            return None

        entry = self.metadata_cache[plugin_name]

        if entry.is_expired(entry.manifest_snapshot.ttl_seconds):
            self._remove_plugin(plugin_name)
            return None

        # Check if file was modified
        if current_mtime is not None:
            if entry.manifest_snapshot.mtime != current_mtime:
                # File was modified, invalidate cache
                self._remove_plugin(plugin_name)
                return None

        entry.record_hit()
        return entry.manifest_snapshot

    def get_ui_metadata(self, plugin_name: str) -> Optional[Dict[str, Any]]:
        """Get just the UI metadata for a plugin.
        
        Args:
            plugin_name: Plugin name
            
        Returns:
            UI metadata dict or None
        """
        snapshot = self.get_plugin_manifest(plugin_name)
        return snapshot.ui_metadata if snapshot else None

    def get_live_channel_metadata(
        self, plugin_name: str
    ) -> Optional[Dict[str, Any]]:
        """Get just the live channel metadata for a plugin.
        
        Args:
            plugin_name: Plugin name
            
        Returns:
            Live channel metadata dict or None
        """
        snapshot = self.get_plugin_manifest(plugin_name)
        return snapshot.live_channel_metadata if snapshot else None

    def _remove_plugin(self, plugin_name: str) -> None:
        """Internal: remove plugin from cache.
        
        Args:
            plugin_name: Plugin name
        """
        if plugin_name in self.metadata_cache:
            del self.metadata_cache[plugin_name]
        if plugin_name in self.mtime_tracker:
            del self.mtime_tracker[plugin_name]

    def invalidate_plugin(self, plugin_name: str) -> None:
        """Explicitly invalidate a plugin's cache.
        
        Args:
            plugin_name: Plugin name
        """
        self._remove_plugin(plugin_name)

    def clear_all(self) -> None:
        """Clear all cached data."""
        self.metadata_cache.clear()
        self.mtime_tracker.clear()

    def stats(self) -> Dict:
        """Get cache statistics."""
        total_hits = sum(entry.hits for entry in self.metadata_cache.values())
        return {
            "cached_plugins": len(self.metadata_cache),
            "total_hits": total_hits,
            "avg_hits_per_plugin": (
                total_hits / len(self.metadata_cache) if self.metadata_cache else 0
            ),
        }


# Global singleton
_fastlane_plugin_metadata_cache: Optional[FastlanePluginMetadataCache] = None


def get_fastlane_plugin_metadata_cache() -> FastlanePluginMetadataCache:
    """Get or create global fastlane plugin metadata cache."""
    global _fastlane_plugin_metadata_cache
    if _fastlane_plugin_metadata_cache is None:
        _fastlane_plugin_metadata_cache = FastlanePluginMetadataCache()
    return _fastlane_plugin_metadata_cache


def reset_fastlane_plugin_metadata_cache() -> None:
    """Reset global fastlane plugin metadata cache (test isolation)."""
    global _fastlane_plugin_metadata_cache
    _fastlane_plugin_metadata_cache = None
