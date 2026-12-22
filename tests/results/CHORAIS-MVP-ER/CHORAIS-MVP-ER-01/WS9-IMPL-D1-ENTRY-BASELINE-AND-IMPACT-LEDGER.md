# WS9-IMPL-D1 — Entry Baseline and Implementation Impact Ledger

Programme: CHORAIS-MVP-ER-01
Workstream: WS-9, Browser Demonstration and Integration
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-IMPLEMENTATION-COMMISSION-01
Executor: Zed (FM-M7 Fugue-Fast)
Date: 2026-12-22

## 1. Entry conditions verified (§C2)

| Condition | Evidence | Result |
|---|---|---|
| Current HEAD and branch | `07ccaa82` on `main` (local commits only; no remote push performed at any point) | PASS |
| Design acceptance recording | `:25-fr-and-ws9-assessments-returned` (session-log) + instruments recorded verbatim under `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` | PASS |
| WS9-D1..D8 design evidence | Present (recorded under the design-assessment return) | PASS |
| Presence routes and API contracts | `/personas` route and `POST /api/execute` contract inspected and unchanged | PASS |
| Sutarti execution and permission mappings | `Permission.READ` map and `OperatorAuthMiddleware` inspected | PASS |
| Chorais execution entry points | `run_chord_file` → `run_chord_source` (`chord/bootstrap/run_chord.py`) unchanged | PASS |
| Protected-surface membership | No protected surface touched (see WS9-IMPL-D6) | PASS |
| Pre-existing scratch | 19 untracked scratch entries inventoried and preserved verbatim (see WS9-IMPL-D8) | PASS |
| Baseline test populations | Regression populations established (see WS9-IMPL-D6) | PASS |
| Material conflicts | None found | PASS |

## 2. Implementation impact ledger (exact changed paths)

### 2.1 Sutarti (adaptations A-1, A-2) — additive only

| Path | Change | Lines |
|---|---|---|
| `sutarti/runtime/core.py` | ADD `+43` — `_canonical_error_payload()` helper (A-2) and additive wiring in the `_execute_via_chorais` except-branch only | +43 |
| `sutarti/web/api.py` | ADD `+100` — `DEMO_CHORD_FIXTURE_ALLOWLIST` (5 entries), `list_demo_chord_fixtures()`, additive `GET /api/demo/chord-fixtures` route (A-1) | +100 |
| `sutarti/web/authorisation.py` | ADD `+6` — `("GET", "/api/demo/chord-fixtures"): Permission.READ` permission mapping | +6 |

Zero Sutarti deletions. Zero modifications of existing Sutarti handlers, admission, CSRF or authorisation logic.

### 2.2 Presence (Option B additive route) — additive only

| Path | Change | Lines |
|---|---|---|
| `presence/src/lib/api/demo.ts` | NEW — types mirroring verified wire shapes; `looksLikeGovernanceRefusal` presentational heuristic; `buildStageTimeline` from trace `metadata.stage_id` | 150 |
| `presence/src/lib/components/demo/FixturePicker.svelte` | NEW | 80 |
| `presence/src/lib/components/demo/ExecutionProgress.svelte` | NEW | 148 |
| `presence/src/lib/components/demo/ChordResultPanel.svelte` | NEW | 254 |
| `presence/src/lib/components/demo/ProvenancePanel.svelte` | NEW | 90 |
| `presence/src/routes/demo/+page.svelte` | NEW — the `/demo` MVP demonstration route | 193 |
| `presence/src/lib/components/Sidebar.svelte` | ADD 1 navigation entry (`{ href: '/demo', label: 'MVP Demo' }`) — the single permitted nav line | +1 |

### 2.3 Test enablement (Instrument B B2 bounded)

| Path | Change |
|---|---|
| `presence/package.json` | ADD `@playwright/test` ^1.66.1 devDependency; ADD `test:e2e` script (`playwright test --config tests/e2e/playwright.config.ts --project=chromium`) |
| `presence/package-lock.json` | Lockfile updated correspondingly (+46 lines) |
| `presence/tests/e2e/playwright.config.ts` | Enablement corrections: `webServer.command` fixed to `npm run dev -- --port 5173 --strictPort` (previous command built adapter-static and ran a non-existent `node build` — never served the baseURL port); `testDir` corrected from `./tests/e2e` to `.` (the config file itself lives inside `tests/e2e/`, so the previous value resolved to a non-existent nested path); `reporter` retained. No project/dependency changes beyond the devDependency |
| `presence/tests/e2e/ws9_demo.spec.ts` | NEW — BT-01..BT-12 executable browser specifications | 199 |

Installed browser runtime: Playwright chromium headless shell (local environment only). Exact versions recorded in WS9-IMPL-D4.

### 2.4 Generated static bundle (disclosed, not a protected surface)

Running the existing `npm run build` static gate caused the tracked adapter-static output under `chorais/web/static/` to regenerate: 59 deleted hashed `_app/immutable/*` assets, 61 new untracked hashed assets, plus refreshed `_app/version.json` and `index.html`. The regenerated bundle includes the compiled `/demo` route (verified present in `_app/immutable/nodes/`). This is deterministic generated output of the authorised additive source changes, not a hand edit and not a protected surface; it is included in the per-path staging and disclosed here and in WS9-IMPL-D6 per ADD-AC-06 truthfulness.

### 2.5 Backend test files (new)

| Path | Lines | Tests |
|---|---|---|
| `tests/unit/test_ws9_a1_demo_fixture_endpoint.py` | 183 | 8 |
| `tests/unit/test_ws9_a2_canonical_error_carriage.py` | 202 | 10 |
| `tests/unit/test_ws9_cross_boundary_dark.py` | 196 | 6 |

### 2.6 Chorais core

**ZERO Chorais core modifications** — confirmed by `git status`: no tracked file outside `sutarti/`, `presence/`, `chorais/web/static/` (generated bundle), `.fugue/` (recording) and `tests/` (new WS-9 tests + deliverables) was modified. Zero new fixtures. Zero grammar/parser changes.

## 3. Footprint conformance against Instrument A §A4

| Expected | Actual | Verdict |
|---|---|---|
| ~6 additive Presence files | 7 source files (6 new + api/demo.ts … exactly 6 new files + 1 nav line in an existing file) | CONFORMANT (6 new files + 1 nav line) |
| One navigation addition | 1 line in `Sidebar.svelte` | CONFORMANT |
| Two bounded Sutarti adaptations | A-1 + A-2 exactly as authorised | CONFORMANT |
| ~3 new test files | 3 backend test files + 1 browser spec file | CONFORMANT (~3 + spec) |
| Zero Chorais core modifications | 0 | CONFORMANT |
| Zero new fixtures | 0 (allow-list references existing tracked fixtures only) | CONFORMANT |

No expansion beyond the accepted footprint occurred; no §C9 STOP condition was encountered during implementation.

## 4. Environmental limitations (disclosed, non-blocking)

- `eslint` is not installed in this environment (`sh: eslint: command not found`); `svelte-check` likewise unavailable. The executed static gate is the production `npm run build` (passed). Recorded as an environmental limitation, not a check skipped by choice.
- `@playwright/test` browsers installed locally as required by Instrument B B2; no unrelated frontend tooling upgraded.
