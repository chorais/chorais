# W2-M1-D5 — Regression, Protected-Surface and Drift Ledger (incl. Targeted-Sweep Decision)

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `4a4ff049`

## 1. Targeted-sweep decision (commission §4 M1.3)

**Decision: targeted sweep, full-unit sweep DEFERRED.** Basis:

1. The W2-M1 diff touches exactly three files, all in the managed execution path (`cluster_executor.py`, `assembly_executor.py`, `scena_executor.py`) — no parser, grammar, lowering, evaluator, Canonical Scena file, fixture, manifest or certified surface.
2. The executed targeted population directly covers every touched module and every consumer of the changed behaviour: cluster/assembly/scena execution, persona execution consumers, WS5 (persona dispatch/e2e/schema carriage — persona-field consumers), WS6-A..D (cluster semantics), WS-7 (error/replay), x140/x141 (API freeze), chord-sanity negative conformance and the WS3-A..D language fixture corpora (language conformance — confirms no language regression, per the standing rule that stale chord files are renovated rather than the language regressed).
3. The LE-M5 full-unit sweep of record (11,913/3/12/400 with attributed failures, baseline `6ca145a5`) governs the language baseline; no language or protected surface changed under W2-M1, so re-running it now would add no information and its standing attributed failures (C-1..C-3) are carried unchanged. Per pre-M1 §8 discipline, any later material baseline change requires its own relevance assessment; the full sweep is deferred to programme-close reconciliation (consistent with AD-10/E3 disposition of the fastlane fingerprint concern).
4. If the Authority judges the governing regression policy requires a full sweep at this gate, Zed will execute it on request before W2-M1 acceptance is finalised.

## 2. Executed regression ledger (exact commands `python3 -m pytest <targets> -q`)

| Population | Files | Result |
|---|---|---|
| W2-M1 new suite | `tests/unit/test_ws2_w2m1_cognition_carriage.py` | **18 passed** |
| Core touched-path | `test_cluster_executor.py`, `test_assembly_executor.py`, `test_execution_cluster.py`, `test_execution_assembly.py`, `test_runtime_context.py` | **70 passed** |
| Managed scena | `tests/mvp/scena/` (incl. x1111 e2e golden/dark, provenance, governance typed errors, failure cascade) | **106 passed** |
| API freeze | `test_runtime_api_freeze_x141.py`, `test_runtime_api_surface_freeze_x140.py` | **passed** |
| WS6-A/B/C | `test_ws6a_cluster_dispatch.py`, `test_ws6b_collective_results.py`, `test_ws6c_*.py` (6 files) | 225 passed, **2 failed = C-1, C-2** |
| WS6-D | `test_ws6d_d1..d5` (10 files) | 417 passed + 14 subtests, **1 failed = C-3** |
| WS-7 | `test_ws7_m1..m4` (5 files) | **178 passed** |
| chord-sanity | `test_chord_sanity_negative_conformance.py` | **23 passed** |
| WS3 language corpora | `test_ws3a_fixture_corpus_fa.py` … `test_ws3d_fixture_corpus_fd.py` | **42 passed + 44 subtests** |
| Persona/cluster consumers | `test_execution_persona.py`, `test_canonical_persona_cluster_failure_x4112.py`, `test_ir_persona_cluster_builder.py` | **29 passed** |
| WS5 consumers | `test_ws5a_persona_dispatch.py`, `test_ws5a_persona_e2e.py`, `test_ws5b_p4_e2e.py`, `test_ws5c_*.py` (3 files) | **120 passed + 4 subtests** |

**Totals: 1,128 passed + 62 subtests passed; 3 failed — all three are the standing carried qualifications C-1 (M7 exempt-surface digest pin), C-2 (persona M7 pin), C-3 (DS18 stale XM8 manifest constant), reproduced and attributed exactly as carried since LE-M5/Gate A. Zero new failures. Zero skips observed in the executed populations. No test was repinned, weakened or skipped to obtain GREEN.**

## 3. Protected-surface and drift ledger

| Surface | Status |
|---|---|
| XM8/X.M.8 | LOCKED, 405 members, digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` — untouched; DS18 constant remains stale (C-3, carried) |
| Parser pins `8602cb31`/`ab94d675`/`f1bf628f`, reserved-word pin 118 | untouched, no parser regeneration |
| M7 pins | untouched; C-1/C-2 remain failed-and-attributed |
| Certified surfaces / x140 / x141 | unchanged (freeze suites pass) |
| Fixtures / manifests / golden corpora | untouched |
| Grammar / language semantics | untouched — WS3 corpora + chord-sanity green confirm no language regression; stale chord files are NOT made compliant by regression (renovation is a successor concern) |
| FCQR R-31/R-32 | unchanged (OPEN/DEFERRED) |
| Thirteen standing pauses incl. Pause #12 | binding, unchanged |
| Scratch | 15 pre-existing untracked entries preserved untouched (D7 inventory) |
| CLE `CHORD-LANGUAGE-EXTENSIONS` | OPEN / DESIGNED / RATIFIED / NOT STARTED — not activated |

## 4. Unexplained drift

**Zero.** Every diff hunk is in D2 §1; every failure is attributed; no file outside the three runtime modules and the new test file was modified.

— W2-M1-D5 END —
