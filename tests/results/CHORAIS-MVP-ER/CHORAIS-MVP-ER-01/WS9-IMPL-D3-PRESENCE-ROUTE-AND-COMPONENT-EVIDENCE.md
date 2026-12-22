# WS9-IMPL-D3 — Presence Route and Component Implementation Evidence

Programme: CHORAIS-MVP-ER-01
Workstream: WS-9
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-IMPLEMENTATION-COMMISSION-01
Executor: Zed (FM-M7 Fugue-Fast)
Date: 2026-12-22

## 1. Architecture (Option B as ratified)

```
Presence /demo  →  Sutarti API  →  Chorais Core  →  results/evidence  →  Sutarti  →  Presence
       (existing auth/CSRF/apiFetch)   (POST /api/execute)   (run_chord_file)      (existing /ws/live + /api/live/{channel})
```

One additive dedicated route. The existing `/personas` route and all existing components are untouched (BT-10 verifies `/personas` remains functional in the browser suite).

## 2. Implemented files

| File | Purpose |
|---|---|
| `presence/src/routes/demo/+page.svelte` (193 lines) | Route orchestration: fixture load → selection → submission → live progress → result/refusal → provenance |
| `presence/src/lib/api/demo.ts` (150 lines) | Wire-shape types verified against actual Sutarti responses; `looksLikeGovernanceRefusal` presentational heuristic; `buildStageTimeline` derived from real trace events (`metadata.stage_id`) |
| `presence/src/lib/components/demo/FixturePicker.svelte` (80) | Server-allow-list fixture selection (only what `GET /api/demo/chord-fixtures` returns; no free-form path input) |
| `presence/src/lib/components/demo/ExecutionProgress.svelte` (148) | Execution-level live phases from the existing live transport |
| `presence/src/lib/components/demo/ChordResultPanel.svelte` (254) | Accepted `RuntimeResult` output, canonical typed-error fields, governance-refusal rendering |
| `presence/src/lib/components/demo/ProvenancePanel.svelte` (90) | Execution identity (`exec_id`/execution id), trace/evidence links, node attribution |

All components carry `data-testid` attributes matching the browser specification (`ws9_demo.spec.ts`).

## 3. Required route capabilities (§C3-A) vs. implementation

| Capability | Implementation | Reuse |
|---|---|---|
| Known-good Chord fixture selection | `FixturePicker` fed exclusively by A-1 endpoint | A-1 allow-list; existing `apiFetch` |
| Execution submission | `POST /api/execute` with the selected fixture path | Existing authenticated API + CSRF path unchanged |
| Persona/cluster demonstration | Fixtures include persona and cluster chords from the allow-list | Existing Chorais execution core |
| Execution-level progress | Existing `SutartiLiveBridge` (`/ws/live` → `/api/live/{channel}`) executions channel — the same transport consumed by `/operator` | Existing transport; no WebSockets added, no new events |
| Completed output | `ChordResultPanel` renders the `RuntimeResult` wire shape (`status`, `final_stage_id`, `termination_reason`, `accumulated_outputs`, …) | Existing response contract |
| Post-hoc stage timeline | `buildStageTimeline` from real `trace` events (`metadata.stage_id`) — post-hoc only; live stage-level streaming excluded per §C6 | Existing `RuntimeResult.trace` |
| Canonical error presentation | `canonical_error` fields (`error_code`, `error_type`, `message`, `filename`) rendered verbatim; string fallback path preserved | A-2 additive field |
| Governance refusal | `looksLikeGovernanceRefusal` presentational heuristic over the real fail-closed payload — refusal rendered as a distinct state, never as success | Existing governance semantics |
| Execution identity / provenance | `ProvenancePanel` over existing identity/evidence fields returned by the execution contract | WS-7 provenance contract |

## 4. Verification

- `npm run build` (production Vite build): **PASS** — this is the static gate; eslint/svelte-check not installed in this environment (recorded in WS9-IMPL-D1 §4).
- The compiled `/demo` route is present in the regenerated static bundle (`chorais/web/static/_app/immutable/nodes/12.BHkX60Ia.js`), confirming route registration.
- The route is exercised end to end by the executable browser suite (WS9-IMPL-D4): real login → real `/demo` → real fixture picker → real submission → real Chorais execution → real rendering.
- No fake execution engine, no substituted result, no second parser, no new transport.

## 5. Boundary preservation

- `presence/src/routes/demo/` and `presence/src/lib/components/demo/` are wholly new directories; no existing route, component, store or layout file was modified except the single authorised `Sidebar.svelte` nav line.
- Existing authentication, CSRF and API facilities were reused, not reimplemented. BT-12 verifies they remain effective.
