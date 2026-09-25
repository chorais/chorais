"""Tests for plugin metadata endpoint semantics (CEIT-2.8.4.6).

Modernized in Batch L: the retired in-test ``MockPluginMetadataService`` and
the stale ``Session(user_email=..., user_roles=...)`` construction were
replaced by the real production pipeline -- ``validate_plugin_yaml`` builds
metadata, and ``PluginUIService`` performs the RBAC filtering -- so these
tests exercise the actual production filtering semantics (exact role-set
intersection, no admin wildcard).
"""

import pytest
from chorais.web.plugin_metadata import validate_plugin_yaml
from chorais.web.plugin_ui_service import PluginUIService


@pytest.fixture
def service(tmp_path):
    """Real PluginUIService against an empty plugins root; tests seed the cache."""
    return PluginUIService(tmp_path / "plugins")


def _seed(service: PluginUIService, name: str, raw: dict) -> None:
    """Validate raw plugin.yaml-shaped data and cache it under the service."""
    metadata = validate_plugin_yaml(raw)
    service.plugins_cache[name] = metadata


class TestPluginMetadataEndpoint:
    """Test GET /api/runtime/plugins semantics."""

    @pytest.fixture
    def admin_roles(self):
        return ['admin']

    @pytest.fixture
    def viewer_roles(self):
        return ['viewer']

    def test_get_plugins_admin(self, service, admin_roles):
        """Test admin can access all plugins."""
        _seed(service, 'plugin1', {
            'name': 'plugin1',
            'version': '1.0.0',
            'description': 'Plugin 1',
            'roles': ['viewer', 'operator', 'admin'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:plugin1:events']},
        })

        plugins = service.get_plugins_for_user(admin_roles)

        assert len(plugins) == 1
        assert plugins[0]['name'] == 'plugin1'

    def test_get_plugins_viewer(self, service, viewer_roles):
        """Test viewer sees only viewer-accessible plugins."""
        _seed(service, 'plugin1', {
            'name': 'plugin1',
            'version': '1.0.0',
            'description': 'Plugin 1',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:plugin1:events']},
        })
        _seed(service, 'plugin2', {
            'name': 'plugin2',
            'version': '1.0.0',
            'description': 'Plugin 2 (admin only)',
            'roles': ['admin'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:plugin2:events']},
        })

        plugins = service.get_plugins_for_user(viewer_roles)

        assert len(plugins) == 1
        assert plugins[0]['name'] == 'plugin1'

    def test_metadata_response_format(self, service):
        """Test metadata response has correct format."""
        _seed(service, 'test_plugin', {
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
        })

        plugins = service.get_plugins_for_user(['viewer'])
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

    def test_operator_access(self, service):
        """Test operator access to plugins."""
        _seed(service, 'operator_plugin', {
            'name': 'operator_plugin',
            'version': '1.0.0',
            'description': 'For operators',
            'roles': ['operator', 'admin'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:operator_plugin:events']},
        })

        plugins = service.get_plugins_for_user(['operator'])

        assert len(plugins) == 1

    def test_no_plugins(self, service):
        """Test endpoint when no plugins exist."""
        plugins = service.get_plugins_for_user(['viewer'])

        assert len(plugins) == 0

    def test_multiple_plugins_multiple_roles(self, service):
        """Test filtering with multiple plugins and user roles.

        Production filtering is exact role intersection: a viewer+operator
        user sees p1 (viewer), p2 (operator, admin) and p3 (viewer, operator).
        The pre-modernization expectation omitted p2, contradicting the
        intersection contract the service (and the old mock) implements.
        """
        _seed(service, 'p1', {
            'name': 'p1',
            'version': '1.0.0',
            'description': 'P1',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:p1:events']},
        })
        _seed(service, 'p2', {
            'name': 'p2',
            'version': '1.0.0',
            'description': 'P2',
            'roles': ['operator', 'admin'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:p2:events']},
        })
        _seed(service, 'p3', {
            'name': 'p3',
            'version': '1.0.0',
            'description': 'P3',
            'roles': ['viewer', 'operator'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': ['plugin:p3:events']},
        })

        # User with viewer + operator roles
        plugins = service.get_plugins_for_user(['viewer', 'operator'])

        assert len(plugins) == 3
        names = {p['name'] for p in plugins}
        assert names == {'p1', 'p2', 'p3'}

    def test_ui_components_included(self, service):
        """Test UI components are included in response."""
        _seed(service, 'rich_plugin', {
            'name': 'rich_plugin',
            'version': '1.0.0',
            'description': 'Rich plugin',
            'roles': ['admin'],
            'ui': {
                'pages': [
                    {'id': 'p1', 'title': 'Page 1', 'component': 'pages/Page1.svelte',
                     'route': '/plugins/rich_plugin'},
                    {'id': 'p2', 'title': 'Page 2', 'component': 'pages/Page2.svelte',
                     'route': '/plugins/rich_plugin'},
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
        })

        plugins = service.get_plugins_for_user(['admin'])
        plugin = plugins[0]

        assert len(plugin['ui']['pages']) == 2
        assert len(plugin['ui']['panels']) == 1
        assert len(plugin['ui']['widgets']) == 1

    def test_live_channels_included(self, service):
        """Test live channels are included in response."""
        _seed(service, 'live_plugin', {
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
        })

        plugins = service.get_plugins_for_user(['viewer'])
        plugin = plugins[0]

        assert len(plugin['live']['channels']) == 3
        assert 'plugin:live_plugin:events' in plugin['live']['channels']