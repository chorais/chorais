"""Tests for plugin RBAC enforcement (CEIT-2.8.4.6)."""

import pytest
from chorais.web.auth.rbac import PERMISSIONS


class PluginRBACEnforcer:
    """Enforces RBAC for plugin access."""
    
    # Role hierarchy: admin > operator > viewer
    ROLE_HIERARCHY = {'admin': 2, 'operator': 1, 'viewer': 0}
    
    @staticmethod
    def can_access_plugin(user_roles: list, plugin_roles: list) -> bool:
        """Check if user can access plugin.
        
        Role hierarchy: admin >= operator >= viewer
        User can access if they have a role >= minimum required role.
        Roles are case-insensitive.
        """
        if not plugin_roles:
            return False
        
        # Normalize roles to lowercase
        user_roles_lower = [r.lower() for r in user_roles]
        plugin_roles_lower = [r.lower() for r in plugin_roles]
        
        # Get max role level user has
        user_level = max((PluginRBACEnforcer.ROLE_HIERARCHY.get(role, -1) for role in user_roles_lower), default=-1)
        
        # Get min role level plugin requires
        plugin_level = min((PluginRBACEnforcer.ROLE_HIERARCHY.get(role, -1) for role in plugin_roles_lower), default=-1)
        
        # User can access if they have a level >= plugin's minimum requirement
        return user_level >= plugin_level
    
    @staticmethod
    def can_access_plugin_page(user_roles: list, plugin_roles: list) -> bool:
        """Check if user can access plugin page."""
        return PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles)
    
    @staticmethod
    def can_access_plugin_panel(user_roles: list, plugin_roles: list) -> bool:
        """Check if user can access plugin panel."""
        return PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles)
    
    @staticmethod
    def can_access_plugin_widget(user_roles: list, plugin_roles: list) -> bool:
        """Check if user can access plugin widget."""
        return PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles)
    
    @staticmethod
    def can_access_plugin_channel(user_roles: list, plugin_roles: list, channel: str) -> bool:
        """Check if user can subscribe to plugin live channel."""
        # User must be able to access plugin to access its channels
        return PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles)


class TestPluginRBAC:
    """Test plugin RBAC enforcement."""
    
    def test_admin_access_all_plugins(self):
        """Test admin can access all plugins."""
        user_roles = ['admin']
        
        plugin_configs = [
            ['viewer'],
            ['operator'],
            ['admin'],
            ['viewer', 'operator'],
            ['viewer', 'operator', 'admin'],
        ]
        
        for plugin_roles in plugin_configs:
            assert PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles)
    
    def test_operator_access_limited(self):
        """Test operator access is limited."""
        user_roles = ['operator']
        
        # Operator can access operator and viewer plugins
        assert PluginRBACEnforcer.can_access_plugin(user_roles, ['operator'])
        assert PluginRBACEnforcer.can_access_plugin(user_roles, ['viewer'])
        assert PluginRBACEnforcer.can_access_plugin(user_roles, ['operator', 'admin'])
        
        # Operator cannot access admin-only plugins
        assert not PluginRBACEnforcer.can_access_plugin(user_roles, ['admin'])
    
    def test_viewer_access_most_limited(self):
        """Test viewer access is most limited."""
        user_roles = ['viewer']
        
        # Viewer can access viewer plugins only
        assert PluginRBACEnforcer.can_access_plugin(user_roles, ['viewer'])
        assert PluginRBACEnforcer.can_access_plugin(user_roles, ['viewer', 'operator'])
        
        # Viewer cannot access operator or admin plugins
        assert not PluginRBACEnforcer.can_access_plugin(user_roles, ['operator'])
        assert not PluginRBACEnforcer.can_access_plugin(user_roles, ['admin'])
    
    def test_multiple_roles(self):
        """Test user with multiple roles."""
        user_roles = ['viewer', 'operator']
        
        # Can access viewer (any role >= viewer level)
        assert PluginRBACEnforcer.can_access_plugin(user_roles, ['viewer'])
        
        # Can access operator (has operator role)
        assert PluginRBACEnforcer.can_access_plugin(user_roles, ['operator'])
        
        # Can access viewer+operator (highest is operator)
        assert PluginRBACEnforcer.can_access_plugin(user_roles, ['viewer', 'operator'])
        
        # Cannot access admin-only (max is operator)
        assert not PluginRBACEnforcer.can_access_plugin(user_roles, ['admin'])
    
    def test_empty_plugin_roles(self):
        """Test plugin with no roles (should deny all)."""
        user_roles = ['admin']
        plugin_roles = []
        
        assert not PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles)
    
    def test_empty_user_roles(self):
        """Test user with no roles."""
        user_roles = []
        plugin_roles = ['viewer']
        
        assert not PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles)
    
    def test_page_access_same_as_plugin(self):
        """Test page access uses plugin roles."""
        user_roles = ['viewer']
        plugin_roles = ['viewer']
        
        # Page access same as plugin access
        assert (PluginRBACEnforcer.can_access_plugin_page(user_roles, plugin_roles) ==
                PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles))
    
    def test_panel_access_same_as_plugin(self):
        """Test panel access uses plugin roles."""
        user_roles = ['operator']
        plugin_roles = ['operator']
        
        assert (PluginRBACEnforcer.can_access_plugin_panel(user_roles, plugin_roles) ==
                PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles))
    
    def test_widget_access_same_as_plugin(self):
        """Test widget access uses plugin roles."""
        user_roles = ['admin']
        plugin_roles = ['admin']
        
        assert (PluginRBACEnforcer.can_access_plugin_widget(user_roles, plugin_roles) ==
                PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles))
    
    def test_channel_access_same_as_plugin(self):
        """Test channel access uses plugin roles."""
        user_roles = ['viewer']
        plugin_roles = ['viewer']
        channel = 'plugin:test:events'
        
        assert (PluginRBACEnforcer.can_access_plugin_channel(user_roles, plugin_roles, channel) ==
                PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles))
    
    def test_rbac_denies_viewer_admin_plugin(self):
        """Test RBAC denies viewer access to admin plugins."""
        user_roles = ['viewer']
        plugin_roles = ['admin']
        
        assert not PluginRBACEnforcer.can_access_plugin_page(user_roles, plugin_roles)
        assert not PluginRBACEnforcer.can_access_plugin_panel(user_roles, plugin_roles)
        assert not PluginRBACEnforcer.can_access_plugin_widget(user_roles, plugin_roles)
        assert not PluginRBACEnforcer.can_access_plugin_channel(user_roles, plugin_roles, 'plugin:admin:events')
    
    def test_rbac_allows_matching_role(self):
        """Test RBAC allows when role matches or exceeds."""
        test_cases = [
            # User role >= plugin minimum role
            (['viewer'], ['viewer']),      # viewer >= viewer
            (['operator'], ['operator']),  # operator >= operator
            (['admin'], ['admin']),        # admin >= admin
            (['operator'], ['viewer']),    # operator >= viewer
            (['admin'], ['viewer']),       # admin >= viewer
            (['admin'], ['operator']),     # admin >= operator
            (['viewer', 'operator'], ['viewer']),
            (['viewer', 'operator'], ['operator']),
            (['admin'], ['viewer', 'operator', 'admin']),  # admin >= min(all)
        ]
        
        for user_roles, plugin_roles in test_cases:
            assert PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles), \
                f"Expected {user_roles} to access {plugin_roles}"
    
    def test_rbac_denies_no_matching_role(self):
        """Test RBAC denies when role insufficient."""
        test_cases = [
            # User role < plugin minimum role
            (['viewer'], ['operator']),    # viewer < operator
            (['viewer'], ['admin']),       # viewer < admin
            (['operator'], ['admin']),     # operator < admin
            (['viewer', 'operator'], ['admin']),  # max(viewer,operator)=operator < admin
        ]
        
        for user_roles, plugin_roles in test_cases:
            assert not PluginRBACEnforcer.can_access_plugin(user_roles, plugin_roles), \
                f"Expected {user_roles} to NOT access {plugin_roles}"
    
    def test_rbac_case_insensitive(self):
        """Test RBAC roles are case-insensitive."""
        # Uppercase user role, lowercase plugin role
        assert PluginRBACEnforcer.can_access_plugin(['VIEWER'], ['viewer'])
        
        # Lowercase user role, uppercase plugin role
        assert PluginRBACEnforcer.can_access_plugin(['viewer'], ['VIEWER'])
        
        # Mixed case
        assert PluginRBACEnforcer.can_access_plugin(['Viewer'], ['VIEWER'])
        
        # Hierarchy still works with mixed case
        assert PluginRBACEnforcer.can_access_plugin(['ADMIN'], ['viewer'])
        assert not PluginRBACEnforcer.can_access_plugin(['VIEWER'], ['admin'])
    
    def test_rbac_consistent_across_components(self):
        """Test RBAC is consistent across page/panel/widget."""
        user_roles = ['viewer']
        plugin_roles = ['viewer']
        
        page_access = PluginRBACEnforcer.can_access_plugin_page(user_roles, plugin_roles)
        panel_access = PluginRBACEnforcer.can_access_plugin_panel(user_roles, plugin_roles)
        widget_access = PluginRBACEnforcer.can_access_plugin_widget(user_roles, plugin_roles)
        channel_access = PluginRBACEnforcer.can_access_plugin_channel(user_roles, plugin_roles, 'test')
        
        assert page_access == panel_access == widget_access == channel_access


class TestPluginRBACIntegration:
    """Test RBAC integration with plugin system."""
    
    def test_filter_plugins_by_user_roles(self):
        """Test filtering plugins by user roles."""
        plugins = [
            {'name': 'p1', 'roles': ['viewer']},
            {'name': 'p2', 'roles': ['operator']},
            {'name': 'p3', 'roles': ['admin']},
            {'name': 'p4', 'roles': ['viewer', 'operator']},
        ]
        
        user_roles = ['viewer']
        
        filtered = [p for p in plugins 
                   if PluginRBACEnforcer.can_access_plugin(user_roles, p['roles'])]
        
        assert len(filtered) == 2
        names = {p['name'] for p in filtered}
        assert names == {'p1', 'p4'}
    
    def test_filter_plugins_operator(self):
        """Test filtering plugins for operator."""
        plugins = [
            {'name': 'p1', 'roles': ['viewer']},
            {'name': 'p2', 'roles': ['operator']},
            {'name': 'p3', 'roles': ['admin']},
        ]
        
        user_roles = ['operator']
        
        filtered = [p for p in plugins 
                   if PluginRBACEnforcer.can_access_plugin(user_roles, p['roles'])]
        
        # Operator can access viewer and operator plugins
        assert len(filtered) == 2
        names = {p['name'] for p in filtered}
        assert names == {'p1', 'p2'}
    
    def test_filter_plugins_admin(self):
        """Test filtering plugins for admin."""
        plugins = [
            {'name': 'p1', 'roles': ['viewer']},
            {'name': 'p2', 'roles': ['operator']},
            {'name': 'p3', 'roles': ['admin']},
        ]
        
        user_roles = ['admin']
        
        filtered = [p for p in plugins 
                   if PluginRBACEnforcer.can_access_plugin(user_roles, p['roles'])]
        
        # Admin can access all plugins
        assert len(filtered) == 3
        names = {p['name'] for p in filtered}
        assert names == {'p1', 'p2', 'p3'}
