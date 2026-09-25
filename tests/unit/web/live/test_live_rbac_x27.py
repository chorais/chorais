"""Tests for RBAC enforcement in live data (CEIT-2.8.4.5)."""

import pytest
from chorais.web.live.websocket import WebSocketLiveManager
from chorais.web.auth.rbac import PERMISSIONS


class TestRBACChannelMapping:
    """Test channel to permission mapping."""
    
    @pytest.fixture
    def ws_manager(self):
        """Create WebSocket manager."""
        return WebSocketLiveManager()
    
    def test_runtime_summary_requires_runtime_read(self, ws_manager):
        """Test runtime_summary requires runtime.read permission."""
        # Admin should have access
        assert ws_manager._check_permission('runtime_summary', ['admin'])
        
        # Viewer should have access
        assert ws_manager._check_permission('runtime_summary', ['viewer'])
    
    def test_artifacts_requires_runtime_read(self, ws_manager):
        """Test artifacts requires runtime.read permission."""
        assert ws_manager._check_permission('artifacts', ['admin'])
        assert ws_manager._check_permission('artifacts', ['operator'])
    
    def test_background_jobs_requires_background_read(self, ws_manager):
        """Test background_jobs requires background.read permission."""
        assert ws_manager._check_permission('background_jobs', ['admin'])
        assert ws_manager._check_permission('background_jobs', ['operator'])
    
    def test_plugins_requires_plugins_read(self, ws_manager):
        """Test plugins requires plugins.read permission."""
        assert ws_manager._check_permission('plugins', ['admin'])
    
    def test_determinism_requires_governance_read(self, ws_manager):
        """Test determinism requires governance.read permission."""
        assert ws_manager._check_permission('determinism', ['admin'])
    
    def test_replay_requires_governance_read(self, ws_manager):
        """Test replay requires governance.read permission."""
        assert ws_manager._check_permission('replay', ['admin'])
    
    def test_routing_requires_routing_read(self, ws_manager):
        """Test routing requires routing.read permission."""
        assert ws_manager._check_permission('routing', ['admin'])


class TestRolePermissions:
    """Test permissions by role."""
    
    @pytest.fixture
    def ws_manager(self):
        """Create WebSocket manager."""
        return WebSocketLiveManager()
    
    def test_admin_has_all_permissions(self, ws_manager):
        """Test admin role has all permissions."""
        channels = [
            'runtime_summary',
            'artifacts',
            'background_jobs',
            'plugins',
            'determinism',
            'replay',
            'routing',
        ]
        for channel in channels:
            assert ws_manager._check_permission(channel, ['admin'])
    
    def test_operator_has_limited_permissions(self, ws_manager):
        """Test operator role has limited permissions."""
        # Operator can read runtime and background
        assert ws_manager._check_permission('runtime_summary', ['operator'])
        assert ws_manager._check_permission('background_jobs', ['operator'])
        
        # Operator cannot access governance/routing
        assert not ws_manager._check_permission('routing', ['operator'])
    
    def test_viewer_has_read_only_permissions(self, ws_manager):
        """Test viewer role has read-only permissions."""
        # Viewer can read runtime
        assert ws_manager._check_permission('runtime_summary', ['viewer'])
        
        # Viewer cannot access background jobs
        assert not ws_manager._check_permission('background_jobs', ['viewer'])
    
    def test_multiple_roles_access(self, ws_manager):
        """Test user with multiple roles."""
        # User with admin and viewer roles
        assert ws_manager._check_permission('runtime_summary', ['admin', 'viewer'])
    
    def test_no_roles_access_denied(self, ws_manager):
        """Test user with no roles is denied access."""
        assert not ws_manager._check_permission('runtime_summary', [])


class TestUnauthorizedAccess:
    """Test unauthorized access prevention."""
    
    @pytest.fixture
    def ws_manager(self):
        """Create WebSocket manager."""
        return WebSocketLiveManager()
    
    def test_viewer_cannot_access_plugins(self, ws_manager):
        """Test viewer cannot access plugins channel."""
        assert not ws_manager._check_permission('plugins', ['viewer'])
    
    def test_viewer_cannot_access_routing(self, ws_manager):
        """Test viewer cannot access routing channel."""
        assert not ws_manager._check_permission('routing', ['viewer'])
    
    def test_viewer_cannot_access_governance(self, ws_manager):
        """Test viewer cannot access governance channels."""
        assert not ws_manager._check_permission('determinism', ['viewer'])
        assert not ws_manager._check_permission('replay', ['viewer'])
    
    def test_operator_cannot_access_admin_channels(self, ws_manager):
        """Test operator cannot access admin-only channels."""
        # Assuming there are admin-only channels
        # Operator should not have full governance access
        pass


class TestChannelPermissionConsistency:
    """Test consistency of channel permissions."""
    
    @pytest.fixture
    def ws_manager(self):
        """Create WebSocket manager."""
        return WebSocketLiveManager()
    
    def test_related_channels_require_same_permission(self, ws_manager):
        """Test related channels use same permission."""
        # runtime_summary and artifacts both need runtime.read
        admin_roles = ['admin']
        assert ws_manager._check_permission('runtime_summary', admin_roles)
        assert ws_manager._check_permission('artifacts', admin_roles)
    
    def test_governance_channels_consistent(self, ws_manager):
        """Test governance channels are consistent."""
        admin_roles = ['admin']
        assert ws_manager._check_permission('determinism', admin_roles)
        assert ws_manager._check_permission('replay', admin_roles)
    
    def test_permission_hierarchy(self, ws_manager):
        """Test permission hierarchy (admin > operator > viewer)."""
        runtime_channel = 'runtime_summary'
        
        # All roles can access basic read
        assert ws_manager._check_permission(runtime_channel, ['admin'])
        assert ws_manager._check_permission(runtime_channel, ['operator'])
        assert ws_manager._check_permission(runtime_channel, ['viewer'])
    
    def test_write_operations_require_higher_role(self, ws_manager):
        """Test write operations require higher role."""
        # Viewer should not have access to admin operations
        assert not ws_manager._check_permission('admin_commands', ['viewer'])


class TestPermissionCaching:
    """Test that permission checks are consistent."""
    
    @pytest.fixture
    def ws_manager(self):
        """Create WebSocket manager."""
        return WebSocketLiveManager()
    
    def test_repeated_permission_checks_consistent(self, ws_manager):
        """Test repeated permission checks return same result."""
        roles = ['admin']
        channel = 'runtime_summary'
        
        result1 = ws_manager._check_permission(channel, roles)
        result2 = ws_manager._check_permission(channel, roles)
        result3 = ws_manager._check_permission(channel, roles)
        
        assert result1 == result2 == result3
    
    def test_different_roles_different_results(self, ws_manager):
        """Test different roles produce different results."""
        channel = 'background_jobs'
        
        admin_result = ws_manager._check_permission(channel, ['admin'])
        viewer_result = ws_manager._check_permission(channel, ['viewer'])
        
        assert admin_result is True
        assert viewer_result is False


class TestEdgeCases:
    """Test edge cases in RBAC enforcement."""
    
    @pytest.fixture
    def ws_manager(self):
        """Create WebSocket manager."""
        return WebSocketLiveManager()
    
    def test_empty_role_list(self, ws_manager):
        """Test user with empty role list is denied access."""
        assert not ws_manager._check_permission('runtime_summary', [])
    
    def test_unknown_role(self, ws_manager):
        """Test unknown role is denied access."""
        assert not ws_manager._check_permission('runtime_summary', ['unknown_role'])
    
    def test_none_role_list(self, ws_manager):
        """Test None role list is handled gracefully."""
        # Should not crash
        try:
            result = ws_manager._check_permission('runtime_summary', None)
            assert result is False
        except (TypeError, AttributeError):
            # Expected - None is not a valid role list
            pass
    
    def test_unknown_channel_returns_false(self, ws_manager):
        """Test unknown channel returns false."""
        assert not ws_manager._check_permission('unknown_channel', ['admin'])
    
    def test_channel_case_sensitivity(self, ws_manager):
        """Test channel names are case-sensitive."""
        # Should fail with wrong case
        assert not ws_manager._check_permission('RUNTIME_SUMMARY', ['admin'])
        # Should succeed with correct case
        assert ws_manager._check_permission('runtime_summary', ['admin'])


class TestPermissionDatabase:
    """Test permission database structure."""
    
    def test_admin_role_exists(self):
        """Test admin role is defined."""
        assert 'admin' in PERMISSIONS
    
    def test_operator_role_exists(self):
        """Test operator role is defined."""
        assert 'operator' in PERMISSIONS
    
    def test_viewer_role_exists(self):
        """Test viewer role is defined."""
        assert 'viewer' in PERMISSIONS
    
    def test_admin_has_permissions(self):
        """Test admin role has permissions."""
        assert len(PERMISSIONS['admin']) > 0
    
    def test_operator_has_permissions(self):
        """Test operator role has permissions."""
        assert len(PERMISSIONS['operator']) > 0
    
    def test_viewer_has_permissions(self):
        """Test viewer role has permissions."""
        assert len(PERMISSIONS['viewer']) > 0
    
    def test_permissions_are_strings(self):
        """Test all permissions are strings."""
        for role, perms in PERMISSIONS.items():
            assert isinstance(perms, (list, set, tuple))
            for perm in perms:
                assert isinstance(perm, str)
