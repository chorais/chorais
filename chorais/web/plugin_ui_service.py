"""Plugin UI service for providing plugin metadata to frontend (CEIT-2.8.4.6)."""

from typing import Dict, List, Any
from pathlib import Path
from chorais.web.plugin_metadata import load_all_plugins, PluginMetadata


class PluginUIService:
    """Service for plugin UI metadata."""
    
    def __init__(self, plugins_root: Path):
        """Initialize with plugins root directory.
        
        Args:
            plugins_root: Path to plugins directory
        """
        self.plugins_root = plugins_root
        self.plugins_cache: Dict[str, PluginMetadata] = {}
        self._reload_cache()
    
    def _reload_cache(self) -> None:
        """Reload plugin metadata cache."""
        self.plugins_cache = load_all_plugins(self.plugins_root)
    
    def get_plugin_metadata(self, plugin_name: str) -> PluginMetadata | None:
        """Get metadata for a specific plugin.
        
        Args:
            plugin_name: Name of plugin
            
        Returns:
            PluginMetadata or None if not found
        """
        return self.plugins_cache.get(plugin_name)
    
    def get_all_plugins_metadata(self) -> Dict[str, PluginMetadata]:
        """Get metadata for all plugins.
        
        Returns:
            Dict mapping plugin names to metadata
        """
        return self.plugins_cache.copy()
    
    def filter_by_roles(
        self,
        plugins: Dict[str, PluginMetadata],
        user_roles: List[str],
    ) -> Dict[str, PluginMetadata]:
        """Filter plugins by user roles (RBAC).
        
        A plugin is accessible if the user has at least one of the plugin's allowed roles.
        
        Args:
            plugins: Dict of plugin metadata
            user_roles: List of user roles
            
        Returns:
            Filtered dict of plugins
        """
        filtered = {}
        user_role_set = set(user_roles)
        
        for name, metadata in plugins.items():
            plugin_roles = set(metadata.roles)
            # Include if any user role is in plugin roles
            if user_role_set & plugin_roles:
                filtered[name] = metadata
        
        return filtered
    
    def get_plugins_for_user(
        self,
        user_roles: List[str],
    ) -> List[Dict[str, Any]]:
        """Get plugins available to user (RBAC-filtered).
        
        Args:
            user_roles: List of user roles
            
        Returns:
            List of plugin metadata dicts
        """
        all_plugins = self.get_all_plugins_metadata()
        filtered = self.filter_by_roles(all_plugins, user_roles)
        
        return [metadata.to_dict() for metadata in filtered.values()]


# Global service instance
_service: PluginUIService | None = None


def get_plugin_ui_service(plugins_root: Path | None = None) -> PluginUIService:
    """Get or create the global plugin UI service.
    
    Args:
        plugins_root: Optional path to plugins directory (for initialization)
        
    Returns:
        PluginUIService instance
    """
    global _service
    
    if _service is None:
        if plugins_root is None:
            # Default to ~/.chorais/plugins
            plugins_root = Path.home() / '.chorais' / 'plugins'
        _service = PluginUIService(plugins_root)
    
    return _service


def reset_plugin_ui_service() -> None:
    """Reset service (for testing)."""
    global _service
    _service = None
