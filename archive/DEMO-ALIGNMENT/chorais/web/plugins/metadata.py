"""Plugin metadata management (CEIT-2.8.4.6/7)."""

import os
import yaml
import json
import time
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass, field
import logging

from chorais.web.plugins.schema import PluginManifest, PluginMetadata, RoleType

logger = logging.getLogger(__name__)


@dataclass
class PluginMetadataCache:
    """Cache for plugin metadata with hot-reload detection and TTL."""
    manifest: PluginManifest
    mtime: float
    metadata: Optional[PluginMetadata] = None
    cached_at: float = field(default_factory=time.time)  # Cache creation time
    ttl_seconds: int = 3600  # TTL in seconds (1 hour default)
    load_errors: List[str] = field(default_factory=list)  # Error history

    def is_expired(self) -> bool:
        """Check if cache entry has expired."""
        return time.time() - self.cached_at > self.ttl_seconds

    def add_error(self, error: str) -> None:
        """Add error to history."""
        self.load_errors.append({
            'timestamp': time.time(),
            'message': error
        })


class PluginMetadataService:
    """Service for loading and managing plugin metadata with advanced error handling."""

    def __init__(self, plugin_root: str = None, cache_ttl_seconds: int = 3600):
        """Initialize plugin metadata service.
        
        Args:
            plugin_root: Root directory for plugins (defaults to ./plugins)
            cache_ttl_seconds: Cache TTL in seconds (default 1 hour)
        """
        self.plugin_root = Path(plugin_root or "./plugins")
        self.cache: Dict[str, PluginMetadataCache] = {}
        self.cache_ttl_seconds = cache_ttl_seconds
        self.load_order: List[str] = []  # Plugin load order (deterministic)
        self.dependency_graph: Dict[str, List[str]] = {}  # For future use

    def scan_plugins(self) -> List[str]:
        """Scan plugin root and return plugin names.
        
        Returns:
            List of plugin directory names in deterministic order
        """
        if not self.plugin_root.exists():
            logger.warning(f"Plugin root does not exist: {self.plugin_root}")
            return []

        plugins = []
        for entry in self.plugin_root.iterdir():
            if entry.is_dir():
                yaml_file = entry / "plugin.yaml"
                if yaml_file.exists():
                    plugins.append(entry.name)

        # Sort for deterministic ordering
        self.load_order = sorted(plugins)
        return self.load_order

    def load_manifest(self, plugin_name: str) -> Tuple[bool, Optional[PluginManifest], Optional[Dict]]:
        """Load plugin manifest file with structured error reporting.
        
        Args:
            plugin_name: Name of plugin directory
            
        Returns:
            (success, manifest, error_details) where error_details has code, message, details
        """
        yaml_path = self.plugin_root / plugin_name / "plugin.yaml"

        if not yaml_path.exists():
            error_details = {
                'code': 'NOT_FOUND',
                'message': f"plugin.yaml not found for {plugin_name}",
                'plugin_name': plugin_name,
                'yaml_path': str(yaml_path)
            }
            logger.error(error_details['message'])
            return False, None, error_details

        try:
            with open(yaml_path, 'r') as f:
                data = yaml.safe_load(f)

            if not isinstance(data, dict):
                error_details = {
                    'code': 'INVALID_FORMAT',
                    'message': f"plugin.yaml must contain YAML dict for {plugin_name}",
                    'plugin_name': plugin_name,
                }
                return False, None, error_details

            # Parse with Pydantic for validation
            try:
                manifest = PluginManifest(**data)
                
                # Check for deprecations and log warnings
                deprecations = manifest.check_deprecations()
                for deprecation in deprecations:
                    logger.warning(deprecation)
                
                return True, manifest, None
            except ValueError as e:
                error_details = {
                    'code': 'VALIDATION_ERROR',
                    'message': f"Schema validation failed for {plugin_name}",
                    'plugin_name': plugin_name,
                    'details': str(e)
                }
                return False, None, error_details

        except yaml.YAMLError as e:
            error_details = {
                'code': 'YAML_ERROR',
                'message': f"Invalid YAML in {plugin_name}/plugin.yaml",
                'plugin_name': plugin_name,
                'details': str(e)
            }
            logger.error(error_details['message'])
            return False, None, error_details

        except Exception as e:
            error_details = {
                'code': 'LOAD_ERROR',
                'message': f"Failed to load {plugin_name}",
                'plugin_name': plugin_name,
                'details': str(e),
                'error_type': type(e).__name__
            }
            logger.error(error_details['message'])
            return False, None, error_details

    def load_plugin(self, plugin_name: str) -> Tuple[bool, Optional[PluginManifest], Optional[Dict]]:
        """Load plugin with caching and hot-reload detection.
        
        Args:
            plugin_name: Name of plugin
            
        Returns:
            (success, manifest, error_details)
        """
        yaml_path = self.plugin_root / plugin_name / "plugin.yaml"

        if not yaml_path.exists():
            error_details = {
                'code': 'NOT_FOUND',
                'message': f"Plugin not found: {plugin_name}",
                'plugin_name': plugin_name,
            }
            return False, None, error_details

        # Get current mtime
        try:
            current_mtime = yaml_path.stat().st_mtime
        except OSError as e:
            error_details = {
                'code': 'STAT_ERROR',
                'message': f"Failed to stat {plugin_name}/plugin.yaml",
                'plugin_name': plugin_name,
                'details': str(e)
            }
            return False, None, error_details

        # Check cache and hot-reload detection
        if plugin_name in self.cache:
            cached = self.cache[plugin_name]
            
            # Check if TTL expired
            if cached.is_expired():
                logger.debug(f"Cache TTL expired for plugin: {plugin_name}")
            # Check if file changed
            elif cached.mtime == current_mtime:
                logger.debug(f"Cache hit for plugin: {plugin_name}")
                return True, cached.manifest, None
            else:
                logger.info(f"Plugin file changed, reloading: {plugin_name}")

        # Load manifest
        success, manifest, error = self.load_manifest(plugin_name)
        if not success:
            return False, None, error

        # Update cache with TTL
        cache_entry = PluginMetadataCache(
            manifest=manifest,
            mtime=current_mtime,
            ttl_seconds=self.cache_ttl_seconds
        )
        self.cache[plugin_name] = cache_entry

        return True, manifest, None

    def load_all_plugins(self) -> Tuple[List[PluginManifest], List[Dict]]:
        """Load all available plugins with deterministic order.
        
        Returns:
            (manifests, errors) where errors are structured error dicts
        """
        plugins = self.scan_plugins()
        manifests = []
        errors = []

        for plugin_name in plugins:
            success, manifest, error = self.load_plugin(plugin_name)
            if success:
                manifests.append(manifest)
            else:
                errors.append(error)

        return manifests, errors

    def get_all_plugins(self) -> List[PluginManifest]:
        """Get all loaded plugin manifests."""
        manifests, errors = self.load_all_plugins()
        if errors:
            logger.warning(f"Failed to load {len(errors)} plugins")
            for error in errors:
                logger.warning(f"  - {error['plugin_name']}: {error['message']}")
        return manifests

    def filter_by_roles(
        self,
        plugins: List[PluginManifest],
        user_roles: List[str],
    ) -> List[PluginManifest]:
        """Filter plugins by user roles with role hierarchy.
        
        RBAC hierarchy: admin (level 2) > operator (level 1) > viewer (level 0)
        User must have role level >= plugin's minimum required level
        
        Args:
            plugins: List of plugin manifests
            user_roles: User's roles
            
        Returns:
            Filtered list of accessible plugins in original order
        """
        if not user_roles:
            return []

        # Role hierarchy levels
        role_levels = {
            RoleType.VIEWER.value: 0,
            RoleType.OPERATOR.value: 1,
            RoleType.ADMIN.value: 2,
        }

        # Normalize roles to lowercase for matching
        user_roles_lower = [r.lower() for r in user_roles]

        # Get user's max level
        user_level = max(
            (role_levels.get(r, -1) for r in user_roles_lower),
            default=-1
        )

        filtered = []
        for plugin in plugins:
            if not plugin.roles:
                # Plugin with no roles is not accessible
                continue

            # Get plugin's min required level
            plugin_roles_lower = [r.lower() for r in plugin.roles]
            plugin_level = min(
                (role_levels.get(r, -1) for r in plugin_roles_lower),
                default=-1
            )

            # User can access if their level >= plugin's minimum level
            if user_level >= plugin_level:
                filtered.append(plugin)

        return filtered

    def get_plugin_metadata(self, plugin_name: str) -> Optional[PluginMetadata]:
        """Get plugin metadata for serialization.
        
        Args:
            plugin_name: Name of plugin
            
        Returns:
            Serialized plugin metadata or None if not found
        """
        if plugin_name not in self.cache:
            success, manifest, _ = self.load_plugin(plugin_name)
            if not success:
                return None
            manifest = self.cache[plugin_name].manifest
        else:
            manifest = self.cache[plugin_name].manifest

        return PluginMetadata.from_manifest(manifest)

    def get_plugin_load_order(self) -> List[str]:
        """Get deterministic plugin load order."""
        return self.load_order

    def get_dependency_graph(self) -> Dict[str, List[str]]:
        """Get plugin dependency graph (for future use)."""
        return self.dependency_graph

    def clear_cache(self) -> None:
        """Clear plugin cache (for testing)."""
        self.cache.clear()

    def cleanup_expired_cache(self) -> None:
        """Remove expired cache entries."""
        expired_keys = [
            key for key, entry in self.cache.items()
            if entry.is_expired()
        ]
        for key in expired_keys:
            del self.cache[key]
        if expired_keys:
            logger.info(f"Cleaned up {len(expired_keys)} expired cache entries")


# Global instance
_service: Optional[PluginMetadataService] = None


def get_plugin_service(plugin_root: str = None) -> PluginMetadataService:
    """Get or create global plugin metadata service."""
    global _service
    if _service is None:
        _service = PluginMetadataService(plugin_root)
    return _service


def reset_plugin_service() -> None:
    """Reset service (for testing)."""
    global _service
    if _service:
        _service.clear_cache()
    _service = None
