# DEMO-AL:1 — Surface Alignment — Session Log

**Session ID:** DEMO-AL-1-OPEN-01
**Date of opening:** 2026-11-24
**Mode:** Alignment Mode — Truthfulness First · Evidence Driven · Additive Migration · Governance Preserved
**Status:** ACTIVE

---

## 1. Tranche Identity & DECOR Anchor

| Field | Value |
|---|---|
| Tranche | **DEMO-AL:1** (canonical, AD-DA-03) — filesystem form `DEMO-AL-1` (authority decision: colon-free storage; "canonical identifiers belong to governance; filesystem paths belong to implementation") |
| Formal name | Surface Alignment |
| Parent branch / megatranche | None — programme-level tranche; first operational tranche of DEMO-ALIGNMENT |
| Executive authority | Programme Authority |
| Tech lead | Zed |
| Executor | Zed |
| Mode | Alignment Mode (Truthfulness First · Evidence Driven · Additive Migration · Governance Preserved) |
| Location (records) | `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/` |
| Results location | `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/` |
| Purpose | Deliver Single Operator Origin · Surface Consolidation · Authentication Alignment · Authorisation Alignment · Fabrication Elimination · Burn-In Validation · Retirement Readiness via CAND-0146 P1/P2/P3/P6/P7 |
| DECOR anchor | **DECOR-DEMO-AL:1** (Surface Alignment Tranche Activation), activated 2026-11-24 |
| Charter provenance | **TIER-2** — programme-charter.md · programme-map.md · tranche-map.md + AD-DA-03 tranche topology |
| Lineage | Programme DEMO-ALIGNMENT (OPEN 2026-11-23, Authority Programme-Open Act) ← ALPHA-DEMO CLOSED · COMPLETE · SUCCESS (2026-11-23) |
| Predecessor tranche | None — first tranche of a new programme (N/A, documented). Lineage evidence: ALPHA-DEMO Closure Act (`ALPHA-03/AUTHORITY-CLOSURE-ALPHA-03.md`) + Authority Programme-Open Act (`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-PROGRAMME-OPEN-DEMO-ALIGNMENT.md`) |
| Successor tranches | DEMO-AL:2 Narrative Alignment · DEMO-AL:3 Runtime Alignment · DEMO-AL:4 Capability Alignment · DEMO-AL:5 Demonstration Validation (all NOT OPENED) |

## 2. Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| DA-R1 | AD-DA-02 admission rule is mandatory | Permitted work categories only: Truthfulness Correction · Alignment Correction · Readiness Improvement · Defect Remediation · Evidence Generation · Governance Preservation. All other categories default deny. Priority order: Truthfulness > Governance > Evidence > Readiness > Convenience. |
| DA-R2 | Mandatory consolidation sequence | Add → Validate → Burn-In → Retire. Do Not Delete First. Do Not Rewrite History. Do Not Port The Unneeded. |

## 3. Entry Preconditions Disposition

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| 1 | CAND-0146 quality review complete | MET | `.fugue/work/adr-candidates/CAND-0146-operator-surface-consolidation-and-demonstration-truthfulness-quality-review.md` — PASS, 45/50, DR-01 PASS, zero anti-patterns |
| 2 | Former opening precondition: CAND-0146 disposition before DEMO-AL:1 | MET (with authority act) | AD-DA-01 Controlled Pre-Promotion Execution Authority satisfies the prerequisite (`AUTHORITY-AD-DA-01-PRE-PROMOTION-EXECUTION.md`; recorded in `tranche-map.md` Notes; confirmed by A2 grant) |
| 3 | Opening authorisation captured verbatim | MET | A2 grant recorded verbatim in §5 |

Phase 2 verification summary: dormancy PASS (no `programme-dormancy.md`); inter-tranche PASS
(programme-open report + no active tranche); no-active-tranche PASS after authority-approved
remediation of the stale FM-M6 marker (see §5); predecessor closure N/A (first tranche, lineage
evidenced); standing pauses — none name DEMO-AL:1, A1 "none required".

## 4. Initial Scope & Non-Goals

**In scope (mandate, verbatim structure):** deliver through CAND-0146 P1, P2, P3, P6, P7 and
associated supporting work: Single Operator Origin · Surface Consolidation · Authentication
Alignment · Authorisation Alignment · Fabrication Elimination · Burn-In Validation · Retirement
Readiness.

**Success statement:** DEMO-AL:1 succeeds when every operator-facing capability is served
through the consolidated surface, and every mounted value is traceable to Runtime, Governance,
or Evidence — or explicitly declared Unknown.

**Work streams:** WS-1 P1 authentication plane into sutarti · WS-2 P2 unified config-driven
security module (session/CSRF policies via config; rate limiting as policy) · WS-3 P3
enforcer-only RBAC + RoleManager + `~/.chorais/roles.yaml` + permission-vocabulary map ·
WS-4 P6 burn-in · WS-5 P7 retirement readiness (not-ported rule; C9 Docker entrypoint defect;
C10 double-registration defect).

**Non-goals:** Narrative Audit (DEMO-AL:2) · Runtime Path Validation (DEMO-AL:3) · Mesh/Chaos/
Telemetry Recovery (DEMO-AL:4) · ADR Promotion (external authority act; deferred) · New
Capability Development · Platform Expansion.

## 5. Opening Record

### A1 — Standing-pause lift(s) (verbatim)

```text
No additional pause authority required.

Register Section B standing pauses remain
in force and are carried forward unmodified.

ADR-RX-01 remains active.

No standing pause currently blocks
DEMO-AL:1 opening.
```

Source: opening interview, authority response §2 (2026-11-24). Cross-reference: carried pauses
are debt register §B B1–B9 (`.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` §B);
also restated in `active-tranche.md` Standing Pauses.

### A2 — Opening authorisation (verbatim)

```text
FOLLOWING QUALITY REVIEW:

OPEN DEMO-AL:1

WITHOUT FURTHER ARCHITECTURAL
PREREQUISITES.
```

Recorded 2026-11-23, following CAND-0146 quality review PASS. Associated governing authority:

```text
AD-DA-01
Controlled Pre-Promotion Execution Authority
```

This authority satisfies the former CAND-0146 execution prerequisite.

### A3 — Per-precondition decisions (verbatim)

```text
All currently known opening
preconditions are satisfied.

No further non-MET opening
conditions are identified.
```

### Opening Authority Determination (verbatim)

```text
DEMO-AL:1

STATUS:
    AUTHORISED TO OPEN

QUALITY REVIEW:
    PASS

CAND-0146:
    EXECUTION AUTHORISED

PROMOTION:
    DEFERRED

PRECONDITIONS:
    SATISFIED

TRANCHE ACTIVATION:
    APPROVED

NEXT ACTION:
    CREATE ACTIVE TRANCHE STATE
    GENERATE DECOR
    OPEN DEMO-AL:1
```

### Tranche directory naming (authority decision, verbatim)

```text
Use colon-free storage.

Canonical identifier remains:
    DEMO-AL:1

Filesystem representation:
    DEMO-AL-1

Rationale:
    Canonical identifiers belong to governance.
    Filesystem paths belong to implementation.

Avoid introducing path portability issues.
```

### Protected areas (authority, verbatim summary)

```text
No protected-area modifications are authorised during tranche
execution except where separately governed.

docs/adr/ · docs/design/ · docs/architecture/ remain protected.
ADR promotion remains a separate authority act.
```

### FM-M6 stale-marker remediation (authority ruling, verbatim)

```text
The FM-M6 active marker is recognised as stale state.
Closure evidence supersedes the active status line.

Remediation authorised:
    Update marker state to CLOSED
    or Remove marker if closure provenance is preserved.

Preferred action:
    Amend marker
    Status: CLOSED
    Reason: Reconciled against FM-M6-T1 Closure Act
```

Executed 2026-11-24: `.fugue/state/fm-m6/active-tranche.md` status line amended to
`CLOSED (2026-11-19; marker reconciled 2026-11-24 against FM-M6-T1 Closure Act —
authority-approved stale-state remediation)`. Provenance preserved; contradiction eliminated.

### Standing pauses carried forward

Register §B B1–B9, unmodified (none lifted under A1): ADR-RX-01 standing pause · post-closure
cluster activation requires separate authority · O-R10 consensus-before-arbitration · DP-7
provider-validation claim boundary · XM8 freeze discipline · HITL-3 reference corpus sentinels ·
protected areas · thirteen ECOS-F standing pauses (Lattice DF-B/DF-C uncommissioned per
ADR-0142 AD-05) · AP-6 additive baseline discipline (certification evidence additive-only;
historical records never edited).

### DECOR anchor reference

**DECOR-DEMO-AL:1 (Surface Alignment Tranche Activation)** — five-section DECOR promoted to
`DECOR.md` in this directory; staging copy in `.fugue/state/DEMO-ALIGNMENT/tranche-decor.md`.

### Transition confidence score

**50 (MEDIUM)** — governance-core banding; decoupling rule applies (lawfulness fully
satisfied). Basis: verbatim grants complete (+10); all preconditions MET with evidence (+15);
consistent lineage (+10); startup agrees with repository signals (+10); TIER-2 no TIER-1
charter (−10); predecessor-closure signal N/A (first tranche — evidenced absence, not missing
evidence); FM-M6 stale marker surfaced and remediated by authority direction before activation.

### Authority Context (FM-M3 — informational, non-authoritative, non-scope-creating)

Captured at Phase 3A (authority response, 2026-11-24). Nine considerations, recorded in full
in `active-tranche.md` §Authority Context and summarised in DECOR Design:

1. Objective is **authority consolidation** (many surfaces → one authority chain), not surface
   consolidation per se.
2. **Sutarti is an operator origin, not a product** — the governed entry point; Presence is
   the user-facing experience.
3. Success framing: **"the architecture no longer enables fabrication"** — structural
   prevention over corrective cleanup.
4. **Unknown is a first-class state** — prefer Unknown over estimated/placeholder/mocked/
   fabricated/assumed; an unexplained value is the defect.
5. Presence is becoming the **observable state of the platform** (Runtime → Governance →
   Evidence → Presence).
6. CAND-0146 is a **demonstration architecture**, not final enterprise topology.
7. **Promotion evidence matters more than promotion** — every work package produces evidence
   as a primary output.
8. Chorais (understanding) · Lattice (structured persistence) · Presence (observation) ·
   Sutarti (operation) remain **distinct domains** — consolidate pathways and authority, never
   concept boundaries.
9. Future trajectory: operator → authority → evidence → institutional surface; DEMO-AL:1 is
   foundation work toward persistent organisational intelligence.

Interpretation rule on ambiguity: prefer the interpretation best satisfying Truthfulness ·
Provenance · Authority · Evidence · Governability, even at higher implementation effort.
"The purpose of DEMO-ALIGNMENT is not to make the demonstration impressive. The purpose is to
make the demonstration unquestionably true."

---



## 6. WS-1 Authorisation (verbatim authority guidance, 2026-11-24)

```text
Authority Guidance for WS-1

Priority

Execute:

CAND-0146

P1  Authentication Plane
P2  Unified Security Policy Module


as a single evidence-producing stream.

Avoid implementing P1 in isolation if doing so
creates temporary duplicate security models.


Evidence Expectations

Every change should emit evidence under:

Runtime Evidence
Configuration Evidence
Operator Evidence
Governance Evidence


because promotion readiness will later depend on demonstrating:

The platform became truthful by construction.


rather than:

The implementation appears reasonable.


Success Criteria for WS-1

At work-package closure, an independent reviewer should be able to confirm:

WS1-AC-1
Unauthenticated operator access
is no longer authoritative.

WS1-AC-2
/api/shutdown

/api/cluster/proxy


are protected by the governed path.

WS1-AC-3
One session model exists.

WS1-AC-4
One CSRF model exists.

WS1-AC-5
One authentication authority exists.

WS1-AC-6
Each protection mechanism can be traced to:

Runtime
Policy
Evidence


and not merely implementation convention.


Registry Observation

The missing DEMO-ALIGNMENT row in:

.fugue/programmes/INDEX.md


should remain classified exactly as it currently is:

Governance Preservation Opportunity


Do not interrupt WS-1 to address it.

Touch it at the next registry-affecting act.


Authority Position
DEMO-AL:1
STATUS: ACTIVE

WS-1
STATUS: AUTHORISED

EXECUTION ORDER:

    P1 Authentication Plane
    P2 Unified Security Policy Module

EVIDENCE FIRST:
    YES

TRUTHFULNESS FIRST:
    YES

ADR PROMOTION:
    DEFERRED

NEXT TARGET:
    Governed Security Estate
```

WS-1 is authorised as a single evidence-producing stream (P1 + P2 together, avoiding
temporary duplicate security models). Six acceptance criteria WS1-AC-1…WS1-AC-6 recorded.

---

## 7. Execution Record — WS-1 Code Complete (2026-11-24)

### §7.1 — Governed Security Estate wired into the operator origin

**Categories (AD-DA-02):** Truthfulness Correction · Alignment Correction · Evidence Generation.

1. **`chorais/sutarti/web/api.py`** — `create_sutarti_api` wires the consolidated
   estate from `sutarti.web.security`: `load_security_policy()` / `OperatorSessionStore`
   / `OperatorAuthService` / `RateLimitEngine`; `OperatorAuthMiddleware` added first and
   `CORSMiddleware` added after it (last-added = outermost, so OPTIONS preflight is
   answered before the auth gate); `build_auth_router` mounted (`/auth/login|logout`,
   `/auth/me`, Presence wire-contract parity); auth-gated `GET /api/security/policy`
   serving the effective policy plus `describe_security_mechanisms()` (WS1-AC-6).
   The pre-consolidation CORS-only posture (AD2-WP3) is superseded; `SUTARTI_CORS_ORIGINS`
   compatibility is honoured inside the policy loader.
2. **WebSocket handshake gating** — every `/ws/*` endpoint (`/ws/live` + the four
   HITL-2 handlers) calls `authenticate_websocket(...)` before `accept()`; unauthenticated
   handshakes close 1008. Rationale recorded at the endpoints: `BaseHTTPMiddleware`
   does not intercept websocket scopes. `/ws/live` retains the documented `session=None`
   posture for the RBAC subscription check (RBAC is P3/WS-3 scope; posture documented,
   not disguised).
3. **`chorais/sutarti/web/security.py`** (authored earlier in this stream) gained two
   corrections during wiring:
   - *Defect found by test:* the login router did not bind the client fingerprint at
     session creation, so `session.fingerprint_binding: ip_ua` would silently never
     engage. Fixed with a shared `request_fingerprint()` used by both middleware and
     router (one computation, no drift). Sessions created by login are now bound.
   - Credential materialisation made lazy (on first authentication, not app
     construction) — building the operator origin generates no credentials as a side
     effect.
   - Deployment/test configurability: `SUTARTI_SECURITY_POLICY` (policy file location)
     and `SUTARTI_ADMIN_PASSWORD_FILE` (credential file location) environment overrides,
     alongside `SUTARTI_CORS_ORIGINS`. Defaults unchanged.

### §7.2 — Test evidence

- **`tests/unit/test_sutarti_operator_security_x146.py`** — 27 tests, all passing:
  WS1-AC-1 (gate/exempt/WS rejection), WS1-AC-2 (shutdown + proxy governed),
  WS1-AC-3 (sliding expiry, fingerprint binding, single cookie model), WS1-AC-4
  (CSRF required/lockout), WS1-AC-5 (single authority, invalid credentials,
  lazy materialisation), WS1-AC-6 (mechanism traceability at runtime, policy
  algorithm choice, strict schema, CORS credentials, headers, preflight ordering).
- **Aligned demonstration suites (Alignment Correction):**
  `tests/unit/test_alpha_demo_02_congregation_endpoint.py` and
  `tests/unit/test_alpha_demo_02_operator_live.py` fixtures now authenticate the
  operator and carry CSRF/WS-session automatically (`_OperatorClient`).
- Combined run: **79 passed** across the WS-1 suite + both aligned suites +
  `test_hitl_1_batch_d.py`, `test_cli_security_sutarti_x27.py`,
  `test_sutarti_security_boundary_audit.py` (66 in the latter three, unaffected).

### §7.3 — Evidence package

- `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS1-EVIDENCE.md` — acceptance-criteria
  mapping to runtime points and tests; Runtime/Configuration/Operator/Governance
  evidence sections; **not-ported inventory** (literal-token CSRF, email-login
  placeholder, orphaned CSRF/session middlewares, dual rate-limiters, hollow session
  stub); truthful posture boundaries (service-to-service auth future work; `/ws/live`
  RBAC posture; in-memory session/rate-limit stores).
- `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS1-test-output.txt` — recorded suite output.

### §7.4 — Remaining WS-1 posture notes (truthful, not caveats)

- `/api/cluster/proxy` peer calls require operator auth+CSRF at the operator origin;
  node-to-node service authentication remains future work.
- Session and rate-limit stores are in-memory (single-process operator origin).
- Registry `INDEX.md` DEMO-ALIGNMENT row remains parked per §6 authority guidance —
  untouched during WS-1.

**WS-1 STATUS: CODE COMPLETE — EVIDENCE PACKAGE PRODUCED. ADR promotion: DEFERRED.
Next: operator burn-in (manual verification of the consolidated origin), then WS-1
closure against WS1-AC-1…AC-6.**

---

## 8. Burn-In Record (2026-11-24)

### §8.1 — Finding B-1: `/auth` proxy split-brain (found and fixed)

**Category (AD-DA-02):** Alignment Correction.

**Symptom.** Operator login succeeded in the UI, but the sutarti log showed every
subsequent `/api/*` call 401 and every `/ws/live` handshake rejected 403 — with no
`POST /auth/login` line in the sutarti log at all.

**Root cause.** `presence/vite.config.ts` still routed `/auth` to
`VITE_WEB_ENDPOINT` (chorais web, default `:8080`) while `/api` and `/ws` went to
`VITE_API_ENDPOINT` (sutarti). The operator session was issued by chorais web and
the cookie was foreign to the sutarti session store — exactly the two-origins
split-brain CAND-0146 D1 exists to remove. (When chorais web is absent the same
path produces the earlier ECONNREFUSED-on-`/auth/login` symptom.)

**Fix.** `presence/vite.config.ts` now routes `/auth`, `/api` and `/ws` to the
single sutarti origin (`VITE_API_ENDPOINT`); the `VITE_WEB_ENDPOINT` split is
removed (no remaining references). Runner unchanged — it already emits only
`VITE_API_ENDPOINT`.

**Verification required at next burn-in pass:** login via the UI, confirm the
sutarti log shows `POST /auth/login 200` on :8377, authenticated `/api/*` 200,
and `/ws/live` connecting with the session cookie.

### §8.2 — Burn-in executed (2026-11-24): 24/24 checks passed

Authority position recorded verbatim at §9 directed: execute burn-in validation,
capture operator evidence, evaluate WS1-AC-1…AC-6 against live behaviour.

**Harness:** `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS1-BURN-IN.py` — real
`SutartiRuntime` + real uvicorn origin on a dedicated port (`127.0.0.1:8792`), real
HTTP + real WebSocket handshakes (not TestClient); hermetic credential material via
the policy path overrides. Outputs: `WS1-BURN-IN.json` (machine evidence),
`WS1-BURN-IN.log` (transcript), `WS1-BURN-IN.md` (AC→observation mapping).

**Result: 24/24 checks passed** (run 2026-11-24T10:26:00Z):

- WS1-AC-1: unauthenticated `/api/*` 401 incl. policy view + polling fallback;
  `/ws/live` unauthenticated handshake rejected 403; exempt `/api/health` 200.
- WS1-AC-2: shutdown + proxy 401 unauthenticated; past the gate when governed
  (shutdown 200; proxy unknown-peer 500 = runtime outcome).
- WS1-AC-3: exactly {session_id HttpOnly, csrf_token} cookies; `/auth/me` 200;
  logout revokes → 401.
- WS1-AC-4: missing header 403 "Missing CSRF token in header"; forged 403; valid
  token passes gate.
- WS1-AC-5: wrong credentials 401; login 200 with Presence wire-contract body.
- WS1-AC-6: 8 mechanisms all runtime+policy+evidence traced at runtime; effective
  policy served as data; live 429 at the EFFECTIVE limit (300 × burst 1.5 = 450,
  Retry-After present); exempt path probeable while limited; security headers live;
  CORS preflight answered pre-gate with allow-credentials.

**Harness corrections recorded transparently** (expectation errors, not estate
defects): (1) effective rate-limit cap is 450 (burst 1.5 × 300), engine reports the
effective limit; (2) logout-revocation check reordered before the rate-limit hammer
(the exhausted IP tier correctly 429'd it the first time).

**Outstanding human validation:** the vite-proxy hop (B-1) is validated by
configuration; one operator UI pass recommended (checklist in WS1-BURN-IN.md §
"Remaining human-operator validation").

**WS-1 Closure Determination:** PREPARED for authority —
`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS1-CLOSURE-DETERMINATION-DRAFT.md`.
The determination act itself remains external.

---

## 9. WS-1 Burn-In Directive (verbatim authority position, 2026-11-24)

```
AUTHORITY POSITION

WS-1

STATUS:
    IMPLEMENTATION COMPLETE

STATUS:
    BURN-IN REQUIRED

OBSERVATION

WS-1 has produced sufficient implementation,
testing and evidence artefacts to proceed
to operational validation.

No architectural rework is requested.

No additional implementation work is requested
prior to burn-in.

NEXT STEP

Execute burn-in validation.

Capture operator evidence.

Evaluate WS1-AC-1 through WS1-AC-6 against
live behaviour.

If burn-in succeeds:

    prepare WS-1 Closure Determination.

Thereafter proceed to the next
CAND-0146 work package.
```

---

## 10. WS-1 Closure Determination Draft Prepared (2026-11-24)

In discharge of the §9 directive, the WS-1 Closure Determination DRAFT was
prepared and placed in the results directory:

```text
chorais/tests/results/DEMO-ALIGNMENT/DEMO-AL-1/
    WS1-CLOSURE-DETERMINATION-DRAFT.md
```

Contents:

- Work stream summary (estate delivered, 4 evidence categories emitted)
- Burn-in result: 24/24 checks passed (2026-11-24T10:26:00Z), real runtime,
  real HTTP + real WebSocket handshakes, dedicated harness origin :8792
- Harness corrections recorded transparently (effective rate-limit cap;
  check ordering vs exhausted IP tier)
- WS1-AC-1 through WS1-AC-6 disposition: all MET against live observed
  behaviour; no criterion satisfied by inspection alone
- Burn-in finding B-1 recorded as Defect Remediation (surface routing —
  vite proxy issued login against chorais web; estate behaved truthfully;
  remediation: /auth, /api, /ws all routed to the single sutarti origin)
- Open item: one human UI pass (configuration verification of the vite
  proxy correction) — dischargeable at authority's discretion
- Proposed closure disposition block: WS-1 CLOSURE PROPOSED APPROVED,
  CAND-0146 unchanged DRAFT, promotion DEFERRED, next target P3
- Evidence index by reference

The determination ACT itself remains an external authority act. Nothing
herein self-authorises closure. The draft awaits the authority disposition.

Note: an earlier draft of this determination was prepared in the prior
session but was not found on disk after compaction; it was re-prepared from
the intact burn-in and evidence artefacts (which were verified present) with
no change to the underlying evidence.

---

## 11. WS-1 Closure Authority Determination (verbatim authority act, 2026-11-24)

Authority rendered DEMO-AL:1-WS1-CLOSURE-01 verbatim. Recorded in full at:

```text
.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-WS1-CLOSURE-01.md
```

Authority disposition (verbatim):

```
WS-1

STATUS:
    CLOSED

RESULT:
    SUCCESSFUL

ACCEPTANCE:
    APPROVED

REOPEN REQUIRED:
    NO

BLOCKERS:
    NONE

CAND-0146:
    REMAINS DRAFT

ADR PROMOTION:
    DEFERRED
```

Key rulings carried from the determination:

- All WS-1 acceptance criteria (WS1-AC-1..AC-6) determined MET.
- F-4: the fingerprint binding defect is dispositioned as Defect
  Remediation under AD-DA-02.
- Human Validation Note: the manual UI walkthrough is classified as
  Operational Confidence Evidence — it does not invalidate acceptance;
  failure discovered during it reopens WS-1 only if it materially
  contradicts accepted evidence.
- CAND-0146 posture: unchanged DRAFT; promotion DEFERRED; promotion is an
  evidence-time external determination. This closure act shall not be
  construed as ADR promotion.
- Next Work Stream Determination: P3 Unified Authorisation Layer
  (rbac/enforcer.py, RoleManager Integration, roles.yaml Authority Source,
  Vocabulary Unification, Session-Derived Role Resolution) under DA-R1,
  DA-R2, AD-DA-02. Execution authorised to continue into P3.

DEMO-AL:1 remains ACTIVE.

---

## 12. WS-3 Authority Guidance (verbatim authority position, 2026-11-24)

Following P3 discovery (RBAC estate inventory: 3 vocabularies, ~117
signature-broken off-origin call sites, no RoleManager or roles file, sutarti
sessions hardcoded ["admin"], /ws/live session=None posture), authority
rendered WS-3 guidance verbatim:

```
Authority Guidance
WS-3 (CAND-0146 P3 - Unified Authorisation Layer)

Overall Disposition
STATUS:
    APPROVED TO IMPLEMENT

SCOPE:
    APPROVED

ARCHITECTURAL DIRECTION:
    APPROVED

AC SET:
    APPROVED WITH ADDITIONS

The discovery supports the original D9 direction.

The most important finding is not the 117 broken calls.

The most important finding is:

Authenticated
≠
Authorised

WS-1 established identity.

WS-3 must establish authority.

Ruling 1
Deny By Default

Authority determination:

Unknown Subject    → Deny
Unassigned Subject → Deny
Missing Role Assignment → Deny

No viewer fallback.
No inferred authority.
No convenience role.

Rationale:

Unknown is truthful.
Assumed authority is not.

This aligns directly with:

DA-P1
D4 Truthful Mounting
D9 Unified Authorisation

and with the broader philosophy already established:

Unknown
    >
Placeholder

Ruling 2
Permission Classification

I would separate operational execution from topology mutation.

READ
runtime summary
policy inspection
status views

EXECUTE
runtime execution
operator actions
job invocation

CONFIGURE
cluster join
cluster leave
reconfiguration
provider wiring

ADMIN_ACTION
shutdown
credential reset
role assignment
security mutation

Therefore:

Cluster Proxy
EXECUTE

because it performs work through the cluster.

Cluster Join / Leave
CONFIGURE

because topology changes.

Shutdown
ADMIN_ACTION

because it changes system availability.

This distinction will matter later when Presence starts exposing
operator actions.

Ruling 3
The 117 Broken Call Sites

I agree entirely with the proposed disposition.

Record:

DEFERRED
REASON:
    Transitional Surface
DESTINATION:
    P7 Surface Retirement

Do not repair them now.

Reason:

Repairing an authority path
that will be retired

=
Porting the unneeded.

DA-R2 explicitly argues against that.

WS-3 should strengthen the authoritative path,
not rehabilitate the obsolete one.

Additional Acceptance Criterion

I would add:

WS3-AC-7
Negative Authorisation Evidence

Given:

Authenticated Subject
WITHOUT Required Permission

Then:

Access Denied
HTTP 403
Named Permission Returned
Evidence Recorded

This is important because:

WS-1 proved
Unauthenticated
    →
Denied

WS-3 should prove
Authenticated
    →
Still Denied

when authority is absent.

Those are different properties.

Test Subject Guidance

Do not create a second production operator.

Instead use:

Test Role Configuration
or
Test Subject Fixture

within the test suite.

The goal is:

Authorisation Evidence

not expanding the live operator estate.

One Extra Architectural Principle

I would explicitly capture this in the session log:

Session Authority Principle
Roles may originate from configuration.
Authority originates from the session.

Meaning:

roles.yaml

assigns potential authority.

But:

Session

becomes the runtime authority object.

Nothing should re-read roles.yaml on every authorisation decision.

WS-3 should result in:

Login
    →
Role Resolution
        →
Authoritative Session
            →
RBAC Context
                →
Enforcement

which is a very clean model and aligns with D9.

Implementation Position
WS-3

PROCEED

DENY BY DEFAULT:
    YES

SHUTDOWN:
    ADMIN_ACTION

CLUSTER JOIN/LEAVE:
    CONFIGURE

CLUSTER PROXY:
    EXECUTE

AC-7:
    ADD

117 BROKEN CALL SITES:
    DEFER TO P7

AUTHORITY MODEL:

roles.yaml
    →
RoleManager
        →
Session
            →
RBAC Context
                →
Enforcer
```

Session Authority Principle recorded as a binding tranche principle:
roles.yaml assigns potential authority; the session is the runtime
authority object; no per-decision re-reads of roles.yaml.

---

## 13. Execution Record — WS-3 Implementation Complete (2026-11-24)

Work stream: WS-3 (CAND-0146 P3 — Unified Authorisation Layer), executed
under AD-DA-01 within DEMO-AL:1. Implementation, validation and evidence
package complete; no burn-in performed (awaiting authority directive, per
the WS-1 rhythm).

### 13.1 Delivered

- `chorais/chorais/web/rbac/roles.py` (NEW): `RoleManager` protocol,
  `FileRoleManager` YAML backend (deny-by-default, strict schema fail-loud,
  resolved-once at construction, `reload()` for operator rotation,
  `describe()` evidence surface), `permissions_for_role_strings`,
  `canonical_role_values`, `DEFAULT_SUBJECT_ROLES` (built-in default
  `admin -> ["admin"]`; file absent -> default; file present -> file IS the
  authority, no silent merge).
- `chorais/chorais/web/rbac/vocabulary.py` (NEW): `PERMISSION_ALIASES` —
  all three foreign vocabularies (dot / colon / bare-enum) mapped to the
  canonical `Permission` per Ruling 2 classifications; `resolve_permission`
  (unknown -> None = deny); `describe_vocabulary()` evidence surface.
- `chorais/sutarti/web/authorisation.py` (NEW): `require_permission`
  dependency (401 no-session / 403 named-permission structured detail),
  `ROUTE_PERMISSIONS` published classification map.
- `chorais/sutarti/web/security.py`: `AuthPolicy.roles_file` (default
  `~/.chorais/roles.yaml`, `SUTARTI_ROLES_FILE` override); `OperatorAuthService`
  role resolution at login via RoleManager; unassigned-subject login refusal
  (403, truthful message); 9th security mechanism "authorisation" in
  `describe_security_mechanisms()`.
- `chorais/sutarti/web/api.py`: every non-exempt route gated via
  `Depends(require_permission(...))` matching `ROUTE_PERMISSIONS`;
  `/ws/live` session passed through (former `session=None` posture closed);
  `/api/security/policy` publishes `route_permissions` + `role_store`.
- `chorais/chorais/web/live/websocket.py`: `_check_permission` rewritten on
  the unified layer; `LIVE_CHANNEL_PERMISSIONS` incl. `executions` ->
  `runtime.read`.

### 13.2 Tests and evidence

- NEW `tests/unit/web/rbac/test_role_manager_x146.py` +
  `tests/unit/test_sutarti_operator_authorisation_x146.py` (WS3-AC-1..AC-7
  asserted by name): 41 passed.
- WS-1 suite updated (mechanism set + role-store hermeticity):
  27 passed.
- Aligned estates updated per AD-DA-02 Alignment Correction (viewer
  READ-class live-channel grants; `executions` channel classification;
  unauthorised-subscription dark tests re-anchored on roleless sessions):
  `tests/unit/web` + `tests/unit/distributed` all green.
- FULL `tests/unit` suite: 9984 passed, 1 skipped.
- Evidence: `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-EVIDENCE.md` +
  `WS3-test-output.txt` (69 passed combined run).

### 13.3 Defects found and fixed during the stream (AD-DA-02 Defect Remediation)

- `GET /api/presence/cluster` was registered twice on the origin; the
  ungated duplicate was unreachable dead code (Starlette matches in order).
  Removed; runtime response shape unchanged.
- Four HITL-2 presence REST reads were unclassified on the origin; now
  gated READ and entered in the published map.
- `executions` live channel was absent from the WS gate map, denying the
  origin's real execution-event channel; classified `runtime.read`
  (consistent with `GET /api/live/{channel}` = READ) — ALPHA-DEMO WS
  subscription test restored to green.
- `resolve_permission` accepted enum values but not enum-NAME spellings
  ("MONITOR"); uppercase fallthrough added (unknown still -> None = deny).

### 13.4 Deferrals (per authority guidance §12 Ruling 3)

- ~117 signature-broken off-origin call sites: DEFERRED -> P7 Surface
  Retirement (transitional surface; porting the unneeded).
- `envelope.caller_roles` retirement (D9): DEFERRED (off-origin).
- Registry `INDEX.md` DEMO-ALIGNMENT row: PARKED (Governance Preservation
  Opportunity; next registry-affecting act).

### 13.5 Posture

WS-3 implementation complete; acceptance criteria WS3-AC-1..AC-7 all have
runtime + test evidence. Burn-in NOT started — awaiting authority directive.
CAND-0146 remains DRAFT; promotion DEFERRED.

---

## 14. Manual UI Walkthrough Record — Operator Evidence (2026-11-24)

The Human Validation Note attached to the WS-1 Closure Authority
Determination (DEMO-AL:1-WS1-CLOSURE-01) specified a manual UI walkthrough
as Operational Confidence Evidence covering:

    Presence Login Flow
    Authenticated Runtime Access
    WebSocket Upgrade Behaviour

The operator executed this walkthrough against the live origin (sutarti
:8377, Presence surface :5173) and supplied the connection log. Recorded
findings:

### 14.1 Pre-login posture (governed, negative evidence)

All pre-authentication probes denied on the live origin:

- GET /auth/me, /api/personas, /api/clusters, /api/live/* -> 401
- WebSocket /ws/live -> 403 handshake rejection (repeated)

This is the governed posture functioning as designed (WS1-AC-1, WS1-AC-2),
observed live rather than only in suite evidence.

### 14.2 Post-login (positive evidence)

- POST /auth/login -> 200
- GET /api/runtime/summary, /api/runtime/artifacts -> 200
- WebSocket /ws/live -> accepted, connection open
- GET /api/live/runtime_summary, /api/live/artifacts -> 200 (sustained
  polling over multiple cycles)
- GET /api/runtime/artifacts/exec-s7-unit-1.json -> 200 (artifact content
  retrieval through the dashboard)
- GET /api/personas, /api/clusters, /api/registry/inspect -> 200

All three walkthrough objectives CONFIRMED: login flow, authenticated
runtime access, WebSocket upgrade. No finding contradicts the accepted
WS-1 evidence; the closure determination's reopen condition is not
triggered. WS-1 Operational Confidence Evidence: DISCHARGED.

### 14.3 Observed 404 inventory (truthful absence, dispositioned)

The walkthrough surfaced unmounted endpoints reached by orphaned Presence
pages:

| Endpoint | Disposition |
|---|---|
| GET /api/runtime/background | Deferred with transitional surface (P7 scope); not mounted on origin |
| GET /api/mesh/topology | DEMO-AL:4 Capability Alignment scope (mesh recovery); deliberately not mounted in DEMO-AL:1 |
| GET /api/mesh/chaos/stats, /scenarios, /events | DEMO-AL:4 Capability Alignment scope (chaos capability); deliberately not mounted in DEMO-AL:1 |

These 404s are Unknown-as-first-class behaviour (D4: capability not
mounted -> unavailable, not fabricated). No action taken in DEMO-AL:1;
recorded here as the live observable inventory for DEMO-AL:4 intake.

### 14.4 Evidence classification

- Class: Operator Evidence (Operational Confidence Evidence per
  DEMO-AL:1-WS1-CLOSURE-01).
- Source: operator-supplied sutarti connection log, 2026-11-24.
- Effect: WS-1 Human Validation Note discharged; no tranche state change.
  DEMO-AL:1 remains ACTIVE; WS-3 burn-in still awaits authority directive.

---

## 15. WS-3 Burn-In Authority Directive (verbatim authority act, 2026-11-24)

Recorded verbatim from authority. Directive ID:
`DEMO-AL:1-WS3-BURN-IN-01`.

```markdown
# WS-3 Burn-In Authority Directive
## DEMO-AL:1 Surface Alignment

**Directive ID:** DEMO-AL:1-WS3-BURN-IN-01
**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Stream:** WS-3
**Related Architecture:** CAND-0146-D1 (D9 Unified Authorisation)
**Authority Status:** APPROVED
**Date:** 2026-11-24

---

# Purpose

To authorise operational burn-in of the WS-3 Unified Authorisation Layer
following successful implementation, testing, and evidence generation.

This directive exists to gather:

    Operational Confidence Evidence

and validate that the implemented authorisation posture behaves correctly
on the live operator path.

This is not an implementation phase.

This is an evidence phase.

---

# Pre-Burn-In Position

Authority acknowledges:

    WS-3 Implementation:    COMPLETE
    WS-3 Test Suites:       PASS
    WS-3 Acceptance Evidence: PRESENT
    Regression Validation:  PASS
    Full Unit Suite:        PASS

The tranche may proceed to operational validation.

---

# Burn-In Objectives

The burn-in period shall validate:

    Authentication
        →
    Authorisation
            →
    Observation
                →
    Evidence

through actual operator workflows.

---

# BI3-1 — Positive Authorisation Path

Using the authenticated operator account:

Verify POST /auth/login returns 200 OK and results in:
    Role Resolution
    Session Creation
    Authorised Runtime Access

Evidence Required:
    HTTP Response
    Session Evidence
    Runtime Access Confirmation

---

# BI3-2 — Runtime Visibility

Verify authorised access to:
    Runtime Summary
    Presence Status
    Observability Endpoints

through the governed pathway.

Expected: HTTP 200 for permitted READ operations.

---

# BI3-3 — Live Channel Authorisation

Validate successful upgrade of /ws/live under an authenticated session.

Expected: HTTP 101.

Evidence must demonstrate:
    Authenticated Connection
    Successful Upgrade
    Execution Event Visibility

Particular attention shall be given to the `executions` channel identified
during implementation.

---

# BI3-4 — Security Policy Observability

Validate GET /api/security/policy returns evidence describing:
    Authentication
    Authorisation
    Permission Mapping
    Active Security Mechanisms

The returned description shall align with implemented behaviour.

---

# BI3-5 — Negative Authorisation Evidence

Demonstrate Authenticated does not imply Authorised.

Using a test role assignment or test subject:

Expected:
    HTTP 403
    Named Permission
    Structured Denial Detail

This burn-in objective directly validates: WS3-AC-7.

---

# BI3-6 — WS-1 Operational Confidence Closure

The previously deferred WS-1 operator walkthrough shall be captured during
this burn-in.

Required validation:
    POST /auth/login      200
    GET /api/runtime/*    200
    WebSocket /ws/live    101

Purpose: Operational Confidence Evidence for the WS-1 closure package.

No additional implementation work is required unless contradictory evidence
is discovered.

---

# Burn-In Evidence Requirements

Evidence shall be captured under Runtime / Operator / Governance /
Configuration Evidence and stored alongside existing WS3-EVIDENCE.md
artefacts.

---

# Reopen Conditions

WS-3 shall be reopened only if burn-in identifies:
    Authorisation Bypass
    Permission Misclassification
    Role Resolution Failure
    Evidence Contradiction
    Governance Violation

Non-material cosmetic observations shall not trigger reopening.

---

# Authority Position

    WS-3
    STATUS: BURN-IN AUTHORISED

    IMPLEMENTATION: COMPLETE
    TESTING: COMPLETE
    EVIDENCE: PRESENT

    NEXT TARGET: OPERATIONAL CONFIDENCE
    CAND-0146: REMAINS DRAFT
    ADR PROMOTION: DEFERRED

---

# Expected Outcome

Successful completion of this directive shall permit preparation of:
    WS-3 Closure Determination

and progression to the next authorised CAND-0146 work package within
DEMO-AL:1.

---

# Authority Disposition

    BURN-IN: APPROVED
    OPERATOR VALIDATION: REQUIRED
    IMPLEMENTATION CHANGES: NOT REQUESTED
    REOPEN DEFAULT: NO
    CLOSURE PREPARATION: AUTHORISED FOLLOWING SUCCESSFUL BURN-IN
```

Execution note: BI3-6's walkthrough component was captured on the live
operator origin and recorded at §14 (Manual UI Walkthrough Record); this
burn-in re-validates the same properties on the harness origin and
cross-references §14 as the operator-supplied evidence. BI3-5 uses the
Test Role Configuration per the §12 Test Subject Guidance (roles file
assigning the viewer role to the single credential path — no second
production operator).

---

## 16. Execution Record — WS-3 Burn-In Complete (2026-11-24)

Executed under DEMO-AL:1-WS3-BURN-IN-01 (§15). Evidence phase only; no
implementation changes to the authorisation layer.

### 16.1 Harness

`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-BURN-IN.py` — real
uvicorn-served origins on dedicated burn-in ports (:8793 primary admin
posture with real runtime hub + deterministic provider; :8794 negative
origin under a Test Role Configuration `roles: [viewer]`). Hermetic:
credential/policy/roles at tmp; `~/.chorais` untouched; trace persistence
real, redirected to tmp (AP-1).

### 16.2 Result: 20/20 checks passed

- BI3-1 (positive authorisation): login 200 status ok; roles resolved from
  the RoleManager (user.roles=["admin"], not hardcoded); session cookie
  model {session_id HttpOnly, csrf_token readable}; governed runtime access
  200.
- BI3-2 (runtime visibility): /api/runtime/summary, /api/presence,
  /api/presence/observability all 200 through the governed READ path.
- BI3-3 (live channel authorisation): authenticated /ws/live upgraded;
  REAL execution event on `executions` (frame exec_id == POST /api/execute
  exec_id, phase=started); polling fallback returns the real completed
  event with the real trace hash.
- BI3-4 (policy observability): /api/security/policy 200; mechanisms
  include authentication AND authorisation, all 9 traced;
  route_permissions published and matching Ruling 2
  (execute/execute/configure/admin_action); role_store deny_by_default
  true with resolved assignments.
- BI3-5 (negative authorisation, WS3-AC-7 live): authenticated viewer
  subject denied 403 with NAMED permission on all three classes
  (execute / configure / admin_action), structured detail carrying
  granted_permissions=[monitor, read] and effective_roles=[viewer];
  unauthenticated 401 vs viewer-200-on-READ distinction confirmed —
  Authenticated ≠ Authorised demonstrated live.
- BI3-6 (WS-1 operational confidence): login 200, GET /api/runtime/* 200,
  WS upgrade — re-validated on the harness origin; §14 operator log
  remains the operator-origin evidence.

### 16.3 Defect found during burn-in (harness, not platform)

First harness run: BI3-5 failed 3 checks — the negative origin was
constructed before SUTARTI_ROLES_FILE was re-pointed, so it correctly
loaded the default admin posture. Harness bug; the authorisation layer
behaved exactly as configured (authority follows configuration,
faithfully). Corrected; full re-run 20/20. No platform defect; no
implementation changes.

### 16.4 Reopen conditions: none triggered

Authorisation bypass / misclassification / role-resolution failure /
evidence contradiction / governance violation — none observed.

### 16.5 Evidence artefacts

- `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-BURN-IN.md` (evidence
  document)
- `WS3-BURN-IN.json` (machine evidence, 20 checks)
- `WS3-BURN-IN.log` (human log)

### 16.6 Posture

WS-3 burn-in COMPLETE and successful. Per the directive's Expected
Outcome, preparation of the WS-3 Closure Determination is authorised and
the next CAND-0146 work package within DEMO-AL:1 may be proposed to
authority. Awaiting authority direction. CAND-0146 remains DRAFT;
promotion DEFERRED.

## 17. WS-3 Closure-Draft Authority Direction (verbatim authority position, 2026-11-24)

The following direction was received verbatim from external authority and is
recorded without modification.

```text
Authority Direction
WS-3 Closure Draft

Approved.

Prepare:

WS-3 Closure Determination Draft

following the same structure used for:

DEMO-AL:1-WS1-CLOSURE-01

including:

Findings
Acceptance Criteria Assessment
Burn-In Assessment
Strategic Assessment
Disposition
Next Work Package Recommendation

Closure remains an external authority act.

Findings To Highlight

I would expect the closure draft to explicitly record:

F-1
One Authorisation Authority Established

All enforcement on the operator origin now flows through the target layer.

F-2
Session-Derived Authority Established

Roles originate from configuration.
Authority originates from the session.

F-3
Deny-By-Default Verified

Unknown subjects, unknown permissions and unassigned roles do not receive
inferred authority.

F-4
Authenticated ≠ Authorised Demonstrated

Live 403 evidence gathered for:
execute
configure
admin_action

permission classes.

F-5
Route Permission Mapping Observable

Security posture exposed through:
/api/security/policy

and validated during burn-in.

Next Candidate Work Package

Based on everything reported so far, the natural progression remains:

CAND-0146

P6
Burn-In Consolidation

then

P7
Retirement Readiness

rather than seeking another major implementation work package.

The reason is simple:

Authentication
    COMPLETE

Authorisation
    COMPLETE

Operator Origin
    EMERGING

The highest value activity now becomes proving:

The consolidated path is sufficient
for the demonstration.

rather than building additional layers.

Additional Review Item

During the P6/P7 preparation phase I would ask you to prepare a concise
inventory:

Still Served From Chorais Web

Already Served From Presence/Sutarti

Not Yet Migrated

Explicitly Not Ported

This inventory will be extremely useful during retirement decisions and
eventual ADR promotion review.

Authority Position
WS-3

IMPLEMENTATION:
    ACCEPTED

TESTING:
    ACCEPTED

BURN-IN:
    ACCEPTED

REOPEN CONDITIONS:
    NOT TRIGGERED

CAND-0146:
    REMAINS DRAFT

ADR PROMOTION:
    DEFERRED

NEXT ACTION:
    PREPARE WS-3 CLOSURE DETERMINATION DRAFT

FOLLOWING CLOSURE:
    PLAN P6/P7 CONSOLIDATION AND RETIREMENT READINESS
```

---

## 18. Preparation Record — WS-3 Closure Determination Draft + Migration Inventory (2026-11-24)

Executed per §17. Evidence-phase activity only; no implementation changes.

### 18.1 WS-3 Closure Determination Draft

`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-CLOSURE-DETERMINATION-DRAFT.md`
— structure mirrors DEMO-AL:1-WS1-CLOSURE-01's draft; disposition is PROPOSED
and takes effect only as rendered verbatim by recorded external authority.
Findings recorded exactly as specified (F-1..F-5). Acceptance table
WS3-AC-1..7 all MET against live observation. Burn-in assessment: 20/20,
reopen conditions NOT TRIGGERED, harness defect noted as harness-not-platform.
Next work package recommendation: P6 Burn-In Consolidation → P7 Retirement
Readiness, per authority rationale.

### 18.2 Migration Inventory

`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-MIGRATION-INVENTORY.md`
— the four-category inventory requested in §17, produced by a static
route-surface sweep (no code modified, nothing deleted — DA-R2). Summary:

```text
Still Served From Chorais Web:        9 surface groups (transitional)
Already Served From Presence/Sutarti: 16 routes + 5 WS channels + auth plane
Not Yet Migrated:                     9 surface groups
                                      (routed: P6 / DEMO-AL:4 / P7)
Explicitly Not Ported:                11 items
                                      (incl. WS-1 §4 + WS-3 §4 deferrals)
```

Key findings recorded in the inventory:

- `/api/runtime/background` and `/api/runtime/plugins` are consumed by
  Presence but 404 on the origin (observed in §14) — flagged as P6 decisions
  under D4 (port only if backed by real runtime state; otherwise render
  Unknown; a 404 is truthful, a fabricated payload is not).
- `/api/mesh/topology`, `/api/mesh/performance/*`, `/api/mesh/telemetry/*`
  are defined in chorais web but unmounted even there; `/api/stability/*`
  has no web layer anywhere (runtime logic only); `WS /api/chaos/events` has
  no backend route — all flagged DEMO-AL:4, with an explicit D6 gate on
  certification surfaces.
- `web/api/routing_endpoints.py` (`/api/distributed/*`) and
  `simulator/mesh_endpoints.py` are never-mounted orphans — recommended Not
  Ported.
- ~117 off-origin call sites → P7 (Ruling 3, unchanged); OAuth flows
  dispositioned at P7; registry INDEX.md row remains PARKED.

### 18.3 Posture

WS-3 closure draft and inventory prepared and annexed. Awaiting external
authority: the closure act itself. CAND-0146 remains DRAFT; promotion
DEFERRED. On closure, P6/P7 opening follows per §17.

---

## 19. WS-3 Closure Authority Determination (verbatim authority act, 2026-11-24)

The following determination was rendered verbatim by external authority and
is recorded without modification. Stored additionally as
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-WS3-CLOSURE-01.md`.

```text
DEMO-AL:1-WS3-CLOSURE-01
WS-3 Closure Authority Determination

Determination ID: DEMO-AL:1-WS3-CLOSURE-01
Programme: DEMO-ALIGNMENT
Tranche: DEMO-AL:1 Surface Alignment
Work Stream: WS-3
Related Architecture: CAND-0146-D1 (Draft)
Authority Status: APPROVED

PURPOSE

To determine closure status for WS-3 following successful implementation,
validation, evidence generation, and burn-in execution of the Unified
Authorisation Layer. This determination concludes execution activity
associated with:

CAND-0146
P3
Unified Authorisation Layer

and establishes the next authorised direction within DEMO-AL:1.

EVIDENCE REVIEWED

WS3-EVIDENCE.md
WS3-BURN-IN.md
WS3-BURN-IN.json
WS3-BURN-IN.log
WS3-test-output.txt
WS3-MIGRATION-INVENTORY.md

together with associated session records and tranche evidence.

FINDINGS

F-1 One Authorisation Authority Established
    Authorisation on the operator origin now flows through the target
    authorisation layer. Competing authority paths have not been introduced
    onto the operator origin.

F-2 Session-Derived Authority Established
    Role assignment originates from configuration. Runtime authority
    originates from the authenticated session. The previous hardcoded-role
    posture has been removed from the authoritative path.

F-3 Deny-By-Default Verified
    Burn-in evidence demonstrates: Unknown Subject → Denied; Unknown
    Permission → Denied; Unassigned Authority → Denied. No inferred
    authority behaviour was observed.

F-4 Authenticated Does Not Imply Authorised
    Live burn-in evidence confirms Authenticated remains distinct from
    Authorised. The following permission classes were denied correctly:
    EXECUTE, CONFIGURE, ADMIN_ACTION — with structured evidence returned to
    the caller.

F-5 Observable Authorisation Posture Achieved
    Authorisation behaviour is externally observable through
    /api/security/policy and aligns with: Published Mapping, Enforcement
    Behaviour, Burn-In Observation. This materially strengthens
    demonstration defensibility.

BURN-IN ASSESSMENT

Result: 20 / 20 Checks Passed.

Reopen Conditions Review: no burn-in evidence triggered Authorisation
Bypass, Permission Misclassification, Role Resolution Failure, Governance
Violation, or Evidence Contradiction. The single discovered issue was
classified Harness Defect, Not Platform Defect, and does not affect
acceptance.

ACCEPTANCE CRITERIA DETERMINATION

WS3-AC-1 MET
WS3-AC-2 MET
WS3-AC-3 MET
WS3-AC-4 MET
WS3-AC-5 MET
WS3-AC-6 MET
WS3-AC-7 MET

Authority therefore determines: All WS-3 Acceptance Criteria Satisfied.

MIGRATION INVENTORY ASSESSMENT

The migration inventory is accepted as the authoritative disposition
baseline for subsequent P6 and P7 planning. Particular note is made of:
Background Jobs, Plugin Views, Mesh Topology, Mesh Telemetry, Mesh
Performance, Stability Surfaces — which are now explicitly classified
rather than implicitly assumed.

TRUTHFULNESS ASSESSMENT

Authority specifically endorses the recorded interpretation:

404 → Truthful
Fabricated Payload → Not Truthful

Future P6 decisions shall preserve this posture. Unknown remains preferable
to fabricated certainty.

STRATEGIC ASSESSMENT

WS-3 completes the authority half of the governed operator estate. Within
DEMO-AL:1: WS-1 → Identity, WS-3 → Authority. Together they establish the
foundational conditions necessary for Single Operator Origin, Governed
Surface, Demonstrable Provenance, Truthful Runtime Exposure — as envisioned
by CAND-0146-D1.

CAND-0146 POSTURE

No change. Status: DRAFT. Promotion: DEFERRED. Ratification: External
Authority. Evidence Requirement: Continues. This determination shall not be
construed as ADR promotion.

DISPOSITION

Authority determines:

WS-3
STATUS: CLOSED
RESULT: SUCCESSFUL
ACCEPTANCE: APPROVED
BURN-IN: PASSED
REOPEN REQUIRED: NO
BLOCKERS: NONE

NEXT WORK PACKAGE DETERMINATION

The next authorised execution focus shall be:

CAND-0146
P6 Burn-In Consolidation
followed by
P7 Retirement Readiness

Implementation priority shall be driven by the migration inventory. Initial
decision candidates include: Runtime Background Jobs, Plugin Surfaces,
Presence Dependencies, Unknown Rendering Strategy — under DA-R1, DA-R2,
AD-DA-02 and the continuing requirement for Truthfulness, Provenance,
Authority, Evidence, Governability.

AUTHORITY CONCLUSION

WS-3 is accepted and closed.
DEMO-AL:1 remains ACTIVE.
Execution is authorised to proceed into P6 planning and consolidation
activities.

AUTHORITY DISPOSITION

WS-3: CLOSED
DEMO-AL:1: ACTIVE
CAND-0146: DRAFT
PROMOTION: DEFERRED
NEXT TARGET: P6 BURN-IN CONSOLIDATION
FOLLOWING TARGET: P7 RETIREMENT READINESS
```

---

## 20. Post-Closure Record — WS-3 CLOSED, P6 Planning Open (2026-11-24)

### 20.1 Posture transition

```text
WS-3:    CLOSED (successful; no reopen; no blockers)
WS-1:    CLOSED (unchanged)
DEMO-AL:1: ACTIVE
CAND-0146: DRAFT; promotion DEFERRED (external, evidence-time)
NEXT:    P6 Burn-In Consolidation — planning and consolidation
         activities authorised by DEMO-AL:1-WS3-CLOSURE-01
FOLLOWING: P7 Retirement Readiness
```

### 20.2 Governing baselines carried into P6

- `WS3-MIGRATION-INVENTORY.md` is the authoritative disposition baseline for
  P6/P7 planning (per the determination's Migration Inventory Assessment).
- Truthfulness ruling bound into P6: 404 → Truthful; Fabricated Payload →
  Not Truthful; Unknown preferable to fabricated certainty.
- DA-R1, DA-R2, AD-DA-02 admission rule, AP-1, DA-P1 remain in force.
- DEMO-AL:4-classified surfaces (mesh, chaos, telemetry, performance,
  stability, certification) are NOT to be ported within P6 — under P6 they
  may only receive truthful Unknown rendering, not capability wiring.
- Deferred items unchanged: 117 off-origin call sites → P7;
  `envelope.caller_roles` retirement deferred; registry INDEX.md row parked.

### 20.3 P6 planning proposal prepared

`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-WORK-PACKAGE-PROPOSAL.md` —
proposed work items (P6-W1..W5) and acceptance criteria (P6-AC-1..6)
covering the determination's four decision candidates (Runtime Background
Jobs, Plugin Surfaces, Presence Dependencies, Unknown Rendering Strategy).
Submitted to authority for direction before execution.

---

## 21. P6 Authority Determination (verbatim authority act, 2026-11-24)

The following determination was rendered verbatim by external authority and
is recorded without modification. Stored additionally as
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P6-OPEN-01.md`.

```text
DEMO-AL:1-P6-OPEN-01
P6 Authority Determination Package
DEMO-AL:1 Surface Alignment
Burn-In Consolidation and Truthful Surface Completion

Determination ID: DEMO-AL:1-P6-OPEN-01
Programme: DEMO-ALIGNMENT
Tranche: DEMO-AL:1 Surface Alignment
Related Architecture: CAND-0146-D1 (Draft)
Authority Status: APPROVED

CONTEXT

WS-1 and WS-3 have successfully established Identity and Authority on the
operator origin. P6 exists to determine whether the consolidated surface is
sufficient to become the authoritative demonstration surface. The objective
is not capability expansion. The objective is truthful exposure of capability.

D-1 BACKGROUND JOBS DISPOSITION

Unknown Rendering is the approved default disposition. Where the operator
origin does not possess a truthful runtime state surface for background
jobs: Render Unknown rather than Placeholder, Synthetic State, Estimated
State, Fabricated Payload. No new background-job runtime surface is
authorised under P6. Creation of a new truthful runtime surface constitutes
scope expansion and requires separate authority.

D-2 PLUGIN SURFACE DISPOSITION

Registry-Derived Plugin Catalogue is authorised. Where plugin information
already exists as Runtime State, Registry State, or Evidence State, a
READ-gated operator surface may be exposed. The following remain prohibited:
Plugin Simulation, Synthetic Plugin Status, Fabricated Runtime Capability,
Assumed Health States. Where no truthful state exists: Render Unknown.

D-3 ACCEPTANCE CRITERIA CONFIRMATION

The proposed P6 acceptance model is approved subject to the following
mandatory additions:

P6-AC-1: Every mounted value must resolve to Runtime, Governance, Evidence,
         or Unknown — and nothing else.
P6-AC-2: Every newly exposed route must satisfy ROUTE_PERMISSIONS and
         Security Policy Visibility simultaneously. No route may exist on
         the operator origin without both.
P6-AC-3: Unknown rendering is visually distinct from Error, Unavailable,
         Loading, Fabricated Data.
P6-AC-4: Migration inventory re-run completed.
P6-AC-5: No truthfulness violation introduced.
P6-AC-6: Operator walkthrough succeeds entirely through the consolidated path.

D-4 DEMO-AL:4 SURFACE BOUNDARY

Mesh, Chaos, Telemetry, Stability, Certification remain classified outside
P6 implementation scope. For DEMO-AL:1 these surfaces shall use Truthful
Unknown only. No capability wiring is authorised. No simulation is
authorised. No interim implementation is authorised. No
demonstration-specific façade is authorised.

ADDITIONAL RULING — TRUTHFUL 404 PRINCIPLE

Authority endorses the inventory finding: 404 is a valid truthful state. A
missing capability is preferable to a fabricated capability. Therefore 404
shall not automatically trigger implementation work. The first question is:
Should this capability exist on the operator origin? — not: How quickly can
it be ported?

P6 STRATEGIC GOAL

P6 is not Surface Completion. P6 is Truthful Surface Completion. The
distinction is critical. Success is achieved when an observer can no longer
distinguish between What Exists and What Is Displayed, because the two have
become the same thing.

EXECUTION AUTHORISATION

P6
STATUS: AUTHORISED
BACKGROUND JOBS: UNKNOWN BY DEFAULT
PLUGIN CATALOGUE: AUTHORISED
DEMO-AL:4 SURFACES: UNKNOWN ONLY
NEW CAPABILITY DEVELOPMENT: NOT AUTHORISED
TRUTHFUL 404: ACCEPTED
NEXT DELIVERABLE: P6 Consolidation Evidence Package

AUTHORITY DISPOSITION

P6: OPEN
EXECUTION: AUTHORISED
PRIMARY OBJECTIVE: TRUTHFUL SURFACE COMPLETION
SECONDARY OBJECTIVE: P7 RETIREMENT INPUT GENERATION
CAND-0146: DRAFT
PROMOTION: DEFERRED
```

---

## 22. Execution Record — P6 Opened, Implementation Commenced (2026-11-24)

Executed under DEMO-AL:1-P6-OPEN-01. The determination's AC set
(P6-AC-1..6) SUPERSEDES the proposal's AC set. Dispositions applied:

- P6-W1 Background Jobs → D-1: Unknown rendering; no backend surface; no
  new runtime capability.
- P6-W2 Plugin Catalogue → D-2: registry-derived, READ-gated
  `GET /api/runtime/plugins` on the origin (from the merged registry's
  `plugins` namespace — Registry State); per-plugin detail without truthful
  state renders Unknown; no simulation, no assumed health.
- P6-W3 Unknown Rendering Strategy → shared convention in Presence,
  visually distinct from error/unavailable/loading (P6-AC-3); applied to
  background, plugins detail, and DEMO-AL:4-classified surfaces (D-4:
  Truthful Unknown only, zero wiring).
- P6-W4 Consolidated burn-in harness (P6-BURN-IN.py) — full governed
  operator path incl. Unknown-path probes.
- P6-W5 Migration inventory re-run (P6-AC-4) + P7 retirement inputs.

Execution record continues in §23 following implementation.

## 23. Execution Record — P6 Implementation Complete, Burn-In Passed (2026-11-24)

Executed under DEMO-AL:1-P6-OPEN-01. All five work packages complete;
burn-in passed 19/19; evidence package assembled. Closure remains an
external authority act — DRAFT prepared only.

### P6-W1 Background Jobs (D-1)

- `presence/src/lib/api/background.ts` returns `SurfaceState<BackgroundJob[]>`;
  `BackgroundJobsPanel.svelte` renders `<SurfaceUnknown>` on the 404 path.
- Origin returns truthful `404 {"detail":"Not Found"}` for
  `/api/runtime/background` (live-verified, BI6-3-BACKGROUND-404). No
  runtime surface created (would be scope expansion — separate authority
  required per D-1).

### P6-W2 Plugin Catalogue (D-2)

- Backend: `plugin_catalogue()` helper + READ-gated `GET /api/runtime/plugins`
  in `sutarti/web/api.py` (registry-derived, merged-registry `plugins`
  namespace — Registry State only); `("GET", "/api/runtime/plugins"):
  Permission.READ` in `sutarti/web/authorisation.py`. Route + policy
  surface published simultaneously (P6-AC-2).
- Frontend: `lib/api/plugins.ts` (SurfaceState client);
  `PluginsPanel.svelte` renders the catalogue with a `catalogue` status
  badge — no Enabled/Disabled/health assertions (P6-AC-1);
  `lib/plugins/loader.ts` registers catalogue-only plugin metadata (empty
  ui/live) without invoking component loading, validation, or hot-reload;
  `routes/plugins/[plugin]` renders `<SurfaceUnknown>` for the absent
  detail surface (Truthful 404).
- **Truthful empty catalogue observation:** the development workspace's
  merged registry currently exposes zero `plugins`-namespace entries, so
  the live catalogue truthfully reports `count=0` (BI6-2). Classified
  truthful Registry State, not a defect (DA-P1).

### P6-W3 Unknown Rendering Strategy (P6-AC-3) — complete incl. W3b sweep

- Shared convention: `lib/api/surface.ts` (`SurfaceState<T>`,
  `fetchSurfaceState`, `SurfaceHttpError`) + `SurfaceUnknown.svelte`
  (dashed structural-steel panel, mono UNKNOWN badge — visually distinct
  from error/unavailable/loading/empty). Documented in
  `presence/DESIGN.md` §"Surface State Convention" (implementation
  documentation, not a protected-area act).
- Exemplar: `routes/mesh/+page.svelte` (D-4 surface).
- W3b follow-through sweep (completes the ~18 DEMO-AL:4-targeted pages;
  executed under the same authority, D-4 Truthful Unknown only):
  - Chaos (6 pages + `lib/chaos/adapter.ts` read methods — previously
    unguarded `.json()` on 404 bodies was the crash class observed live).
  - Performance + certification (4 pages + `lib/performance/adapter.ts`,
    `lib/performance/certification_adapter.ts`,
    `lib/performance/certification_stores.ts` — 404 rethrow only; all
    other failure paths unchanged) + `lib/mesh/adapter.ts` read methods +
    `routes/mesh/[node]`.
  - Stability (6 pages, direct-fetch → fetchSurfaceState; plain-JS script
    style preserved on the envelope pages).
- Production build (`vite build` → `chorais/web/static`) passes; served
  artifacts regenerated from the completed source.
- **Observation (not acted on):** `routes/darkmode/runtime` subscribes to
  a non-existent `WS /api/chaos/events` (no backend route anywhere — WS-3
  inventory §3). Connection failure renders a visible error, which is
  truthful (not fabricated); convention wiring there is optional polish —
  recorded for DEMO-AL:4 disposition.

### P6-W4 Burn-In (evidence phase)

- `P6-BURN-IN.py`: real uvicorn origins (:8795 primary default posture,
  :8796 negative Test Role Configuration viewer), hermetic estate, real
  hub + deterministic provider, real trace persistence redirected to tmp.
- **Result: 19/19 checks passed** (`P6-BURN-IN.{log,json,md}`). Objectives
  BI6-1..BI6-6 cover: governed-path regression, catalogue truthfulness,
  truthful-404 probes, live execution regression (real `executions` frame
  + trace hash), policy observability, viewer negative path (WS3-AC-7
  regression).

### P6-W5 Inventory Re-Run (P6-AC-4)

- `P6-MIGRATION-INVENTORY-RERUN.md`: Category 2 +1 route (plugin
  catalogue); Category 3 reduced 9 → 6 groups; Not-Ported/Not-Created
  records 11 → 13; P7 retirement inputs forwarded (superseded web plugin
  model, OAuth flows, deferred call sites unchanged).

### Test Evidence

- New: `tests/unit/test_sutarti_p6_surface_truthfulness_x146.py` — 13
  tests (P6-AC-2 gating/policy simultaneity; P6-AC-1/D-2 registry-projection
  exclusivity incl. forbidden-synthetic-field assertions; D-1/D-4/
  Truthful-404 paths; hermetic via registry-loader stub).
- Combined P6 + WS-3 authorisation + WS-1 security suites: **62 passed**
  (`P6-test-output.txt`).
- Full unit suite: **9997 passed, 1 skipped** (no regressions).

### Outstanding / Deferred

- P6-AC-6 manual Presence UI walkthrough — operational confidence
  evidence; failure reopens P6 only on material contradiction.
- Registry `INDEX.md` DEMO-ALIGNMENT row remains parked (Governance
  Preservation Opportunity — next registry-affecting act).
- ~117 off-origin call sites + `envelope.caller_roles` → P7 (unchanged).
- Next artefact: WS-1/WS-3-style **P6 Closure Determination DRAFT**
  prepared for external authority.

---

## 24. Preparation Record — P6 Closure Determination Draft (2026-11-24)

Prepared `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-CLOSURE-DETERMINATION-DRAFT.md`
per the DEMO-AL:1-P6-OPEN-01 next deliverable, mirroring the WS-3 closure-draft
structure (DEMO-AL:1-WS3-CLOSURE-01 precedent).

Content:

- **DRAFT framing:** the closure ACT is external; nothing herein self-authorises.
- **Findings F-1..F-6:** truthful surface completion achieved; plugin catalogue
  = Registry State only (8-key projection, zero synthetic fields, truthful
  `count=0`); truthful-404 posture holds origin- AND client-side; Unknown
  rendering now structural (`SurfaceState` convention, W3b sweep completed the
  ~18 DEMO-AL:4-targeted pages — supersedes inventory §4 item 5's
  follow-through note, inventory retained verbatim as point-in-time); DA-R2
  compliance preserved under migration pressure (nothing deleted, web surface
  unchanged, Not-Ported records 11 → 13); P6-AC-6 open as operational
  confidence evidence.
- **AC disposition:** P6-AC-1..AC-5 MET with evidence refs; P6-AC-6 OPEN
  (manual walkthrough — operator item).
- **Burn-in assessment:** 19/19; reopen conditions NOT TRIGGERED; no harness
  or platform defects (contrast WS-3's single BI3-5 harness defect);
  observations dispositioned without action (truthful empty catalogue;
  darkmode/runtime WS subscription → DEMO-AL:4; `/api/registry/local` hollow
  body → truthfulness-pass candidate).
- **Proposed disposition:** DRAFT — P6 CLOSED / RESULT SUCCESSFUL /
  P6-AC-6 OPEN-WALKTHROUGH / CAND-0146 unchanged DRAFT / promotion DEFERRED.
- **Next work package recommendation:** P7 Retirement Readiness, consuming
  `P6-MIGRATION-INVENTORY-RERUN.md` as the disposition baseline (superseded
  web plugin model, OAuth flows, ~117 call sites, `envelope.caller_roles`,
  `/api/registry/local` truthfulness pass, registry INDEX.md row parked).
- **Evidence index:** `P6-BURN-IN.{json,log,md,py}`, `P6-EVIDENCE.md`,
  `P6-MIGRATION-INVENTORY-RERUN.md`, `P6-test-output.txt`, the P6 unit suite,
  `presence/DESIGN.md` convention section, session-log §21–§23, this record.

Outstanding before authority presentation:

- **P6-AC-6 manual Presence UI walkthrough** (operator item): dashboard
  background/plugins panels, plugin-detail Unknown surface, mesh exemplar,
  chaos/performance/stability Unknown states, dashboard/data paths. Failure
  reopens P6 only on material contradiction.
- Presentation of this draft to external authority — never self-authorised.
  Authority act to be recorded verbatim in session-log on receipt; thereafter
  P7 planning opens.

---

## 25. P6 Authority Brief Received and Recorded (2026-11-24)

`P6-AUTHORITY-BRIEF.md` received and stored verbatim at
`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-AUTHORITY-BRIEF.md`.

Classification (as stated in the document):

```text
Non-Authoritative Evidence Summary
Purpose: Authority Review Companion for P6 Closure Determination
```

This is NOT an authority act. It is a review companion anticipating the
P6 closure review; it self-describes its Recommendation section as
expectation ("Authority review is expected to support: Closure Recommended")
subject only to P6-AC-6 completion. The closure ACT remains external and
unrendered.

Accuracy verification performed before recording (DA-P1): the brief's AC
posture (P6-AC-1..5 MET, P6-AC-6 OPEN), dispositions table (background /
plugin-runtime / mesh / chaos / stability / certification = Unknown; registry
INDEX row deferred; envelope.caller_roles and ~117 call sites → P7), plugin
catalogue Registry-State-only posture with truthful `count=0`, and
walkthrough scope all reconcile against `P6-EVIDENCE.md`, `P6-BURN-IN.md`,
`P6-MIGRATION-INVENTORY-RERUN.md` and
`P6-CLOSURE-DETERMINATION-DRAFT.md`. No divergence found.

The brief has been added to the closure draft's evidence index.

Sequence now pending:

```text
1. P6-AC-6 manual walkthrough (operator item)
2. Presentation of P6-CLOSURE-DETERMINATION-DRAFT.md +
   P6-AUTHORITY-BRIEF.md to external authority
3. Verbatim recording of the authority determination (§26)
4. P7 Retirement Readiness planning on closure
```

---

## 26. P6-AC-6 Manual Walkthrough — Operator Evidence Recorded (2026-11-24)

The operator performed the manual Presence UI walkthrough (P6-AC-6,
operational confidence evidence) and reported the outcome conversationally.
Operator statement recorded verbatim:

```text
"That seems to work fine"
```

Walkthrough scope per P6-EVIDENCE.md / P6-AUTHORITY-BRIEF.md: dashboard
background-jobs + plugins panels, plugin-detail Unknown surface, mesh
UNKNOWN exemplar, chaos/performance/stability Unknown surfaces, dashboard
and data paths through the consolidated origin.

Classification:

```text
P6-AC-6: SATISFIED (operational confidence evidence)
No material contradiction reported.
No reopen trigger under DEMO-AL:1-P6-OPEN-01 / closure-draft terms.
```

Note on record quality: the operator confirmation was brief and conversational;
it is recorded verbatim as given. A richer walkthrough record (surfaces
visited, observations per surface) may be supplied by the operator and would
be appended as supplementary operator evidence; its absence does not block
closure, per the standing classification of this item.

Effect on the package:

```text
P6-AC-1..AC-6:  ALL MET
P6 open items:  registry INDEX.md row (parked — Governance Preservation
                Opportunity) + recorded P7 deferrals only
Closure draft:  updated to reflect AC-6 completion (AC table, F-6,
                proposed disposition, evidence index)
Point-in-time artefacts (P6-EVIDENCE.md, P6-BURN-IN.md,
P6-AUTHORITY-BRIEF.md) retained verbatim; this record + the draft
supersede their AC-6 OPEN posture.
```

The P6 closure package is now complete and ready for presentation to
external authority. The closure ACT remains external — nothing herein
self-authorises.

---

## 27. P6 Closure Determination Receipt — PENDING VERBATIM DETERMINATION (2026-11-24)

The §27 Authority Determination Record frame was received from the programme
registry and is stored verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P6-CLOSURE-01.md`.

**RECEIPT STATE: PENDING VERBATIM DETERMINATION — P6 REMAINS OPEN.**

Truthfulness finding at receipt (DA-P1):

- §3 (Authority Determination) arrived containing the placeholder
  `> [INSERT AUTHORITY DETERMINATION VERBATIM]` with NO determination text.
- The record's own status line reads "FINAL UPON AUTHORITY ISSUE".
- §4 (Registry Interpretation: "Closure authority: GRANTED") therefore has
  NO operative basis yet. It is retained verbatim as received, not adopted
  as a finding.
- Recording the interpretation as operative without the determination it
  interprets would constitute the fabrication class DEMO-ALIGNMENT exists
  to eliminate. Not done.

What IS truthfully recordable from the frame:

- The authority package was presented (draft + brief + evidence + burn-in
  + session log §1–§26) — consistent with the actual state of those
  artefacts.
- The carried-forward items table matches the recorded deferrals exactly
  (CAND-0146 → Deferred; registry INDEX.md row → Parked; P7 activities →
  Future planning; optimisations → Non-blocking).
- A minor formatting defect in the transmitted carried-forward table was
  repaired at receipt with the repair noted in the stored file.
- Terminology note: the frame uses "Priority 6 (P6)" and "Programme
  Registry"; canonical identity is "P6 Burn-In Consolidation (CAND-0146
  P6)" within DEMO-AL:1. Mapping recorded; no reissue requested.

Companion instrument prepared (user-invited, non-effectual):

- `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-CLOSURE-ACT.md` — DRAFT
  execution instrument transitioning P6 from Authority Granted to Closed
  and Archived upon determination entry. Contains: effective closure
  declaration, baseline freeze table, archive placement, carried-forward
  items, P7 planning authorisation, and an effect record to be completed
  at effect. It authorises NOTHING until the verbatim determination is
  entered in §3.

Required to finalise:

```text
1. The verbatim authority determination text for §3 of
   AUTHORITY-DEMO-AL-1-P6-CLOSURE-01
2. On entry: preamble superseded, placeholder replaced verbatim,
   act becomes final
3. Session-log §28: P6-CLOSURE-ACT effect record
4. P7 Retirement Readiness planning opens
```

Until then: P6 remains OPEN (implementation complete, burn-in passed 19/19,
AC 1–6 MET, closure draft + brief presented, determination awaited).

---

## 28. P6 Closure Determination Entered — P6 CLOSED AND ARCHIVED (2026-11-24)

The verbatim authority determination **AD-P6-CLOSE-01** ("Priority 6 Closure
is APPROVED", EFFECTUAL UPON ISSUE) was received and entered verbatim into
§3 of `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P6-CLOSURE-01.md`.
The §27 pending-receipt preamble is superseded. Nothing was added, repaired,
or invented; the truncation was noted at the point it occurred.

Determination content (verbatim at the authority file):

- Findings 1–7: implementation complete; burn-in 19/19; AC-1..6 satisfied;
  F-6 discharged via operational confidence evidence, no contradiction;
  no blocking findings; deferred items recorded and non-blocking; record
  sufficient for a closure baseline.
- **Determination: P6 Closure APPROVED.** Authority granted to: close P6;
  freeze implementation baseline; freeze burn-in baseline; archive
  execution records; carry forward deferred items without prejudice;
  commence P7 Retirement Readiness planning.
- Conditions: none imposed; no further implementation required; future
  work against the P6 baseline requires a separate authority act.
- Transmission note: the "Effective Disposition" section arrived truncated
  after "Upon recording of this determination:". Operative sections are
  complete. Supplement to be supplied by authority if further text exists.

Execution performed (P6-CLOSURE-ACT effected, session-log §28):

- `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-CLOSURE-ACT.md`: DRAFT →
  EFFECTUAL; governing determination recorded; §7 effect record completed.
- Baselines frozen per the act §3: implementation, burn-in, evaluation,
  walkthrough, governance — all artefacts point-in-time, retained verbatim,
  never amended post-closure.
- Archive placement per the act §4 verified: authority act in programme
  history; P6 records retained in the active tranche evidence directory
  (DEMO-AL:1 remains OPEN — no archive/ relocation until tranche closure).
- Carried-forward items per the act §5, without prejudice: CAND-0146
  (DRAFT, promotion deferred); registry INDEX.md row (parked); ~117 call
  sites + `envelope.caller_roles` (P7); `/api/registry/local` hollow body
  (P7 truthfulness pass); OAuth flows (P7 decision); chorais web residual
  surfaces (P7 retirement evaluation); mesh/chaos/telemetry/performance/
  stability/certification (Truthful Unknown → DEMO-AL:4).

Resulting state:

```text
P6 BURN-IN CONSOLIDATION (CAND-0146 P6)
STATUS:    CLOSED AND ARCHIVED
RESULT:    SUCCESSFUL
BURN-IN:   PASSED 19/19
ACCEPTANCE: 6/6 MET
AUTHORITY: AD-P6-CLOSE-01 (verbatim at AUTHORITY-DEMO-AL-1-P6-CLOSURE-01)
REOPEN:    only by explicit reopen determination

DEMO-AL:1  ACTIVE
CAND-0146  DRAFT (promotion DEFERRED)
NEXT:      P7 RETIREMENT READINESS — planning AUTHORISED (AD-P6-CLOSE-01)
```

---

## 29. AD-P6-CLOSE-01 Received COMPLETE — §3 Determination Entered in Full (2026-11-24)

The complete authority determination AD-P6-CLOSE-01 was received — same ID,
same operative content as §28's entry, with the "Effective Disposition"
section completed and an explicit Authority Statement ("DETERMINATION:
APPROVED · END OF DETERMINATION").

Actions:

- §3 of `AUTHORITY-DEMO-AL-1-P6-CLOSURE-01.md` now holds the FULL
  determination verbatim. The transmission-truncation note is marked
  RESOLVED in the record-status preamble; the earlier gap was filled only
  by authority-supplied text — nothing was invented.
- Formatting note: §3 previously wrapped the determination in an outer
  fenced block, which the determination's own fenced disposition block
  would have broken at render. The outer wrapper was removed; the
  determination text itself is byte-identical to the authority supply.
- `P6-CLOSURE-ACT.md` status note updated: truncation resolved, no effect
  on the act (operative sections were complete at effect).
- Closure state unchanged and re-confirmed:

```text
P6 IMPLEMENTATION ........ COMPLETE
P6 BURN-IN ............... PASSED
P6 ACCEPTANCE ............ ALL MET
P6 FINDINGS .............. DISCHARGED
P6 AUTHORITY ............. GRANTED
P6 STATUS ................ CLOSED

DEMO-AL:1  ACTIVE
CAND-0146  DRAFT (promotion DEFERRED)
NEXT:      P7 RETIREMENT READINESS — planning AUTHORISED
```

§28 remains verbatim as the point-in-time execution record; this §29
completes the determination entry. Provenance chain for AD-P6-CLOSE-01:
§27 (pending receipt frame) → §28 (truncated operative entry + closure
executed) → §29 (complete entry, truncation resolved).

---

## 30. AD-P7-OPEN-01 Authority Disposition Received (verbatim, 2026-11-24)

The authority disposition **AD-P7-OPEN-01 — Preparation of P7 Work Package
Proposal** was received and stored verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-OPEN-01.md`.

Key content:

- P6 closed under AD-P6-CLOSE-01; P6 baselines frozen and governing.
- **Planning authority exists for P7. Implementation authority does not.**
- Zed directed to produce `P7-WORK-PACKAGE-PROPOSAL.md` — preparatory only.
- Required scope: WP-1 OAuth · WP-2 web residual surfaces · WP-3 call-site
  reconciliation (~117 baseline) · WP-4 `envelope.caller_roles` · WP-5
  `/api/registry/local` truthfulness · WP-6 registry INDEX.md reconciliation.
- Ten mandated deliverables; seven acceptance requirements; constraints:
  P6 baseline immutable; planning ≠ execution; recommendation ≠ approval;
  assumptions and evidence gaps must be identified.
- **DETERMINATION: PREPARE FOR REVIEW · NEXT AUTHORITY EVENT:
  AD-P7-REVIEW-01.** No execution authority granted.

---

## 31. Preparation Record — P7 Work Package Proposal Complete (2026-11-24)

`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-WORK-PACKAGE-PROPOSAL.md`
prepared under AD-P7-OPEN-01 — planning only, no implementation activity
performed, no artefact modified, no baseline touched.

Evidence pass conducted (static analysis only):

- **WP-3 verified exactly:** the ~117 baseline re-runs at **117 call sites
  across 13 files — zero variance**. Ownership: 24 mounted-on-chorais-web
  (chaos 13, stress 11) · 93 orphaned (never mounted anywhere, several with
  zero importers). None of the 13 files is imported by sutarti or any
  mounted origin path.
- **Dependency discovery (reshapes WP-2):** sutarti imports shared
  infrastructure from inside the chorais web package — `chorais/web/rbac`
  (unified enforcer: Permission, permissions_for_role_strings,
  FileRoleManager, RoleManager) and `chorais/web/live` (polling, websocket,
  events, manager, resilience). These are load-bearing dependencies of the
  governed security estate → retirement re-scoped to the surface layer, with
  S1 (retain shared libs in place) recommended over S2 (relocate).
- **WP-1 live coherence defect found:** Presence login page renders OAuth
  buttons UNCONDITIONALLY (`routes/login/+page.svelte` L118–147) wired to
  `/auth/login/{provider}` — routes that exist only on the transitional web
  layer and 404 on the authoritative origin. `set_oauth_config` is called
  only from `chorais/web/app.py`; the origin has no OAuth config path.
  Recommendation: retire-from-demo-surface (Alignment Correction).
- **WP-4 authority finding recorded:** `distributed/endpoints/execution.py`
  treats BODY-DECLARED roles as authoritative ("body-declared roles are
  authoritative; auth stub is fallback") — an authority-violation pattern,
  off-origin today, recorded as blocking on any future recovery.
- **WP-5 verified:** `/api/registry/local` returns `200 {"families": {}}`
  with in-code "Would populate" admission; ZERO Presence consumers
  (providers page uses `/api/registry/inspect` only). Recommendation:
  explicit unimplemented signal for DEMO-AL:1.
- **WP-6 confirmed:** `.fugue/programmes/INDEX.md` tracks 8 programmes;
  DEMO-ALIGNMENT absent. Recommendation: incorporate at the first
  recognised registry-affecting act (DEMO-AL:1 closure or AD-P7-REVIEW-01).
- Web app.py mount inventory completed: 13 surface groups; mounted stress
  and chaos have REAL engine backing (`mesh_stress_engine`, `stress_adapter`)
  → deferred to DEMO-AL:4 intake rather than retired.

Deliverables: all ten mandated sections present (Executive Summary,
Inventory Baseline, WP Catalogue, Risk Assessment R-1..R-7, Dependency
Assessment, Retirement Register RC-1..RC-15, Deferred Register DC-1..DC-8,
Sequencing Model (4 phases, auth plane retires last), Acceptance Criteria
P7-AC-1..9, Authority Decision Matrix D-A..D-G). Four evidence gaps and four
assumptions explicitly recorded. No implementation activity proposed as
approved.

State: proposal READY FOR PRESENTATION to authority (next event
AD-P7-REVIEW-01). CAND-0146 remains DRAFT; promotion DEFERRED.

---

## 32. AD-P7-REVIEW-01 Authority Determination Received (verbatim, 2026-11-24)

The AD-P7-REVIEW-01 determination was received and recorded verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-REVIEW-01.md`.

### Receipt checks (per §27/§29 discipline)

- Ending: complete — terminates `END OF DETERMINATION` after a full
  Determination section. No truncation.
- Placeholders: none (`[INSERT…]` absent).
- Sections: Authority Review · Decision Matrix D-A–D-H · Execution
  Authority · Conditions · P7-WP-7 · Determination — all present and
  internally complete.
- Code fences: none in the paste; no nesting risk.
- File integrity after write: 229 lines, 0 fences, determination text
  byte-faithful to the paste.

### Determination summary

STATUS: EFFECTUAL. The P7 Work Package Proposal is APPROVED.
Decision matrix rulings:

- **D-A OAuth** — option (a) approved WITH SCOPE RESTRICTION: retire from
  front-end/user-facing surface ONLY. Backend OAuth code and capability are
  NOT to be retired (indicates a future need not yet implemented end to end).
  Port-to-origin NOT authorised.
- **D-B Retirement scope** — S1 approved. `chorais/web/rbac` and
  `chorais/web/live` excluded from retirement scope; relocation (S2) not
  authorised.
- **D-C caller_roles** — option (a) approved: retires WITH the API surface,
  preserved where possible for later rewiring. Authority records the
  body-declared-roles finding as an unacceptable authority pattern; any
  future recovery must derive authority from session state.
- **D-D `/api/registry/local`** — option (b) approved: explicit unimplemented
  signal; truthful absence preferred; no functional implementation required.
- **D-E Registry INDEX.md** — option (b) approved: DEMO-ALIGNMENT row
  incorporated as part of the first registry-affecting activity arising from
  this determination. Parked omission DISCHARGED.
- **D-F Mounted stress/chaos** — option (a) approved: deferred to DEMO-AL:4
  intake; no retirement execution until that intake concludes.
- **D-G Orphaned call sites (93)** — SUPERSEDES the proposal recommendation:
  retirement DEFERRED pending P7-WP-7; only surfaces assessed as having no
  material demonstration/operational/architectural/strategic value proceed
  to retirement.
- **D-H (NEW)** — retirement shall not proceed solely on orphan status; the
  Authority requires a Capability Recovery Assessment before execution
  authority is granted for retirement of orphan capability domains.

### P7-WP-7 — Capability Recovery Assessment (mandated, planning)

New authority-mandated assessment. For each orphan capability domain
(telemetry, performance, mesh topology, certification, governance/provenance,
distributed execution, simulation infrastructure, supporting machinery):
determine demonstration value, operational value, implementation
completeness, effort-to-demonstrable, dependency complexity, governance
implications, retirement cost, recovery cost, and strategic alignment with
Chorais / Chord / Lattice. Output: a Capability Recovery Register
classifying each domain RETIRE / ARCHIVE / DEFER / COMPLETE AND INTEGRATE.

### Execution authority

Granted to prepare execution instruments implementing the approved rulings,
sequenced per the proposal model: (1) registry and evidence corrections →
(2) truthfulness corrections → (3) OAuth coherence correction → (4)
structured retirement cutover → (5) burn-in and verification after each
authorised phase. Presence wire contract protected throughout.

Conditions (binding): no shared-library relocation; no OAuth port-to-origin;
new dependency discoveries invalidating the inventory baseline trigger
authority review before execution continues; complete provenance trail for
retirement actions; burn-in evidence recorded for every phase.

### Programme interpretation

- The ruling on D-A narrows proposal recommendation (a): OAuth retirement is
  front-end-only; backend preserved. Recorded as binding interpretation.
- D-G + D-H insert P7-WP-7 as a GATE between phases (1)–(3) and full
  retirement cutover of orphan domains: phases 1–3 (registry/truthfulness/
  OAuth coherence) are executable now; orphan retirement awaits WP-7 output
  and a subsequent authority act.
- D-E discharges the parked INDEX.md omission at the first registry-affecting
  act — which per phase (1) is now.
- CAND-0146 remains DRAFT; promotion DEFERRED. ADR-RX-01 pause in force.

Next actions: prepare P7 execution instruments — Phase 1 registry
corrections (INDEX.md row per D-E), Phase 2 truthfulness corrections
(`/api/registry/local` explicit unimplemented signal per D-D), Phase 3 OAuth
front-end coherence correction (per D-A) — each with burn-in evidence; and
prepare the P7-WP-7 Capability Recovery Assessment for authority review.

---

## 33. Execution Record — P7 Phases 1–3 Complete (2026-11-24)

Executed under AD-P7-REVIEW-01 execution authority, per the approved
sequencing model (phases 1–3). Full evidence:
`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE1-3-EVIDENCE.md`.

### Phase 1 — Registry corrections (D-E)

- DEMO-ALIGNMENT row added to `.fugue/programmes/INDEX.md`
  OPEN · ACTIVE-TRANCHE; parked omission DISCHARGED.
- Registry storage defect discovered and repaired (content-preserving):
  the ALPHA-DEMO INTER-TRANCHE row was stored one character per line
  (~880 lines); rejoined to a single line (888 chars, asserted by script);
  no other corruption in the file. Repair script preserved at
  `P7-PHASE1-registry-repair.py`. Refresh 42 entered; programme count
  8 → 9; `_None._` placeholder note amended to remove the false claim
  (ECOS historical note preserved).
- Evidence class: governance. No runtime surface affected.

### Phase 2 — `/api/registry/local` truthfulness correction (D-D)

- `sutarti/web/api.py` `get_local_registry()` re-expressed: 501 with
  structured `not_implemented` signal (implemented=false, truthful node_id,
  D-D authority reference) replacing the `200 {"families": {}}` hollow
  body. Route remains READ-gated; security-policy visibility unchanged
  (P6-AC-2 preserved).
- Verification: unit regression 1273 passed; WS-1 suite 27 passed; P6
  harness re-run 19/19; targeted burn-in `P7-PHASE2-BURN-IN.py` 3/3
  (P7D2-1 authenticated 501 structured signal · P7D2-2 unauthenticated 401
  · P7D2-3 route visible in `/api/security/policy`). Harness JSON
  persisted.
- Harness defect honestly recorded: first harness run failed because the
  helper built a fresh CookieJar opener per call (authenticated check hit
  the unauthenticated path). Fixed in harness; endpoint unchanged.
  Classified harness defect, not platform defect (WS-3 precedent).

### Phase 3 — OAuth front-end coherence correction (D-A)

- `presence/src/routes/login/+page.svelte`: OAuth divider, Microsoft/
  Google buttons, `handleOAuthLogin`, `oauthError`, and `.oauth-*` styles
  removed; provenance comment cites D-A. Per D-A scope restriction:
  `presence/src/lib/api/auth.ts` OAuth client helpers PRESERVED unwired;
  all backend OAuth code/routes in `chorais/web` UNTOUCHED; no
  port-to-origin activity.
- Verification: Presence build PASS; rebuilt bundle written to the
  origin-served `chorais/web/static` (correction is live in the served
  asset); built-surface scan shows zero OAuth UI traces; P6 harness 19/19
  against the origin serving the rebuilt SPA.

### Determination-condition compliance

All five AD-P7-REVIEW-01 conditions satisfied (no shared-library
relocation; no port-to-origin; no new dependency invalidating the inventory
baseline; provenance trail complete — evidence record + repair script +
refresh 42 + in-code provenance comments; burn-in evidence per phase).

### Posture

```text
P7 PHASE 1 ............................. COMPLETE
P7 PHASE 2 ............................. COMPLETE
P7 PHASE 3 ............................. COMPLETE
P7 PHASE 4 (retirement cutover) ....... GATED on P7-WP-7 + authority act
                                        for orphan domains (D-G/D-H)
P7-WP-7 Capability Recovery Assessment  NEXT (mandated, planning)
CAND-0146 .............................. DRAFT; promotion DEFERRED
```

Phase 4 scope note for planning: D-B/D-C authorise web-surface retirement
(S1, surface layer only, caller_roles retires with surface), but D-G/D-H
gate retirement of the 93 orphaned call sites (most of which live in the
orphan estate) on P7-WP-7 output. The interplay must be presented to
authority in the WP-7 package before any cutover execution.

---

## 34. P7-WP-7 Commissioning Act Received (verbatim, 2026-11-24)

The P7-WP-7 COMMISSIONING ACT was received and recorded verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-WP7-COMMISSION-01.md`.

Receipt checks: ending complete (`END OF ACT` after a full DETERMINATION
block); no placeholders; sections complete; no code fences; file integrity
verified after write.

Determination: COMMISSIONED — ASSESSMENT ONLY. No implementation authority,
no retirement authority. Eight domains under review (WP7-D1 Distributed
Execution · D2 Telemetry & Monitoring · D3 Mesh Topology · D4 Performance ·
D5 Chaos Engineering · D6 Stress Testing · D7 Governance & Provenance ·
D8 Certification & Simulation); 11 scoring criteria (1–5); required output
`P7-WP-7-CAPABILITY-RECOVERY-ASSESSMENT.md` with per-domain classification
RETIRE / ARCHIVE / DEFER / COMPLETE-AND-INTEGRATE and the authority
question ("would we intentionally build it as part of Alpha?") answered for
every domain. Next authority event: AD-P7-WP7-REVIEW-01.

Assessment evidence-gathering commenced (static analysis only; no code
modified). Deliverable to be presented to authority; no implementation
changes.

---

## 35. Execution Record — P7-WP-7 Capability Recovery Assessment Complete (2026-11-24)

The commissioned deliverable is complete and recorded at
`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-WP-7-CAPABILITY-RECOVERY-ASSESSMENT.md`
(479 lines). It is presented to the user for onward authority review at
AD-P7-WP7-REVIEW-01.

### Method

Four parallel read-only static-analysis passes (no code modified, no
baselines touched) covering distributed execution; telemetry/mesh;
chaos/stress; and performance/governance/certification/simulation. Evidence
grounded in file inventories (LOC), mount and import analysis,
completeness greps, test-coverage enumeration, and dependency/reverse-
dependency mapping, with file/line citations per domain.

### Inventory correction (recorded for authority)

The P7 proposal attributed mounted chaos/stress surfaces to
`chorais/web/chaos/` and `chorais/web/stress/`; corrected locations are
`chorais/chaos/chaos_endpoints.py` and `chorais/stress/stress_endpoints.py`,
mounted at `chorais/web/app.py:93–100`. Path-labelling correction only; the
WP-3 count baseline (117 total; 24 mounted; 93 orphaned) is unaffected. No
baseline rewrite performed.

### Recommended classification register

| Domain | Classification | Score |
|---|---|---|
| WP7-D1 Distributed Execution | RETIRE (planner/envelope concepts ARCHIVE-optional) | 24 |
| WP7-D2 Telemetry & Monitoring | DEFER → DEMO-AL:4 | 38 |
| WP7-D3 Mesh Topology | DEFER → DEMO-AL:4 | 31 |
| WP7-D4 Performance | DEFER → DEMO-AL:4 | 27 |
| WP7-D5 Chaos Engineering | DEFER → DEMO-AL:4 | 26 |
| WP7-D6 Stress Testing | DEFER → DEMO-AL:4 | 25 |
| WP7-D7 Governance & Provenance | COMPLETE-AND-INTEGRATE (separate authority required) | 38 |
| WP7-D8 Certification & Simulation | RETIRE (provider cert engine ARCHIVE-optional) | 20 |

Retirement recommended only where estates are truthfulness-negative or
authority-unsafe — not merely unmounted. Retirement of D1 and D8 removes
the largest concentrations of the dead `enforce_permission(envelope, string)`
signature. Six authority decision points are enumerated in the deliverable
(§7) for AD-P7-WP7-REVIEW-01, including confirmation that the D-B/D-C
web-surface cutover may proceed independently of the D2–D6 deferrals.

### Posture

Assessment only. No implementation changes, no retirement executed, no
baseline modified. Next authority event: AD-P7-WP7-REVIEW-01.

---

## 36. AD-P7-WP7-REVIEW-01 Authority Determination Received (verbatim, 2026-11-24)

The AD-P7-WP7-REVIEW-01 determination was received and recorded verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-WP7-REVIEW-01.md`.

Receipt checks: ending complete (`END OF DETERMINATION` after a full
DETERMINATION block); no placeholders; all eleven rulings present; no code
fences; file integrity verified after write (306 lines; 11 `Ruling R-`
headers; 14 top-level headers).

### Determination summary

The assessment satisfies the commissioning requirements. Recovery value
shall not be judged by mount status alone (unmounted ≠ valueless), but
code bearing fabricated execution claims, fabricated state, or competing
authority pathways shall not be preserved solely because it exists.

Rulings:

- **R-1** Inventory correction accepted; 117/24/93 baseline unaffected; no
  rewrite.
- **R-2** D1 Distributed Execution: **RETIRE**; planner, scheduler and
  stability-envelope-propagation concepts **ARCHIVED FOR FUTURE REFERENCE**;
  execution endpoint estate not authorised for recovery.
- **R-3** D2 Telemetry: **DEFER → DEMO-AL:4** (binding conditions: governed
  origin authoritative; no fabricated telemetry; surface existing truthful
  signals). Noted high-value Alpha capability.
- **R-4** D3 Mesh Topology: **DEFER → DEMO-AL:4**; Lattice-aligned strategic
  capability; recovery subject to topology-authority ratification, real-data
  sourcing, governed authorisation; no simulator-fed topology mounted.
- **R-5** D4 Performance: **DEFER → DEMO-AL:4**; derive exclusively from
  recorded runtime evidence; mock/fabricated pathways excluded.
- **R-6** D5 Chaos: **DEFER → DEMO-AL:4**; labelled simulation demonstrations
  may carry substantial value; recovered capability must visibly distinguish
  simulated / observed / measured events.
- **R-7** D6 Stress: **DEFER → DEMO-AL:4**; demonstration-positive; prefer
  real-load execution paths.
- **R-8** D7 Governance & Provenance: **COMPLETE-AND-INTEGRATE**; highest-
  value capability; recovery authorised in principle, implementation
  authority NOT granted by this act; successor act to define scope,
  exposure boundaries, read-only guarantees, provenance controls; execution
  home = dedicated work package under **Demonstration Provenance
  Integrity** (not coupled to DEMO-AL:4 intake).
- **R-9** D8: simulator **RETIRE**; provider certification engine
  **ARCHIVE**; no simulator-fed certification recovery; evidence-backed
  certification blocked on D7 delivery.
- **R-10** D2–D6 deferrals to DEMO-AL:4 confirmed; all P7-WP-7
  preconditions adopted as binding authority conditions.
- **R-11** Phase-4 interplay confirmed: D-B and D-C scopes remain valid;
  deferrals do not block cutover; D1/D8 retirement scope defined by this
  determination. Phase-4 preparation may proceed; execution subject to
  explicit execution instruments.

Strategic finding recorded: strongest trajectory = Governance & Provenance
→ Telemetry & Monitoring → Mesh/Fabric Visualisation → Chaos & Stress
Demonstration → Performance Evidence.

### Next authority events

P7-PHASE4-EXECUTION-AUTHORITY-01 and/or DPI-WP-1-COMMISSION-01.

### Programme interpretation

Two execution threads now exist:

1. **P7 Phase 4** — retirement cutover per D-B (web surface layer,
   excluding `chorais/web/rbac` + `chorais/web/live`), D-C (caller_roles
   retires with surface), R-2 (D1 estate retire + concept archive), R-9
   (simulator retire + provider cert engine archive). Zed to draft the
   execution instrument for authority issuance; no retirement executed
   before P7-PHASE4-EXECUTION-AUTHORITY-01.
2. **DPI** — a dedicated Demonstration Provenance Integrity work package
   (D7) awaits its own commissioning act; not initiated under DEMO-AL:1
   authority until commissioned.

AD-P7-REVIEW-01 Conditions 1–5 remain binding through phase 4 (no shared-
library relocation; no OAuth port-to-origin; new-dependency discovery →
authority review; provenance trail; burn-in per phase). CAND-0146 remains
DRAFT; promotion DEFERRED.

---

## 37. Preparation Record — P7 Phase 4 Execution Instrument Drafted (2026-11-24)

Per R-11 ("Phase-4 preparation may proceed. Execution remains subject to
explicit execution instruments"), the phase-4 execution instrument draft
was prepared and recorded at
`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE4-EXECUTION-INSTRUMENT.md`
(205 lines). It is presented for authority issuance at
P7-PHASE4-EXECUTION-AUTHORITY-01. **No execution has occurred under this
instrument.**

### Scope drafted

- **D-B (S1):** web surface layer — runtime/health/auth-session/live-
 duplicate routes and SPA duplicate mount retired; `chorais/web/static/`
 untouched (origin serves the same build); shared `web/rbac` + `web/live`
 machinery protected (sutarti import scan re-verified).
- **D-C (a):** `caller_roles` retires with `chorais/distributed/`; dormant
  field in `web/security/envelope.py` recorded as residual completing at
  DEMO-AL:4 intake (envelope machinery coupled to deferred stress/chaos).
- **R-2 (D1):** distributed estate RETIRE (~7,144 LOC + 17 test files);
  planner/scheduler/stability-envelope-propagation ARCHIVED to
  `archive/P7/distributed-concepts/` with basis README.
- **R-9 (D8):** simulator RETIRE (~820 LOC + 2 test files); provider
  endpoint HTTP skins RETIRE (30 orphaned, broken-auth sites); provider
  certification engine ARCHIVED to `archive/P7/provider-certification-
  engine/` (evidence-backed certification blocked on D7).

### Out of scope (explicit)

Stress/chaos mounted surfaces + envelope machinery + AuthMiddleware
(deferred per D-F/R-10); `sutarti/`; `presence/` (wire contract byte-
identical); OAuth backend (preserved per D-A).

### Staging and acceptance

Three stages (4a orphan/estate cutover → 4b duplicate-route cutover → 4c
inventory reconciliation), each with burn-in; eight acceptance criteria
(PH4-AC-1..8) including provenance trail, archive existence, origin-serving
verification (WS-1 27 / WS-3 / P6 19/19), deferred-surface integrity,
static-dir integrity, and inventory residuals limited to recorded
deferrals.

### Decision point flagged

DP-PH4-1: `chorais/runtime/chaos/{partition,governance}_endpoints.py` (16
orphaned sites) — recommended DEFER with D5 to DEMO-AL:4; default if the
determination is silent is DEFER.

### Posture

Preparation only. No retirement executed. Next authority event:
P7-PHASE4-EXECUTION-AUTHORITY-01.

---

## 38. AD-P7-PHASE4-COMPOSITE-01 Authority Determination Received (verbatim, 2026-11-24)

The phase-4 composite determination was received and recorded verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-PHASE4-COMPOSITE-01.md`.

Receipt checks: ending complete (`END OF DETERMINATION`); no placeholders;
all ten sections present; code fences balanced (6 markers, 3 blocks); file
integrity verified after write (281 lines).

### Determination summary

FM-M7 Fugue-Fast composite act: execution authority, acceptance criteria,
burn-in requirements and closure conditions combined into a single act,
adopting the drafted P7-PHASE4-EXECUTION-INSTRUMENT as its scope basis.

- **Stage 4A approved:** D1 retirement; D8 simulator retirement; provider
  endpoint skins retirement; orphan web/mesh retirement; archive creation
  for planner, scheduler, stability-envelope-propagation concepts and the
  provider certification engine. Recovery/mounting of retired distributed
  endpoints and simulator-fed certification NOT approved.
- **Stage 4B approved:** duplicate runtime/health/auth-session/live surface
  retirement and duplicate SPA mount retirement, with origin-served
  surfaces authoritative and verified throughout.
- **Stage 4C approved:** inventory re-run, retirement-readiness statement,
  residual verification, closure evidence. Expected residual: deferred
  stress/chaos surfaces + associated deferred recovery assets.
- **DP-PH4-1 ruled DEFER** — the 16 orphaned runtime-chaos endpoint sites
  are untouched in Phase 4 (consistent with D5 / DEMO-AL:4 ownership).
- **Eight binding acceptance criteria PH4-AC-1..8** adopted (provenance
  trail; archives created and recorded BEFORE retirement; no deferred-
  estate modification; origin operational; WS-1/WS-3/P6 suites passing;
  wire contract byte-identical; expected inventory residual; no
  truthfulness regression).
- **Burn-in after each stage** (may combine if attributable). Failures
  recorded.
- **Authority-by-exception** defined: no further review if scope unchanged,
  all ACs pass, burn-in passes, variance explained, no new truthfulness
  concern; review required on AC failure, new routes, recovery work,
  deferred-estate modification, or unsatisfiable provenance.
- **FM-M7 Automatic Completion Clause:** on full pass, P7 PHASE 4 =
  COMPLETE without successor determination; executor authorised to record
  completion/acceptance/closure evidence, update programme state, and
  prepare DEMO-AL:1 retirement-readiness outputs.
- Closure conditions: final inventory reconciliation; retirement evidence
  package; archive register; acceptance record; completion record — the
  resulting record becomes the authoritative retirement baseline.
- Strategic trajectory reaffirmed (Governance & Provenance → Telemetry →
  Mesh/Fabric → Chaos & Stress → Performance); D7 proceeds only through a
  dedicated authority vehicle.

Disposition: EXECUTION AUTHORITY GRANTED; COMPLETION AUTHORITY DELEGATED
UNDER FM-M7. Next authority event: DPI-WP-1-COMMISSION-01 (or exception-
triggered review).

Execution of Stage 4A commenced under this determination.

### Mid-execution authority refinement (recorded 2026-11-24)

Following initial Stage 4A deletion of the retiring estates, the Programme
Authority refined the retirement mechanics: retired items shall be
**archived in full rather than deleted** — reinstated from git and moved to
`archive/DEMO-ALIGNMENT/` at mirrored repository paths, preserving
reinstatement capability and development context. Guiding statement
recorded verbatim:

> Aligning for the demo should not make the system appear cleaner not
> functionally weaker.

This refinement is consistent with the R-2 preservation posture (ARCHIVED
FOR FUTURE REFERENCE rather than permanently discarded) and extends it to
the full retirement register. `archive/` is an established repository
pattern (retired RET-1 estate copies) and is excluded from pytest
collection via `norecursedirs` in `pyproject.toml`.

### Refinement execution record

- 78 files reinstated verbatim via git restore and moved under
  `archive/DEMO-ALIGNMENT/` at mirrored paths: `chorais/distributed/`,
  `chorais/simulator/`, `chorais/providers/*_endpoints.py` (4 skins),
  `chorais/web/{api,mesh endpoint files,plugins/,plugin_metadata.py,
  plugin_ui_service.py,routes/auth_stub.py}`, and the 26 associated test
  files under mirrored `tests/unit/…` paths.
- `archive/DEMO-ALIGNMENT/README.md` written: disposition register,
  non-retired exclusions, reinstatement guidance (governance-act
  requirement, known hazards from P7-WP-7 evidence), provenance statement.
- Live-tree amendments stand (mesh `__init__` no longer exports a router;
  routes `__all__` emptied with provenance note); sanity import check
  passed for `chorais.web.mesh`, `chorais.web.routes`, `chorais.web.app`,
  `chorais.providers.certification`.
- Companion `archive/P7/` concept extracts (planner/scheduler/
  envelope-propagation, provider certification engine) retained as created
  earlier in the stage.
- Stage 4A burn-in not yet executed; to follow.

---

## 39. Execution Record — Stage 4A Close-Out: Planner/Scheduler Archive Completion (2026-11-24)

### Trigger

Static import-coupling sweep (no test execution) during Phase-4 close-out
found the four planner/scheduler concept files still in-tree although
Stage 4A had created their `archive/P7/distributed-concepts/` copies and
the instrument §2.3 mandated their ARCHIVE disposition. The interim
execution pass had left the originals in-tree as dormant code (recorded
as such in the archive README at the time).

### Actions

1. Verified all four archive copies byte-identical to the in-tree
   originals (`diff`): `chorais/routing/distributed_planner.py`,
   `chorais/routing/distributed_scheduler.py`,
   `chorais/runtime/distributed_planner.py`,
   `chorais/runtime/distributed_scheduler.py`.
2. Verified zero live importers of the four modules (source scan across
   `chorais/`, `sutarti/`, `tests/`). Both modules' imports of the retired
   `chorais.distributed` estate had been ImportError-guarded; no caller
   depended on either branch.
3. Removed the four in-tree originals (`git rm`) — completing the §2.3
   archive action; archive copies under `archive/P7/distributed-concepts/`
   are now the authoritative preservation (PH4-AC-1 provenance trail:
   copy-identity verification + git history).
4. Archived the two estate-coupled test files with their estate
   (`tests/unit/runtime/test_routing_{planner,scheduler}_x27.py` →
   `archive/P7/distributed-concepts/tests/unit/runtime/`, mirrored paths),
   under the estate-coupled test rule: their subject was dormant unmounted
   capability, and green tests over unmounted capability would constitute
   fabricated assurance (DA-P1 analogue at the test layer).
5. `archive/P7/distributed-concepts/README.md` corrected to record actual
   final state (originals removed, tests archived, completion note) and a
   residual recorded against
   `chorais/runtime/distributed_routing_endpoints.py` (orphan APIRouter
   skin, not named in the instrument, left in place; its import now depends
   on archived modules; never imported by live code or collected tests;
   disposition candidate for DEMO-AL:4 intake or successor authority note).

### Out-of-scope guard

`chorais/runtime/distributed_routing_endpoints.py` and
`chorais/routing/distributed_router.py` were NOT retired: neither is named
in the instrument §2.3 retire/archive lists. No scope expansion occurred.

### Targeted verification

- `tests/unit/test_distributed_router_x27.py`,
  `tests/integration/test_distributed_routing_flow_x27.py`,
  `tests/golden/test_distributed_routing_golden_x27.py`,
  `tests/dark/test_distributed_routing_dark_x27.py`: 68 passed (retained
  routing machinery unaffected).
- `tests/unit/runtime` + `tests/unit/web`: 842 passed.

---

## 40. Execution Record — Phase-4 Close-Out: Estate-Coupled Integration Test Disposition and Final Full-Suite Classification (2026-11-24)

### Static classification (bucketing, no full-suite execution)

All in-tree test files were classified against the retired estates by
import analysis (not by executing the full suite):

- Five `tests/integration/test_auth_*_x27.py` files: exercise the legacy
  `chorais.web.app` duplicate auth-session surface retired under Stage 4B
  (observed 404-vs-401 failures against retired routes). The retained auth
  machinery is separately covered by `tests/unit/test_auth_*.py`.
  → **ARCHIVED WITH ESTATE** (`archive/DEMO-ALIGNMENT/tests/integration/`,
  mirrored paths).
- `tests/integration/test_web_{standalone,embedded}_x27.py`: every test in
  both files asserts HTTP 200 against routes retired under Stage 4B
  (duplicate runtime/health/auth surfaces; admin login → 404). →
  **ARCHIVED WITH ESTATE** (same destination).
- `tests/unit/test_alpha_demo_02_operator_live.py`: hybrid — single test
  (`test_web_app_live_router_paths`) imported the archived
  `chorais.web.live.routes`; the remainder exercises sutarti machinery.
  → **AMENDED IN PLACE**: retired test function removed, replaced by a
  provenance comment recording the Stage 4B retirement and noting that
  live-channel paths are exercised against the sutarti origin by
  superseding tests in the same file.
- False positives ruled out (no action):
  `tests/test_hitl_3_batch_e_web_api_errors.py` (string-literal provider_id
  only), `tests/unit/runtime/fastlane/test_fastlane_caches_x30.py`
  (imports `chorais.runtime.fastlane.plugin_metadata` — a different,
  retained module), `tests/unit/test_discovery_security_gate_golden_x74.py`
  and `tests/unit/test_user_runtime_plugins_x27.py` (name/attribute
  collisions only), `tests/unit/test_release_manifest_x31.py` and
  `tests/unit/test_drift_detection_framework_x28.py` (string-literal
  envelope fields only).
- `archive/DEMO-ALIGNMENT/README.md` register extended with the seven
  archived integration test files and the close-out provenance note.

### Targeted verification (pre full-suite)

- Amended file + 8 retained auth unit files: 120 passed.
- x146 governance suites (WS-1 security, WS-3 authorisation, P6 surface
  truthfulness, role manager): 82 passed.
- `tests/test_hitl_2_batch_g_unification.py` (mocked `create_app`; retained
  `web.unified` config machinery): 24 passed.
- Retained routing machinery: 68 passed. `tests/unit/runtime` +
  `tests/unit/web`: 842 passed. Manifest/drift suites: 97 passed.

### Final full-suite classification (Stage 4C inventory input)

`FASTLANE_SLA_SEC=8 python -m pytest tests/ -q --ignore=tests/results`
(full output: `/tmp/al1-phase4-final2.txt`):

```text
18580 passed
   26 skipped
   91 failed
  1421 subtests passed
```

All 91 failures are the two recorded PRE-EXISTING clusters; zero
Phase-4-induced failures remain:

- 89 subtest failures in `tests/mvp/test_xm8_lockdown.py` (frozen-manifest
  hash mismatches; `chorais/execution/*` untouched by the cutover).
- 2 failures in `tests/test_hitl_3_batch_m_provider_contract.py`
  (message-mismatch; `chord/` carries pre-existing working-tree edits
  unrelated to this cutover).

Pre-cutover comparison: the Phase-4 cutover introduced no new failure
clusters; the earlier intermediate run's unclassified ~53 failures are
dispositioned as the archive moves above (their subject estates were
retired) — no retained-estate regression was found.

### PH4-AC posture at close-out

PH4-AC-1 (provenance trails): satisfied (git history + archive copies +
copy-identity verification). PH4-AC-2 (archives before retirement):
satisfied (interim gap now closed). PH4-AC-3 (no deferred estate
modified): satisfied (`chorais/chaos/`, `chorais/stress/`, runtime-chaos
endpoints untouched). PH4-AC-4 (origin serving operational): satisfied
(Stage 4B live probe: stress/chaos 200, retired routes 404, truthful /api
metadata). PH4-AC-5 (WS-1/WS-3/P6 suites passing): satisfied (82/82 x146).
PH4-AC-6 (presence wire contract): untouched (`presence/` not modified in
this close-out). PH4-AC-7 (inventory reconciliation): pending — Stage 4C
call-site re-run to follow. PH4-AC-8 (no truthfulness regression):
satisfied (no fabricated capability re-entered the tree; archived tests
preserve honest red posture for their estates).

---

## 41. P7-PHASE4-COMPLETION-BUNDLE-01 Commissioning Act Received and Executed (2026-11-24)

### Receipt

The commissioning act P7-PHASE4-COMPLETION-BUNDLE-01 was received and
recorded verbatim as presented (Status: COMMISSIONED; Determination Sought:
NONE; Authority Required: NONE UNLESS EXCEPTION TRIGGERED). It commissions
the Phase-4 completion bundle — inventory reconciliation, evidence
consolidation, acceptance verification, completion recording — under the
FM-M7 completion delegation of AD-P7-PHASE4-COMPOSITE-01. No new retirement,
recovery, or implementation scope was introduced.

### Execution Record (Activities A–D)

All four commissioned deliverables produced in
`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/`:

- `P7-PHASE4-INVENTORY-RERUN.md` (Activity A): re-ran the WP-3 methodology
  (`grep 'enforce_permission(envelope,'`, live tree, archive excluded).
  Result: 117 → 40 call sites / 4 files, zero variance — the 77 retired
  sites reconcile exactly against the WP-3 per-file baseline. Residual: 40
  sites, all attributed (chaos 13, stress 11 mounted per D-F/R-10;
  runtime-chaos 16 orphaned per DP-PH4-1 DEFER) — all DEMO-AL:4 deferred
  recovery scope. Coupled scans: zero live `caller_roles` body-authority
  sites (dormant envelope field + middleware wiring retained, retiring at
  DEMO-AL:4 intake per instrument §2.2); governed path audit clean (no
  string-alias pattern in `sutarti/` or `rbac/enforcer.py`; session-derived
  `enforce_permission_via_envelope` only). Commission §3 expected residual
  state matched; no unexplained residuals. One residual observation
  recorded: `chorais/runtime/distributed_routing_endpoints.py` (orphan
  skin, outside instrument scope, left in place; disposition candidate for
  DEMO-AL:4 intake).
- `P7-PHASE4-EVIDENCE.md` (Activity B): archives (92 + 12 files),
  retirement execution (Stages 4A/4B + close-outs), test disposition,
  validation runs, burn-in outcomes (combined-evidence clause of composite
  §6: Stage 4B 62/62 + final full suite, attributable per stage), inventory
  deltas, recorded residuals, authority acts cited.
- `P7-PHASE4-ACCEPTANCE-RECORD.md` (Activity C): PH4-AC-1..8 all recorded
  PASS with evidence references. Variances: NONE. Exception triggers
  (Commission §6): NONE — no authority return required.
- `P7-PHASE4-COMPLETION-RECORD.md` (Activity D): final disposition state
  per Commission §7 recorded; FM-M7 completion clause satisfied —
  `P7 PHASE 4 STATUS = COMPLETE` recorded by the executor.

### Post-execution state

```text
P7 PHASE 4 .......................... COMPLETE
D1 / D8 ............................. RETIRED (archived in full)
Planner / Scheduler / Envelope-Propagation / Provider-Cert-Engine
                                    ARCHIVED
D2–D6 .............................. DEFERRED TO DEMO-AL:4
D7 .................................. AWAITING DPI-WP-1-COMMISSION-01
CAND-0146 ........................... DRAFT (promotion DEFERRED)
DEMO-AL:1 ........................... ACTIVE
```

The retirement baseline is frozen atop the frozen P6 baseline. DEMO-AL:1
remaining work: retirement-readiness statement → tranche closure review
(external authority act). Strategic transition per Commission §8 recorded:
DPI-WP-1 (Governance & Provenance) first, then DEMO-AL:4 intake.

---

## 42. AD-DEMO-AL1-CLOSURE-01 Authority Determination Received (verbatim, 2026-11-24)

Recorded verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL1-CLOSURE-01.md`.
Summary of effect:

- Closure authority GRANTED for DEMO-AL:1 (F-1..F-8 findings; no further
  readiness review required; frozen closure baseline = WS-1 + WS-3 + P6 +
  P7 + Phase-4 Completion Bundle + session record through closure).
- Deferred scope confirmed outside the tranche: DPI-WP-1 (authorised in
  principle, separate commission required) and DEMO-AL:4 (deferred with
  binding preconditions).
- Opening authority GRANTED for DEMO-AL:2 Narrative Alignment — "DEMO-AL:2
  IS HEREBY OPENED upon closure of DEMO-AL:1"; "No additional opening
  determination is required."
- Programme state: DEMO-AL:1 CLOSED · DEMO-AL:2 OPEN · DPI-WP-1 PENDING
  COMMISSION · DEMO-AL:4 DEFERRED RECOVERY INTAKE · CAND-0146 PROMOTION
  DEFERRED.

### Executor transition plan

The tranche-closure input contract (fugue-governance) requires mandatory
inputs not yet present as standalone artefacts: reconciliation-report.md,
ratification-record.md, tranche capability assessment,
tranche-reconcile-report.md. Closure execution shall:

1. perform the read-only tranche reconciliation to produce the
   reconciliation evidence (closure consumes reconciliation, never
   re-litigates);
2. compile the ratification record from the received authority
   determinations (recording, not re-ratifying);
3. compile the tranche capability assessment from recorded evidence with
   explicit capability-truth classifications;
4. execute closure Phases 2–15 (state preservation, reconstruction
   narratives, closure record, successor inputs, draft successor charter,
   state retirement, close summary, closure report);
5. execute the DEMO-AL:2 opening under the granted opening authority
   (fugue-tranche-open).

---

## 43. Tranche Reconciliation Complete (2026-11-24)

Read-only reconciliation executed under fugue-reconcile v1.3 (Phases 1–8) while the
working-state marker remains ACTIVE. Report:
`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/reconciliation-report.md`.
Working-state staging mirror:
`.fugue/state/DEMO-ALIGNMENT/tranche-reconcile-report.md`.

### Disposition counts

```text
RECORDED ............... 22
PARTIAL-RECORDED ....... 1  (C9 Docker entrypoint remediation — see below)
UNRECORDED ............. 0
UNDECLARED ............. 0
DEFERRED ............... 5  (C7→AL:4 · C11→AL:2 · C10-topology→AL:4 ·
                            C12→external CAND-0146 promotion · §A A1–A3→external)
NOT TAKEN opportunities  2  (non-mandatory; observational)
```

### Key findings

- All five work streams (WS-1..WS-5), both governance rulings, and all Design exit
  expectations are RECORDED with acceptance rulings and cited evidence. Burn-in
  chain: WS-1 24/24 · WS-3 20/20 · P6 19/19 · per-stage Phase-4 burn-ins; final
  full suite 18580 passed / 91 pre-existing estate-coupled failures (§40).
- **C9 (Docker entrypoint defect) classified PARTIAL-RECORDED, honestly:** adoption
  into WS-5 scope is recorded (DECOR routed table; §4), but no remediation execution
  record exists anywhere in session-log §§4–42 or the P7-PHASE4 artefacts, and the
  defect remains observable (`docker/web/Dockerfile` L61–65/L80–84 →
  `chorais.web.app:app`; `chorais/chorais/web/app.py` has no module-level `app`).
  Remainder routed to DEMO-AL:4 intake review + successor authority note on the
  recorded user-direction basis (§38–§39: preserve residual context, mark future
  concerns) and the recorded orphan-skin precedent
  (`P7-PHASE4-INVENTORY-RERUN.md` §4). Destination flagged INFERRED for authority
  confirmation in the closure record. Nothing invented.
- **C10 registration half verified RECORDED by direct code observation:** exactly
  one `/api/presence/cluster` registration (`sutarti/web/api.py` L677–681) plus a
  single ROUTE_PERMISSIONS entry (`sutarti/web/authorisation.py` L92–96). The
  topology-call wiring half remains DEFERRED → DEMO-AL:4 per DECOR.
- UNDECLARED candidates examined and resolved as covered (registry storage repair
  within AD-P7-REVIEW-01 sequencing item 1; harness defects within DA-R1
  categories) — recorded as methodology observations, not scope drift.
- DECOR five-section conformance verified (FM-M6-T1): conformant, no lens mapping
  required.
- Confidence: 45 (LOW band) — arithmetic in report §12; score depressed solely by
  the disclosed C9 exception forfeiting the unblemished-record signal; no
  contradictions, no missing artefacts, no UNKNOWN destinations. Decoupling rule
  applies: lawfulness rests on the recorded authority chain, not the score.
- Capability assessment required (runtime-behaviour objectives); compilation
  commissioned as a closure input under the §42 transition plan step 3
  (`DEMO-AL1-CAPABILITY-ASSESSMENT.md`).
- Registry observation (non-blocking): `.fugue/programmes/INDEX.md` row still reads
  "P7 OPEN" — stale; refresh belongs to the closure act, never to reconciliation.

### Posture

```text
RECONCILIATION .......... COMPLETE (evidence prepared for closure consumption)
CLOSURE INPUTS .......... reconciliation ✓ · ratification record (step 2) pending ·
                          capability assessment (step 3) pending
CLOSURE Phases 2–15 ..... NEXT (under AD-DEMO-AL1-CLOSURE-01 authority)
DEMO-AL:2 OPENING ....... QUEUED (granted opening authority, §42)
```

---

## 44. Closure Executed — DEMO-AL:1 CLOSED (2026-11-24)

Closure executed under the recorded authority AD-DEMO-AL1-CLOSURE-01 (§42),
fugue-tranche-closure v1.1 Phases 2–15.

### Closure inputs completed

- `ratification-record.md` — compiled from the twelve recorded authority acts
  (recording, not re-ratifying; contract tension disclosed).
- `DEMO-AL1-CAPABILITY-ASSESSMENT.md` — capability truth table compiled from
  recorded evidence; zero production-proven claims; no silent promotion.

### Closure artefacts produced

- State evidence preserved verbatim: `state/{active-tranche,initial-decor,
  startup-report,tranche-decor,tranche-map,tranche-open-report,
  tranche-reconcile-report}.md`.
- `SUCCESSOR_INPUTS.md` (12 items, every destination recorded).
- `SUCCESSOR_TRANCHE_CHARTER.md` (Status DRAFT; Authority NOT APPROVED; planning
  evidence only — the opening authority is §7 of the closure determination).
- `closure-record.md` (full historical interpretation; strategic outcome:
  authorised objective YES / programme vision PARTIAL by design).
- `closure-authority-record.md` (authority, date, decision, evidence basis).
- `TRANCHE_CLOSE_SUMMARY.md` and `TRANCHE_CLOSURE_REPORT.md` (verification).

### Closure chronology

```text
RECONCILED ........ 2026-11-24 (§43)
RATIFIED .......... compiled from existing acts (no re-ratification)
CAPABILITY ........ assessed from recorded evidence
CLOSED ............ AD-DEMO-AL1-CLOSURE-01 — DEMO-AL:1 STATUS = CLOSED
STATE RETIRED ..... tranche-local working state deleted after verbatim preservation
MAP UPDATED ....... DEMO-AL:1 CLOSED (historical location recorded)
SUCCESSOR ......... DEMO-AL:2 Narrative Alignment — OPENED (per determination §7);
                    operational opening via fugue-tranche-open recorded next
```

---

*Session log initialised at tranche opening (2026-11-24). Mutable while DEMO-AL:1 remains

open; protected on ratification and closure.*
