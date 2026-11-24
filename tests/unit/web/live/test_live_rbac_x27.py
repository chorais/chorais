"""Tests for RBAC enforcement in live data (CEIT-2.8.4.5)."""

import pytest
from chorais.web.live.websocket import WebSocketLiveManager
from chorais.web.auth.rbac import PERMISSIONS
from chorais.web.rbac import Permission, permissions_for_role_strings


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
        """Test operator role has limited permissions.

        WS-3 alignment correction: under the unified authorisation layer all
        live channels are READ-class and operator carries READ, so operator
        is granted every live read channel (previously routing.read was
        absent from the legacy operator set and this channel was denied)."""
        assert ws_manager._check_permission('runtime_summary', ['operator'])
        assert ws_manager._check_permission('background_jobs', ['operator'])
        assert ws_manager._check_permission('routing', ['operator'])
        # The operator/viewer difference lives in the permission set, not in
        # the live read channels: operator carries WRITE/EXECUTE, viewer not.
        assert Permission.WRITE in permissions_for_role_strings(['operator'])
        assert Permission.WRITE not in permissions_for_role_strings(['viewer'])
    
    def test_viewer_has_read_only_permissions(self, ws_manager):
        """Test viewer role has read-only permissions.

        WS-3 alignment correction: viewer carries the canonical READ
        permission, so every READ-class live channel is granted — including
        background_jobs (previously denied via the legacy per-surface
        matrix). Viewer remains read-only: no WRITE/EXECUTE."""
        assert ws_manager._check_permission('runtime_summary', ['viewer'])
        assert ws_manager._check_permission('background_jobs', ['viewer'])
    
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
    
    def test_viewer_can_access_read_class_channels(self, ws_manager):
        """WS-3 alignment correction: viewer holds the canonical READ
        permission, so read-class channels (plugins, routing, governance
        views) are granted under the unified vocabulary — the legacy
        per-surface denial is superseded."""
        assert ws_manager._check_permission('plugins', ['viewer'])
        assert ws_manager._check_permission('routing', ['viewer'])
        assert ws_manager._check_permission('determinism', ['viewer'])
        assert ws_manager._check_permission('replay', ['viewer'])
        # Deny properties that genuinely survive the unification:
        assert not ws_manager._check_permission('unknown_channel', ['viewer'])
        assert not ws_manager._check_permission('runtime_summary', [])
    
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
        """WS-3 alignment correction: every live channel is READ-class, so
        channel-level results no longer differ between admin and viewer. The
        role difference lives in the resolved permission SET (admin carries
        the full canonical estate; viewer read+monitor only)."""
        channel = 'background_jobs'
        assert ws_manager._check_permission(channel, ['admin']) is True
        assert ws_manager._check_permission(channel, ['viewer']) is True
        admin_granted = permissions_for_role_strings(['admin'])
        viewer_granted = permissions_for_role_strings(['viewer'])
        assert admin_granted != viewer_granted
        assert viewer_granted < admin_granted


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
