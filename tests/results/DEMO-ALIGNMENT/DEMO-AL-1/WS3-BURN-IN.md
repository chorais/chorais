# WS-3 Burn-In Evidence — Unified Authorisation Layer (CAND-0146 P3)

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Stream:** WS-3
**Authority:** DEMO-AL:1-WS3-BURN-IN-01 (verbatim at session-log §15)
**Date:** 2026-11-24
**Result:** `20/20 checks passed`

---

## 1. Burn-In Posture

This was an evidence phase, not an implementation phase. The harness
(`WS3-BURN-IN.py`) drove REAL uvicorn-served sutarti operator origins (real
HTTP, real WebSocket handshakes, real runtime execution — no TestClient):

- **Primary origin (:8793)** — built-in default posture
  (`admin -> ["admin"]` from the RoleManager default store). Real runtime
  hub with one deterministic provider registration so BI3-3 observes a REAL
  execution event. Trace persistence real (AP-1), redirected into tmp.
- **Negative origin (:8794)** — Test Role Configuration per the §12 Test
  Subject Guidance: the same admin credential path assigned
  `roles: [viewer]` through `roles.yaml`. No second production operator.

Hermetic throughout: credential/policy/roles material at tmp paths;
`~/.chorais` never read or written. Dedicated burn-in ports; the operator's
`:8377` origin was untouched.

## 2. Objective-by-Objective Results

### BI3-1 — Positive Authorisation Path

| Check | Observed | Result |
|---|---|---|
| `BI3-1-LOGIN-200` | `POST /auth/login -> 200; status=ok` | PASS |
| `BI3-1-ROLE-RESOLUTION` | `user_id=admin; roles=['admin']` — resolved from the RoleManager (default store), not hardcoded | PASS |
| `BI3-1-SESSION` | `GET /auth/me -> 200`; exactly `{session_id, csrf_token}` cookies | PASS |
| `BI3-1-RUNTIME-ACCESS` | `GET /api/runtime/summary -> 200` under the session | PASS |

### BI3-2 — Runtime Visibility (governed READ path)

| Check | Observed | Result |
|---|---|---|
| `BI3-2-SUMMARY` | `GET /api/runtime/summary -> 200` (real node identity) | PASS |
| `BI3-2-PRESENCE` | `GET /api/presence -> 200` | PASS |
| `BI3-2-OBSERVABILITY` | `GET /api/presence/observability -> 200` | PASS |

### BI3-3 — Live Channel Authorisation (`executions` in focus)

| Check | Observed | Result |
|---|---|---|
| `BI3-3-WS-UPGRADE` | authenticated `/ws/live` handshake upgraded (101-equivalent) | PASS |
| `BI3-3-EXEC-EVENT` | `POST /api/execute -> exec_id=exec-0`; live frame `type=executions, phase=started, exec_id=exec-0` — the REAL identity from the REAL execution path | PASS |
| `BI3-3-POLL` | `GET /api/live/executions -> 200; phase=completed; trace_hash=present` — real persisted trace evidence | PASS |

The `executions` channel classified during implementation is confirmed
live: subscription authorised, real started event delivered over WS, real
completed event (with the real trace hash) retrievable via the polling
fallback.

### BI3-4 — Security Policy Observability

| Check | Observed | Result |
|---|---|---|
| `BI3-4-POLICY-200` | `GET /api/security/policy -> 200` | PASS |
| `BI3-4-MECH` | mechanisms include `authentication` AND `authorisation`; all 9 mechanisms carry runtime+policy+evidence traces | PASS |
| `BI3-4-ROUTE-MAP` | published mapping: `execute=execute, cluster/proxy=execute, cluster/join=configure, shutdown=admin_action` — authority Ruling 2 as data | PASS |
| `BI3-4-ROLE-STORE` | `deny_by_default=true; assignments={'admin': ['admin']}` | PASS |

The returned description aligns with implemented behaviour — the published
map IS the enforcement map (same constants wired into the routes).

### BI3-5 — Negative Authorisation Evidence (WS3-AC-7 live)

Test subject authenticated on the negative origin (viewer Test Role
Configuration):

| Check | Observed | Result |
|---|---|---|
| `BI3-5-AUTHENTICATED` | `GET /auth/me -> 200` (subject exists and is authenticated) | PASS |
| `BI3-5-EXECUTE-403` | `POST /api/execute -> 403; required=execute; granted=['monitor','read']; roles=['viewer']` — named permission + structured denial detail | PASS |
| `BI3-5-CONFIGURE-403` | `POST /api/cluster/join -> 403; required=configure` | PASS |
| `BI3-5-ADMIN-403` | `POST /api/shutdown -> 403; required=admin_action` | PASS |
| `BI3-5-401-VS-403` | unauthenticated `GET /api/runtime/summary -> 401` (WS-1 property); viewer `-> 200` on permitted READ (authorisation is granular, not blanket) | PASS |

Core property demonstrated live: **Authenticated does not imply
Authorised.** All three negative classifications (EXECUTE, CONFIGURE,
ADMIN_ACTION) denied with the NAMED permission and the granted set.

### BI3-6 — WS-1 Operational Confidence

| Check | Observed | Result |
|---|---|---|
| `BI3-6-RUNTIME-200` | `GET /api/runtime/artifacts -> 200` under the session | PASS |
| login 200 / runtime 200 / WS upgrade | BI3-1-LOGIN-200, BI3-1-RUNTIME-ACCESS, BI3-3-WS-UPGRADE | PASS |

The operator-supplied live log walkthrough (session-log §14, Manual UI
Walkthrough Record) is cross-referenced as the operator-origin evidence;
the harness re-validated the same properties on the burn-in origin. WS-1
Operational Confidence: CONFIRMED TWICE (§14 live log + this harness).

## 3. Defect Found During Burn-In (harness, not platform)

The first harness run failed BI3-5 (3 checks): the negative origin was
built before `SUTARTI_ROLES_FILE` was re-pointed, so it loaded the default
admin posture and correctly granted the viewer-intended subject admin
authority. Root cause was in the harness (environment override applied
after app construction), not in the authorisation layer — the layer
behaved exactly as its configuration said it would, which is itself a
truthful property (authority follows configuration, faithfully). The
harness was corrected and the full burn-in re-run: 20/20.

No platform defect was found. No implementation changes were made to the
authorisation layer during burn-in.

## 4. Evidence Classes

- **Runtime Evidence:** 20 live checks against real served origins;
  `WS3-BURN-IN.json` (machine), `WS3-BURN-IN.log` (human).
- **Operator Evidence:** negative-denial bodies observed with named
  permissions and granted sets; login/session/cookie wire contract
  observed live.
- **Configuration Evidence:** `roles.yaml` (Test Role Configuration) drove
  the negative posture end-to-end; the default store drove the primary
  posture; both published truthfully at `/api/security/policy`.
- **Governance Evidence:** executed under DEMO-AL:1-WS3-BURN-IN-01; no
  reopen condition triggered; CAND-0146 remains DRAFT; promotion DEFERRED.

## 5. Reopen Conditions Assessment

| Condition | Observed |
|---|---|
| Authorisation Bypass | Not observed (20/20 incl. all negative classes) |
| Permission Misclassification | Not observed (published map == enforced map) |
| Role Resolution Failure | Not observed (both postures resolved from their configured stores) |
| Evidence Contradiction | Not observed (§14 live log and harness agree) |
| Governance Violation | Not observed |

## 6. Verification

```bash
python tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-BURN-IN.py
# -> BURN-IN RESULT: 20/20 checks passed
```

## 7. Posture

Burn-in COMPLETE and successful. Per the directive's Expected Outcome:
preparation of the WS-3 Closure Determination is authorised, and the next
authorised CAND-0146 work package within DEMO-AL:1 may be proposed to
authority. CAND-0146 remains DRAFT; promotion DEFERRED (external,
evidence-time).
