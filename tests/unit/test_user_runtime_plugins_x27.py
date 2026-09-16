"""
Unit tests for user_runtime plugin system.
"""

import pytest
from chorais.runtime.user_runtime.plugins.base import (
    UserRuntimePlugin,
    DashboardPlugin,
)
from chorais.runtime.user_runtime.plugins.registry import (
    PluginRegistry,
    get_global_registry,
)


class SimplePlugin(UserRuntimePlugin):
    """Simple test plugin."""
    
    @property
    def name(self) -> str:
        return "simple-plugin"
    
    @property
    def version(self) -> str:
        return "1.0.0"
    
    @property
    def description(self) -> str:
        return "A simple test plugin"
    
    def initialize(self) -> None:
        self.initialized = True
    
    def shutdown(self) -> None:
        self.initialized = False
    
    def add_summary_section(self, summary: dict) -> dict:
        return {**summary, "simple_plugin_added": True}


class TestPlugin(DashboardPlugin):
    """Test dashboard plugin."""
    
    @property
    def name(self) -> str:
        return "test-dashboard"
    
    @property
    def version(self) -> str:
        return "1.0.0"
    
    @property
    def description(self) -> str:
        return "Test dashboard"
    
    @property
    def dashboard_type(self) -> str:
        return "timeline"
    
    def initialize(self) -> None:
        pass
    
    def shutdown(self) -> None:
        pass
    
    def render_dashboard(self, execution_data: dict) -> dict:
        return {"dashboard": "test", "data": execution_data}


class TestUserRuntimePlugin:
    """Tests for UserRuntimePlugin base class."""
    
    def test_plugin_interface(self):
        """Test plugin interface."""
        plugin = SimplePlugin()
        
        assert plugin.name == "simple-plugin"
        assert plugin.version == "1.0.0"
        assert plugin.description == "A simple test plugin"
    
    def test_plugin_lifecycle(self):
        """Test plugin lifecycle."""
        plugin = SimplePlugin()
        
        plugin.initialize()
        assert plugin.initialized is True
        
        plugin.shutdown()
        assert plugin.initialized is False
    
    def test_add_summary_section(self):
        """Test adding summary section."""
        plugin = SimplePlugin()
        
        result = plugin.add_summary_section({"key": "value"})
        
        assert result["key"] == "value"
        assert result["simple_plugin_added"] is True
    
    def test_default_methods_return_none(self):
        """Test default methods return None/same input."""
        plugin = SimplePlugin()
        
        artifacts = plugin.add_artifact_view({"art": "fact"})
        assert artifacts == {"art": "fact"}
        
        story = plugin.add_story_step([])
        assert story == []
        
        output = plugin.add_structured_output_format("test", {})
        assert output is None
    
    def test_validate_safety(self):
        """Test safety validation."""
        plugin = SimplePlugin()
        
        assert plugin.validate_safety() is True


class TestDashboardPlugin:
    """Tests for DashboardPlugin."""
    
    def test_dashboard_plugin_interface(self):
        """Test dashboard plugin interface."""
        plugin = TestPlugin()
        
        assert plugin.dashboard_type == "timeline"
        assert plugin.name == "test-dashboard"
    
    def test_render_dashboard(self):
        """Test rendering dashboard."""
        plugin = TestPlugin()
        
        result = plugin.render_dashboard({"execution": "data"})
        
        assert result["dashboard"] == "test"
        assert result["data"]["execution"] == "data"


class TestPluginRegistry:
    """Tests for PluginRegistry."""
    
    def test_registry_creation(self):
        """Test creating registry."""
        registry = PluginRegistry()
        
        assert len(registry.plugins) == 0
        assert len(registry.plugin_metadata) == 0
    
    def test_register_plugin(self):
        """Test registering plugin."""
        registry = PluginRegistry()
        plugin = SimplePlugin()
        
        registry.register_plugin(plugin)
        
        assert len(registry.plugins) == 1
        assert registry.get_plugin("simple-plugin") is not None
    
    def test_register_multiple_plugins(self):
        """Test registering multiple plugins."""
        registry = PluginRegistry()
        plugin1 = SimplePlugin()
        plugin2 = TestPlugin()
        
        registry.register_plugin(plugin1, order=10)
        registry.register_plugin(plugin2, order=20)
        
        assert len(registry.plugins) == 2
    
    def test_unregister_plugin(self):
        """Test unregistering plugin."""
        registry = PluginRegistry()
        plugin = SimplePlugin()
        
        registry.register_plugin(plugin)
        assert len(registry.plugins) == 1
        
        registry.unregister_plugin("simple-plugin")
        assert len(registry.plugins) == 0
    
    def test_get_plugin(self):
        """Test getting plugin by name."""
        registry = PluginRegistry()
        plugin = SimplePlugin()
        
        registry.register_plugin(plugin)
        
        retrieved = registry.get_plugin("simple-plugin")
        
        assert retrieved is not None
        assert retrieved.name == "simple-plugin"
    
    def test_list_plugins(self):
        """Test listing plugins."""
        registry = PluginRegistry()
        plugin1 = SimplePlugin()
        plugin2 = TestPlugin()
        
        registry.register_plugin(plugin1, order=10)
        registry.register_plugin(plugin2, order=20)
        
        plugins = registry.list_plugins()
        
        assert len(plugins) == 2
        names = [p["name"] for p in plugins]
        assert "simple-plugin" in names
        assert "test-dashboard" in names
    
    def test_get_plugins_sorted(self):
        """Test getting plugins sorted by order."""
        registry = PluginRegistry()
        plugin1 = SimplePlugin()
        plugin2 = TestPlugin()
        
        registry.register_plugin(plugin1, order=100)
        registry.register_plugin(plugin2, order=10)
        
        sorted_plugins = registry.get_plugins_sorted()
        
        assert sorted_plugins[0].name == "test-dashboard"
        assert sorted_plugins[1].name == "simple-plugin"
    
    def test_apply_summary_plugins(self):
        """Test applying summary plugins."""
        registry = PluginRegistry()
        plugin = SimplePlugin()
        
        registry.register_plugin(plugin)
        
        result = registry.apply_summary_plugins({"original": "data"})
        
        assert result["original"] == "data"
        assert result["simple_plugin_added"] is True
    
    def test_apply_artifact_plugins(self):
        """Test applying artifact plugins."""
        registry = PluginRegistry()
        
        artifacts = {"determinism": {}}
        result = registry.apply_artifact_plugins(artifacts)
        
        assert result == artifacts
    
    def test_apply_story_plugins(self):
        """Test applying story plugins."""
        registry = PluginRegistry()
        
        story = [{"step": 1}]
        result = registry.apply_story_plugins(story)
        
        assert result == story
    
    def test_apply_output_plugins(self):
        """Test applying output format plugins."""
        registry = PluginRegistry()
        
        result = registry.apply_output_plugins("json", {})
        
        assert result is None
    
    def test_shutdown_all(self):
        """Test shutting down all plugins."""
        registry = PluginRegistry()
        plugin = SimplePlugin()
        
        registry.register_plugin(plugin)
        plugin.initialize()
        
        registry.shutdown_all()
        
        assert len(registry.plugins) == 0


class TestGlobalRegistry:
    """Tests for global registry singleton."""
    
    def test_get_global_registry(self):
        """Test getting global registry."""
        registry1 = get_global_registry()
        registry2 = get_global_registry()
        
        assert registry1 is registry2
    
    def test_global_registry_persists(self):
        """Test global registry persists across calls."""
        registry = get_global_registry()
        plugin = SimplePlugin()
        
        registry.register_plugin(plugin)
        
        registry2 = get_global_registry()
        assert registry2.get_plugin("simple-plugin") is not None
        
        # Cleanup
        registry.unregister_plugin("simple-plugin")
