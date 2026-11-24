"""Canonical permission-vocabulary map (CAND-0146 P3 / WS-3, D9).

The estate historically carried THREE permission vocabularies:

1. Dot vocabulary (chorais web resource-action): ``runtime.read``,
   ``plugins.write``, ``governance.read``, ...
2. Colon vocabulary (providers / chaos / mesh endpoints):
   ``provider:certificate:create``, ``chaos:partition:write``, ...
3. The canonical :class:`~chorais.web.rbac.models.Permission` enum
   (``read``, ``execute``, ``admin_action``, ...) — plus bare/uppercase
   aliases that the transitional surfaces passed by convention.

This module is the ONE reconciliation point: every foreign vocabulary name
maps to exactly one canonical :class:`Permission`. Mapping choices follow
the WS-3 authority Ruling 2 classification (READ / EXECUTE / CONFIGURE /
ADMIN_ACTION) and are recorded here as data, not convention — the map is
the published, citable artefact (WS3-AC-6).

Enforcement never consumes the foreign names directly: call sites resolve
through :func:`resolve_permission` and enforce the canonical permission.
"""

from __future__ import annotations

from chorais.web.rbac.models import Permission

P = Permission

# Each entry: foreign-vocabulary name -> canonical Permission. Comments
# record the classification rationale where it is not self-evident.
PERMISSION_ALIASES: dict[str, Permission] = {
    # --- dot vocabulary (chorais web resource-action) ---
    "runtime.read": P.READ,
    "runtime.write": P.WRITE,
    "plugins.read": P.READ,
    "plugins.write": P.WRITE,
    "background.read": P.READ,
    "background.write": P.EXECUTE,  # background job submission is work invocation
    "settings.read": P.READ,
    "settings.write": P.CONFIGURE,  # settings mutation is configuration
    "governance.read": P.READ,
    "routing.read": P.READ,
    # --- colon vocabulary (providers / chaos / mesh) ---
    "provider:certificate:create": P.WRITE,
    "provider:certificate:read": P.READ,
    "provider:certificate:revoke": P.ADMIN_ACTION,  # revoking trust is a security mutation
    "provider:certification:approve": P.ADMIN_ACTION,  # ratification-class authority
    "provider:external:register": P.CONFIGURE,  # provider wiring
    "provider:external:sync": P.EXECUTE,  # performs work through the provider
    "provider:external:read": P.READ,
    "provider:governance:write": P.WRITE,
    "provider:governance:approve": P.ADMIN_ACTION,  # ratification-class authority
    "provider:governance:assess": P.EXECUTE,
    "provider:governance:read": P.READ,
    "provider:compliance:report": P.WRITE,
    "provider:audit:conduct": P.ADMIN_ACTION,  # audit authority
    "provider:audit:read": P.READ,
    "provider:provenance:write": P.WRITE,
    "provider:provenance:read": P.READ,
    "chaos:denial:write": P.WRITE,
    "chaos:denial:read": P.READ,
    "chaos:partition:write": P.WRITE,
    "chaos:partition:read": P.READ,
    "mesh:telemetry:read": P.READ,
    # --- bare aliases seen at transitional call sites ---
    "read": P.READ,
    "write": P.WRITE,
    "delete": P.DELETE,
    "execute": P.EXECUTE,
    "configure": P.CONFIGURE,
    "monitor": P.MONITOR,
    "admin": P.ADMIN_ACTION,
}

# Canonical enum values (and their uppercase names, which the broken
# transitional call sites passed by convention) resolve via the enum itself;
# resolve_permission falls through to Permission.from_string, accepting both
# "read" and "READ" spellings of canonical names.


def resolve_permission(alias: str) -> Permission | None:
    """Resolve a permission name from ANY known vocabulary to the canonical
    :class:`Permission`, or ``None`` when the name is unknown (callers must
    treat ``None`` as deny — an unresolvable authority claim grants
    nothing)."""
    if not isinstance(alias, str):
        return None
    mapped = PERMISSION_ALIASES.get(alias)
    if mapped is not None:
        return mapped
    # Permission.from_string matches enum VALUES (lowercase); transitional
    # call sites passed enum NAMES ("MONITOR", "READ"), so accept the
    # uppercase spelling as a final fallthrough. Unknown stays None = deny.
    return Permission.from_string(alias) or Permission.from_string(alias.lower())


def describe_vocabulary() -> dict[str, object]:
    """The vocabulary map as plain data (WS3-AC-6 evidence surface)."""
    by_permission: dict[str, list[str]] = {}
    for alias, permission in PERMISSION_ALIASES.items():
        by_permission.setdefault(permission.value, []).append(alias)
    return {
        "canonical_permissions": sorted(p.value for p in Permission),
        "alias_count": len(PERMISSION_ALIASES),
        "aliases_by_permission": {k: sorted(v) for k, v in sorted(by_permission.items())},
        "foreign_vocabularies": ["dot (resource.action)", "colon (ns:resource:action)", "bare/enum"],
    }
