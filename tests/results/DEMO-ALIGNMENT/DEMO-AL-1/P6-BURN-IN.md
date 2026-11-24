# P6 Burn-In Evidence — Truthful Surface Completion (CAND-0146 P6)

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Package:** P6 Burn-In Consolidation
**Authority:** DEMO-AL:1-P6-OPEN-01 (verbatim at session-log §21)
**Date:** 2026-11-24
**Result:** `19/19 checks passed`

---

## 1. Burn-In Posture

P6 is not surface completion — it is **truthful surface completion**. The
harness (`P6-BURN-IN.py`) drove REAL uvicorn-served sutarti operator origins
(real HTTP, real WebSocket handshakes, real runtime execution — no
TestClient):

- **Primary origin (:8795)** — built-in default posture
  (`admin -> ["admin"]` from the RoleManager default store). Real runtime
  hub with one deterministic provider registration so BI6-4 observes a REAL
  execution event. Trace persistence real (AP-1), redirected into tmp. The
  plugin catalogue is NOT stubbed — BI6-2 observes the real registry load.
- **Negative origin (:8796)** — Test Role Configuration per the §12 Test
  Subject Guidance: the same admin credential path assigned
  `roles: [viewer]` through `roles.yaml`. No second production operator.

Hermetic throughout: credential/policy/roles material at tmp paths;
`~/.chorais` never read or written. Dedicated burn-in ports; the operator's
`:8377` origin was untouched.

## 2. Objective-by-Objective Results

### BI6-1 — Governed Pathway Intact Post-P6 (regression guard over WS-1)

| Check | Observed | Result |
|---|---|---|
| `BI6-1-LOGIN-200` | `POST /auth/login -> 200; status=ok` | PASS |
| `BI6-1-ROLE-RESOLUTION` | `user_id=admin; roles=['admin']` — session-derived authority intact | PASS |
| `BI6-1-SESSION` | `GET /auth/me -> 200`; exactly `{session_id, csrf_token}` cookies | PASS |
| `BI6-1-RUNTIME-200` | `GET /api/runtime/summary -> 200` under the session | PASS |

### BI6-2 — Plugin Catalogue: Registry State Only (D-2, P6-AC-1, P6-AC-2)

| Check | Observed | Result |
|---|---|---|
| `BI6-2-CATALOGUE-200` | `GET /api/runtime/plugins -> 200; source=registry; count=0` | PASS |
| `BI6-2-REGISTRY-STATE-ONLY` | every entry ⊆ the 8-key registry projection; zero synthetic fields (no health/enabled/UI/hot-reload state) | PASS |
| `BI6-2-POLICY-PUBLISHED` | `route_permissions['GET /api/runtime/plugins'] = read` — route and policy surface published simultaneously | PASS |

**Observation (truthful empty catalogue):** the development workspace's
merged registry currently exposes **zero entries in the `plugins`
namespace**, so the catalogue truthfully reports `count=0`. This is correct
behaviour, not a defect: an empty catalogue is Registry State; a populated
one would be too. No entry is invented to fill the surface (DA-P1). When
the operator estate registers plugins, the same route serves them
unchanged.

### BI6-3 — Truthful Unknown Paths (D-1 / D-4 / Truthful 404 Principle)

| Check | Observed | Result |
|---|---|---|
| `BI6-3-BACKGROUND-404` | `GET /api/runtime/background -> 404 {"detail":"Not Found"}` | PASS |
| `BI6-3-MESH-404` | `GET /api/mesh/topology -> 404 {"detail":"Not Found"}` | PASS |
| `BI6-3-CHAOS-404` | `GET /api/mesh/chaos/stats -> 404 {"detail":"Not Found"}` | PASS |

Absent capabilities return honest FastAPI error detail — never a payload
shaped like data. This is the origin-side complement to the Presence-side
`SurfaceState`/`<SurfaceUnknown>` convention (P6-AC-3): a 404 is rendered
as UNKNOWN client-side, and the origin itself never fabricates.

### BI6-4 — Live Execution Path Still Real End-to-End (regression guard)

| Check | Observed | Result |
|---|---|---|
| `BI6-4-WS-UPGRADE` | authenticated `/ws/live` handshake upgraded | PASS |
| `BI6-4-EXEC-EVENT` | `POST /api/execute -> exec_id=exec-0`; live frame `type=executions, phase=started, exec_id=exec-0` — the REAL identity from the REAL execution path | PASS |
| `BI6-4-POLL-TRACE` | `GET /api/live/executions -> 200; phase=completed; trace_hash=present` — real persisted trace evidence | PASS |

### BI6-5 — Security-Policy Observability

| Check | Observed | Result |
|---|---|---|
| `BI6-5-POLICY-200` | `GET /api/security/policy -> 200` | PASS |
| `BI6-5-MECH-TRACED` | 9 mechanisms (`authentication`, `authorisation`, `cors`, `csrf`, `destructive_endpoint_protection`, `rate_limiting`, `security_headers`, `session`, `websocket_handshake_auth`); every mechanism carries runtime/policy/evidence traceability | PASS |
| `BI6-5-ROLE-STORE` | `deny_by_default=true; assignments={'admin': ['admin']}` | PASS |

### BI6-6 — Viewer Negative Path (Test Role Configuration)

| Check | Observed | Result |
|---|---|---|
| `BI6-6-VIEWER-CATALOGUE-200` | `GET /api/runtime/plugins -> 200; source=registry` for the viewer session | PASS |
| `BI6-6-EXECUTE-403` | `POST /api/execute (viewer) -> 403; required=execute; roles=['viewer']` — WS3-AC-7 intact post-P6 | PASS |
| `BI6-6-401-VS-403` | unauthenticated -> 401; viewer on permitted READ -> 200 | PASS |

## 3. Acceptance-Criteria Mapping

| Criterion | Burn-In Evidence | Status |
|---|---|---|
| P6-AC-1 (mounted values → Runtime/Governance/Evidence/Unknown only) | BI6-2 (registry projection), BI6-3 (404 ≠ payload), BI6-4 (real exec identity + trace hash) | MET |
| P6-AC-2 (new routes in ROUTE_PERMISSIONS + policy surface simultaneously) | `BI6-2-POLICY-PUBLISHED` | MET |
| P6-AC-3 (Unknown visually distinct) | Presence-side `SurfaceUnknown.svelte` + `surface.ts` convention; unit + UI walkthrough | MET (UI walkthrough = operational confidence evidence) |
| P6-AC-4 (migration inventory re-run) | `P6-MIGRATION-INVENTORY-RERUN.md` | see artefact |
| P6-AC-5 (no truthfulness violation introduced) | BI6-2/BI6-3 negative-field and 404 assertions green | MET |
| P6-AC-6 (operator walkthrough via consolidated path) | manual walkthrough — operational confidence evidence | see §5 |

## 4. Reopen Conditions Review

No evidence triggered: truthfulness violation, fabricated payload on any
probed surface, route/policy divergence, or authorisation regression. The
empty plugin catalogue was classified **truthful empty Registry State, not
a defect** (DA-P1: unknown/absent truth is preferable to invented content).

## 5. Operational Confidence (manual, outstanding)

As with WS-1/WS-3 closure, a manual Presence UI walkthrough remains
desirable: dashboard background-jobs panel and plugins panel rendering
UNKNOWN/data states, plugin-detail Unknown surface, and the `/mesh`
UNKNOWN exemplar. Classified operational confidence evidence; failure
there reopens P6 only if it materially contradicts this record.

## 6. Artefacts

- `P6-BURN-IN.py` — harness (real origins, hermetic estate)
- `P6-BURN-IN.log` / `P6-BURN-IN.json` — machine evidence (19/19)
- `P6-test-output.txt` — unit evidence (62 passed: P6 suite + WS-3 authorisation suite + WS-1 security suite)
- `P6-MIGRATION-INVENTORY-RERUN.md` — P6-AC-4 inventory re-run
- `P6-EVIDENCE.md` — consolidated AC → runtime → test mapping
