"""
Tests for plugin RBAC (Role-Based Access Control) (CEIT-2.8.4.6)

Modernized in Batch L: tests previously bypassed ``__init__`` via
``PluginUIService.__new__`` and injected the retired private field
``_plugins``. They now build a real ``PluginUIService`` and seed the real
cache field (``plugins_cache``).

RBAC contract note: production ``filter_by_roles`` uses exact role-set
intersection -- a plugin is visible iff one of the plugin's allowed roles is
among the user's roles. There is no admin wildcard, so an admin whose only
role is 'admin' does not see viewer-only plugins.
"""

import pytest
from chorais.web.plugin_ui_service import PluginUIService
from chorais.web.plugin_metadata import PluginMetadata, PluginUISchema, PluginLiveConfig


@pytest.fixture
def service(tmp_path):
    """Real PluginUIService against an empty plugins root.

    The constructor's initial load is a no-op for a nonexistent root; tests
    then seed ``plugins_cache`` directly with metadata objects.
    """
    return PluginUIService(tmp_path / "plugins")


@pytest.fixture
def sample_plugins():
    """Create sample plugins with different roles"""
    return {
        'viewer_only': PluginMetadata(
            name='viewer_only',
            version='1.0.0',
            description='Plugin accessible to viewers',
            roles=['viewer'],
            ui=PluginUISchema(pages=[], panels=[], widgets=[]),
            live=PluginLiveConfig(channels=[])
        ),
        'operator_admin': PluginMetadata(
            name='operator_admin',
            version='1.0.0',
            description='Plugin accessible to operators and admins',
            roles=['operator', 'admin'],
            ui=PluginUISchema(pages=[], panels=[], widgets=[]),
            live=PluginLiveConfig(channels=[])
        ),
        'admin_only': PluginMetadata(
            name='admin_only',
            version='1.0.0',
            description='Plugin only for admins',
            roles=['admin'],
            ui=PluginUISchema(pages=[], panels=[], widgets=[]),
            live=PluginLiveConfig(channels=[])
        ),
        'all_roles': PluginMetadata(
            name='all_roles',
            version='1.0.0',
            description='Plugin for all roles',
            roles=['viewer', 'operator', 'admin'],
            ui=PluginUISchema(pages=[], panels=[], widgets=[]),
            live=PluginLiveConfig(channels=[])
        ),
    }


class TestRBACFiltering:
    """Test RBAC filtering logic"""

    def test_viewer_can_access_viewer_plugins(self, service, sample_plugins):
        """Test viewer can access viewer-only plugins"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['viewer'])

        assert 'viewer_only' in result
        assert result['viewer_only'].name == 'viewer_only'

    def test_viewer_cannot_access_operator_plugins(self, service, sample_plugins):
        """Test viewer cannot access operator-only plugins"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['viewer'])

        assert 'operator_admin' not in result

    def test_viewer_cannot_access_admin_plugins(self, service, sample_plugins):
        """Test viewer cannot access admin-only plugins"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['viewer'])

        assert 'admin_only' not in result

    def test_viewer_can_access_all_roles_plugins(self, service, sample_plugins):
        """Test viewer can access plugins available to all roles"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['viewer'])

        assert 'all_roles' in result

    def test_operator_can_access_operator_plugins(self, service, sample_plugins):
        """Test operator can access operator plugins"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['operator'])

        assert 'operator_admin' in result

    def test_operator_cannot_access_admin_only_plugins(self, service, sample_plugins):
        """Test operator cannot access admin-only plugins"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['operator'])

        assert 'admin_only' not in result

    def test_operator_cannot_access_viewer_only_plugins(self, service, sample_plugins):
        """Test operator cannot access viewer-only plugins"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['operator'])

        assert 'viewer_only' not in result

    def test_admin_can_access_all_plugins(self, service, sample_plugins):
        """Test admin can access every admin-permitted plugin.

        Production uses exact role intersection, so an admin whose only role
        is 'admin' sees all plugins that include 'admin' in their roles -- but
        not viewer-only plugins (previously asserted; no admin wildcard
        exists in the production filter).
        """
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['admin'])

        assert len(result) == 3
        assert 'operator_admin' in result
        assert 'admin_only' in result
        assert 'all_roles' in result
        assert 'viewer_only' not in result

    def test_multiple_roles_provides_union_access(self, service, sample_plugins):
        """Test user with multiple roles has union of access"""
        service.plugins_cache = sample_plugins

        # User with viewer and operator roles
        result = service.filter_by_roles(sample_plugins, ['viewer', 'operator'])

        # Should have viewer, operator, and all_roles plugins
        assert 'viewer_only' in result
        assert 'operator_admin' in result
        assert 'all_roles' in result
        # But not admin-only
        assert 'admin_only' not in result

    def test_intersection_based_access_control(self, service, sample_plugins):
        """Test that access control uses set intersection"""
        service.plugins_cache = sample_plugins

        # Viewer + Operator user (partial access)
        result = service.filter_by_roles(sample_plugins, ['viewer', 'operator'])

        assert len(result) == 3  # viewer_only, operator_admin, all_roles

    def test_empty_role_list_grants_no_access(self, service, sample_plugins):
        """Test user with no roles has no access"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, [])

        assert len(result) == 0

    def test_unknown_role_does_not_grant_access(self, service, sample_plugins):
        """Test user with unknown role has no access"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['unknown_role'])

        assert len(result) == 0

    def test_case_sensitive_role_matching(self, service, sample_plugins):
        """Test role matching is case-sensitive"""
        service.plugins_cache = sample_plugins

        # 'Viewer' (capital V) should not match 'viewer'
        result = service.filter_by_roles(sample_plugins, ['Viewer'])

        assert len(result) == 0

    def test_filtering_returns_dict(self, service, sample_plugins):
        """Test filter_by_roles returns a dictionary"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['viewer'])

        assert isinstance(result, dict)

    def test_filtering_preserves_plugin_order(self, service, sample_plugins):
        """Test filtered results can be relied upon for consistent ordering"""
        service.plugins_cache = sample_plugins

        result1 = service.filter_by_roles(sample_plugins, ['admin'])
        result2 = service.filter_by_roles(sample_plugins, ['admin'])

        # Both should have same keys
        assert list(result1.keys()) == list(result2.keys())


class TestGetPluginsForUser:
    """Test get_plugins_for_user method"""

    def test_returns_list(self, service, sample_plugins):
        """Test get_plugins_for_user returns a list"""
        service.plugins_cache = sample_plugins

        result = service.get_plugins_for_user(['viewer'])

        assert isinstance(result, list)

    def test_returns_dicts(self, service, sample_plugins):
        """Test get_plugins_for_user returns list of dicts"""
        service.plugins_cache = sample_plugins

        result = service.get_plugins_for_user(['viewer'])

        assert all(isinstance(item, dict) for item in result)

    def test_includes_metadata_fields(self, service, sample_plugins):
        """Test returned dicts include metadata fields"""
        service.plugins_cache = sample_plugins

        result = service.get_plugins_for_user(['admin'])

        for plugin_dict in result:
            assert 'name' in plugin_dict
            assert 'version' in plugin_dict
            assert 'description' in plugin_dict
            assert 'roles' in plugin_dict
            assert 'ui' in plugin_dict
            assert 'live' in plugin_dict

    def test_includes_ui_schema(self, service, sample_plugins):
        """Test returned dicts include UI schema"""
        service.plugins_cache = sample_plugins

        result = service.get_plugins_for_user(['viewer'])

        for plugin_dict in result:
            ui = plugin_dict['ui']
            assert 'pages' in ui
            assert 'panels' in ui
            assert 'widgets' in ui

    def test_includes_live_config(self, service, sample_plugins):
        """Test returned dicts include live configuration"""
        service.plugins_cache = sample_plugins

        result = service.get_plugins_for_user(['viewer'])

        for plugin_dict in result:
            live = plugin_dict['live']
            assert 'channels' in live


class TestRBACEdgeCases:
    """Test RBAC edge cases"""

    def test_single_role_plugin(self, service):
        """Test plugin with single role"""
        plugin = PluginMetadata(
            name='single',
            version='1.0.0',
            description='Single role',
            roles=['operator'],
            ui=PluginUISchema(pages=[], panels=[], widgets=[]),
            live=PluginLiveConfig(channels=[])
        )

        # Operator should access
        assert 'single' in service.filter_by_roles({'single': plugin}, ['operator'])

        # Viewer should not
        assert 'single' not in service.filter_by_roles({'single': plugin}, ['viewer'])

    def test_all_three_roles_user(self, service, sample_plugins):
        """Test user with all three roles"""
        service.plugins_cache = sample_plugins

        result = service.filter_by_roles(sample_plugins, ['viewer', 'operator', 'admin'])

        # Should access all plugins
        assert len(result) == len(sample_plugins)