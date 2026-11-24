# WS-3 Closure Determination — DRAFT (For External Authority)

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Stream:** WS-3 — CAND-0146 P3 (Unified Authorisation Layer)
**Status:** DRAFT — this document proposes a disposition. The closure ACT itself is an external authority act and must be rendered verbatim by recorded authority. Nothing herein self-authorises closure.
**Date:** 2026-11-24
**Authority basis:** DEMO-AL:1-WS3-BURN-IN-01 (session-log §15, verbatim: "Successful completion of this directive shall permit preparation of: WS-3 Closure Determination"); authority closure-draft direction (session-log §17): findings F-1..F-5 as specified; AD-DA-01, AD-DA-02; DA-R1, DA-R2.

---

# 1. Purpose

To present the complete WS-3 evidence package and a proposed closure disposition
for authority determination, in discharge of the DEMO-AL:1-WS3-BURN-IN-01
Expected Outcome.

No implementation activity is requested. No architectural rework is proposed.
This document consumes recorded evidence by reference, and annexes the
authority-requested migration inventory (`WS3-MIGRATION-INVENTORY.md`).

---

# 2. Work Stream Summary

WS-3 delivered the unified authorisation layer (CAND-0146 D9) across
`chorais/chorais/web/rbac/{enforcer,vocabulary,roles,models}.py` and the
sutarti operator origin (`chorais/sutarti/web/{authorisation,security,api,live}.py`):

- One authorisation authority: every governed route on the operator origin
  resolves through a single `required_permission` dependency backed by the
  unified enforcer; enforcement constants are the SAME objects compiled into
  the published `ROUTE_PERMISSIONS` map.
- Session-derived authority: `roles.yaml` → `FileRoleManager`/`RoleManager`
  (resolved once at login) → authoritative Session → RBAC context → Enforcer.
  Roles originate from configuration; authority originates from the session.
  Nothing re-reads roles.yaml per authorisation decision.
- Deny by default: unknown subject, unassigned subject, unknown role and
  unknown permission alias all deny; no viewer fallback, no inferred
  authority, no convenience role.
- Permission classification per authority Ruling 2: READ / EXECUTE /
  CONFIGURE / ADMIN_ACTION — cluster proxy = EXECUTE, cluster
  join/leave + registry export/merge = CONFIGURE, shutdown = ADMIN_ACTION.
- Live-channel authorisation unified: `/ws/live` subscription checks flow
  through the same layer; the real `executions` channel classified
  `runtime.read`.
- `GET /api/security/policy` publishes the route → permission classification
  and the deny-by-default role-store posture as data (WS3-AC-5).
- Viewer-READ semantic alignment applied as AD-DA-02 Alignment Corrections:
  viewer carries canonical READ (all READ-class live channels granted);
  genuine deny properties re-anchored on roleless sessions.

Evidence categories emitted (per WS-1-pattern authority guidance):

- Runtime evidence: live burn-in observations (`WS3-BURN-IN.json/.log`)
- Configuration evidence: `ROUTE_PERMISSIONS` served as data at
  `/api/security/policy`
- Operator evidence: session-log §13–§16 execution, walkthrough, burn-in
  records; §14 operator-origin log
- Governance evidence: this determination draft + `WS3-EVIDENCE.md` +
  `WS3-MIGRATION-INVENTORY.md`

---

# 3. Burn-In Result

```text
BURN-IN RESULT: 20/20 checks passed
Run: 2026-11-24 (see WS3-BURN-IN.json for per-check timestamps)
Directive: DEMO-AL:1-WS3-BURN-IN-01
Harness:   WS3-BURN-IN.py
Origins:   real SutartiRuntime + uvicorn — :8793 primary admin posture
           (real delegation hub + deterministic provider, real trace
           persistence redirected to tmp)
           :8794 negative viewer origin under a Test Role Configuration
           (roles: [viewer]) — never a second production operator
Transport: real HTTP + real WebSocket handshakes — not TestClient
Machine evidence: WS3-BURN-IN.json (per-check expected/observed/at)
Transcript:       WS3-BURN-IN.log
AC mapping:       WS3-BURN-IN.md
```

Burn-in objective coverage: BI3-1 positive authorisation; BI3-2 runtime
visibility; BI3-3 live channel authorisation (real `executions` event, frame
exec_id matching `POST /api/execute`); BI3-4 policy observability (9
mechanisms incl. authorisation, route_permissions matching Ruling 2); BI3-5
negative authorisation (live 403 with named permission across all three
classes); BI3-6 WS-1 operational confidence (login 200 / runtime 200 / WS
upgrade — §14 operator-origin log remains the operator evidence).

One initial harness failure (BI3-5, 3 checks): the negative origin was
constructed before `SUTARTI_ROLES_FILE` was re-pointed, so it faithfully
loaded the default admin posture. Harness defect — the authorisation layer
behaved exactly as configured. Corrected; full re-run 20/20. No platform
defect; no implementation changes.

---

# 4. Acceptance Criteria Disposition

Evaluated against observed live behaviour and the recorded test suites; no
criterion satisfied by inspection alone.

| Criterion | Statement | Observation | Verdict |
|---|---|---|---|
| WS3-AC-1 | Single authorisation authority on the operator origin | All governed routes resolve through the unified dependency/enforcer; `ROUTE_PERMISSIONS` is the single source, compiled into the served policy map | **MET** |
| WS3-AC-2 | Session-derived authority (roles from config, authority from session) | BI3-1: login resolves roles via RoleManager (`user.roles=["admin"]`, not hardcoded); session carries the resolved context; no per-decision file reads | **MET** |
| WS3-AC-3 | Deny by default for unknown subjects / unassigned roles / unknown permissions | Unit suite (41 passed) + BI3-5 viewer origin: empty roles grant nothing; unknown role/permission alias → None → deny; no viewer fallback | **MET** |
| WS3-AC-4 | Permission classification per Ruling 2 | BI3-4: route_permissions published and matching (execute/configure/admin_action classes incl. shutdown=ADMIN_ACTION, join/leave=CONFIGURE, proxy=EXECUTE) | **MET** |
| WS3-AC-5 | Route permission mapping observable as data | `GET /api/security/policy` 200: mechanisms incl. authentication AND authorisation, all 9 traced; route_permissions + deny_by_default role_store published | **MET** |
| WS3-AC-6 | Authenticated ≠ Authorised preserved | BI3-3/BI3-2: viewer READ 200 vs admin EXECUTE flows; regression suite green; full unit suite 9984 passed, 1 skipped | **MET** |
| WS3-AC-7 | Negative authorisation evidence (auth'd subject without permission → 403 + named permission + evidence) | BI3-5 live: authenticated viewer denied 403 with NAMED permission on execute/configure/admin_action; structured detail carries granted_permissions=[monitor, read], effective_roles=[viewer] | **MET** |

Supplementary evidence: WS-1 suite re-run green (27 passed, mechanism set now
incl. `authorisation`); aligned ALPHA-DEMO live suites updated and green
(viewer-READ semantics, `executions` channel classification).

---

# 5. Findings (per authority specification)

## F-1
### One Authorisation Authority Established

All enforcement on the operator origin flows through the target layer. There
is no parallel permission path: the compiled `ROUTE_PERMISSIONS` map is both
the enforcement source and the served policy description, so drift between
declared and enforced posture is structurally prevented.

## F-2
### Session-Derived Authority Established

Roles originate from configuration (`roles.yaml` → RoleManager, resolved once
at login); authority originates from the session. The runtime authority object
is the resolved session context — nothing re-reads roles.yaml per decision.

## F-3
### Deny-By-Default Verified

Unknown subjects, unassigned roles and unknown permissions receive no
inferred authority. No viewer fallback, no convenience role. Recorded in the
served policy posture (`deny_by_default: true`) and demonstrated live.

## F-4
### Authenticated ≠ Authorised Demonstrated

Live 403 evidence gathered for all three permission classes (execute /
configure / admin_action) using an authenticated viewer subject under a Test
Role Configuration — denial names the required permission and carries
structured detail. WS-1 proved Unauthenticated → Denied; WS-3 proves
Authenticated → Still Denied when authority is absent.

## F-5
### Route Permission Mapping Observable

Security posture is exposed through `GET /api/security/policy` and validated
during burn-in (BI3-4): route → permission classification matches Ruling 2
exactly and is served as inspectable data, linking Policy → Runtime Behaviour
→ Operator Observation.

---

# 6. Burn-In Assessment

```text
RESULT:              20/20 PASSED
REOPEN CONDITIONS:   NOT TRIGGERED
  Authorisation bypass:        none observed
  Permission misclassification: none observed
  Role resolution failure:     none observed
  Evidence contradiction:      none observed
  Governance violation:        none observed
HARNESS DEFECT:      1 (BI3-5 env-ordering) — harness, not platform;
                     corrected and recorded (session-log §16.3)
```

Per the directive: non-material cosmetic observations did not trigger
reopening; none were observed beyond the harness correction.

---

# 7. Scope and Governance Conditions

- All work executed under AD-DA-01 (Controlled Pre-Promotion Execution
  Authority). No act herein constitutes ADR Acceptance, Ratification, or
  Promotion. CAND-0146 remains DRAFT; promotion DEFERRED (external,
  evidence-time).
- AD-DA-02 admission rule: every WS-3 work item traced to Truthfulness
  Correction / Alignment Correction / Defect Remediation / Evidence
  Generation / Governance Preservation. Baseline preserved.
- DA-R1 (deny by default) implemented as specified. DA-R2 (Add → Validate →
  Burn-In → Retire) upheld: nothing deleted; not-ported/deferred items are
  recorded in `WS3-EVIDENCE.md` §4 and `WS3-MIGRATION-INVENTORY.md` §4.
- Authority Ruling 3 upheld: the ~117 signature-broken off-origin call sites
  are DEFERRED → P7, not repaired.
- Session Authority Principle recorded (§12 guidance): roles may originate
  from configuration; authority originates from the session.
- ADR-RX-01 Pause and all Register Section B standing pauses remain in force
  and unmodified.

---

# 8. Strategic Assessment

WS-3 completes the identity→authority chain that WS-1 opened:

```text
Authentication (WS-1)  →  Authorisation (WS-3)  →  Observation  →  Evidence
```

The operator origin now enforces a single, inspectable, deny-by-default
authorisation posture whose declared and enforced behaviour are the same
artifact. This is the second realised implementation of Truthful By
Construction: the platform no longer merely denies the unauthorised — it can
SHOW, as data, why and under what classification it denies. That directly
advances DA-P1 (Demonstrations Must Be True) and the CC-7 Demonstration
Defensibility assessment to come.

With authentication and authorisation COMPLETE, the operator origin is
EMERGING rather than complete: the highest-value remaining activity is
proving the consolidated path is sufficient for the demonstration —
consolidating burn-in evidence and preparing retirement readiness — rather
than building additional layers.

---

# 9. Proposed Closure Disposition (For Authority)

The following disposition is PROPOSED. It takes effect only if and as
rendered verbatim by recorded external authority.

```text
WS-3 CLOSURE DETERMINATION

STATUS:
    PROPOSED — AWAITING AUTHORITY

BURN-IN:
    PASSED 20/20 (DEMO-AL:1-WS3-BURN-IN-01)
    REOPEN CONDITIONS: NOT TRIGGERED

ACCEPTANCE CRITERIA:
    WS3-AC-1  MET
    WS3-AC-2  MET
    WS3-AC-3  MET
    WS3-AC-4  MET
    WS3-AC-5  MET
    WS3-AC-6  MET
    WS3-AC-7  MET

OPEN ITEMS:
    NONE BLOCKING
    (deferrals recorded: 117 off-origin call sites → P7;
     envelope.caller_roles retirement deferred;
     registry INDEX.md row parked)

WS-3 CLOSURE:
    PROPOSED: APPROVED

CAND-0146 STATUS:
    UNCHANGED — DRAFT
    PROMOTION: DEFERRED

NEXT TARGET:
    P6 — Burn-In Consolidation
    then P7 — Retirement Readiness
```

---

# 10. Next Work Package Recommendation

Per authority direction, the natural progression is:

```text
CAND-0146
P6 — Burn-In Consolidation
then
P7 — Retirement Readiness
```

Rationale (authority): Authentication COMPLETE · Authorisation COMPLETE ·
Operator Origin EMERGING. The next proof is that the consolidated path is
sufficient for the demonstration — not another implementation layer.

P6/P7 preparation consumes the migration inventory annexed to this draft:

- `WS3-MIGRATION-INVENTORY.md` — four categories: Still Served From Chorais
  Web (9 surface groups) / Already Served From Presence-Sutarti (16 routes +
  5 WS channels + auth plane) / Not Yet Migrated (9 surface groups, routed to
  P6 decisions, DEMO-AL:4, or P7) / Explicitly Not Ported (11 items).
- P6 candidates flagged by the inventory: `/api/runtime/background` and
  `/api/runtime/plugins` (consumed by Presence, 404 on the origin) — port
  behind READ only if backed by real runtime state; otherwise panels render
  Unknown. A 404 is truthful; a fabricated payload is not (D4).
- DEMO-AL:4 candidates flagged: mesh, chaos, telemetry, performance, and the
  stability surfaces (no web layer exists anywhere for `/api/stability/*`);
  certification surfaces carry an explicit D6 gate.
- P7 candidates: the ~117 deferred call sites, OAuth flow disposition,
  chorais-web-only view models, and residual Category 1 shrinkage toward
  retirement readiness.

---

# 11. Evidence Index

All paths relative to `chorais/tests/results/DEMO-ALIGNMENT/DEMO-AL-1/`:

| Artefact | Role |
|---|---|
| `WS3-BURN-IN.json` | Machine evidence — 20 per-check expected/observed/at |
| `WS3-BURN-IN.log` | Timestamped run transcript |
| `WS3-BURN-IN.md` | BI3-1..6 → live-observation mapping + harness correction record |
| `WS3-BURN-IN.py` | Reproducible harness (real runtimes, real transport, Test Role Configuration) |
| `WS3-EVIDENCE.md` | AC → runtime → test mapping; 4 evidence categories; deferrals |
| `WS3-MIGRATION-INVENTORY.md` | Authority-requested 4-category migration inventory (annex) |
| `WS3-test-output.txt` | Combined suite output (69 passed) |
| Session-log §12 | WS-3 authority guidance (verbatim) |
| Session-log §13 | Execution record |
| Session-log §14 | Manual UI walkthrough (operator evidence; WS-1 human validation discharged) |
| Session-log §15 | Burn-in directive (verbatim) |
| Session-log §16 | Burn-in record incl. harness correction (§16.3) |
| Session-log §17 | Closure-draft direction (verbatim) |
| Session-log §18 | Closure draft + inventory preparation record |
