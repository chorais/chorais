# D4 — Three-Option Design Comparison 01

| Field | Value |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-DESIGN-AND-IMPLEMENTATION-ASSESSMENT-COMMISSION-01 · Binding Addendum: AUTHORITY-CHORAIS-MVP-ER-01-WS9-PRESENCE-SUTARTI-INTEGRATION-BOUNDARY-ADDENDUM-01 |
| Deliverable | WS9-D4 — Three-Option Design Comparison 01 |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed (FM-M7 Fugue-Fast) |
| Date | 2026-12-22 |
| Classification | DESIGN ASSESSMENT EVIDENCE — READ-ONLY INSPECTION / NO PRODUCT IMPLEMENTATION |

**Evidence basis:** HEAD `6c65cdba`. Inputs: WS9-D1 (inventory), WS9-D2 (coverage matrix), WS9-D3 (gap register G-CH-1/2/3, SU-G0/G1, PR-G1/G2/G3). All footprints are file-level estimates grounded in the inspected code, not commitments. Discharges AC-08/AC-09 and ADD-AC-03 (part; completed in D5).

---

## 1. Selection constraints (from the commission and addendum)

- Compare ≥3 options; select the **smallest evidence-supported** option.
- The browser must **not** invent evidence or substitute a simplified error taxonomy — every presentation surface must project an existing backend contract.
- Sutarti is first-class: the design must cover Presence UI → Sutarti API → Chorais Core → Results/Evidence → Sutarti → Presence, reusing existing Chorais contracts; **no** second execution engine, alternative admission pathway, or competing evidence model.
- Frozen/certified surfaces keep their existing change authority: XM8 LOCKED 405 (digest `43060214…daa1b`), parser pins `8602cb31`/`ab94d675`/`f1bf628f`, reserved-word pin 118, x140/x141 frozen APIs, WS-7 contracts, WS-4 `ParallelCoordinator` contracts, 13 standing pauses.
- Do not assume new transports (WS + polling already exist, D3 §4).

## 2. The three options

### Option A — Extend the existing `/personas` route

Add Chord input, chord-result rendering, live subscription and canonical-error rendering to `presence/src/routes/personas/+page.svelte` (767 lines) and `lib/api/personas.ts`.

**Footprint estimate:**

| Element | Files |
|---|---|
| Chord input UI + dual-shape result rendering in one component | `personas/+page.svelte` (grows ~200-350 lines on top of 767) |
| Request/schema extension | `lib/api/personas.ts` (extend `ActorRequest` / add chord request type) |
| Live subscription grafted into the page | reuses `lib/api/live.ts` (no change) |
| Sutarti adaptations (A-1/A-2, common to all options) | `sutarti/web/api.py`, chord-failure carriage in `sutarti/runtime/core.py` region |
| Tests | presence-side (no runner exists — manual checklists + Playwright specs currently unrunnable) + pytest for Sutarti adaptations |

**Assessment:** technically smallest *diff*, but it mutates an **accepted AD2-WP3/ALPHA-DEMO artefact mid-disposition**. The personas route is the already-ratified end-user ask surface (D1 §2; D2 rows 1-2, 9); folding the chord demo into it (i) enlarges the regression surface of an accepted capability (persona/cluster loop must keep working unchanged), (ii) forces one component to render two different result shapes (`ActorResult` and `RuntimeResult`-shaped payload) plus live events, pushing the page well past 1000 lines, and (iii) entangles WS-9 acceptance with AD2-WP3 disposition. Evidence: route size and dual-shape facts per D1 §4 and D3 §2.2/§3.

### Option B — One additive dedicated MVP demonstration route (recommended)

Add a new Presence route (e.g. `/demo` or `/mvp`) that composes existing client libraries (`apiFetch`, `live.ts`, personas API client pattern) with new components for: Chord-fixture selection, submission, execution-level live progress, post-hoc stage timeline, canonical error/refusal presentation, provenance/evidence links. Backed by the two minimal additive Sutarti adaptations.

**Footprint estimate:**

| Element | Files |
|---|---|
| New route page | `presence/src/routes/demo/+page.svelte` (new, ~300-400 lines) + nav entry in `+layout.svelte` |
| New demo API client | `presence/src/lib/api/demo.ts` (new; reuse `apiFetch` from `csrf.ts`) |
| New components (fixture picker, result/trace timeline, error/refusal panel) | `presence/src/lib/components/demo/*.svelte` (new, 3-5 small files) |
| Live subscription | **zero new code** — reuse `lib/api/live.ts` as `/operator` does (D3 §4, PR-G3) |
| Sutarti adaptations (common) | `sutarti/web/api.py` (additive GET fixture endpoint, ~40-70 lines) + additive canonical-error carriage on chord failure (`sutarti/runtime/core.py` region, ~10-30 lines) |
| Backend tests (pytest) | new `tests/unit/test_sutarti_ws9_*` (2 files est.) |
| Browser tests | extend `presence/tests/` per D6 (manual checklist + Playwright specs; runner caveat D1 §6) |
| Fixtures | **zero new fixtures** — `tests/fixtures/wsle/language_features/golden/g01_basic_execution.chord`, dark corpus, `tests/fixtures/cluster/ws6b_cluster_three_member.chord` (all existing, D3 §3) |

**Assessment:** all changes are additive; the accepted personas route and every frozen/certified surface are untouched; each gap in the D3 register closes against an existing contract. Matches the initial Authority preference.

### Option C — Minimal standalone surface

Build a separate minimal standalone page/app (outside the SvelteKit route tree or a second micro-frontend) that speaks directly to Sutarti.

**Footprint estimate:** new standalone entry (own HTML/JS bundle or second SvelteKit app), duplicated auth/CSRF handling (`apiFetch` conventions), duplicated live-client logic or a raw WS client, own build wiring; plus the same Sutarti adaptations.

**Assessment:** disproportionate. The existing SvelteKit app already provides the governed origin model (Vite proxy → Sutarti), CSRF double-submit, session auth and a working live client — a standalone surface re-implements these conventions (auth/governance boundary duplication risk) or bypasses them (boundary violation). No evidence in the inventory (D1) shows any constraint that requires isolation from the SvelteKit app. Rejected as larger and riskier than B with zero capability benefit.

## 3. Comparison table

| Criterion | A (extend /personas) | B (additive demo route) | C (standalone) |
|---|---|---|---|
| Chord input (G-CH-1) | yes, entangled | yes, isolated | yes, isolated |
| RuntimeResult-shape rendering (G-CH-2) | dual-shape in one component | dedicated components | dedicated, but duplicated conventions |
| Fixture carriage (SU-G0) | same additive endpoint | same additive endpoint | same additive endpoint |
| Live execution progress (P-exec) | graft into page | reuse `live.ts` directly | re-implement or duplicate |
| Post-hoc stage timeline (P-stage) | yes | yes | yes |
| Canonical error/refusal presentation (PR-G1/G2) | yes | yes | yes |
| Provenance/evidence presentation (AC-06) | partial fit | yes (links to DPI endpoints) | yes |
| Regression surface on accepted artefacts | **HIGH** (mutates AD2-WP3 route mid-disposition) | **LOW** (additive only) | LOW (but new auth surface) |
| Sutarti adaptations | same 2 | same 2 | same 2 |
| Approx Presence files touched | 2 (both modified) | ~5-8 (mostly new; layout nav touched) | ≥4 new + duplicated conventions |
| Boundary-preservation risk (ADD-AC-04) | low-med | **LOW** | MED (auth boundary duplication/bypass) |
| Relative effort | small diff, high review/regression cost | **smallest evidence-supported total** | largest |

## 4. Recommendation (AC-09)

**Option B — one additive dedicated MVP demonstration route** is the smallest option supported by evidence:

1. It is the only option that closes every D3 gap with **zero mutation** of accepted artefacts (the personas route, AD2-WP3) and zero frozen/certified-surface exposure (ADD-AC-04).
2. Its only backend changes are the two **additive** Sutarti adaptations (A-1 fixture enumeration, A-2 canonical-error carriage) — required under **every** option, so they do not differentiate A or C.
3. Its transport, auth, CSRF and live-client needs are already met by existing, governed Presence libraries — the exact duplication Option C would pay for.
4. It matches the initial Authority preference; Option C was only to be selected if A/B were disproportionate, and the inventory (D1) shows B is a bounded additive composition.

Option A is recorded as viable-but-discommended (regression surface on an accepted artefact); Option C as disproportionate.

## AC gate evidence (WS9-D4)

| Gate | Requirement | Evidence |
|---|---|---|
| AC-08 | Three implementation approaches compared | §2 A/B/C with per-option footprint tables; §3 criterion matrix |
| AC-09 | Minimal recommended design selected with evidence | §4 (four evidence-backed reasons; C rejection tied to D1 inventory) |
| ADD-AC-03 (part) | Minimal Sutarti adaptation footprint proposed | §2 A-1/A-2 identified as common to all options (full list in D5 §4) |

— WS9-D4 END —
