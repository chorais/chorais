"""Tests for plugin.yaml schema validation (CEIT-2.8.4.6)."""

import pytest
import yaml
from pathlib import Path
from typing import Dict, Any


class PluginYAMLValidator:
    """Validates plugin.yaml schema."""
    
    REQUIRED_FIELDS = {'name', 'version', 'description', 'roles', 'ui', 'live'}
    REQUIRED_UI_FIELDS = {'pages', 'panels', 'widgets'}
    REQUIRED_LIVE_FIELDS = {'channels'}
    
    @staticmethod
    def validate(plugin_dict: Dict[str, Any]) -> tuple[bool, list[str]]:
        """Validate plugin.yaml schema.
        
        Returns:
            (is_valid, errors)
        """
        errors = []
        
        # Check top-level fields
        for field in PluginYAMLValidator.REQUIRED_FIELDS:
            if field not in plugin_dict:
                errors.append(f"Missing required field: {field}")
        
        if errors:
            return False, errors
        
        # Validate name
        name = plugin_dict.get('name', '')
        if not isinstance(name, str) or not name:
            errors.append("name must be non-empty string")
        if not name.isidentifier():
            errors.append(f"name '{name}' is not valid identifier")
        
        # Validate version
        version = plugin_dict.get('version', '')
        if not isinstance(version, str) or not version:
            errors.append("version must be non-empty string")
        # Basic semver check
        parts = version.split('.')
        if len(parts) != 3 or not all(p.isdigit() for p in parts):
            errors.append(f"version '{version}' must be semver (X.Y.Z)")
        
        # Validate description
        description = plugin_dict.get('description', '')
        if not isinstance(description, str):
            errors.append("description must be string")
        
        # Validate roles
        roles = plugin_dict.get('roles', [])
        if not isinstance(roles, list):
            errors.append("roles must be list")
        valid_roles = {'viewer', 'operator', 'admin'}
        for role in roles:
            if role not in valid_roles:
                errors.append(f"Invalid role: {role} (must be {valid_roles})")
        
        # Validate UI
        ui = plugin_dict.get('ui', {})
        if not isinstance(ui, dict):
            errors.append("ui must be dict")
        else:
            for field in PluginYAMLValidator.REQUIRED_UI_FIELDS:
                if field not in ui:
                    errors.append(f"Missing ui.{field}")
            
            # Validate UI components
            for component_type in ['pages', 'panels', 'widgets']:
                components = ui.get(component_type, [])
                if not isinstance(components, list):
                    errors.append(f"ui.{component_type} must be list")
                else:
                    for i, comp in enumerate(components):
                        if not isinstance(comp, dict):
                            errors.append(f"ui.{component_type}[{i}] must be dict")
                            continue
                        
                        # Check required component fields
                        for field in {'id', 'title', 'component'}:
                            if field not in comp:
                                errors.append(f"ui.{component_type}[{i}] missing {field}")
                        
                        # Validate component path
                        comp_path = comp.get('component', '')
                        if component_type == 'pages' and not comp_path.startswith('pages/'):
                            errors.append(f"ui.pages component must start with 'pages/'")
                        elif component_type == 'panels' and not comp_path.startswith('panels/'):
                            errors.append(f"ui.panels component must start with 'panels/'")
                        elif component_type == 'widgets' and not comp_path.startswith('widgets/'):
                            errors.append(f"ui.widgets component must start with 'widgets/'")
                        
                        if not comp_path.endswith('.svelte'):
                            errors.append(f"Component path must end with .svelte: {comp_path}")
        
        # Validate live
        live = plugin_dict.get('live', {})
        if not isinstance(live, dict):
            errors.append("live must be dict")
        else:
            if 'channels' not in live:
                errors.append("Missing live.channels")
            else:
                channels = live.get('channels', [])
                if not isinstance(channels, list):
                    errors.append("live.channels must be list")
                else:
                    for i, channel in enumerate(channels):
                        if not isinstance(channel, str):
                            errors.append(f"live.channels[{i}] must be string")
                        elif not channel.startswith('plugin:'):
                            errors.append(f"Channel must start with 'plugin:': {channel}")
        
        return len(errors) == 0, errors


class TestPluginYAMLSchema:
    """Test plugin.yaml schema validation."""
    
    def test_valid_minimal_schema(self):
        """Test valid minimal plugin.yaml."""
        schema = {
            'name': 'test_plugin',
            'version': '1.0.0',
            'description': 'Test plugin',
            'roles': ['viewer'],
            'ui': {
                'pages': [],
                'panels': [],
                'widgets': [],
            },
            'live': {
                'channels': ['plugin:test_plugin:events'],
            }
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert is_valid, f"Errors: {errors}"
    
    def test_valid_full_schema(self):
        """Test valid complete plugin.yaml."""
        schema = {
            'name': 'my_plugin',
            'version': '1.2.3',
            'description': 'My plugin description',
            'roles': ['viewer', 'operator', 'admin'],
            'ui': {
                'pages': [
                    {
                        'id': 'my_page',
                        'title': 'My Page',
                        'component': 'pages/MyPage.svelte',
                        'route': '/plugins/my_plugin',
                    }
                ],
                'panels': [
                    {
                        'id': 'my_panel',
                        'title': 'My Panel',
                        'component': 'panels/MyPanel.svelte',
                    }
                ],
                'widgets': [
                    {
                        'id': 'my_widget',
                        'title': 'My Widget',
                        'component': 'widgets/MyWidget.svelte',
                    }
                ],
            },
            'live': {
                'channels': [
                    'plugin:my_plugin:events',
                    'plugin:my_plugin:status',
                ],
            }
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert is_valid, f"Errors: {errors}"
    
    def test_missing_required_field(self):
        """Test missing required top-level field."""
        schema = {
            'name': 'test_plugin',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            # Missing 'ui' and 'live'
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert not is_valid
        assert any('Missing required field' in e for e in errors)
    
    def test_invalid_name(self):
        """Test invalid plugin name."""
        schema = {
            'name': 'invalid-name!',  # Not valid identifier
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:test:events']},
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert not is_valid
        assert any('not valid identifier' in e for e in errors)
    
    def test_invalid_version(self):
        """Test invalid version format."""
        schema = {
            'name': 'test_plugin',
            'version': '1.0',  # Missing patch
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:test:events']},
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert not is_valid
        assert any('semver' in e for e in errors)
    
    def test_invalid_role(self):
        """Test invalid role."""
        schema = {
            'name': 'test_plugin',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['invalid_role'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:test:events']},
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert not is_valid
        assert any('Invalid role' in e for e in errors)
    
    def test_missing_ui_component(self):
        """Test missing UI component field."""
        schema = {
            'name': 'test_plugin',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {
                'pages': [
                    {
                        'id': 'page1',
                        'title': 'Page 1',
                        # Missing 'component'
                    }
                ],
                'panels': [],
                'widgets': [],
            },
            'live': {'channels': ['plugin:test:events']},
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert not is_valid
        assert any('missing component' in e for e in errors)
    
    def test_invalid_component_path_prefix(self):
        """Test invalid component path prefix."""
        schema = {
            'name': 'test_plugin',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {
                'pages': [
                    {
                        'id': 'page1',
                        'title': 'Page 1',
                        'component': 'wrong/MyPage.svelte',  # Should start with 'pages/'
                    }
                ],
                'panels': [],
                'widgets': [],
            },
            'live': {'channels': ['plugin:test:events']},
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert not is_valid
        assert any('must start with' in e for e in errors)
    
    def test_component_not_svelte(self):
        """Test non-svelte component file."""
        schema = {
            'name': 'test_plugin',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {
                'pages': [
                    {
                        'id': 'page1',
                        'title': 'Page 1',
                        'component': 'pages/MyPage.tsx',  # Should be .svelte
                    }
                ],
                'panels': [],
                'widgets': [],
            },
            'live': {'channels': ['plugin:test:events']},
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert not is_valid
        assert any('.svelte' in e for e in errors)
    
    def test_invalid_live_channel_format(self):
        """Test invalid live channel format."""
        schema = {
            'name': 'test_plugin',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {
                'channels': ['invalid_channel'],  # Should start with 'plugin:'
            }
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert not is_valid
        assert any("must start with 'plugin:'" in e for e in errors)
    
    def test_empty_ui_components_valid(self):
        """Test that empty UI components are valid."""
        schema = {
            'name': 'test_plugin',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {
                'pages': [],
                'panels': [],
                'widgets': [],
            },
            'live': {'channels': ['plugin:test:events']},
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert is_valid, f"Errors: {errors}"
    
    def test_multiple_pages_panels_widgets(self):
        """Test schema with multiple components."""
        schema = {
            'name': 'multi_plugin',
            'version': '2.0.0',
            'description': 'Multi component plugin',
            'roles': ['admin'],
            'ui': {
                'pages': [
                    {'id': 'p1', 'title': 'Page 1', 'component': 'pages/Page1.svelte'},
                    {'id': 'p2', 'title': 'Page 2', 'component': 'pages/Page2.svelte'},
                ],
                'panels': [
                    {'id': 'pn1', 'title': 'Panel 1', 'component': 'panels/Panel1.svelte'},
                ],
                'widgets': [
                    {'id': 'w1', 'title': 'Widget 1', 'component': 'widgets/Widget1.svelte'},
                    {'id': 'w2', 'title': 'Widget 2', 'component': 'widgets/Widget2.svelte'},
                ],
            },
            'live': {
                'channels': ['plugin:multi_plugin:events', 'plugin:multi_plugin:status'],
            }
        }
        
        is_valid, errors = PluginYAMLValidator.validate(schema)
        assert is_valid, f"Errors: {errors}"
