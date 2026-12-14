# D10: Regression Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14
Gates: G5 (Regression), LST-AST-4

---

## 1. Regression Matrix

All runs via `.venv/bin/python -m pytest … -q` from the repo root. All green at the final state (commits `4d27f641` + `1a3376f2` + the LST family).

| Suite | Files | Result |
|---|---|---|
| Chord syntax | `tests/chord/syntax` | PASS |
| Chord ergonomics | `tests/chord/ergonomics` | PASS |
| Scena IR | `tests/unit/test_scena_ir.py`, `test_scena_ir_stage_graph_x5337.py` | PASS |
| Effective IR | `test_scena_effective_ir.py`, `test_scena_end_to_end_effective_ir.py`, `test_effective_ir_to_scena_ast_x5410a1.py`, `test_chorus_effective_ir.py` | PASS |
| WS-4 conformance (6 files) | `test_ws4_parallel_coordinator.py`, `test_ws4_probe_conformance.py`, `test_ws4_runtime_loop_parallel.py`, `test_ws4_stage_executor_parallel.py`, `test_ws4_timeout_modes_t3.py`, `test_ws4_wait_semantics_w2.py` | PASS |
| Timeout semantics | `tests/test_g5_timeout_semantics.py` | PASS |
| Round-trip | `tests/test_roundtrip_g2b.py`, `test_roundtrip_validation_g26.py` | 87 passed |
| **RC-WS4-6 conformance family** | `tests/unit/test_lst_level_s_timeout.py` | **33 passed** |
| Aggregate (carriage-phase run) | The above minus LST | 240 passed + 21 subtests, 0 failures |

## 2. Gate Relevance of Each Suite

| Suite | Guards |
|---|---|
| Syntax/ergonomics | Grammar amendment introduced no regression in previously accepted language forms (LST-34 leg) |
| Scena/Effective IR suites | IR carriage (builder fallback) did not disturb existing extraction pathways — Level-I parallel timeout precedence intact (ST-10) |
| WS-4 conformance | The six accepted WS-4 concurrency capabilities remain intact; no runtime change occurred (digests unchanged) |
| G5 timeout semantics | Existing timeout contract (D3 of WS-4) preserved |
| Round-trip ×2 | Raising fidelity: new timeout emission does not break existing round-trip contracts |
| LST family | New acceptance coverage (D9) |

## 3. Preservation Gates

| Gate | Status |
|---|---|
| LST-AST-4: full parser/AST/IR/round-trip regression | **SATISFIED** (all suites above) |
| Existing parser or AST regressions (ST-09) | NOT TRIGGERED |
| Existing Level-I timeout semantics changed (ST-10) | NOT TRIGGERED (suite + untouched-visitor evidence) |
| Silent carriage without consumption (ST-11) | NOT TRIGGERED (D8 runtime evidence) |

## 4. Known Non-Regressions

- `ChordLexer.py` header-path digest variance: attributed generation artefact (D5 §2.2), no semantic effect.
- XM8 lockdown subtest failures for the 5 drifted pinned surfaces: **expected posture** — red pending the separately authorised re-freeze act (D11). Not a code regression; the manifest correctly reports authorised drift.

## 5. Gate Determination

**Gate G5 (Regression): SATISFIED.** Existing language, runtime, System Probe and round-trip tests remain passing; the only red is the expected pre-re-freeze lockdown drift.
