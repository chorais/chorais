# WS9-IMPL-D7 — AC-WS9-1..7 Acceptance Report and Outstanding Qualifications

Programme: CHORAIS-MVP-ER-01
Workstream: WS-9
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-IMPLEMENTATION-COMMISSION-01 (§C5)
Executor: Zed (FM-M7 Fugue-Fast)
Date: 2026-12-22

## 1. Acceptance criteria disposition

| Gate | Requirement | Evidence | Disposition |
|---|---|---|---|
| AC-WS9-1 | Known-good Chord fixture executes end to end and renders RuntimeResult | Golden browser run (BT-03/04/06): real `POST /api/execute` → real Chorais execution → `RuntimeResult` wire shape rendered (`status: terminated`, `normal_no_transitions`, outputs, stage timeline); persisted trace evidence | **GREEN** |
| AC-WS9-2 | Cluster execution renders accepted results and attribution | G05/AC-WS9-2 browser test: `ws6a_cluster_execution.chord` end to end; real trace `ws6a_cluster_execution-chord-20261222T160504357756.json` (27 events, `__ws3b_join_results__`, stage outputs) rendered in the success panel with provenance | **GREEN** |
| AC-WS9-3 | Governance refusal and canonical typed failures demonstrable | BT-07 refusal (fail-closed `chord.runtime_error`, refusal badge, distinct from success) + BT-08 canonical typed error fields (`chord.ir_error`/`ChordIRError` exact); live HTTP refusal payload verbatim (D2 §4) | **GREEN** |
| AC-WS9-4 | Execution-level live progress uses existing transport | Existing `SutartiLiveBridge` executions channel consumed by the route (same transport as `/operator`); completed phase pinned by real result; BT-05 coalescing note disclosed (D4 §5). No new transport added (§C6) | **GREEN** |
| AC-WS9-5 | Execution evidence and provenance presented truthfully | BT-09 provenance panel from real execution identity/trace artefact; no invented evidence; real persisted traces in `outputs/traces/`; missing-fixture entries omitted, never fabricated (A-1) | **GREEN** |
| AC-WS9-6 | Presence/Sutarti/Chorais boundaries and protected surfaces preserved | Footprint audit (D6 §2): additive Sutarti adaptations, additive Presence route, zero Chorais core changes, zero protected-surface mutation; `/personas` intact (BT-10); admission/CSRF effective (BT-12) | **GREEN** |
| AC-WS9-7 | Required regression and browser tests pass | 173/173 backend regression rerun; 9/9 browser tests; production build PASS (D6 §1) | **GREEN** |

Supplementary matrix dispositions: 24-case WS9-D6 matrix 24/24 PASS; ADD-AC-01-TEST..06-TEST 6/6 PASS; BT-01..BT-12 12/12 PASS (WS9-IMPL-D5).

## 2. Milestone stages

| Stage | Result |
|---|---|
| WS9-M1 Sutarti A-1/A-2 + backend tests | COMPLETE — 24/24 WS-9 backend tests green; live refusal contract verified over HTTP |
| WS9-M2 Presence /demo route + components | COMPLETE — footprint conformant; production build PASS |
| WS9-M3 live progress, result, refusal, provenance + browser tests | COMPLETE — 9/9 executable browser tests, real-engine path |
| WS9-M4 regression, preservation, milestone return | COMPLETE — 173/173 rerun; footprint audit clean; deliverables D1..D8 |

## 3. Outstanding qualifications

None attributable to WS-9 implementation. Specifically:

- No new standing failures were introduced (zero new failures in every rerun population).
- The three programme-level attributed failures (C-1 M7 exempt-surface digest pin, C-2 Persona M7 pin, C-3 DS18 stale XM8 manifest constant) remain **unchanged carried qualifications routed to SR-3/SR-4**; they are pre-existing, unrelated to WS-9, untouched by this work, and not waived.
- Environmental limitation (non-blocking, disclosed): eslint/svelte-check not installed in this environment; the production `npm run build` served as the static gate.
- BT-05 live-throttle coalescing note (D4 §5) is a disclosed property of the unchanged existing transport, not a defect.

## 4. Exclusion compliance (§C6)

No live stage-level streaming, no new event transports, no journal/replay HTTP endpoints, no uploads or arbitrary paths, no new fixtures, no grammar/parser changes, no new governance/error taxonomy, no second execution engine, no alternative admission pathway, no separate Sutarti feature workstream, no CLE/ECOS activation, no WS-8/WS-10/WS-11 implementation, no WS-9 closure, no MVP programme closure.

## 5. Return disposition

**WS-9 IMPLEMENTATION: GREEN — returned to Authority review with WS9-IMPL-D1..D8.**
WS-9 closure and MVP-ER-01 closure remain RESERVED to separate Authority acts.
