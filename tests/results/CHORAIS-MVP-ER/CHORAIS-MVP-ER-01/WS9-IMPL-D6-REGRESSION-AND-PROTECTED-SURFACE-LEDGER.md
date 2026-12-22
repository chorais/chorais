# WS9-IMPL-D6 — Regression and Protected-Surface Ledger

Programme: CHORAIS-MVP-ER-01
Workstream: WS-9
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-IMPLEMENTATION-COMMISSION-01
Executor: Zed (FM-M7 Fugue-Fast)
Date: 2026-12-22

## 1. Regression execution (WS9-M4, post-implementation)

Environment: repo root, Python 3.12.13 / pytest 9.2.0, `.venv/bin/python -m pytest`. All runs post-implementation (after Sutarti A-1/A-2 + Presence changes).

| Population | Command (files) | Result |
|---|---|---|
| WS-9 backend (A-1, A-2, cross-boundary) | `tests/unit/test_ws9_a1_demo_fixture_endpoint.py` `tests/unit/test_ws9_a2_canonical_error_carriage.py` `tests/unit/test_ws9_cross_boundary_dark.py` | **24 passed** (8 + 10 + 6) |
| Sutarti delegation + dark execution | `test_sutarti_execution_delegation.py` (1), `test_sutarti_execution_dark.py` (7) | **8 passed** |
| Sutarti operator authorisation / security / p6 truthfulness / boundary audit | `test_sutarti_operator_authorisation_x146.py` (22), `test_sutarti_operator_security_x146.py` (25), `test_sutarti_p6_surface_truthfulness_x146.py` (12), `test_sutarti_security_boundary_audit.py` (2) | **61 passed** |
| Sutarti bridge + DPI provenance + AL5WP2 corrections | `test_sutarti_bridge_x27.py` (30), `test_sutarti_dpi_provenance_surface_dpiwp1.py` (30), `test_al5wp2_corrections.py` (20) | **80 passed** |
| **Combined rerun (all above in one invocation)** | 12 files | **173 passed, 0 failed, 0 skipped** (65.79s) |
| Browser suite | `npm run test:e2e -- tests/e2e/ws9_demo.spec.ts --reporter=line` (Playwright chromium, real backend) | **9 passed** |
| Presence static gate | `npm run build` (production Vite build) | **PASS** |

Zero new failures. Zero unexplained drift. Per-file test counts verified by collection: delegation 1, exec-dark 7, op-auth 22, op-sec 25, p6 12, boundary-audit 2, bridge 30, dpi 30, al5wp2 20, ws9-a1 8, ws9-a2 10, ws9-cross 6 = 173.

Scope note: this commission's regression obligation is the implementation-affected populations above plus the browser suite and static build (Instrument B B5). The full-unit sweep (regression of record `python3 -m pytest tests/ -x0 -q`, 11,981/3 attributed C-1/C-2/C-3/12/412) was most recently executed and accepted at W2-M4 and is not re-executed by WS-9; the three standing failures remain attributed carried qualifications (SR-3/SR-4) and were not touched by this work.

## 2. Changed-path footprint audit (ADD-AC-06-TEST)

`git diff --stat` / `git status --porcelain` audited at return time. Complete tracked-change list:

- `sutarti/runtime/core.py` (+43), `sutarti/web/api.py` (+100), `sutarti/web/authorisation.py` (+6) — authorised A-2/A-1 only, additive.
- `presence/src/lib/components/Sidebar.svelte` (+1) — the single authorised nav line.
- `presence/package.json`, `presence/package-lock.json` — bounded Playwright enablement only (devDep + script).
- `presence/tests/e2e/playwright.config.ts` — bounded enablement corrections (webServer command, testDir).
- `chorais/web/static/**` — regenerated adapter-static output (59 deleted / 61 added hashed assets, `version.json`, `index.html`) — deterministic generated output of the additive source changes, disclosed; not a protected surface (see WS9-IMPL-D1 §2.4).
- New files: 6 Presence source files (`demo.ts`, 4 demo components, `routes/demo/+page.svelte`), `presence/tests/e2e/ws9_demo.spec.ts`, 3 backend test files, WS9-IMPL-D1..D8 deliverables, Fugue recording updates.

No other tracked file changed. **Zero Chorais core modifications. Zero mutations outside the authorised footprint.**

## 3. Protected-surface ledger

| Protected surface | Status |
|---|---|
| XM8 LOCKED / 405 members / digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` | UNCHANGED (no XM8 file touched) |
| Parser pins `8602cb31`, `ab94d675`, `f1bf628f` | UNCHANGED |
| Reserved-word pin 118 | UNCHANGED |
| Existing M7 pins | UNCHANGED |
| x140/x141 frozen API contracts | UNCHANGED (frozen-API suites green within operator/security populations) |
| Thirteen standing pauses, incl. Pause #12 | UNCHANGED |
| FCQR R-31 / R-32 standing dispositions | UNCHANGED |
| WS6-C/D accepted semantics | UNCHANGED (ws6a/ws6b fixtures execute identically; bridge suites green) |
| WS-7 canonical errors, attribution, journal, zero-call replay | UNCHANGED (A-2 is a projection of existing typed payloads only; provenance tests green) |
| WS-4 ParallelCoordinator contracts | UNCHANGED (cluster execution through existing coordinator; AL5WP2/W2 suites green) |
| Existing `/personas` route and components | UNCHANGED (BT-10 real-browser verification) |
| Sutarti admission, CSRF, authorisation controls | UNCHANGED (boundary-audit + authorisation suites green; A-1 mapping is additive READ) |
| CLE OPEN / DESIGNED / RATIFIED / NOT STARTED | UNCHANGED |

## 4. Scratch preservation

All 19 pre-existing untracked scratch entries preserved verbatim (enumerated in WS9-IMPL-D8 §3). New untracked artefacts are limited to: the 6 new Presence files, ws9 spec, 3 backend test files, 3 recorded instrument directories, WS9-IMPL deliverables, regenerated static-bundle assets, and `presence/test-results/` (empty — no failures).

## 5. Verdict

GREEN: regression green across every affected population, browser evidence executable and passing, footprint exactly the authorised scope, protected surfaces unchanged, zero product regressions.
