# P7 Phase 1–3 Execution Evidence
## DEMO-AL:1 Surface Alignment — P7 Retirement Readiness

**Authority:** AD-P7-REVIEW-01 (2026-11-24) — verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-REVIEW-01.md`
**Sequencing:** per the approved P7 Work Package Proposal model (phases 1–3)
**Classification:** Execution Evidence (Condition 4 provenance trail)
**Date:** 2026-11-24

---

# Phase 1 — Registry Corrections (ruling D-E)

## Actions

1. **DEMO-ALIGNMENT row incorporated** into `.fugue/programmes/INDEX.md`
   `OPEN · ACTIVE-TRANCHE` (DEMO-AL:1 Surface Alignment, opened 2026-11-24;
   full authority chain and state-domain locators in the row). Discharges
   the parked INDEX.md omission per D-E.
2. **Registry storage-defect repair (discovered during this act).** The
   ALPHA-DEMO `OPEN · INTER-TRANCHE` row had been stored one character per
   physical line (~880 lines, former lines 70–947). Rejoined to a single
   line; concatenation is the exact inverse of the corruption and the
   repair script asserts the joined row starts `| **ALPHA-DEMO**` and ends
   `|` — no character added, removed, or altered. No other corrupted region
   exists in the file (single-char-line scan outside 70–947 found only the
   blockquote `>` at line 8).
3. **Adjacent maintenance:** the `_None._` placeholder note in
   `OPEN · ACTIVE-TRANCHE` amended to `_(...` — removes the now-false
   "None" claim while preserving the ECOS historical note intact.
4. Programme count line updated 8 → 9. Refresh log entry **refresh 42**
   prepended.

## Provenance

- Repair script (preserved):
  `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE1-registry-repair.py`
- Post-repair verification: ALPHA-DEMO row single line (888 chars) at
  `INDEX.md` line 71; DEMO-ALIGNMENT row at line 56; count line at 126;
  file reduced 2007 → 1153 physical lines.

## Evidence class

Governance Evidence. No runtime surface affected.

---

# Phase 2 — Truthfulness Correction: `/api/registry/local` (ruling D-D)

## Change

`sutarti/web/api.py` — `get_local_registry()` re-expressed from
`200 {"families": {}}` (with in-code "Would populate" admission) to an
**explicit unimplemented signal**:

- `HTTP 501` with structured body:
  `error="not_implemented"`, `implemented=false`, truthful `node_id`,
  reason stating no truthful runtime source exists in DEMO-AL:1, and
  `authority="AD-P7-REVIEW-01 ruling D-D (2026-11-24)"`.
- Endpoint remains READ-gated via `require_permission(Permission.READ)`;
  security-policy visibility unchanged.
- Zero Presence consumers (verified in P7-WP-5); zero test dependencies on
  the response shape (`tests/unit/test_hitl_1_batch_d.py` asserts route
  existence only).

## Verification

| Instrument | Result |
|---|---|
| Unit regression (`pytest tests/unit/ -k "sutarti or x146 or registry"`) | **1273 passed** |
| P6 burn-in harness re-run (`P6-BURN-IN.py`, ports 8793–8796) | **19/19 checks passed** (2026-11-24 13:48) |
| WS-1 security suite (`test_sutarti_operator_security_x146.py`) | **27 passed** |
| Targeted Phase 2 burn-in (`P7-PHASE2-BURN-IN.py`, port 8797) | **3/3** |

## Targeted burn-in checks

| Check | Expected | Observed | Result |
|---|---|---|---|
| P7D2-1 | Authenticated READ subject → 501 structured not_implemented signal | HTTP 501; `error=not_implemented`; `implemented=False`; `authority=AD-P7-REVIEW-01 ruling D-D` | PASS |
| P7D2-2 | Unauthenticated subject → 401 (WS-1 posture intact) | HTTP 401 | PASS |
| P7D2-3 | Route remains in security-policy visibility | HTTP 200; `registry/local` present | PASS |

Harness defect note (truthful record): the first harness run failed with a
**harness defect** — the `request()` helper constructed a fresh
`CookieJar` opener per call, so the authenticated check actually exercised
the unauthenticated path (401 with string detail). Fixed in the harness;
endpoint behaviour required no change. Classified per WS-3 precedent:
harness defect, not platform defect.

## Evidence artefacts

- `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE2-BURN-IN.py`
- `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE2-BURN-IN.json` (3/3)

## Evidence class

Runtime Evidence + Operator Evidence + Configuration Evidence (env-overridden
harness estate; live origin never touched on :8377).

---

# Phase 3 — OAuth Front-End Coherence Correction (ruling D-A)

## Change

`presence/src/routes/login/+page.svelte` — OAuth retired from the
**user-facing surface only**, per D-A scope restriction:

- Removed: OAuth divider, Microsoft/Google buttons, `handleOAuthLogin()`,
  `oauthError` state, and `.oauth-*` styles.
- Added provenance comment at the removal site citing D-A and the rationale
  (the operator origin does not possess OAuth login; the surface must not
  advertise capability it does not possess).
- **Preserved (per D-A: backend/capability retirement not acceptable):**
  - `presence/src/lib/api/auth.ts` OAuth client helpers
    (`getOAuthLoginUrl`, `startOAuthFlow`) — retained unwired for future
    port-to-origin work;
  - all backend OAuth code and routes in `chorais/web` — untouched;
  - no port-to-origin activity performed (D-A prohibits under DEMO-AL:1).

## Verification

| Instrument | Result |
|---|---|
| Presence production build (`npm run build`) | **PASS** (built in 2.40s; adapter-static wrote to `chorais/web/static`) |
| Built-surface scan (`chorais/web/static/_app/immutable/`) | **No** "Continue with Microsoft"/"Google"/oauth UI traces |
| P6 burn-in harness re-run against the origin serving the rebuilt SPA | **19/19** (origin healthy post-rebuild) |

## Evidence class

Operator Evidence + Configuration Evidence. The rebuild wrote directly to
the origin-served surface (`chorais/web/static`), so the correction is live
in the served asset, not merely in source.

---

# Determination-Condition Compliance

| Condition | Compliance |
|---|---|
| 1. No shared-library relocation | `chorais/web/rbac`, `chorais/web/live` untouched |
| 2. No OAuth port-to-origin | None performed; helpers preserved unwired |
| 3. New dependency → authority review | No new dependency discovered; inventory baseline not invalidated |
| 4. Complete provenance trail | This record + repair script + refresh 42 + provenance comments in code |
| 5. Burn-in evidence per phase | Phase 1: governance (registry verification); Phase 2: 3/3 targeted + 1273 unit + 19/19 harness; Phase 3: build + surface scan + 19/19 harness |

# Posture

```text
P7 PHASE 1 (registry corrections) ......... COMPLETE
P7 PHASE 2 (truthfulness corrections) ..... COMPLETE
P7 PHASE 3 (OAuth coherence correction) ... COMPLETE
P7 PHASE 4 (structured retirement cutover) GATED — orphan-domain retirement
                                           awaits P7-WP-7 + authority act
P7-WP-7 Capability Recovery Assessment .... NEXT (mandated, planning)
CAND-0146 ................................. DRAFT (promotion DEFERRED)
```

Truthful Unknown preserved throughout: no fabricated payload was introduced
in any phase; the 501 signal, preserved-unwired helpers, and provenance
comments all record truthful absence rather than placeholder behaviour.
