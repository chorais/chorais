"""
Unit tests for RBAC system.
"""

import pytest
from chorais.web.auth.rbac import Role, has_permission, PERMISSIONS


class TestRole:
    """Tests for Role enum."""
    
    def test_role_admin(self):
        """Test admin role."""
        assert Role.ADMIN.value == "admin"
    
    def test_role_operator(self):
        """Test operator role."""
        assert Role.OPERATOR.value == "operator"
    
    def test_role_viewer(self):
        """Test viewer role."""
        assert Role.VIEWER.value == "viewer"


class TestPermissions:
    """Tests for permission matrix."""
    
    def test_admin_permissions(self):
        """Test admin has all permissions."""
        admin_perms = PERMISSIONS[Role.ADMIN]
        
        assert "runtime.read" in admin_perms
        assert "runtime.write" in admin_perms
        assert "plugins.read" in admin_perms
        assert "plugins.write" in admin_perms
        assert "settings.write" in admin_perms
    
    def test_operator_permissions(self):
        """Test operator permissions."""
        op_perms = PERMISSIONS[Role.OPERATOR]
        
        # Operator can read and write runtime
        assert "runtime.read" in op_perms
        assert "runtime.write" in op_perms
        
        # Operator can't write settings
        assert "settings.write" not in op_perms
    
    def test_viewer_permissions(self):
        """Test viewer permissions."""
        viewer_perms = PERMISSIONS[Role.VIEWER]
        
        # Viewer can only read
        assert "runtime.read" in viewer_perms
        assert "runtime.write" not in viewer_perms


class TestHasPermission:
    """Tests for has_permission function."""
    
    def test_admin_has_all_permissions(self):
        """Test admin user has all permissions."""
        admin_user = {
            "user_id": "admin",
            "email": "admin@localhost",
            "roles": ["admin"],
        }
        
        assert has_permission(admin_user, "runtime.read")
        assert has_permission(admin_user, "runtime.write")
        assert has_permission(admin_user, "settings.write")
    
    def test_operator_has_runtime_write(self):
        """Test operator can write runtime."""
        op_user = {
            "user_id": "bob",
            "email": "bob@example.com",
            "roles": ["operator"],
        }
        
        assert has_permission(op_user, "runtime.read")
        assert has_permission(op_user, "runtime.write")
        assert not has_permission(op_user, "settings.write")
    
    def test_viewer_no_write(self):
        """Test viewer can't write."""
        viewer_user = {
            "user_id": "alice",
            "email": "alice@example.com",
            "roles": ["viewer"],
        }
        
        assert has_permission(viewer_user, "runtime.read")
        assert not has_permission(viewer_user, "runtime.write")
        assert not has_permission(viewer_user, "plugins.write")
    
    def test_multiple_roles(self):
        """Test user with multiple roles."""
        multi_user = {
            "user_id": "charlie",
            "email": "charlie@example.com",
            "roles": ["operator", "viewer"],
        }
        
        # Should have union of permissions
        assert has_permission(multi_user, "runtime.read")
        assert has_permission(multi_user, "runtime.write")
        assert has_permission(multi_user, "background.write")
    
    def test_invalid_role(self):
        """Test user with invalid role."""
        invalid_user = {
            "user_id": "user",
            "email": "user@example.com",
            "roles": ["invalid_role"],
        }
        
        # Invalid role shouldn't grant permissions
        assert not has_permission(invalid_user, "runtime.read")
    
    def test_empty_roles(self):
        """Test user with no roles."""
        no_role_user = {
            "user_id": "user",
            "email": "user@example.com",
            "roles": [],
        }
        
        # No roles means no permissions
        assert not has_permission(no_role_user, "runtime.read")
