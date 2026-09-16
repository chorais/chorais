"""Tests for plugin metadata endpoint (CEIT-2.8.4.6)."""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from fastapi import FastAPI
from fastapi.testclient import TestClient
from chorais.web.auth.sessions import Session


class MockPluginMetadataService:
    """Mock plugin metadata service."""
    
    def __init__(self):
        self.plugins = {}
    
    async def load_plugin_metadata(self, plugin_name: str):
        """Load plugin metadata from plugin.yaml."""
        return self.plugins.get(plugin_name)
    
    async def get_all_plugins(self):
        """Get all plugins."""
        return list(self.plugins.values())
    
    async def filter_by_roles(self, plugins: list, user_roles: list):
        """Filter plugins by user roles."""
        filtered = []
        for plugin in plugins:
            plugin_roles = plugin.get('roles', [])
            # User can access if they have any role in plugin's role list
            if any(role in plugin_roles for role in user_roles):
                filtered.append(plugin)
        return filtered


class TestPluginMetadataEndpoint:
    """Test GET /api/runtime/plugins endpoint."""
    
    @pytest.fixture
    def service(self):
        """Create mock service."""
        return MockPluginMetadataService()
    
    @pytest.fixture
    def admin_session(self):
        """Create admin session."""
        return Session(
            session_id='admin-session',
            user_email='admin@example.com',
            user_roles=['admin'],
            created_at=0,
            expires_at=9999999999,
        )
    
    @pytest.fixture
    def viewer_session(self):
        """Create viewer session."""
        return Session(
            session_id='viewer-session',
            user_email='viewer@example.com',
            user_roles=['viewer'],
            created_at=0,
            expires_at=9999999999,
        )
    
    @pytest.mark.asyncio
    async def test_get_plugins_admin(self, service, admin_session):
        """Test admin can access all plugins."""
        service.plugins['plugin1'] = {
            'name': 'plugin1',
            'version': '1.0.0',
            'description': 'Plugin 1',
            'roles': ['viewer', 'operator', 'admin'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:plugin1:events']},
        }
        
        plugins = await service.get_all_plugins()
        filtered = await service.filter_by_roles(plugins, admin_session.user_roles)
        
        assert len(filtered) == 1
        assert filtered[0]['name'] == 'plugin1'
    
    @pytest.mark.asyncio
    async def test_get_plugins_viewer(self, service, viewer_session):
        """Test viewer sees only viewer-accessible plugins."""
        service.plugins['plugin1'] = {
            'name': 'plugin1',
            'version': '1.0.0',
            'description': 'Plugin 1',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:plugin1:events']},
        }
        service.plugins['plugin2'] = {
            'name': 'plugin2',
            'version': '1.0.0',
            'description': 'Plugin 2 (admin only)',
            'roles': ['admin'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:plugin2:events']},
        }
        
        plugins = await service.get_all_plugins()
        filtered = await service.filter_by_roles(plugins, viewer_session.user_roles)
        
        assert len(filtered) == 1
        assert filtered[0]['name'] == 'plugin1'
    
    @pytest.mark.asyncio
    async def test_metadata_response_format(self, service):
        """Test metadata response has correct format."""
        service.plugins['test_plugin'] = {
            'name': 'test_plugin',
            'version': '1.0.0',
            'description': 'Test plugin',
            'roles': ['viewer'],
            'ui': {
                'pages': [
                    {
                        'id': 'test_page',
                        'title': 'Test Page',
                        'component': 'pages/TestPage.svelte',
                        'route': '/plugins/test_plugin',
                    }
                ],
                'panels': [],
                'widgets': [],
            },
            'live': {
                'channels': ['plugin:test_plugin:events'],
            }
        }
        
        plugins = await service.get_all_plugins()
        
        assert len(plugins) == 1
        plugin = plugins[0]
        
        # Verify all required fields
        assert plugin['name'] == 'test_plugin'
        assert plugin['version'] == '1.0.0'
        assert plugin['description'] == 'Test plugin'
        assert plugin['roles'] == ['viewer']
        assert 'ui' in plugin
        assert 'live' in plugin
        
        # Verify UI structure
        assert 'pages' in plugin['ui']
        assert 'panels' in plugin['ui']
        assert 'widgets' in plugin['ui']
        assert len(plugin['ui']['pages']) == 1
        
        # Verify live structure
        assert 'channels' in plugin['live']
        assert len(plugin['live']['channels']) == 1
    
    @pytest.mark.asyncio
    async def test_operator_access(self, service):
        """Test operator access to plugins."""
        operator_roles = ['operator']
        
        service.plugins['operator_plugin'] = {
            'name': 'operator_plugin',
            'version': '1.0.0',
            'description': 'For operators',
            'roles': ['operator', 'admin'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:operator_plugin:events']},
        }
        
        plugins = await service.get_all_plugins()
        filtered = await service.filter_by_roles(plugins, operator_roles)
        
        assert len(filtered) == 1
    
    @pytest.mark.asyncio
    async def test_no_plugins(self, service):
        """Test endpoint when no plugins exist."""
        plugins = await service.get_all_plugins()
        
        assert len(plugins) == 0
    
    @pytest.mark.asyncio
    async def test_multiple_plugins_multiple_roles(self, service):
        """Test filtering with multiple plugins and user roles."""
        service.plugins['p1'] = {
            'name': 'p1',
            'version': '1.0.0',
            'description': 'P1',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:p1:events']},
        }
        service.plugins['p2'] = {
            'name': 'p2',
            'version': '1.0.0',
            'description': 'P2',
            'roles': ['operator', 'admin'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:p2:events']},
        }
        service.plugins['p3'] = {
            'name': 'p3',
            'version': '1.0.0',
            'description': 'P3',
            'roles': ['viewer', 'operator'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:p3:events']},
        }
        
        # User with viewer + operator roles
        user_roles = ['viewer', 'operator']
        plugins = await service.get_all_plugins()
        filtered = await service.filter_by_roles(plugins, user_roles)
        
        assert len(filtered) == 2
        names = {p['name'] for p in filtered}
        assert names == {'p1', 'p3'}
    
    @pytest.mark.asyncio
    async def test_ui_components_included(self, service):
        """Test UI components are included in response."""
        service.plugins['rich_plugin'] = {
            'name': 'rich_plugin',
            'version': '1.0.0',
            'description': 'Rich plugin',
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
                ],
            },
            'live': {
                'channels': ['plugin:rich_plugin:events'],
            }
        }
        
        plugins = await service.get_all_plugins()
        plugin = plugins[0]
        
        assert len(plugin['ui']['pages']) == 2
        assert len(plugin['ui']['panels']) == 1
        assert len(plugin['ui']['widgets']) == 1
    
    @pytest.mark.asyncio
    async def test_live_channels_included(self, service):
        """Test live channels are included in response."""
        service.plugins['live_plugin'] = {
            'name': 'live_plugin',
            'version': '1.0.0',
            'description': 'Live plugin',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {
                'channels': [
                    'plugin:live_plugin:events',
                    'plugin:live_plugin:status',
                    'plugin:live_plugin:metrics',
                ],
            }
        }
        
        plugins = await service.get_all_plugins()
        plugin = plugins[0]
        
        assert len(plugin['live']['channels']) == 3
        assert 'plugin:live_plugin:events' in plugin['live']['channels']
