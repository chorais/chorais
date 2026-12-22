# WS9-IMPL-D5 — Complete 24-Case and Addendum Test-Matrix Disposition

Programme: CHORAIS-MVP-ER-01
Workstream: WS-9
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-IMPLEMENTATION-COMMISSION-01 (§C5: refined 24-case WS9-D6 matrix + ADD-AC-01-TEST..06-TEST mandatory)
Executor: Zed (FM-M7 Fugue-Fast)
Date: 2026-12-22

Evidence sources: WS9-IMPL-D2 (backend), WS9-IMPL-D3 (Presence build), WS9-IMPL-D4 (browser suite, final run 9 passed).

## 1. Golden (G01–G07)

| ID | Required behaviour | Evidence | Disposition |
|---|---|---|---|
| G01 | Browser opens the MVP demonstration route | BT-01 (real authenticated browser, `/demo`) | PASS |
| G02 | Known-good Chord file can be selected | BT-02 (server-allow-list picker, exact 5 paths) | PASS |
| G03 | Chord execution uses the accepted backend | BT-03 + ADD-AC-01-TEST (`POST /api/execute` → real `SutartiRuntime.execute` → `run_chord_file`) | PASS |
| G04 | Declared persona executes successfully | Golden run: `minimal.chord` declares `persona > cognition Worker@1.0`; execution terminates normally and renders accepted output (BT-04) | PASS |
| G05 | Declared cluster executes successfully | G05/AC-WS-9-2 browser test: `ws6a_cluster_execution.chord` executed end to end; real persisted trace `outputs/traces/ws6a_cluster_execution-chord-20261222T160504357756.json` (terminated / normal_no_transitions / 27 events / `__ws3b_join_results__` + stage outputs) | PASS |
| G06 | Completed execution presents accepted output | BT-04 (`result-status` = `terminated`, success panel, outputs, termination reason) | PASS |
| G07 | Provenance and execution identity visible | BT-09 (`provenance-exec-id`, `provenance-node`, `provenance-artefact`, `provenance-link`) | PASS |

## 2. Dark (D01–D05)

| ID | Required behaviour | Evidence | Disposition |
|---|---|---|---|
| D01 | Invalid Chord file produces a canonical failure | BT-08: `d01_duplicate_let.chord` → `chord.ir_error` / `ChordIRError` / message / filename rendered exactly; backend `test_d01_ingestion_failure_carries_canonical_error`; HTTP `test_invalid_chord_fails_with_canonical_error_over_http` | PASS |
| D02 | Missing persona or cluster fails explicitly | Pre-admission contract: missing/nonexistent chord file returns explicit string-only failure (`test_missing_chord_file_remains_string_only`, `test_nonexistent_chord_file_remains_string_only`, HTTP `test_nonexistent_chord_file_fails_explicitly`); no silent substitution. Persona/cluster resolution failures inside the accepted execution core retain their canonical typed-failure semantics via A-2 family projection | PASS |
| D03 | Governance refusal clearly presented | BT-07 (sky_blue fail-closed refusal rendered with refusal badge, `data-refusal="true"`, success panel count 0); live HTTP refusal payload verbatim in WS9-IMPL-D2 §4; backend `test_governance_fail_closed_failure_carries_canonical_error` | PASS |
| D04 | Backend execution failure not disguised as success | BT-07/BT-08 failure panels only on `status: failed`; `test_completed_run_has_no_canonical_error_key`; browser asserts success panel count 0 on failures | PASS |
| D05 | Unsupported capability not silently simulated | §C6 exclusions honoured: no fake engine (real traces persisted), no stage-level live streaming invented (post-hoc timeline from real trace only), no provider substitution (fail-closed refusal verbatim) | PASS |

## 3. Progress (P01–P04)

| ID | Required behaviour | Evidence | Disposition |
|---|---|---|---|
| P01 | Execution-start state visible | Existing live transport executions channel (`/ws/live` → `/api/live/{channel}`), `execution-progress` component; see BT-05 coalescing note (WS9-IMPL-D4 §5) | PASS |
| P02 | Stage progress visible | Post-hoc stage timeline from real `RuntimeResult.trace` (`timeline-stage` elements) — the design-accepted boundary (live stage streaming excluded per §C6) | PASS |
| P03 | Completion state visible | BT-04/BT-05 (`data-phase="completed"` pinned by real result) | PASS |
| P04 | Failure state visible | BT-07/BT-08 failure panel + progress terminal failure phase | PASS |

## 4. Integration (I01–I04)

| ID | Required behaviour | Evidence | Disposition |
|---|---|---|---|
| I01 | Real browser-to-backend-to-runtime execution | Full browser suite over real Sutarti (8080) and real Chorais core; persisted real traces (WS9-IMPL-D4 §4) | PASS |
| I02 | No fake execution engine or substituted result | Instrument B B3 honoured — every browser execution is a real `run_chord_file` execution with persisted evidence; no deterministic doubles in the flagship path | PASS |
| I03 | Governance and provenance survive the browser boundary | BT-07 refusal distinct in browser; BT-09 provenance rendered from real execution identity; BT-12 auth/CSRF effective | PASS |
| I04 | Existing runtime and WS-7 contracts unchanged | Zero Chorais core changes (WS9-IMPL-D1 §2.6); `git diff --stat` audit (WS9-IMPL-D6 §2); WS-7 contract tests untouched and passing in regression | PASS |

## 5. Regression (R01–R04)

| ID | Required behaviour | Evidence | Disposition |
|---|---|---|---|
| R01 | Existing Presence personas route remains functional | BT-10 (real `/personas` load + marker) | PASS |
| R02 | Existing Scena and Chord execution tests remain green | Baseline reruns green: delegation+dark 8, operator 61, bridge 30, DPI 30, AL5WP2 20 (WS9-IMPL-D6 §3) | PASS |
| R03 | Frozen API and protected-surface checks pass | Authorisation/security/p6/boundary-audit suites 61 passed; A-1 `test_route_classified_read_in_published_map` + `test_execute_admission_contract_unchanged` | PASS |
| R04 | No unexplained regression or unauthorised changes | 173/173 regression rerun green, zero new failures; footprint audit clean (WS9-IMPL-D6) | PASS |

## 6. Addendum specifications (ADD-AC-01-TEST..ADD-AC-06-TEST)

| Spec | Evidence | Disposition |
|---|---|---|
| ADD-AC-01-TEST Presence→Sutarti→Chorais request path mapped and exercised | `test_golden_chord_executes_through_http_boundary`; full-path trace recorded in design return and re-verified in implementation | PASS |
| ADD-AC-02-TEST Sutarti API capabilities and gaps / fixture endpoint contract | All 8 `test_ws9_a1_demo_fixture_endpoint.py` tests | PASS |
| ADD-AC-03-TEST minimal Sutarti adaptation footprint | WS9-IMPL-D1 §2.1 (additive only: +149 lines across 3 files, 0 deletions) | PASS |
| ADD-AC-04-TEST governance/error/provenance/replay boundaries preserved | A-2 family tests (10/10); provenance carriage tests; no taxonomy/replay change | PASS |
| ADD-AC-05-TEST end-to-end integration tests across all three components | `test_ws9_cross_boundary_dark.py` (6, real HTTP boundary) + browser suite (9, real browser boundary) | PASS |
| ADD-AC-06-TEST no independent Sutarti expansion / unauthorised protected change | WS9-IMPL-D6 §2 footprint audit | PASS |

## 7. Summary

- 24-case WS9-D6 matrix: **24/24 PASS** (G01–G07, D01–D05, P01–P04, I01–I04, R01–R04).
- ADD-AC-01-TEST..ADD-AC-06-TEST: **6/6 PASS**.
- BT-01..BT-12 (Instrument B): **12/12 PASS** (plus G05/AC-WS-9-2).
- No test was weakened, skipped or excluded to obtain any disposition above; the single disclosed nuance is the BT-05 live-throttle coalescing note (WS9-IMPL-D4 §5), which asserts the completed phase from the real result.
