"""Role resolution for the unified authorisation layer (CAND-0146 P3 / WS-3).

Provides:
- RoleManager: the role-resolution interface (protocol)
- FileRoleManager: first backend — YAML file store, deny-by-default
- permissions_for_role_strings: roles -> canonical permissions (target model)

SESSION AUTHORITY PRINCIPLE (DEMO-AL:1 authority guidance §12):
    Roles may originate from configuration.
    Authority originates from the session.

``roles.yaml`` assigns *potential* authority; the authenticated session is
the runtime authority object. Role resolution happens ONCE, at login
(``OperatorAuthService.authenticate``). Nothing re-reads the role store per
authorisation decision — enforcement builds its RBAC view from the
session's already-resolved roles (``role_source="session"``).

DENY BY DEFAULT (authority Ruling 1):
    Unknown subject    -> no roles -> deny
    Unassigned subject -> no roles -> deny
    Missing assignment -> no roles -> deny

No viewer fallback. No inferred authority. No convenience role.

File schema (strict — unknown keys, unknown subjects structure, or
non-canonical role names fail loudly at load; a misconfigured authority
store must never silently degrade, matching the security-policy loader):

    subjects:
      admin:
        roles: [admin]

Canonical role vocabulary is the 3-tier unified hierarchy in
``chorais.web.rbac.models`` (viewer | operator | admin). When the file is
absent the built-in default posture applies (``DEFAULT_SUBJECT_ROLES``);
the file is never created as a side effect — its existence is operator
intent. When present, the file IS the authority (no silent merging with
defaults).
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Iterable, Mapping, Protocol

import yaml

from chorais.web.rbac.models import (
    DEFAULT_ROLE_PERMISSIONS,
    Permission,
    Role,
)

logger = logging.getLogger("chorais.web.rbac.roles")

# Built-in default posture when no roles file exists: the single operator
# credential path is the admin password file, so the default assignment
# preserves today's behaviour exactly. Documented default configuration,
# same pattern as the security-policy loader (defaults <- file).
DEFAULT_SUBJECT_ROLES: dict[str, list[str]] = {"admin": ["admin"]}


def canonical_role_values() -> frozenset[str]:
    """The canonical role vocabulary (single source of role names)."""
    return frozenset(role.value for role in Role)


def permissions_for_role_strings(role_strings: Iterable[str]) -> frozenset[Permission]:
    """Resolve role-name strings to the canonical permission set.

    Unknown role names are dropped with a warning (they grant nothing —
    deny-by-default), never invented into a convenience role. Empty input
    grants nothing."""
    granted: set[Permission] = set()
    known: set[str] = set()
    for raw in role_strings:
        role = Role.from_string(raw)
        if role is None:
            logger.warning("Unknown role name ignored (grants nothing): %r", raw)
            continue
        known.add(role.value)
        granted |= DEFAULT_ROLE_PERMISSIONS.get(role, set())
    if known:
        logger.debug("Role resolution: %s -> %s", sorted(known), sorted(p.value for p in granted))
    return frozenset(granted)


class RoleManager(Protocol):
    """Role-resolution interface (D9: role management behind one interface).

    Backends answer one question: which canonical roles does this subject
    hold? Implementations MUST be resolved-then-cached (no per-decision
    I/O) — the Session Authority Principle."""

    def roles_for_subject(self, subject: str) -> list[str]: ...


class FileRoleManager:
    """YAML file-backed role store — the first RoleManager backend.

    Resolution contract: loaded ONCE at construction (fail-loud on an
    invalid file), answered from memory thereafter; :meth:`reload` exists
    for operator rotation and tests, never for per-decision reads."""

    def __init__(self, path: Path, defaults: Mapping[str, list[str]] | None = None):
        self.path = path
        self._defaults: dict[str, list[str]] = {
            k: list(v) for k, v in (defaults if defaults is not None else DEFAULT_SUBJECT_ROLES).items()
        }
        self._subject_roles: dict[str, list[str]] = {}
        self._source: str = ""
        self.reload()

    # -- loading -------------------------------------------------------

    def reload(self) -> None:
        """Re-read the role store. Strict validation; an invalid file raises
        rather than degrading (truthfulness-first)."""
        if not self.path.exists():
            self._subject_roles = {k: list(v) for k, v in self._defaults.items()}
            self._source = "built-in-default"
            logger.debug("Role store absent (%s) — built-in default posture", self.path)
            return
        raw = yaml.safe_load(self.path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError(f"{self.path}: roles file must be a mapping")
        unknown_keys = set(raw) - {"subjects"}
        if unknown_keys:
            raise ValueError(
                f"{self.path}: unknown roles-file keys {sorted(unknown_keys)} (known: ['subjects'])"
            )
        subjects_raw = raw.get("subjects", {})
        if not isinstance(subjects_raw, dict):
            raise ValueError(f"{self.path}: 'subjects' must be a mapping")
        canonical = canonical_role_values()
        subjects: dict[str, list[str]] = {}
        for subject, assignment in subjects_raw.items():
            if not isinstance(assignment, dict) or set(assignment) - {"roles"}:
                raise ValueError(
                    f"{self.path}: subject {subject!r} must be a mapping with only key 'roles'"
                )
            roles = assignment.get("roles", [])
            if not isinstance(roles, list) or not all(isinstance(r, str) for r in roles):
                raise ValueError(f"{self.path}: subject {subject!r} roles must be a list of strings")
            bad = [r for r in roles if r not in canonical]
            if bad:
                raise ValueError(
                    f"{self.path}: subject {subject!r} has non-canonical role(s) {bad} "
                    f"(canonical: {sorted(canonical)})"
                )
            subjects[str(subject)] = list(dict.fromkeys(roles))  # dedupe, preserve order
        self._subject_roles = subjects
        self._source = str(self.path)
        logger.info("Role store loaded from %s (%d subject(s))", self.path, len(subjects))

    # -- resolution (Session Authority Principle: no I/O here) ----------

    def roles_for_subject(self, subject: str) -> list[str]:
        """Canonical roles for a subject; empty list for unknown/unassigned
        subjects (deny-by-default — no viewer fallback, no inferred
        authority)."""
        return list(self._subject_roles.get(subject, []))

    # -- evidence surface ----------------------------------------------

    def describe(self) -> dict[str, object]:
        """Role-store posture as plain data (Configuration Evidence)."""
        return {
            "source": self._source,
            "file_present": self.path.exists(),
            "path": str(self.path),
            "subjects": sorted(self._subject_roles),
            "assignments": {k: list(v) for k, v in sorted(self._subject_roles.items())},
            "canonical_roles": sorted(canonical_role_values()),
            "deny_by_default": True,
        }
