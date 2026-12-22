# D7 — Draft WS-9 Browser Demonstration Implementation Commission 01

> **DRAFT / NOT ISSUED**
> This document is a **draft proposal produced by the executor** (Zed, FM-M7 Fugue-Fast) as deliverable WS9-D7 of the issued design-and-implementation-assessment commission. It is **NOT an issued instrument**. It creates no authority, obligations, or permissions. **Only the Authority (`figurativelycthulhu`) can issue an implementation commission**, with or without amendment, supersession, or refusal. Nothing herein may be executed until an issued instrument records that decision.

| Field | Value |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-DESIGN-AND-IMPLEMENTATION-ASSESSMENT-COMMISSION-01 · Binding Addendum: AUTHORITY-CHORAIS-MVP-ER-01-WS9-PRESENCE-SUTARTI-INTEGRATION-BOUNDARY-ADDENDUM-01 |
| Deliverable | WS9-D7 — Draft Implementation Commission 01 (**DRAFT / NOT ISSUED**) |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed (FM-M7 Fugue-Fast) |
| Date | 2026-12-22 |
| Classification | DRAFT INSTRUMENT TEXT — NOT ISSUED — NO AUTHORITY EFFECT — NO PRODUCT IMPLEMENTATION PERFORMED |

**Evidence basis:** HEAD `6c65cdba`. Structure mirrors prior WS-2 milestone commissions (e.g. `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01`: determinations/entry → scope → exclusions → sequence and pauses → acceptance criteria → deliverables → recording and STOP). Content derives from WS9-D3 (gaps), WS9-D4 (Option B), WS9-D5 (footprint/effort/exclusions), WS9-D6 (criteria/matrix).

---

## 1. Authority determinations and entry (PROPOSED — for Authority decision)

*(Drafted as the Authority would need to determine them; none of these determinations is made.)*

1. WS-9 (Browser Demonstration and Integration) enters its implementation phase upon issuance of the successor to this draft, adopting **Option B** — one additive dedicated MVP demonstration route — as selected on evidence in WS9-D4 §4.
2. The Binding Addendum AUTHORITY-CHORAIS-MVP-ER-01-WS9-PRESENCE-SUTARTI-INTEGRATION-BOUNDARY-ADDENDUM-01 applies in full to the implementation: Sutarti is first-class; the covered path is Presence UI → Sutarti API → Chorais Core → Execution Results/Evidence → Sutarti → Presence; no second execution engine, alternative admission pathway, or competing evidence model; frozen/certified API surfaces keep their existing change authority.
3. The two minimal Sutarti adaptations (A-1 fixture allow-list endpoint; A-2 additive canonical-error carriage) are authorised as additive-only changes, per WS9-D5 §2.2 and ADD-AC-03.
4. The prior ~1–2 day effort hypothesis is recorded as **validated with corrected bounds ~2–3 days (estimate, not commitment)** per WS9-D5 §4.

## 2. Implementation scope (PROPOSED)

### 2.1 Presence (additive)

- New route `presence/src/routes/demo/+page.svelte` + one nav entry in `+layout.svelte`.
- New `presence/src/lib/api/demo.ts` composing existing `apiFetch` (CSRF), session auth, and the existing `LiveClient` (`lib/api/live.ts`) — no changes to `csrf.ts`, `auth.ts`, `live.ts`, `personas.ts`.
- New components per WS9-D5 §2.1: fixture picker (A-1-backed), execution progress (live `executions` channel), chord result panel with post-hoc stage timeline from `RuntimeResult.trace`, canonical error/refusal panel, provenance panel linking existing DPI endpoints.
- Chord input is **server-side allow-list selection only** (no free-form path entry, no upload).

### 2.2 Sutarti (two additive adaptations)

- **A-1:** additive read-only `GET` endpoint enumerating allow-listed known-good `.chord` fixtures, permission-mapped through the existing `require_permission` estate (`sutarti/web/api.py`), preserving cwd-rooted path verification (`sutarti/runtime/core.py` chord branch).
- **A-2:** additive `canonical_error` response field on chord-path failure, projected from existing `typed_error_payload` (`chorais/runtime/errors.py:371`) where the exception is typed; existing `{"status":"failed","error":str(e)}` fields unchanged.

### 2.3 Chorais core

- **No product changes.** All execution, governance, taxonomy, provenance, journal and replay machinery consumed as-is.

## 3. Exclusions (PROPOSED — binding on the implementation if issued)

Exactly the WS9-D5 §5 list:

1. No live stage streaming (no observer/publisher change in the execution loop); stage progress is post-hoc from `RuntimeResult.trace`.
2. No accepted-output-journal HTTP surface (deferred).
3. No replay HTTP surface (WS-7 replay contracts untouched; CLI-only retained).
4. No new transports (WS `/ws/live` + polling fallback only; no SSE, no additional channels).
5. No governance-corpus pages beyond linking existing DPI surfaces.
6. No grammar, governance, or replay changes (pins `8602cb31`/`ab94d675`/`f1bf628f`, reserved-word pin 118, XM8 LOCKED digest `43060214…daa1b`, x140/x141, WS-7/WS-4 contracts untouched).
7. No new fixtures (existing corpus only: `tests/fixtures/wsle/language_features/golden/g01_basic_execution.chord`, dark corpus, `tests/fixtures/cluster/ws6b_cluster_three_member.chord`).
8. No second execution engine, alternative admission pathway, or competing evidence model.
9. No file-upload chord input.

## 4. Implementation sequence and milestone pauses (PROPOSED)

| Step | Work | Pause condition |
|---|---|---|
| S-1 | Sutarti A-1 + A-2 with pytest (I01–I03, ADD-AC-02-TEST, ADD-AC-03-TEST green) | **PAUSE** — record backend evidence before any Presence work begins |
| S-2 | Presence route + components + demo client | — |
| S-3 | Live progress wiring (P01–P04) and result/error/provenance panels (G01–G07, D03) | **PAUSE** — record browser-evidence per §5 before acceptance review |
| S-4 | Full regression pass (R01–R04 + D1 §8 baseline suites) and evidence recording | **PAUSE** — STOP for Authority acceptance |

## 5. Acceptance criteria (PROPOSED — from WS9-D6 §1)

All of AC-WS9-1..AC-WS9-7, evidenced by the refined 24-case matrix (G01–G07, D01–D05, P01–P04, I01–I04, R01–R04) and the ADD-AC-01..ADD-AC-06 test specifications, adapted to Option B. Runner caveats of WS9-D6 §4 apply (Playwright not installed; provider-bound cases require `CHORAIS_OLLAMA_ENDPOINT`; unexecutable cases must be recorded UNEXECUTED with reasons, never silently skipped).

## 6. Deliverables (PROPOSED)

1. Implementation evidence report (routes, files, tests, commands + outcomes) recorded under `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` in the established convention.
2. WS9-D8 — authority-side instrument recording implementation evidence and disposition (**written by the Authority/parent only**, not by the implementing executor).
3. Updated tranche records per the Fugue governance core (recording discipline; no `.fugue/*` writes by the implementing executor beyond recording to `tests/results/`).

## 7. Protected surfaces and zero-change guarantees (PROPOSED — AC-12 carrier)

- XM8 LOCKED 405 and digest `43060214…daa1b`; parser pins `8602cb31`, `ab94d675`, `f1bf628f`; reserved-word pin 118.
- x140/x141 frozen APIs; 13 standing pauses; WS-7 contracts (journal, replay, canonical taxonomy, attribution); WS-4 `ParallelCoordinator` contracts; CLE (NOT STARTED) untouched.
- AD2-WP3 `/personas` route files: **zero modification** (regression-protected by R03).
- `sutarti/web` governed estate: changes limited to A-1 + A-2, additive, permission-mapped, error-formatter-consistent (regression-protected by R02 and ADD-AC-02-TEST).

## 8. STOP conditions (PROPOSED)

The implementing executor STOPs and returns to the Authority if any of:

1. Any required change would touch a frozen/certified surface, a WS-7/WS-4 contract, or the grammar/parse layer.
2. A-1 or A-2 cannot be implemented additively (e.g. path validation or response schema requires modification rather than extension).
3. Regression evidence (R-series or D1 §8 baselines) cannot be reproduced green.
4. Scope pressure to add live stage streaming, journal/replay HTTP surfaces, new transports, or any §3 exclusion — none of which this draft authorises.
5. Playwright (or the chosen browser-test runner) cannot be made executable, such that AC-WS9 evidence cannot be produced — return the runner decision to the Authority rather than substituting weakened evidence.

## 9. Recording and STOP authority (PROPOSED)

Upon completion or STOP: record evidence per §6; do not close WS-9, do not dispose milestones, do not issue or amend any instrument — those acts remain with the Authority. The Authority reserves issuance of, amendment to, supersession of, or refusal of this draft commission in its entirety.

---

> **DRAFT / NOT ISSUED**
> End of draft text. This document has no authority effect. **Only the Authority can issue it.** No implementation work has been performed under this draft by the executor, and none may be until an issued instrument records the Authority's decision.

## AC gate evidence (WS9-D7)

| Gate | Requirement | Evidence |
|---|---|---|
| AC-10 (part) | Bounded implementation footprint and dependencies established | §2 scope (mirrors D5 §2); §4 sequence |
| AC-11 (part) | Acceptance tests specified | §5 adopts WS9-D6 §1–§3 criteria and matrix |
| AC-12 | Protected surfaces and existing runtime contracts preserved | §7 zero-change guarantees + §3 exclusions 1–8 |
| AC-13 | No product implementation or unauthorised frontend expansion performed | Header Classification + §9 recording rules — this executor performed **zero** product changes; draft proposes only |
| AC-14 | Complete design return and Authority STOP | §8 STOP conditions + §9 — design return complete (D1–D7); executor STOPs at assessment; Authority adjudicates |
| ADD-AC-03 | Minimal Sutarti adaptation footprint proposed | §2.2 (A-1, A-2 only) |
| ADD-AC-06 | No independent Sutarti feature expansion or unauthorised protected-surface change | §2.2 additive scope; §3 exclusion 8; §7 guarantees |

— WS9-D7 END (DRAFT / NOT ISSUED) —
