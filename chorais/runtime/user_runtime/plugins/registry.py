"""
Plugin discovery, loading, and lifecycle management.
"""

from __future__ import annotations

import importlib
import inspect
from typing import Any, Optional, Type
from pathlib import Path

from .base import UserRuntimePlugin


class PluginRegistry:
    """Registry for user_runtime plugins."""
    
    def __init__(self):
        """Initialize registry."""
        self.plugins: dict[str, UserRuntimePlugin] = {}
        self.plugin_metadata: dict[str, dict[str, Any]] = {}
    
    def register_plugin(
        self,
        plugin_instance: UserRuntimePlugin,
        order: int = 100,
    ) -> None:
        """
        Register a plugin.
        
        Args:
            plugin_instance: Plugin instance
            order: Execution order (lower = earlier)
        """
        if not plugin_instance.validate_safety():
            raise ValueError(f"Plugin {plugin_instance.name} failed safety check")
        
        self.plugins[plugin_instance.name] = plugin_instance
        self.plugin_metadata[plugin_instance.name] = {
            "version": plugin_instance.version,
            "description": plugin_instance.description,
            "order": order,
        }
        
        plugin_instance.initialize()
    
    def unregister_plugin(self, name: str) -> None:
        """Unregister a plugin."""
        if name in self.plugins:
            plugin = self.plugins[name]
            plugin.shutdown()
            del self.plugins[name]
            del self.plugin_metadata[name]
    
    def get_plugin(self, name: str) -> Optional[UserRuntimePlugin]:
        """Get plugin by name."""
        return self.plugins.get(name)
    
    def list_plugins(self) -> list[dict[str, Any]]:
        """List all registered plugins."""
        return [
            {
                "name": name,
                **metadata,
            }
            for name, metadata in self.plugin_metadata.items()
        ]
    
    def get_plugins_sorted(self) -> list[UserRuntimePlugin]:
        """Get plugins sorted by execution order."""
        items = [
            (name, self.plugin_metadata[name]["order"], self.plugins[name])
            for name in self.plugins.keys()
        ]
        items.sort(key=lambda x: x[1])
        return [item[2] for item in items]
    
    def load_plugin_module(self, module_path: str) -> None:
        """
        Load plugin from module path.
        
        Args:
            module_path: Python module path (e.g., "myapp.plugins.my_dashboard")
        """
        try:
            module = importlib.import_module(module_path)
        except ImportError as e:
            raise ImportError(f"Failed to load plugin module {module_path}: {e}")
        
        # Find all plugin classes in module
        for name, obj in inspect.getmembers(module):
            if (
                inspect.isclass(obj)
                and issubclass(obj, UserRuntimePlugin)
                and obj is not UserRuntimePlugin
            ):
                try:
                    instance = obj()
                    self.register_plugin(instance)
                except Exception as e:
                    raise RuntimeError(f"Failed to instantiate plugin {name}: {e}")
    
    def apply_summary_plugins(
        self,
        summary: dict[str, Any],
    ) -> dict[str, Any]:
        """Apply summary plugins."""
        result = dict(summary)
        for plugin in self.get_plugins_sorted():
            result = plugin.add_summary_section(result)
        return result
    
    def apply_artifact_plugins(
        self,
        artifacts: dict[str, Any],
    ) -> dict[str, Any]:
        """Apply artifact plugins."""
        result = dict(artifacts)
        for plugin in self.get_plugins_sorted():
            result = plugin.add_artifact_view(result)
        return result
    
    def apply_story_plugins(
        self,
        story: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """Apply story plugins."""
        result = list(story)
        for plugin in self.get_plugins_sorted():
            result = plugin.add_story_step(result)
        return result
    
    def apply_output_plugins(
        self,
        format_name: str,
        data: dict[str, Any],
    ) -> Optional[str]:
        """Apply output format plugins."""
        for plugin in self.get_plugins_sorted():
            result = plugin.add_structured_output_format(format_name, data)
            if result is not None:
                return result
        return None
    
    def apply_operator_plugins(
        self,
        view: dict[str, Any],
    ) -> dict[str, Any]:
        """Apply operator view plugins."""
        result = dict(view)
        for plugin in self.get_plugins_sorted():
            result = plugin.add_operator_view_section(result)
        return result
    
    def apply_background_plugins(
        self,
        status: dict[str, Any],
    ) -> dict[str, Any]:
        """Apply background status plugins."""
        result = dict(status)
        for plugin in self.get_plugins_sorted():
            result = plugin.add_background_status_section(result)
        return result
    
    def shutdown_all(self) -> None:
        """Shutdown all plugins."""
        for plugin in list(self.plugins.values()):
            plugin.shutdown()
        self.plugins.clear()
        self.plugin_metadata.clear()


# Global registry instance
_global_registry: Optional[PluginRegistry] = None


def get_global_registry() -> PluginRegistry:
    """Get global plugin registry (singleton)."""
    global _global_registry
    if _global_registry is None:
        _global_registry = PluginRegistry()
    return _global_registry
