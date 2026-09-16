"""RBAC unification tests (CEIT-2.8.4.8 Step 3).

Tests unified RBAC enforcement across backend, Presence, and distributed subsystems.
"""

import pytest
from chorais.web.rbac.models import (
    Role,
    Permission,
    RBACContext,
    create_rbac_context,
    DEFAULT_ROLE_PERMISSIONS,
)
from chorais.web.rbac.enforcer import (
    RBACEnforcer,
    get_rbac_enforcer,
    reset_rbac_enforcer,
    enforce_role,
    enforce_permission,
    has_any_role,
    has_all_roles,
)


class TestRoleHierarchy:
    """Test 3-tier role hierarchy."""

    def test_role_enum_values(self):
        """Test role enum has correct values."""
        assert Role.VIEWER.value == "viewer"
        assert Role.OPERATOR.value == "operator"
        assert Role.ADMIN.value == "admin"

    def test_role_hierarchy_levels(self):
        """Test role hierarchy levels."""
        assert Role.hierarchy_level(Role.VIEWER) == 0
        assert Role.hierarchy_level(Role.OPERATOR) == 1
        assert Role.hierarchy_level(Role.ADMIN) == 2

    def test_role_from_string(self):
        """Test converting string to Role."""
        assert Role.from_string("viewer") == Role.VIEWER
        assert Role.from_string("operator") == Role.OPERATOR
        assert Role.from_string("admin") == Role.ADMIN
        assert Role.from_string("invalid") is None


class TestPermissionModel:
    """Test permission model."""

    def test_permission_enum_values(self):
        """Test permission enum has correct values."""
        assert Permission.READ.value == "read"
        assert Permission.WRITE.value == "write"
        assert Permission.ADMIN_ACTION.value == "admin_action"

    def test_permission_from_string(self):
        """Test converting string to Permission."""
        assert Permission.from_string("read") == Permission.READ
        assert Permission.from_string("write") == Permission.WRITE
        assert Permission.from_string("admin_action") == Permission.ADMIN_ACTION
        assert Permission.from_string("invalid") is None


class TestRolePermissionMapping:
    """Test default role-to-permission mapping."""

    def test_viewer_permissions(self):
        """Test viewer has read + monitor permissions."""
        viewer_perms = DEFAULT_ROLE_PERMISSIONS[Role.VIEWER]
        assert Permission.READ in viewer_perms
        assert Permission.MONITOR in viewer_perms
        assert Permission.WRITE not in viewer_perms
        assert Permission.ADMIN_ACTION not in viewer_perms

    def test_operator_permissions(self):
        """Test operator has read + write + execute + monitor."""
        operator_perms = DEFAULT_ROLE_PERMISSIONS[Role.OPERATOR]
        assert Permission.READ in operator_perms
        assert Permission.WRITE in operator_perms
        assert Permission.EXECUTE in operator_perms
        assert Permission.MONITOR in operator_perms
        assert Permission.ADMIN_ACTION not in operator_perms

    def test_admin_permissions(self):
        """Test admin has all permissions."""
        admin_perms = DEFAULT_ROLE_PERMISSIONS[Role.ADMIN]
        assert Permission.READ in admin_perms
        assert Permission.WRITE in admin_perms
        assert Permission.DELETE in admin_perms
        assert Permission.ADMIN_ACTION in admin_perms
        assert Permission.MANAGE_USERS in admin_perms
        assert Permission.MANAGE_POLICIES in admin_perms


class TestRBACContextCreation:
    """Test RBAC context creation."""

    def test_create_viewer_context(self):
        """Create context for viewer role."""
        context = create_rbac_context(
            user_id="user_viewer",
            session_id="session_1",
            roles=[Role.VIEWER],
        )

        assert context.user_id == "user_viewer"
        assert context.session_id == "session_1"
        assert context.effective_role == Role.VIEWER
        assert Permission.READ in context.permissions
        assert Permission.WRITE not in context.permissions

    def test_create_operator_context(self):
        """Create context for operator role."""
        context = create_rbac_context(
            user_id="user_op",
            session_id="session_2",
            roles=[Role.OPERATOR],
        )

        assert context.effective_role == Role.OPERATOR
        assert Permission.READ in context.permissions
        assert Permission.WRITE in context.permissions
        assert Permission.ADMIN_ACTION not in context.permissions

    def test_create_admin_context(self):
        """Create context for admin role."""
        context = create_rbac_context(
            user_id="user_admin",
            session_id="session_3",
            roles=[Role.ADMIN],
        )

        assert context.effective_role == Role.ADMIN
        assert Permission.ADMIN_ACTION in context.permissions
        assert Permission.MANAGE_USERS in context.permissions

    def test_create_multiple_roles_context(self):
        """Create context with multiple roles."""
        context = create_rbac_context(
            user_id="user_multi",
            session_id="session_4",
            roles=[Role.VIEWER, Role.OPERATOR],
        )

        # Effective role should be highest in hierarchy
        assert context.effective_role == Role.OPERATOR
        # Permissions should be union of both roles
        assert Permission.READ in context.permissions
        assert Permission.WRITE in context.permissions

    def test_context_immutability(self):
        """Test context is frozen/immutable."""
        context = create_rbac_context(
            user_id="user_immutable",
            session_id="session_5",
            roles=[Role.VIEWER],
        )

        # Attempting to modify should raise error
        with pytest.raises(Exception):  # FrozenInstanceError
            context.user_id = "modified"


class TestRBACContextMethods:
    """Test RBACContext checking methods."""

    def test_has_role(self):
        """Test has_role() method."""
        context = create_rbac_context(
            user_id="user_1",
            session_id="session_1",
            roles=[Role.OPERATOR],
        )

        assert context.has_role(Role.OPERATOR) is True
        assert context.has_role(Role.VIEWER) is False
        assert context.has_role(Role.ADMIN) is False

    def test_has_permission(self):
        """Test has_permission() method."""
        context = create_rbac_context(
            user_id="user_2",
            session_id="session_2",
            roles=[Role.OPERATOR],
        )

        assert context.has_permission(Permission.READ) is True
        assert context.has_permission(Permission.WRITE) is True
        assert context.has_permission(Permission.ADMIN_ACTION) is False

    def test_has_any_role(self):
        """Test has_any_role() method."""
        context = create_rbac_context(
            user_id="user_3",
            session_id="session_3",
            roles=[Role.OPERATOR],
        )

        assert context.has_any_role([Role.OPERATOR, Role.ADMIN]) is True
        assert context.has_any_role([Role.VIEWER, Role.ADMIN]) is False

    def test_has_all_roles(self):
        """Test has_all_roles() method."""
        context = create_rbac_context(
            user_id="user_4",
            session_id="session_4",
            roles=[Role.VIEWER, Role.OPERATOR],
        )

        assert context.has_all_roles([Role.VIEWER, Role.OPERATOR]) is True
        assert context.has_all_roles([Role.VIEWER]) is True
        assert context.has_all_roles([Role.VIEWER, Role.ADMIN]) is False

    def test_min_role_for_permission(self):
        """Test min_role_for_permission() method."""
        context = create_rbac_context(
            user_id="user_5",
            session_id="session_5",
            roles=[Role.ADMIN],
        )

        assert context.min_role_for_permission(Permission.READ) == Role.VIEWER
        assert context.min_role_for_permission(Permission.WRITE) == Role.OPERATOR
        assert context.min_role_for_permission(Permission.ADMIN_ACTION) == Role.ADMIN


class TestRBACContextSerialization:
    """Test RBAC context serialization."""

    def test_context_to_dict(self):
        """Test converting context to dict."""
        context = create_rbac_context(
            user_id="user_serial",
            session_id="session_serial",
            roles=[Role.OPERATOR],
        )

        context_dict = context.to_dict()

        assert context_dict["user_id"] == "user_serial"
        assert context_dict["session_id"] == "session_serial"
        assert "operator" in context_dict["roles"]
        assert context_dict["effective_role"] == "operator"

    def test_context_dict_has_all_fields(self):
        """Test dict has all required fields."""
        context = create_rbac_context(
            user_id="user_fields",
            session_id="session_fields",
            roles=[Role.VIEWER],
            role_source="ldap",
            expires_at="2026-12-31T23:59:59Z",
            restrictions={"department": "engineering"},
        )

        context_dict = context.to_dict()

        assert "user_id" in context_dict
        assert "session_id" in context_dict
        assert "roles" in context_dict
        assert "permissions" in context_dict
        assert "effective_role" in context_dict
        assert "role_source" in context_dict
        assert "assigned_at" in context_dict
        assert "expires_at" in context_dict
        assert "restrictions" in context_dict


class TestRBACEnforcer:
    """Test RBAC enforcer functionality."""

    def teardown_method(self):
        """Reset enforcer after each test."""
        reset_rbac_enforcer()

    def test_enforcer_singleton(self):
        """Test enforcer is singleton."""
        enforcer1 = get_rbac_enforcer()
        enforcer2 = get_rbac_enforcer()
        assert enforcer1 is enforcer2

    def test_set_and_get_context(self):
        """Test setting and getting RBAC context."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_enforce",
            session_id="session_enforce",
            roles=[Role.OPERATOR],
        )

        enforcer.set_context(context)
        assert enforcer.get_context() == context

    def test_clear_context(self):
        """Test clearing context."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_clear",
            session_id="session_clear",
            roles=[Role.VIEWER],
        )

        enforcer.set_context(context)
        assert enforcer.get_context() is not None

        enforcer.clear_context()
        assert enforcer.get_context() is None

    def test_enforce_role_success(self):
        """Test successful role enforcement."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_role_ok",
            session_id="session_role_ok",
            roles=[Role.ADMIN],
        )
        enforcer.set_context(context)

        # Should succeed
        result = enforcer.enforce_role(Role.ADMIN, raise_on_failure=False)
        assert result is True

    def test_enforce_role_failure(self):
        """Test failed role enforcement."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_role_fail",
            session_id="session_role_fail",
            roles=[Role.VIEWER],
        )
        enforcer.set_context(context)

        # Should fail silently
        result = enforcer.enforce_role(Role.ADMIN, raise_on_failure=False)
        assert result is False

        # Should raise
        with pytest.raises(PermissionError):
            enforcer.enforce_role(Role.ADMIN, raise_on_failure=True)

    def test_enforce_permission_success(self):
        """Test successful permission enforcement."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_perm_ok",
            session_id="session_perm_ok",
            roles=[Role.OPERATOR],
        )
        enforcer.set_context(context)

        # Should succeed
        result = enforcer.enforce_permission(Permission.WRITE, raise_on_failure=False)
        assert result is True

    def test_enforce_permission_failure(self):
        """Test failed permission enforcement."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_perm_fail",
            session_id="session_perm_fail",
            roles=[Role.VIEWER],
        )
        enforcer.set_context(context)

        # Should fail silently
        result = enforcer.enforce_permission(Permission.WRITE, raise_on_failure=False)
        assert result is False

        # Should raise
        with pytest.raises(PermissionError):
            enforcer.enforce_permission(Permission.WRITE, raise_on_failure=True)

    def test_enforce_any_role(self):
        """Test enforce_any_role method."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_any",
            session_id="session_any",
            roles=[Role.OPERATOR],
        )
        enforcer.set_context(context)

        # Should succeed if any role matches
        result = enforcer.enforce_any_role([Role.ADMIN, Role.OPERATOR], raise_on_failure=False)
        assert result is True

        # Should fail if none match
        result = enforcer.enforce_any_role([Role.ADMIN], raise_on_failure=False)
        assert result is False

    def test_enforce_all_roles(self):
        """Test enforce_all_roles method."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_all",
            session_id="session_all",
            roles=[Role.VIEWER, Role.OPERATOR],
        )
        enforcer.set_context(context)

        # Should succeed if all roles present
        result = enforcer.enforce_all_roles([Role.VIEWER, Role.OPERATOR], raise_on_failure=False)
        assert result is True

        # Should fail if not all present
        result = enforcer.enforce_all_roles([Role.VIEWER, Role.ADMIN], raise_on_failure=False)
        assert result is False


class TestGlobalHelpers:
    """Test global helper functions."""

    def teardown_method(self):
        """Reset enforcer after each test."""
        reset_rbac_enforcer()

    def test_enforce_role_helper(self):
        """Test global enforce_role helper."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_helper_role",
            session_id="session_helper_role",
            roles=[Role.ADMIN],
        )
        enforcer.set_context(context)

        # Should succeed
        result = enforce_role(Role.ADMIN, raise_on_failure=False)
        assert result is True

    def test_enforce_permission_helper(self):
        """Test global enforce_permission helper."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_helper_perm",
            session_id="session_helper_perm",
            roles=[Role.OPERATOR],
        )
        enforcer.set_context(context)

        # Should succeed
        result = enforce_permission(Permission.WRITE, raise_on_failure=False)
        assert result is True

    def test_has_any_role_helper(self):
        """Test global has_any_role helper."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_helper_any",
            session_id="session_helper_any",
            roles=[Role.OPERATOR],
        )
        enforcer.set_context(context)

        # Should succeed
        result = has_any_role([Role.OPERATOR, Role.ADMIN])
        assert result is True

    def test_has_all_roles_helper(self):
        """Test global has_all_roles helper."""
        enforcer = get_rbac_enforcer()
        context = create_rbac_context(
            user_id="user_helper_all",
            session_id="session_helper_all",
            roles=[Role.VIEWER, Role.OPERATOR],
        )
        enforcer.set_context(context)

        # Should succeed
        result = has_all_roles([Role.VIEWER, Role.OPERATOR])
        assert result is True


class TestRBACEnvelopeIntegration:
    """Test RBAC integration with security envelope."""

    def teardown_method(self):
        """Reset enforcer after each test."""
        reset_rbac_enforcer()

    def test_enforce_permission_via_envelope_roles(self):
        """Test enforcing permissions directly from envelope roles."""
        enforcer = get_rbac_enforcer()

        # Simulate envelope with operator roles
        envelope_roles = ["operator"]

        # Should succeed for operator permission
        result = enforcer.enforce_permission_via_envelope(
            Permission.WRITE,
            envelope_roles,
            raise_on_failure=False,
        )
        assert result is True

        # Should fail for admin-only permission
        result = enforcer.enforce_permission_via_envelope(
            Permission.ADMIN_ACTION,
            envelope_roles,
            raise_on_failure=False,
        )
        assert result is False

    def test_enforce_permission_via_multiple_envelope_roles(self):
        """Test enforcement with multiple envelope roles."""
        enforcer = get_rbac_enforcer()

        # Simulate envelope with multiple roles
        envelope_roles = ["viewer", "operator"]

        # Should succeed (union of permissions)
        result = enforcer.enforce_permission_via_envelope(
            Permission.WRITE,
            envelope_roles,
            raise_on_failure=False,
        )
        assert result is True
