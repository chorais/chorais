# WS-1 Closure Determination — DRAFT (For External Authority)

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Stream:** WS-1 — CAND-0146 P1 (Authentication Plane) + P2 (Unified Security Policy Module)
**Status:** DRAFT — this document proposes a disposition. The closure ACT itself is an external authority act and must be rendered verbatim by recorded authority. Nothing herein self-authorises closure.
**Date:** 2026-11-24
**Authority basis:** session-log §9 (verbatim directive: "Execute burn-in validation. Capture operator evidence. Evaluate WS1-AC-1 through WS1-AC-6 against live behaviour. If burn-in succeeds: prepare WS-1 Closure Determination."), AD-DA-01, AD-DA-02.

---

# 1. Purpose

To present the complete WS-1 evidence package and a proposed closure disposition
for authority determination, in discharge of the §9 directive.

No implementation activity is requested. No architectural rework is proposed.
This document consumes recorded evidence by reference.

---

# 2. Work Stream Summary

WS-1 delivered the consolidated security estate within
`chorais/sutarti/web/api.py` + `chorais/sutarti/web/security.py`:

- One authentication authority: `OperatorAuthService` behind
  `OperatorAuthMiddleware` on the sutarti operator origin.
- One session model: `OperatorSessionStore` issuing exactly
  `{session_id (HttpOnly), csrf_token (JS-readable)}` with
  `request_fingerprint()` binding at session creation.
- One CSRF model: synchroniser token via `X-CSRF-Token` header on all
  mutating operator calls.
- One rate-limit engine: `RateLimitEngine` reporting the EFFECTIVE limit
  (`X-RateLimit-Limit`) under policy control.
- `GET /api/security/policy` (auth-gated): serves `describe_security_mechanisms()`
  — 8 mechanisms, each carrying runtime + policy + evidence traces (WS1-AC-6).
- All five `/ws/*` endpoints authenticate the WebSocket handshake before
  `accept()`; unauthenticated handshakes close 1008.
- CORS added after the auth middleware (outermost), so preflight from the
  Presence origin is answered before the gate.
- Presence wire contract preserved: `/auth/login` response
  `{csrf_token, status: "ok", user: {user_id, email, roles}}` with admin
  identity `admin / admin@localhost / ["admin"]`.

Evidence categories emitted (per WS-1 authority guidance):

- Runtime evidence: live burn-in observations (`WS1-BURN-IN.json/.log`)
- Configuration evidence: `describe_security_mechanisms()` served as data
- Operator evidence: session-log §7/§8 execution and burn-in records
- Governance evidence: this determination draft + `WS1-EVIDENCE.md`

---

# 3. Burn-In Result

```text
BURN-IN RESULT: 24/24 checks passed
Run: 2026-11-24T10:26:00Z
Harness: WS1-BURN-IN.py
Origin: real SutartiRuntime + uvicorn on 127.0.0.1:8792
        (dedicated harness port; operator :8377 untouched)
Transport: real HTTP + real WebSocket handshakes — not TestClient
Machine evidence: WS1-BURN-IN.json (per-check expected/observed/at)
Transcript:       WS1-BURN-IN.log
AC mapping:       WS1-BURN-IN.md
```

Two initial check failures were harness expectation errors, corrected and
recorded transparently (`WS1-BURN-IN.md` §Harness corrections):

1. Rate-limit probe initially expected the configured cap (300) rather than
   the engine's EFFECTIVE cap (300 × 1.5 = 450) — expectation corrected.
2. Logout-revocation check originally ran after the rate-limit hammer and
   correctly received 429 from the exhausted IP tier — reordered before the
   hammer.

Neither correction was an estate defect. Both demonstrate live engine
behaviour.

---

# 4. Acceptance Criteria Disposition

Evaluated against observed live behaviour; no criterion satisfied by
inspection alone.

| Criterion | Statement | Live observation | Verdict |
|---|---|---|---|
| WS1-AC-1 | Unauthenticated operator access is not authoritative | `/api/runtime/summary` 401 · `/api/security/policy` 401 · `/api/live/runtime_summary` 401 · unauth `/ws/live` rejected 403 · exempt `/api/health` 200 | **MET** |
| WS1-AC-2 | `/api/shutdown` + `/api/cluster/proxy` protected by the governed path | Unauth: both 401. Governed (session + valid CSRF): both past the security gate (200 / 500 runtime outcome — gate behaviour under test) | **MET** |
| WS1-AC-3 | One session model | Login issues exactly `{session_id, csrf_token}`; `/auth/me` 200 with cookie; logout 200 → `/auth/me` 401 (revocation) | **MET** |
| WS1-AC-4 | One CSRF model | Missing header → 403; forged token → 403; valid synchroniser passes gate | **MET** |
| WS1-AC-5 | One authentication authority | Wrong password 401; correct login 200 with Presence wire-contract body | **MET** |
| WS1-AC-6 | Each mechanism traceable to Runtime / Policy / Evidence | `/api/security/policy` 200 — 8 mechanisms, all non-empty runtime+policy+evidence traces; live 429 after 434 requests, `X-RateLimit-Limit=450`, `Retry-After=52`; security headers live; CORS preflight 200 pre-gate; authenticated `/ws/live` handshake accepted | **MET** |

Supplementary live observations: security headers `nosniff` / `SAMEORIGIN` /
`no-referrer-when-downgrade` on live responses; exempt `/api/health` remained
probeable while the IP tier was rate-limited.

---

# 5. Burn-In Finding B-1 (Defect Remediation — AD-DA-02 category)

**Finding:** After successful login, all `/api/*` calls returned 401 and
`/ws/live` was rejected 403 with no `POST /auth/login` in the sutarti log.

**Root cause:** `presence/vite.config.ts` routed `/auth` →
`VITE_WEB_ENDPOINT` (chorais web, default `:8080`). Login was issued by
chorais web; sutarti's session store correctly rejected the foreign cookie.
The defect was in the surface routing, not the security estate — the estate
behaved truthfully by refusing unauthenticated traffic.

**Remediation:** vite proxy now routes `/auth`, `/api`, `/ws` to the single
sutarti origin (`VITE_API_ENDPOINT`); `VITE_WEB_ENDPOINT` removed (no
remaining references). `presence_runner.py` unchanged (already emitted only
`VITE_API_ENDPOINT`). Recorded as session-log §8.1.

**Classification:** Alignment Correction + Defect Remediation. Permitted
under AD-DA-02.

---

# 6. Open Item — One Human UI Pass

The harness validates the operator origin directly. One hop is validated by
configuration rather than live browser traffic: the vite proxy correction
from B-1. The remaining operator validation checklist
(`WS1-BURN-IN.md` §Remaining human-operator validation):

```text
1. Restart presence preview (proxy config loads at startup)
2. Log in as admin
3. Confirm in the sutarti log:
   POST /auth/login 200        (on :8377 — no longer silent)
   GET /api/runtime/* 200
   WebSocket /ws/live 101      (not "connection rejected (403)")
```

This is a configuration-verification step, not an implementation step. It
may be discharged before or after the authority act, at authority's
discretion.

---

# 7. Scope and Governance Conditions

- All work executed under AD-DA-01 (Controlled Pre-Promotion Execution
  Authority). No act herein constitutes ADR Acceptance, Ratification, or
  Promotion. CAND-0146 remains DRAFT.
- AD-DA-02 admission rule: every WS-1 work item traced to Truthfulness
  Correction / Alignment Correction / Readiness Improvement / Defect
  Remediation / Evidence Generation. Baseline preserved.
- AP-1 and DA-P1 upheld: no fabricated values introduced; the estate
  demonstrably refuses what it cannot authenticate (B-1 behaviour is the
  proof, not a defect).
- ADR-RX-01 Pause and all Register Section B standing pauses remain in
  force and unmodified.
- Not-ported inventory recorded in `WS1-EVIDENCE.md` (literal-"token" CSRF,
  email-login placeholder, orphaned middlewares with cookie-flag drift,
  dual rate-limiters, hollow session stub). Per DA-R2: nothing deleted;
  simply not ported.

---

# 8. Proposed Closure Disposition (For Authority)

The following disposition is PROPOSED. It takes effect only if and as
rendered verbatim by recorded external authority.

```text
WS-1 CLOSURE DETERMINATION

STATUS:
    PROPOSED — AWAITING AUTHORITY

BURN-IN:
    PASSED 24/24 (2026-11-24T10:26:00Z)

ACCEPTANCE CRITERIA:
    WS1-AC-1  MET
    WS1-AC-2  MET
    WS1-AC-3  MET
    WS1-AC-4  MET
    WS1-AC-5  MET
    WS1-AC-6  MET

OPEN ITEMS:
    One human UI pass (configuration verification)
    — may be discharged at authority's discretion

WS-1 CLOSURE:
    PROPOSED: APPROVED

CAND-0146 STATUS:
    UNCHANGED — DRAFT
    PROMOTION: DEFERRED

NEXT TARGET:
    P3 — RBAC Single Layer
    (rbac/enforcer.py, RoleManager interface,
     roles file in ~/.chorais;
     resolves /ws/live session=None posture)
```

---

# 9. Evidence Index

All paths relative to `chorais/tests/results/DEMO-ALIGNMENT/DEMO-AL-1/`:

| Artefact | Role |
|---|---|
| `WS1-BURN-IN.json` | Machine evidence — per-check expected/observed/at |
| `WS1-BURN-IN.log` | Timestamped run transcript |
| `WS1-BURN-IN.md` | AC → live-observation mapping + harness correction record |
| `WS1-BURN-IN.py` | Reproducible harness (real runtime, real transport) |
| `WS1-EVIDENCE.md` | AC → runtime → test mapping; 4 evidence categories; not-ported inventory; truthful posture boundaries |
| `WS1-test-output.txt` | Unit suite output (27 AC-named tests + aligned demo suites) |
| Session-log §6 | WS-1 authorisation (verbatim authority guidance) |
| Session-log §7 | Execution record |
| Session-log §8 | Burn-in record incl. B-1 (§8.1) and harness burn-in (§8.2) |
| Session-log §9 | Burn-in directive (verbatim authority position) |
