# D8 — EVIDENCE REPORT, PRESERVATION VERIFICATION AND FUGUE RECORDING 01

| Field | Value |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-DESIGN-AND-IMPLEMENTATION-ASSESSMENT-COMMISSION-01 |
| Addendum | AUTHORITY-CHORAIS-MVP-ER-01-WS9-PRESENCE-SUTARTI-INTEGRATION-BOUNDARY-ADDENDUM-01 (binding; recorded alongside the commission) |
| Deliverable | D8 — Evidence Report, Preservation Verification and Fugue Recording |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed (FM-M7 Fugue-Fast) |
| Date | 2026-12-22 |
| Classification | Design-assessment recording evidence — NO product implementation |

---

## 1. Execution summary

Instrument C and its binding addendum were recorded verbatim and executed as a **design/current-state assessment only**: read-only inspection of `presence/` (SvelteKit/TypeScript), `sutarti/` (incl. `sutarti/web`), the Chorais execution core (`chorais/`), plus seven bounded existing pytest runs and one sibling-repo-free evidence trail. Entry baseline HEAD `6c65cdba` on `main`. **Zero product files were modified** — no route implemented, no frontend/backend/runtime change, no new API, no new transport, no grammar/governance/replay change. 19 pre-existing untracked scratch entries preserved untouched (including `MPV-PC-ALL_DELIVERABLES.md` cited verbatim).

**Headline design determination (AC-09):** **Option B — one additive dedicated MVP demonstration route** — is the smallest evidence-supported option: ~6 new additive Presence files (+1 nav line), **zero Chorais core changes**, two additive Sutarti adaptations (A-1 fixture allow-list GET endpoint; A-2 additive `canonical_error` response field on the chord path), ~3 new test files, zero new fixtures, zero exposure to protected surfaces. Validated effort: **~2–3 days** (honest correction of the prior ~1–2 day hypothesis; estimate, not a commitment). WS-9-D7 records the resulting implementation commission as **DRAFT / NOT ISSUED**.

## 2. Deliverables recorded

| Deliverable | File (at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`) | Principal gates |
|---|---|---|
| WS9-D1 | `WS9-D1-PRESENCE-ROUTE-COMPONENT-AND-API-INVENTORY-01.md` | AC-01 |
| WS9-D2 | `WS9-D2-MVP-CAPABILITY-TO-BROWSER-COVERAGE-MATRIX-01.md` | AC-02, AC-07 |
| WS9-D3 | `WS9-D3-EXECUTION-PROGRESS-GOVERNANCE-AND-EVIDENCE-GAP-ANALYSIS-01.md` | AC-03, AC-04, AC-05, AC-06 + ADD-AC-01, ADD-AC-02 |
| WS9-D4 | `WS9-D4-THREE-OPTION-DESIGN-COMPARISON-01.md` | AC-08 |
| WS9-D5 | `WS9-D5-RECOMMENDED-ARCHITECTURE-AND-BOUNDED-IMPLEMENTATION-FOOTPRINT-01.md` | AC-09, AC-10 + ADD-AC-03 |
| WS9-D6 | `WS9-D6-PROPOSED-ACCEPTANCE-CRITERIA-AND-TEST-MATRIX-01.md` | AC-11 + ADD-AC-05 |
| WS9-D7 | `WS9-D7-DRAFT-IMPLEMENTATION-COMMISSION-01.md` (**DRAFT / NOT ISSUED**) | AC-14 + ADD-AC-06 |
| WS9-D8 | this file | AC-12, AC-13, AC-14 |

## 3. Key evidence (source-grounded)

- **Verified request path (ADD-AC-01):** `/personas` `ask()` (`presence/src/routes/personas/+page.svelte:127-191`) → `apiFetch` double-submit CSRF (`presence/src/lib/api/csrf.ts`) → `POST /api/execute` (`presence/src/lib/api/personas.ts:92-109`) → Vite proxy `/api/*` → `localhost:8080` (`presence/vite.config.ts:14-33`) → FastAPI `POST /api/execute` behind `OperatorAuthMiddleware` + `require_permission(EXECUTE)` (`sutarti/web/api.py:548`) → `SutartiRuntime.execute` (`sutarti/runtime/core.py:260`) → actor path `_execute_congregation_via_chorais` (`:573-696` → `run_cognition_delegation`, `chorais/cli/cognition_integration.py:151`) or **chord path** `_execute_via_chorais` (`:484-540` → `run_chord_file`, `chord/bootstrap/run_chord.py:971` → `run_chord_source` `:700`: chord_to_scena → governance → Ollama fail-closed `:806-813` → `DefaultRuntimeLoop` `:924-927`) → evidence persisted (`persist_run_trace_artefact`/`persist_run_evidence` → `outputs/traces/*.json`) → response projected (`ActorResult` `core.py:669-682`; chord payload `:536` region) → live phases via `SutartiLiveBridge` (`sutarti/web/live.py:60-268`) over the EXISTING `/ws/live` + `/api/live/{channel}` transport (no WebSockets assumption needed — the existing transport suffices).
- **Chord-execution gap (AC-03):** three parts — no Presence input surface (no `chord_file` in `ActorRequest`; no Chord selection UI); no `RuntimeResult`-shaped rendering (distinct from `ActorResult`); browser cannot know cwd-relative fixture paths (needs allow-list). Chord-via-HTTP has zero test coverage today (only runtime-level `test_al5wp2_corrections.py`).
- **Progress/lifecycle gap (AC-04):** execution-level started/completed/failed is ALREADY live via the existing `executions` channel (consumed by `/operator`, not `/personas`); stage-level POST-HOC timeline already exists in `RuntimeResult.trace` (zero new machinery); stage-level LIVE streaming has no producer anywhere and is **excluded** as new instrumentation (addendum/instrument prohibition).
- **Governance/error/evidence (AC-05/AC-06):** canonical typed failures and refusal propagation exist end-to-end except one carriage gap — chord-path exception flattening in `core.py:536-541` (proposed additive `canonical_error` field A-2, projected via existing `typed_error_payload`); provenance/trace artefacts already persisted and retrievable; no evidence invention anywhere in the design.
- **Bounded existing tests run (recorded in WS9-D1 §8; all passing, read-only discipline):** `tests/unit/test_sutarti_execution_delegation.py` + `test_sutarti_execution_dark.py` (8 passed); `test_sutarti_bridge_x27.py` + `test_sutarti_dpi_provenance_surface_dpiwp1.py` (60 passed); `test_sutarti_operator_authorisation_x146.py` (22 passed); `test_alpha_demo_02_congregation_endpoint.py` (7 passed); `test_al5wp2_corrections.py` (20 passed); `test_wsle_m5_language_feature_corpus.py -k "G01 or g01"` (1 passed). Presence e2e suite **UNEXECUTED** — Playwright runner not installed (absent from `presence/package.json`/`node_modules`); disclosed, not silently skipped.

## 4. Preservation verification

| Protected surface | Recorded restriction | Status at return |
|---|---|---|
| XM8 | LOCKED / 405 members / digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` | UNCHANGED |
| Parser pins | `8602cb31`, `ab94d675`, `f1bf628f` | UNCHANGED |
| Reserved-word pin | 118 | UNCHANGED |
| M7 pins | existing | UNCHANGED |
| x140/x141 | frozen API contracts | UNCHANGED (proposed Sutarti adaptations are additive and outside certified/frozen surfaces; frozen surfaces keep their existing change authority per addendum §3) |
| FCQR R-31/R-32 | standing dispositions | UNCHANGED |
| Standing pauses | all thirteen, incl. Pause #12 | UNCHANGED / IN FORCE |
| WS6-C/D semantics | accepted agreement/consensus | UNCHANGED |
| WS-7 | canonical errors, provenance, journal, zero-call replay | UNCHANGED (design REUSES these contracts; no competing evidence model) |
| WS-4 | `ParallelCoordinator` contracts | UNCHANGED |
| Chord grammar / parser / IR | frozen | UNCHANGED (no parser touched; Chord files consumed through the existing `run_chord_file` entry point only) |
| Governance/replay contracts | frozen | UNCHANGED (no second execution engine, no alternative admission pathway) |
| CLE | `CHORD-LANGUAGE-EXTENSIONS` OPEN / DESIGNED / RATIFIED / NOT STARTED | UNCHANGED |
| Presence `/personas` route | accepted AD2-WP3 surface | UNCHANGED (Option B selected precisely because it does not mutate this route) |
| Fugue history / scratch | all prior records | UNCHANGED (additive appends only; pre-existing scratch preserved) |

## 5. Fugue recording performed (additive dated supersession only)

- Commission + addendum recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-DESIGN-AND-IMPLEMENTATION-ASSESSMENT-COMMISSION-01/` (`COMMISSION-ISSUED-01.md` + `INTEGRATION-BOUNDARY-ADDENDUM-ISSUED-01.md`).
- **WS-9 state recorded as ESSENTIAL / DESIGN ASSESSMENT RELEASED** (not implementation-released) via session-log `:24-instruments-abc-recorded-fr-ws9-released`, tranche-map addendum, active-tranche section, INDEX.md DATED UPDATE (13) — and a further return section for this assessment's completion (next `:NN` after `:24`).
- Staging: explicit per-path `git add` only (never `git add -A`) — the four instrument/addendum files, FR-D1..D7, WS9-D1..D8, session-log, tranche-map, active-tranche, INDEX.md, MVP-RESIDUAL-CONCERNS-REGISTER-01.md, and the commit message file.
- Commits: **local only; NO remote push** (verified post-commit — local ahead of `origin/main`). Recording commit is the immediate successor of entry baseline `6c65cdba`.

## 6. Explicit non-effects (AC-13, C9 boundaries)

This assessment did NOT: implement the new route or any Presence/Sutarti/Chorais product change; add a runtime API or event transport; change Chord grammar, governance or replay contracts; activate CLE; open ECOS-G; begin desirable MVP implementation; close WS-9 or MVP-ER-01; open a separate Sutarti workstream. WS9-D7 is a **DRAFT / NOT ISSUED** proposal — only the Authority can issue a WS-9 implementation commission.

## 7. AC-01..AC-14 + ADD-AC-01..ADD-AC-06 disposition summary

| Gate | Requirement | Disposition |
|---|---|---|
| AC-01 | Presence route/component/API inventory verified | **GREEN** — WS9-D1 (routes, components, endpoints, scripts, tests; e2e runner-absence disclosed) |
| AC-02 | Backend execution capabilities mapped | **GREEN** — WS9-D2 16-row matrix with hop-by-hop citations |
| AC-03 | Chord-file execution gap precisely established | **GREEN** — WS9-D3 G-CH-1..3 + HTTP-coverage-test gap |
| AC-04 | Progress/lifecycle presentation gap established | **GREEN** — WS9-D3 tier resolution (existing executions channel / post-hoc trace / excluded live stage streaming) |
| AC-05 | Governance refusal + canonical error rendering assessed | **GREEN** — WS9-D3 §5 (one carriage gap identified: chord-path exception flattening) |
| AC-06 | Provenance/evidence presentation assessed | **GREEN** — WS9-D2/WS9-D3 (persisted trace artefacts; zero-invention design) |
| AC-07 | Persona/cluster demonstration capabilities assessed | **GREEN** — WS9-D2 (persona + cluster loops browser-demonstrable today) |
| AC-08 | Three approaches compared | **GREEN** — WS9-D4 (A/B/C across 12 criteria with footprints) |
| AC-09 | Minimal recommended design selected with evidence | **GREEN** — Option B (smallest; zero mutation of accepted artefacts) |
| AC-10 | Bounded footprint and dependencies established | **GREEN** — WS9-D5 (~6 Presence files, 2 Sutarti adaptations, ~3 test files; ~2–3 days validated) |
| AC-11 | Golden/dark/browser-integration acceptance tests specified | **GREEN** — WS9-D6 (AC-WS9-1..7; refined 24-case matrix; ADD-AC specs) |
| AC-12 | Protected surfaces and runtime contracts preserved | **GREEN** — §4 table; zero tracked product change |
| AC-13 | No product implementation or unauthorised frontend expansion | **GREEN** — zero product edits; WS9-D7 remains DRAFT / NOT ISSUED |
| AC-14 | Complete design return and Authority STOP | **GREEN** — WS9-D1..D8 recorded; local commits; no push; **STOPPED at Authority review** |
| ADD-AC-01 | Presence → Sutarti → Chorais request path mapped | **GREEN** — §3 path (hop-by-hop, file:line) |
| ADD-AC-02 | Existing Sutarti API capabilities and gaps identified | **GREEN** — WS9-D3 §4 (incl. A-1/A-2 gap decomposition) |
| ADD-AC-03 | Minimal Sutarti adaptation footprint proposed | **GREEN** — A-1 (additive allow-list GET) + A-2 (additive `canonical_error` field) only |
| ADD-AC-04 | Governance, error, provenance, replay boundaries preserved | **GREEN** — design reuses existing contracts; no second engine/admission path/evidence model |
| ADD-AC-05 | End-to-end integration tests specified across all three components | **GREEN** — WS9-D6 I01–I04 + ADD-AC-05 specs |
| ADD-AC-06 | No independent Sutarti expansion or unauthorised protected-surface change | **GREEN** — both adaptations additive, permission-mapped, contract-reusing; nothing implemented |

**Commission disposition: GREEN — WS-9 design return complete; recommended design Option B, ~2–3 days, DRAFT commission prepared and NOT ISSUED. STOP at Authority review.**
