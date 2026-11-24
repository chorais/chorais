# WS-3 Evidence — Unified Authorisation Layer (CAND-0146 P3)

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Stream:** WS-3 — Unified Authorisation Layer (P3)
**Date:** 2026-11-24
**Authority:** AD-DA-01 (pre-promotion execution authorised), AD-DA-02 (baseline frozen; admission rule), AD-DA-03 (canonical DEMO-AL identifiers), authority guidance recorded in `session-log.md` §12 (Rulings 1–3, WS3-AC-7, Session Authority Principle, Test Subject Guidance)
**Governing principles:** AP-1 Truthfulness · DA-P1 Demonstrations Must Be True · D4 Truthful Mounting · D9 Unified Authorisation

---

## 1. Core Property

```text
WS-1 proved   Unauthenticated  -> Denied
WS-3 proves   Authenticated     -> STILL Denied (when authority is absent)
```

Authenticated is not Authorised. Identity (WS-1) and authority (WS-3) are
distinct properties with distinct evidence.

---

## 2. Delivered Estate

ONE authorisation authority on the operator origin. Roles may originate
from configuration; authority originates from the session:

```text
roles.yaml -> RoleManager -> Session -> RBAC Context -> Enforcer
```

| Component | Runtime | Location |
|---|---|---|
| RoleManager interface + first backend | `FileRoleManager` (YAML store, deny-by-default, strict schema fail-loud, resolved-once at construction, `reload()` for operator rotation) | `chorais/chorais/web/rbac/roles.py` |
| Canonical permission vocabulary | `PERMISSION_ALIASES` + `resolve_permission()` — all three foreign vocabularies (dot, colon, bare/enum) map to the ONE canonical `Permission`; unknown name resolves to None = deny | `chorais/chorais/web/rbac/vocabulary.py` |
| Route enforcement | `require_permission(permission)` FastAPI dependency; 401 without session, 403 with named required permission + granted set + effective roles | `chorais/sutarti/web/authorisation.py` |
| Published classification map | `ROUTE_PERMISSIONS` — every non-exempt operator route classified READ / EXECUTE / CONFIGURE / ADMIN_ACTION; served as data at `GET /api/security/policy` | `chorais/sutarti/web/authorisation.py` |
| Role resolution at login | `OperatorAuthService.authenticate` resolves roles ONCE via RoleManager; unassigned subject (credentials verify, no roles) → login refused 403 | `chorais/sutarti/web/security.py` |
| WebSocket subscription authorisation | `WebSocketLiveManager._check_permission` resolves dot-vocab channel requirements through the unified layer; session now passed into `/ws/live` (former `session=None` posture closed) | `chorais/chorais/web/live/websocket.py` |

Policy source chain: built-in default (`admin -> ["admin"]`) ←
`~/.chorais/roles.yaml` (when present, the file IS the authority — no
silent merging) ← `SUTARTI_ROLES_FILE` (location override).

### Permission classification (authority Ruling 2)

```text
READ         runtime summary, policy inspection, status views, presence REST
EXECUTE      /api/execute, /api/cluster/proxy (work through the cluster)
CONFIGURE    /api/cluster/join, /api/cluster/leave, registry export/merge
ADMIN_ACTION /api/shutdown (system availability)
```

### Wire-in points (`chorais/sutarti/web/api.py`)

- Every non-exempt route carries `Depends(require_permission(...))` matching
  `ROUTE_PERMISSIONS` (verified by test, not by convention).
- `/api/security/policy` now publishes `route_permissions` (the full
  classification map) and `role_store` (the role-store posture) as data.
- `/ws/live` passes the authenticated session into `handle_connection`.
- Four HITL-2 presence REST reads (`/api/presence/nodes`,
  `/api/presence/nodes/{node_id}`, `/api/presence/health`,
  `/api/presence/observability`) were found unclassified on the origin and
  are now gated READ.
- One dead duplicate registration of `GET /api/presence/cluster` (ungated,
  registered after the gated route and therefore unreachable — Starlette
  matches in order) was removed; runtime behaviour unchanged, Defect
  Remediation under AD-DA-02.

---

## 3. Acceptance Criteria → Runtime + Test Evidence

Tests: `tests/unit/web/rbac/test_role_manager_x146.py` +
`tests/unit/test_sutarti_operator_authorisation_x146.py` (41 passed) +
updated WS-1 suite (27 passed). Recorded output: `WS3-test-output.txt`
(69 passed combined).

### WS3-AC-1 — One authorisation authority

- Runtime: all enforcement flows through `chorais.web.rbac`; the live WS
  check resolves through the unified vocabulary + role model (comment-cited
  in code); sutarti routes enforce via `require_permission`.
- Tests: `test_security_policy_describes_authorisation_mechanism`,
  `test_no_unclassified_operator_route`,
  `test_declared_requirements_match_the_published_map`.

### WS3-AC-2 — Roles resolve session → RoleManager → roles.yaml (not hardcoded)

- Runtime: `OperatorAuthService` takes the RoleManager; roles resolved once
  at login; nothing re-reads the store per decision (Session Authority
  Principle).
- Tests: `test_role_resolution_comes_from_the_role_store`,
  `test_session_is_the_runtime_authority_object`.

### WS3-AC-3 — Deny by default (Ruling 1)

- Runtime: unknown subject / unassigned subject / empty roles grant nothing;
  no viewer fallback; unknown permission alias resolves to None = deny;
  unknown role names dropped with warning; unassigned-but-valid credentials
  are refused at login (403).
- Tests: `test_unassigned_subject_refused_at_login`,
  `test_empty_roles_grant_nothing`, `test_unknown_role_grants_nothing`,
  `test_unknown_channel_denied_for_any_session`, plus RoleManager suite
  deny-by-default tests.

### WS3-AC-4 — Permission classification implemented (Ruling 2)

- Runtime: `ROUTE_PERMISSIONS` implements the authority determination
  (proxy=EXECUTE, join/leave=CONFIGURE, shutdown=ADMIN_ACTION).
- Tests: `test_admin_governed_paths_still_pass_the_gate`,
  `test_reads_available_to_viewer`,
  `test_declared_requirements_match_the_published_map`.

### WS3-AC-5 — Session Authority Principle

- Runtime: `FileRoleManager` answers from memory; `reload()` exists only for
  operator rotation; no per-decision I/O anywhere in the chain.
- Tests: `test_session_is_the_runtime_authority_object`, RoleManager
  suite `test_no_per_decision_reread*`.

### WS3-AC-6 — Authorisation posture published as evidence

- Runtime: `GET /api/security/policy` returns `route_permissions` +
  `role_store` blocks; `describe_vocabulary()` exposes the alias map.
- Tests: `test_role_store_published_as_configuration_evidence`,
  `test_security_policy_describes_authorisation_mechanism`, vocabulary map
  tests.

### WS3-AC-7 — Negative authorisation evidence (added by authority)

- Runtime: 403 body is a structured detail:
  `{reason, required_permission, granted_permissions, effective_roles}`.
- Tests: `test_viewer_denied_execute_names_the_permission`,
  `test_viewer_denied_configure_names_the_permission`,
  `test_viewer_denied_admin_action_names_the_permission`,
  `test_401_vs_403_distinction`.
- Property recorded: unauthenticated → 401 (WS-1); authenticated without
  authority → 403 with the NAMED permission (WS-3). Different properties.

### Test Subject Guidance compliance

- No second production operator created. Viewer sessions are produced by a
  Test Role Configuration: the same admin credential path assigned
  `roles: [viewer]` through the roles file at `SUTARTI_ROLES_FILE`
  (`_viewer_client` fixture). Authorisation evidence, not estate expansion.

---

## 4. Deferrals (recorded, not silently dropped)

| Item | Disposition | Reason |
|---|---|---|
| ~117 signature-broken off-origin call sites (`enforce_permission(envelope, "STRING")`) | DEFERRED → P7 Surface Retirement | Transitional surface; repairing an authority path that will be retired = porting the unneeded (DA-R2). Authority guidance §12 Ruling 3. |
| `envelope.caller_roles` retirement (D9) | DEFERRED | Distributed surface, off-origin; no enforcement depends on it on the operator origin. |
| Registry `INDEX.md` DEMO-ALIGNMENT row | PARKED | Governance Preservation Opportunity; touched at next registry-affecting act per authority. |

---

## 5. Semantic Changes (recorded as AD-DA-02 Alignment Corrections)

1. **Viewer live-channel grants.** Under the unified model viewer carries
   canonical READ and every live channel is READ-class, so viewer is now
   granted `background_jobs`, `plugins`, `determinism`, `replay`, `routing`
   (previously denied via the legacy per-surface matrix). Viewer remains
   read-only by permission set (no WRITE/EXECUTE). Legacy denial assertions
   in `test_live_rbac_x27.py`, `test_live_websocket_x27.py`,
   `test_live_dark_golden_x27.py` updated to the unified posture; the
   genuine deny properties (empty roles, unknown role, unknown channel)
   are asserted explicitly.
2. **`executions` live channel classified.** The sutarti origin publishes
   real execution events on channel `executions` (SutartiLiveBridge); it was
   missing from the WS channel map, so subscriptions to the demonstration's
   primary channel were denied as "unknown". Classified `runtime.read`
   (consistent with the published HTTP counterpart
   `GET /api/live/{channel}` = READ). ALPHA-DEMO WS subscription test
   restored to green as a consequence.
3. **Dead duplicate route removed.** `GET /api/presence/cluster` was
   registered twice (gated L627, ungated L911); the ungated registration was
   unreachable. Removed; response shape unchanged at runtime.

---

## 6. Evidence Categories (per authority guidance)

### Runtime Evidence

- 41 WS-3 tests + 27 WS-1 tests + full aligned live/RBAC/demo trees: all
  passing. Full `tests/unit` suite: 9984 passed, 1 skipped (recorded in
  session log §13). Recorded output: `WS3-test-output.txt`.
- Enforcement behaviour observable on the origin: 401 without session,
  403 with named permission, login refusal for unassigned subjects, WS deny
  frames `{"type":"error","message":"Unauthorized"}`.

### Configuration Evidence

- `roles.yaml` schema is strict (unknown keys, non-canonical roles fail
  loudly at load); absence falls to the documented built-in default; the
  file is never created as a side effect.
- `SUTARTI_ROLES_FILE` override; policy/roles locations deployment-
  configurable.
- `GET /api/security/policy` publishes the classification map and role
  posture as data.

### Operator Evidence

- Unassigned-subject login refusal message names the condition truthfully:
  "Credential verified but subject has no assigned authority".
- 403 denials name the required permission and the granted set — the
  operator can see WHY authority was absent, not just that it was.
- Role rotation is an operator act (`reload()`), never per-decision.

### Governance Evidence

- Executed under AD-DA-01; no ADR promotion implied (CAND-0146 remains
  DRAFT). Admission-rule compliance: all changes trace to WS3-AC-1..AC-7
  (Truthfulness Correction / Alignment Correction / Defect Remediation /
  Evidence Generation).
- Authority guidance §12 recorded verbatim in session log; rulings
  implemented as written (Ruling 1 deny-by-default, Ruling 2
  classifications, Ruling 3 deferral, AC-7 added, test-subject guidance,
  Session Authority Principle).

---

## 7. Known Posture Boundaries (truthful statements, not caveats)

- `roles.yaml` is file-backed and resolved at login. Role changes require a
  service restart or an explicit `reload()`; there is no operator UI for
  role assignment (role assignment is an ADMIN_ACTION classification for
  future surface work, not an implemented capability — no fabrication).
- The 3-tier role vocabulary (viewer | operator | admin) is the canonical
  set; finer-grained per-route roles are future work behind the same
  RoleManager interface.
- Negative-evidence 403 bodies are structured detail objects; the Presence
  surface currently renders the `detail` string form — structured rendering
  is a surface task, not an authorisation one.

---

## 8. Verification Commands

```bash
# WS-3 suites
python -m pytest tests/unit/web/rbac/test_role_manager_x146.py \
                  tests/unit/test_sutarti_operator_authorisation_x146.py \
                  tests/unit/test_sutarti_operator_security_x146.py -q
# Aligned live/RBAC estate
python -m pytest tests/unit/web tests/unit/distributed -q
# Full unit suite
python -m pytest tests/unit -q
```

Manual burn-in checklist (operator): restart sutarti (:8377); log in as
`admin`; confirm dashboard loads (`GET /api/runtime/* 200`), a viewer-role
operator sees 403 with a named permission on `/api/execute`, and
`GET /api/security/policy` lists the authorisation mechanism, route
permissions and role store.
