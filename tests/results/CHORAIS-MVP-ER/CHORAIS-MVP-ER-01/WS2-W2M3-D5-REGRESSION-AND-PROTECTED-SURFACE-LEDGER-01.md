# W2-M3-D5 — Regression and Protected-Surface Preservation Ledger

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Baseline:** entry HEAD `110d67bc` · **Product diff:** 3 files **+107/−0** (assembly_executor +11, cluster_executor +81, scena_executor +15) + new test suite (AC-11 ledger in §3)

## 1. Full-unit sweep decision (R06): DEFERRED — evidence-based

The full-unit sweep is **DEFERRED** for W2-M3, on the same evidence-based rationale accepted for the W2-M2 predecessor (W2-M2-D5 §1), restated here against the actual W2-M3 diff:

- The W2-M3 product diff is **3 files, +107/−0**, all inside `chorais/runtime/` (`cluster_executor.py`, `assembly_executor.py`, `scena_executor.py`), all additive declaration-carriage and admission code. No parser, grammar, fixture, manifest, golden corpus, pin or protected-surface file appears in the diff.
- The W2-M3-diffed code is directly covered by the targeted populations below — **1,350 passed + 82 subtests**, including every consumer of the three touched executors (managed Scena 106; assembly/execution 82; WS5 120+4; WS6-A/B/C/D 634+22; WS-7 178; W2-M1/W2-M2 suites green).
- The LE-M5 full-unit baseline (**11,913 passed / 3 failed / 12 skipped / 400 subtests**) governs the language corpus and is NOT a substitute for milestone evidence.
- **Trigger of record:** a cumulative full-unit reconciliation across all WS-2 implementation changes (W2-M1 + W2-M2 + W2-M3) is **MANDATORY before WS-2 programme-close** — this is the same trigger recorded at W2-M2 and remains binding (W2-M2-Q3 carried, not discharged).

## 2. Regression ledger (exact totals)

Every population executed 2026-12-22 against the W2-M3 working tree (`python3 -m pytest`, exact totals from recorded runs):

| # | Population | Files / scope | Result | Failures |
|---|---|---|---|---|
| 1 | New W2-M3 suite | `tests/unit/test_ws2_w2m3_metadata.py` | **24 passed + 6 subtests** | 0 |
| 2 | W2-M1 + W2-M2 + cluster executor + WS-4 coordinator + WS6-A | `test_ws2_w2m1_cognition_carriage.py`, `test_ws2_w2m2_fanout.py`, `test_cluster_executor.py`, `test_ws4_parallel_coordinator.py`, `test_ws6a_cluster_dispatch.py` | **126 passed + 6 subtests** | 0 |
| 3 | Assembly / execution consumers | `test_assembly_executor.py`, `test_execution_cluster.py`, `test_execution_assembly.py`, `test_runtime_context.py`, `test_execution_persona.py`, `test_x4112*.py`, `test_ir_persona_cluster_builder.py` | **82 passed** | 0 |
| 4 | x140/x141 freeze + chord-sanity | `test_runtime_api_freeze_x141.py`, x140, chord-sanity | **38 passed** | 0 |
| 5 | WS6-B + WS6-C (6 files) | `test_ws6b_collective_results.py`; `test_ws6c_alias_binding.py`, `test_ws6c_emr_collective_replay.py`, `test_ws6c_governed_agreement.py`, `test_ws6c_m7_fix_native_format_correction.py`, `test_ws6c_member_resolution_table.py`, `test_ws6c_r28_multiple_outputs.py` | **183 passed** | 2 — **C-1, C-2 (standing)** |
| 6 | WS6-D (11 files) | `test_ws6d_d1.py`, `test_ws6d_d2l1.py`…`test_ws6d_d2l5.py`, `test_ws6d_d3_csp.py`, `test_ws6d_d4a.py`, `test_ws6d_d4b.py`, `test_ws6d_d5.py`, `test_ws6d_d6.py` | **451 passed + 22 subtests** | 1 — **C-3 (standing)** |
| 7 | WS-7 M1–M4 | `test_ws7_m1.py`, `test_ws7_m2.py`, `test_ws7_m3.py`, `test_ws7_m4_ad5.py`, `test_ws7_m4_stage_router.py` | **178 passed** | 0 |
| 8 | WS5 consumers | ws5a dispatch/e2e, `test_ws5b_p4_e2e.py`, `test_ws5c_nso_native_structured_output.py`, `test_ws5c_pmr_persona_materialisation.py`, `test_ws5c_schema_carriage.py` | **120 passed + 4 subtests** | 0 |
| 9 | WS3 corpora (language conformance) | ws3a–ws3d | **42 passed + 44 subtests** | 0 |
| 10 | Managed Scena | `tests/mvp/scena/` | **106 passed** | 0 |
| | **TOTAL** | | **1,350 passed + 82 subtests** | **3 failed = exactly C-1/C-2/C-3** |

**Standing failure signatures re-verified (AC-12):** all three failures are digest mismatches in which the code side produces the LOCKED XM8 digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` while the pin constants hold stale values — C-1 (M7 exempt-surface digest pin), C-2 (persona M7 pin), C-3 (DS18 stale XM8 manifest constant). Unchanged standing qualifications; no test skipped, weakened or repinned.

**Predecessor reconciliation:** W2-M2 recorded 1,326 passed + 76 subtests. W2-M3 adds exactly the new suite (+24 tests, +6 subtests) and touches no other population's membership → 1,326 + 24 = 1,350 passed; 76 + 6 = 82 subtests. **Delta reconciles exactly; zero unexplained drift.**

## 3. Protected-surface ledger (AC-11, AC-09)

| Surface | Status | Evidence |
|---|---|---|
| Product diff blast radius | 3 runtime files +107/−0, all additive; no deletions, no signature changes | `git diff --stat` (D2 §1) |
| `parallel_coordinator.py` | 0-line diff — WS-4 coordinator reused unchanged | absent from `git diff` |
| `_arbitrate` / arbitration path | 0-line diff — `first_non_empty` unchanged | D4 §1 |
| WS6-C/D agreement & consensus sources | 0-line diff | D4 §6 |
| Accepted-output journal / replay | 0-line diff | D4 §5 |
| x140/x141 frozen API (`ScenaExecutor`, `StageExecutor`, `DefaultStageExecutor`, tool executors) | PASS — private helpers/additive internals only, no public signature change; freeze suites green (D5 row 4: 38 passed) | freeze test metadata check is `issubset` — additive metadata keys permitted |
| XM8 | LOCKED, 405 members, digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` unchanged; C-3 is the stale DS18 constant only | D5 row 6 failure signature |
| Parser pins `8602cb31` / `ab94d675` / `f1bf628f` | Unchanged — no grammar/parser file touched | absent from diff |
| Reserved-word pin 118 | Unchanged | absent from diff |
| M7 pins | Unchanged — C-1/C-2 are the standing stale-constant qualifications, not W2-M3 effects | D5 row 5 failure signatures |
| FCQR R-31/R-32 | Standing dispositions untouched | no FCQR path in diff |
| Thirteen standing pauses incl. Pause #12 | All binding — no checkpoint/restart implementation | no pause-related path in diff |
| CLE `CHORD-LANGUAGE-EXTENSIONS` | OPEN / DESIGNED / RATIFIED / NOT STARTED — no grammar, syntax or language primitive added | WS3 corpora + chord-sanity green (rows 4, 9) |
| Fixtures / manifests / golden corpora | Untouched — no fixture or manifest path in the diff | `git diff` file list |
| Pre-existing scratch | 17 untracked entries preserved, untouched, uncommitted | P01 (D7 verifies) |

## 4. Drift statement

**Zero new failures. Zero unexplained drift.** Every population's result reconciles exactly with its W2-M2 predecessor count plus the attributable delta (new W2-M3 suite). The three standing attributed failures C-1/C-2/C-3 remain visible with identical signatures and are carried, not waived (W2-M2-Q1 / AC-12).

— W2-M3-D5 END —
