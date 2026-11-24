"""WS-3 (DEMO-ALIGNMENT / DEMO-AL:1, CAND-0146 P3) — unified role resolution
and permission-vocabulary map.

Acceptance criteria asserted by name (citable as Runtime Evidence):

- WS3-AC-2: roles resolve session -> RoleManager -> roles.yaml, not
  hardcoded in the authentication path. Deny-by-default: unknown subject,
  unassigned subject, and missing assignment all grant NOTHING — no viewer
  fallback, no inferred authority, no convenience role (authority Ruling 1).
- WS3-AC-6: the canonical vocabulary map exists as DATA covering the three
  historic vocabularies (dot, colon, bare/enum).

Session Authority Principle (authority guidance §12): the role store is
loaded once; resolution never re-reads the file per decision — ``reload``
is explicit, for operator rotation and tests.

Hermetic: the suite writes roles files only under ``tmp_path``; the real
``~/.chorais`` estate is never read or written.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from chorais.web.rbac import (
    DEFAULT_SUBJECT_ROLES,
    FileRoleManager,
    Permission,
    canonical_role_values,
    permissions_for_role_strings,
    resolve_permission,
)


# ---------------------------------------------------------------------------
# WS3-AC-2: deny-by-default role resolution
# ---------------------------------------------------------------------------


class TestDenyByDefault:
    def test_absent_file_builtin_default_preserves_operator_posture(
        self, tmp_path: Path
    ) -> None:
        manager = FileRoleManager(tmp_path / "roles.yaml")
        assert manager.roles_for_subject("admin") == ["admin"]
        assert manager.describe()["source"] == "built-in-default"

    def test_unknown_subject_grants_nothing(self, tmp_path: Path) -> None:
        manager = FileRoleManager(tmp_path / "roles.yaml")
        assert manager.roles_for_subject("ghost") == []

    def test_unassigned_subject_grants_nothing(self, tmp_path: Path) -> None:
        roles_file = tmp_path / "roles.yaml"
        roles_file.write_text(
            "subjects:\n  admin:\n    roles: [admin]\n  auditor:\n    roles: []\n",
            encoding="utf-8",
        )
        manager = FileRoleManager(roles_file)
        assert manager.roles_for_subject("auditor") == []

    def test_file_is_the_authority_when_present(self, tmp_path: Path) -> None:
        roles_file = tmp_path / "roles.yaml"
        roles_file.write_text(
            "subjects:\n  admin:\n    roles: [viewer]\n", encoding="utf-8"
        )
        manager = FileRoleManager(roles_file)
        assert manager.roles_for_subject("admin") == ["viewer"]
        assert manager.describe()["source"] == str(roles_file)

    def test_no_viewer_fallback_for_missing_assignment(self, tmp_path: Path) -> None:
        roles_file = tmp_path / "roles.yaml"
        roles_file.write_text("subjects: {}\n", encoding="utf-8")
        manager = FileRoleManager(roles_file)
        assert manager.roles_for_subject("admin") == []
        granted = permissions_for_role_strings(manager.roles_for_subject("admin"))
        assert granted == frozenset()

    def test_non_canonical_role_name_fails_loudly(self, tmp_path: Path) -> None:
        roles_file = tmp_path / "roles.yaml"
        roles_file.write_text(
            "subjects:\n  admin:\n    roles: [superuser]\n", encoding="utf-8"
        )
        with pytest.raises(ValueError, match="non-canonical role"):
            FileRoleManager(roles_file)

    def test_unknown_schema_key_fails_loudly(self, tmp_path: Path) -> None:
        roles_file = tmp_path / "roles.yaml"
        roles_file.write_text("permissions:\n  admin: [all]\n", encoding="utf-8")
        with pytest.raises(ValueError, match="unknown roles-file key"):
            FileRoleManager(roles_file)

    def test_canonical_role_vocabulary_is_the_three_tier_model(self) -> None:
        assert canonical_role_values() == frozenset({"viewer", "operator", "admin"})
        assert DEFAULT_SUBJECT_ROLES == {"admin": ["admin"]}


# ---------------------------------------------------------------------------
# Session Authority Principle: no per-decision re-reads
# ---------------------------------------------------------------------------


class TestSessionAuthorityPrinciple:
    def test_resolution_does_not_re_read_per_decision(self, tmp_path: Path) -> None:
        roles_file = tmp_path / "roles.yaml"
        roles_file.write_text(
            "subjects:\n  admin:\n    roles: [admin]\n", encoding="utf-8"
        )
        manager = FileRoleManager(roles_file)
        first = manager.roles_for_subject("admin")
        # Operator mutates the file after resolution: the resolved store does
        # NOT change (authority was resolved, the session carries it).
        roles_file.write_text(
            "subjects:\n  admin:\n    roles: [viewer]\n", encoding="utf-8"
        )
        assert manager.roles_for_subject("admin") == first == ["admin"]
        # Explicit reload is the only path to new authority.
        manager.reload()
        assert manager.roles_for_subject("admin") == ["viewer"]


# ---------------------------------------------------------------------------
# Role strings -> canonical permissions
# ---------------------------------------------------------------------------


class TestPermissionsForRoleStrings:
    def test_admin_grants_the_full_model(self) -> None:
        granted = permissions_for_role_strings(["admin"])
        assert Permission.ADMIN_ACTION in granted
        assert Permission.EXECUTE in granted
        assert Permission.READ in granted

    def test_viewer_grants_read_and_monitor_only(self) -> None:
        assert permissions_for_role_strings(["viewer"]) == frozenset(
            {Permission.READ, Permission.MONITOR}
        )

    def test_unknown_role_names_grant_nothing(self) -> None:
        assert permissions_for_role_strings(["superuser", "root"]) == frozenset()

    def test_empty_roles_grant_nothing(self) -> None:
        assert permissions_for_role_strings([]) == frozenset()

    def test_mixed_known_and_unknown_keeps_known_only(self) -> None:
        granted = permissions_for_role_strings(["operator", "bogus"])
        assert granted == frozenset(
            {Permission.READ, Permission.WRITE, Permission.EXECUTE, Permission.MONITOR}
        )


# ---------------------------------------------------------------------------
# WS3-AC-6: the vocabulary map is data covering all three vocabularies
# ---------------------------------------------------------------------------


class TestVocabularyMap:
    def test_dot_vocabulary_resolves(self) -> None:
        assert resolve_permission("runtime.read") is Permission.READ
        assert resolve_permission("settings.write") is Permission.CONFIGURE
        assert resolve_permission("background.write") is Permission.EXECUTE

    def test_colon_vocabulary_resolves(self) -> None:
        assert resolve_permission("provider:certificate:create") is Permission.WRITE
        assert resolve_permission("provider:certificate:revoke") is Permission.ADMIN_ACTION
        assert resolve_permission("chaos:partition:write") is Permission.WRITE
        assert resolve_permission("mesh:telemetry:read") is Permission.READ

    def test_bare_and_canonical_names_resolve(self) -> None:
        assert resolve_permission("read") is Permission.READ
        assert resolve_permission("admin") is Permission.ADMIN_ACTION
        # Uppercase enum-name passthrough (the transitional call-site form)
        assert resolve_permission("MONITOR") is Permission.MONITOR
        assert resolve_permission("ADMIN_ACTION") is Permission.ADMIN_ACTION

    def test_live_channel_requirements_resolve_through_the_map(self) -> None:
        # The live manager's channel requirements (dot vocabulary) must all
        # resolve — an unresolvable requirement would be a silent deny.
        for alias in ("runtime.read", "background.read", "plugins.read", "governance.read", "routing.read"):
            assert resolve_permission(alias) is not None, alias

    def test_unknown_alias_resolves_to_none(self) -> None:
        assert resolve_permission("totally:unknown:permission") is None
        assert resolve_permission("") is None

    def test_map_is_describable_as_data(self) -> None:
        from chorais.web.rbac import describe_vocabulary

        data = describe_vocabulary()
        assert data["alias_count"] > 20
        assert set(data["foreign_vocabularies"]) == {
            "dot (resource.action)",
            "colon (ns:resource:action)",
            "bare/enum",
        }
        # Every canonical permission is reachable through at least the enum
        # passthrough; the map itself records the foreign aliases.
        assert "execute" in data["aliases_by_permission"]
