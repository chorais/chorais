"""WS-3 (DEMO-ALIGNMENT / DEMO-AL:1, CAND-0146 P3): operator authorisation.

ONE authorisation authority on the operator origin: every enforcement
decision flows through ``chorais.web.rbac`` (the unified enforcer layer).

SESSION AUTHORITY PRINCIPLE (authority guidance §12): roles may originate
from configuration (``roles.yaml`` via the RoleManager at login); authority
originates from the session. This module never reads the role store — it
builds the RBAC view from the session's already-resolved roles.

Permission classification (authority Ruling 2):

    READ         runtime summary, policy inspection, status views
    EXECUTE      runtime execution, operator actions, job invocation
    CONFIGURE    cluster join/leave, reconfiguration, provider wiring
    ADMIN_ACTION shutdown, credential reset, role assignment, security mutation

Specifically (authority determination):
    Cluster Proxy      -> EXECUTE   (performs work through the cluster)
    Cluster Join/Leave -> CONFIGURE (topology changes)
    Shutdown           -> ADMIN_ACTION (changes system availability)
"""

from __future__ import annotations

from typing import Callable

from fastapi import HTTPException, Request

from chorais.web.rbac import Permission, permissions_for_role_strings


def require_permission(permission: Permission) -> Callable[[Request], None]:
    """FastAPI dependency enforcing one canonical permission against the
    authenticated session's resolved roles.

    Deny-by-default (authority Ruling 1): unknown/unassigned subjects carry
    no roles, grant nothing, and are denied — no viewer fallback, no
    inferred authority. Denials are 403 and return the NAMED required
    permission plus the granted set (WS3-AC-7: negative authorisation
    evidence). A request that somehow reaches a protected route without a
    session is 401 (authentication property, WS-1) — a different property
    from 403 (authorisation, WS-3)."""

    async def _dependency(request: Request) -> None:
        session = getattr(request.state, "session", None)
        if session is None:
            # Structurally unreachable behind the auth middleware for
            # protected paths; kept as a truthful guard, not a shortcut.
            raise HTTPException(status_code=401, detail="Authentication required")
        granted = permissions_for_role_strings(session.roles)
        if permission not in granted:
            raise HTTPException(
                status_code=403,
                detail={
                    "reason": "Permission denied",
                    "required_permission": permission.value,
                    "granted_permissions": sorted(p.value for p in granted),
                    "effective_roles": sorted(set(session.roles)),
                },
            )

    # Inspectable for evidence: the route's declared requirement can be
    # verified against the published map by the test suite.
    _dependency.required_permission = permission  # type: ignore[attr-defined]
    return _dependency


# The published route -> permission classification for the operator origin.
# Enforcement uses the SAME constants (see create_sutarti_api wiring), so
# this map is the single source of the origin's authorisation posture and is
# served as data at GET /api/security/policy (WS3-AC-5). /api/health and
# /api/ready are deliberately absent: they are exempt unauthenticated
# reachability probes, not operator capability. /ws/live is listed with a
# WS marker: its subscription check is enforced in the live manager through
# the unified layer, not by an HTTP dependency.
ROUTE_PERMISSIONS: dict[tuple[str, str], Permission] = {
    # READ — status views, policy inspection, reads
    ("GET", "/api/security/policy"): Permission.READ,
    ("GET", "/api/runtime/summary"): Permission.READ,
    ("GET", "/api/runtime/artifacts"): Permission.READ,
    ("GET", "/api/runtime/artifacts/{name}"): Permission.READ,
    # P6 D-2: registry-derived plugin catalogue (Registry State only — the
    # origin has no plugin-runtime state; detail renders Unknown client-side)
    ("GET", "/api/runtime/plugins"): Permission.READ,
    ("GET", "/api/live/{channel}"): Permission.READ,
    ("GET", "/api/personas"): Permission.READ,
    ("GET", "/api/clusters"): Permission.READ,
    # WS-9 A-1 (DEMO): allow-listed demonstration Chord fixture discovery
    # for the Presence /demo picker. Read-only, server-side allow-list,
    # no client-supplied paths, no file upload, execution admission
    # unchanged. Classified here so the published policy map stays the
    # single authorisation source (WS3-AC-1).
    ("GET", "/api/demo/chord-fixtures"): Permission.READ,
    ("GET", "/api/registry/inspect"): Permission.READ,
    ("GET", "/api/registry/local"): Permission.READ,
    ("GET", "/api/registry/distributed"): Permission.READ,
    ("GET", "/api/observe"): Permission.READ,
    ("GET", "/api/presence"): Permission.READ,
    ("GET", "/api/presence/cluster"): Permission.READ,
    # HITL-2 presence REST surface (read-only node/health/observability views)
    ("GET", "/api/presence/nodes"): Permission.READ,
    ("GET", "/api/presence/nodes/{node_id}"): Permission.READ,
    ("GET", "/api/presence/health"): Permission.READ,
    ("GET", "/api/presence/observability"): Permission.READ,
    ("GET", "/api/cluster/list"): Permission.READ,
    ("GET", "/api/diagnostics"): Permission.READ,
    # DPI-WP-1 (DEMO-ALIGNMENT): read-only governance/provenance surface.
    # Visibility over evidence that already exists; GET-only, no mutation
    # pathway, no authority action issuable through it (T-5, DPI-AC-8).
    ("GET", "/api/governance/index"): Permission.READ,
    ("GET", "/api/governance/records"): Permission.READ,
    ("GET", "/api/governance/records/{record_id:path}"): Permission.READ,
    ("GET", "/api/governance/evidence-map"): Permission.READ,
    ("GET", "/api/provenance/traces"): Permission.READ,
    ("GET", "/api/provenance/traces/{trace_id}"): Permission.READ,
    # AL4-WP-1 (DEMO-AL:4): truthful telemetry aggregation from runtime
    # state only. GET-only, no mutation pathway; unobservable values render
    # as unknown and engine telemetry is reported not-wired, never invented
    # (AL4-T1..T5, DA-P1).
    ("GET", "/api/telemetry/summary"): Permission.READ,
    # AL4-WP-4 (DEMO-AL:4): runtime-derived truthful topology surface. The
    # SutartiRuntime is the sole topology authority (R-3); GET-only, no
    # mutation pathway, no archived skin or authorisation model revived
    # (MP-1..MP-6, AL4-FABRIC-AC-1..9, DA-P1).
    ("GET", "/api/mesh/topology"): Permission.READ,
    # AL4-WP-5 (DEMO-AL:4): evidence-based performance surface. Figures are
    # observed values or labelled derivations over runtime evidence; no
    # simulated, mocked, or fabricated latency/throughput values (R-5,
    # AL4-PERF-AC-1..8, DA-P1). GET-only.
    ("GET", "/api/performance/summary"): Permission.READ,
    # EXECUTE — runtime execution, operator actions
    ("POST", "/api/execute"): Permission.EXECUTE,
    ("POST", "/api/cluster/proxy"): Permission.EXECUTE,
    # CONFIGURE — topology and registry-tier mutation
    ("POST", "/api/cluster/join"): Permission.CONFIGURE,
    ("POST", "/api/cluster/leave"): Permission.CONFIGURE,
    ("POST", "/api/registry/export"): Permission.CONFIGURE,
    ("POST", "/api/registry/merge"): Permission.CONFIGURE,
    # ADMIN_ACTION — system availability / security mutation
    ("POST", "/api/shutdown"): Permission.ADMIN_ACTION,
    # AL3-WP-2 (DEMO-AL:3, A-1): identity-plane classification. /auth/me is
    # the operator identity inspection surface; it is session-gated by the
    # middleware and now declares its permission from the SAME published map
    # (WS3-AC-1: no unclassified operator route on the identity plane).
    # /auth/login (credential exchange) and /auth/logout (session teardown)
    # remain authentication mechanics, not operator capability, and are
    # deliberately unclassified.
    ("GET", "/auth/me"): Permission.READ,
    # WebSocket (subscription authorisation in the unified live manager)
    ("WS", "/ws/live"): Permission.READ,
}
