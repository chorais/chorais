# W2-M2-D5 — Regression, Full-Sweep Decision, Protected-Surface and Drift Ledger

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M2`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01` (ISSUED, recorded `fae9bdb0`)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `fae9bdb0`
**Command pattern:** `python3 -m pytest <targets> -q` per population.

---

## 1. Full-unit sweep decision (commission §4 W2-M2.3)

**Decision: targeted sweep; full-unit sweep DEFERRED with a recorded programme-close trigger.** Basis:

1. The W2-M2 diff touches exactly **one** production file (`chorais/runtime/cluster_executor.py`), plus one new test file. No parser, grammar, lowering, evaluator, Canonical Scena file, fixture, manifest or certified surface changed.
2. The executed targeted population directly covers every touched module and every consumer of the changed behaviour: the new W2-M2 suite, the W2-M1 carriage suite, `cluster_executor` and `assembly_executor` suites, execution consumers (cluster/assembly/persona/context), the **WS-4 `ParallelCoordinator` suite itself** (the reused coordinator), WS6-A (cluster dispatch incl. the accepted ceiling contract), WS6-B/C/D (collective/agreement semantics), WS5 (persona dispatch/e2e/schema), WS-7 (error taxonomy/propagation/replay), x140/x141 API freeze, chord-sanity negative conformance, WS3 FA–FD language corpora and the managed-Scena populations (x1111 e2e golden/dark, provenance, governance typed errors, failure cascade).
3. The LE-M5 full-unit sweep of record (11,913 passed / 3 failed / 12 skipped / 400 subtests, baseline `6ca145a5`) governs the language baseline; no language or protected surface changed under W2-M2, so re-running it now would add no information, and its standing attributed failures (C-1..C-3) are carried unchanged. Consistent with the Authority-accepted W2-M1 D5 §1 rationale and D6 §1 A3 ("does not establish a new full-unit regression baseline; the next WS-2 programme-close reconciliation must determine the required full-suite execution").
4. **Trigger of record:** the WS-2 programme-close reconciliation must account for the cumulative WS-2 implementation changes (W2-M1 `7464cc1a` + W2-M2) and determine and execute the required full-suite run before any WS-2 closure. No closure act is implied by this deferral.
5. If the Authority judges the governing regression policy requires a full sweep at this gate, Zed will execute it on request before W2-M2 acceptance is finalised.

## 2. Executed regression ledger (exact totals)

| # | Population | Files | Result |
|---|---|---|---|
| 1 | New W2-M2 suite | `tests/unit/test_ws2_w2m2_fanout.py` | **26 passed + 6 subtests** (C02 permutations) |
| 2 | W2-M1 suite + cluster executor + WS-4 coordinator + WS6-A | `test_ws2_w2m1_cognition_carriage.py`, `test_cluster_executor.py`, `test_ws4_parallel_coordinator.py` (48), `test_ws6a_cluster_dispatch.py` | **100 passed** |
| 3 | Touched-path + persona/cluster consumers | `test_assembly_executor.py`, `test_execution_cluster.py`, `test_execution_assembly.py`, `test_runtime_context.py`, `test_execution_persona.py`, `test_canonical_persona_cluster_failure_x4112.py`, `test_ir_persona_cluster_builder.py` | **82 passed** |
| 4 | API freeze + negative conformance | `test_runtime_api_freeze_x141.py`, `test_runtime_api_surface_freeze_x140.py`, `test_chord_sanity_negative_conformance.py` | **38 passed** |
| 5 | WS6-B + WS6-C (6 files) | `test_ws6b_collective_results.py` (39); `test_ws6c_*.py`: alias 21, emr 23, governed 34, m7fix 21, member_res 17, r28 28 | **183 passed, 2 failed = C-1 (M7 exempt-surface digest), C-2 (persona M7 pin)** |
| 6 | WS6-D (11 files) | d1..d4b (9 files) 383 + 14 subtests; d5 34; d6 34 + 8 subtests | **451 passed + 22 subtests, 1 failed = C-3 (DS18 stale XM8 manifest constant)** |
| 7 | WS-7 M1–M4 | `test_ws7_m1_governance_evidence.py`, `test_ws7_m2_error_taxonomy.py`, `test_ws7_m3_error_propagation.py`, `test_ws7_m4_ad5_compatibility.py`, `test_ws7_m4_stage_router.py` | **178 passed** |
| 8 | WS5 consumers | `test_ws5a_persona_dispatch.py`, `test_ws5a_persona_e2e.py`, `test_ws5b_p4_e2e.py`, `test_ws5c_*.py` (3 files) | **120 passed + 4 subtests** |
| 9 | WS3 language corpora | `test_ws3a_fixture_corpus_fa.py` … `test_ws3d_fixture_corpus_fd.py` | **42 passed + 44 subtests** |
| 10 | Managed scena | `tests/mvp/scena/` (incl. x1111 e2e golden/dark, provenance, governance typed errors, failure cascade) | **106 passed** |

**TOTALS: 1,326 passed + 76 subtests passed; 3 failed — exactly the three standing carried qualifications C-1/C-2/C-3, reproduced and attributed, carried since LE-M5/Gate A. Zero new failures. Zero skips observed in the executed populations. No test was repinned, weakened or skipped to obtain GREEN.**

## 3. Population-count reconciliation notes (honest disclosure)

1. **WS6-D delta vs the W2-M1 ledger:** W2-M1 D5 recorded WS6-D as "417 passed + 14 subtests". The WS6-D directory now contains **11 files**: the W2-M1-era population (d1..d4b = 383 + 14; d5 = 34) plus `test_ws6d_d6_institutional_provenance_and_replay.py` (34 + 8 subtests), added by WS6-D milestone D6 (commit `b6c229e5`) **after** the W2-M1 return. Files d1..d5 verified unchanged since `7464cc1a` (empty diff). 383 + 34 + 34 = 451 and 14 + 8 = 22 — today's figures reconcile exactly with the recorded WS6-D growth; no drift.
2. **WS6-B/C total vs the W2-M1 ledger:** W2-M1 D5 recorded WS6-A/B/C as "225 passed, 2 failed". Today's **identical, unchanged files** (`test_ws6a_cluster_dispatch.py` 27, `test_ws6b_collective_results.py` 39, six `test_ws6c_*.py` 144) sum to **210 passed + 2 failed** (row 2 includes ws6a's 27; row 5 records 39 + 144). The files are verified unchanged since `7464cc1a`; the failure attribution is the decisive check and reproduces **exactly C-1 and C-2** on both ledgers. The W2-M1 aggregate of 225 appears to have been over-counted; today's per-file numbers are recorded as authoritative. W2-M1's D5 is NOT rewritten (historical record preserved); this note is the dated correction of record.
3. Entry-baseline figures in W2-M2-D1 §4 (73 passed) are entry-gate baselines, not W2-M2 results; actuals are recorded here.

## 4. Protected-surface and drift ledger

| Surface | Status |
|---|---|
| XM8/X.M.8 | LOCKED, 405 members, digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` — untouched; DS18 constant remains stale (C-3, carried) |
| Parser pins `8602cb31`/`ab94d675`/`f1bf628f`, reserved-word pin 118 | untouched, no parser regeneration |
| M7 pins | untouched; C-1/C-2 remain failed-and-attributed |
| Certified surfaces / x140 / x141 | unchanged — freeze suites pass (row 4); `ClusterExecutor`/`ParallelCoordinator` are not frozen symbols and their public signatures are unchanged (D2 §6) |
| Fixtures / manifests / golden corpora | untouched |
| Grammar / language semantics | untouched — WS3 corpora 42 + 44 subtests and chord-sanity green confirm no language regression |
| WS6-A ceiling evaluation contract | untouched — D01/D02 exercise it as accepted (typed refusal above ceiling, boundary exactly-equal executes) |
| WS6-C/D agreement/decision authority | untouched — I04 evidences `first_non_empty` / `deterministic_minimal_arbitration` with no quorum/consensus vocabulary; WS6-D suites pass (standing C-3 only) |
| WS-4 `ParallelCoordinator` | untouched (0-line diff); its own 48-test suite green |
| FCQR R-31/R-32 | unchanged (OPEN/DEFERRED) |
| Thirteen standing pauses incl. Pause #12 | binding, unchanged (no checkpoint/restart implemented) |
| Scratch | 17 pre-existing untracked entries preserved untouched (D7 §4) |
| CLE `CHORD-LANGUAGE-EXTENSIONS` | OPEN / DESIGNED / RATIFIED / NOT STARTED — not activated |

## 5. Unexplained drift

**Zero.** The complete diff is one production file (D2 §1) plus one new test file; every failure is attributed (C-1/C-2/C-3); no file outside the diff footprint was modified.

— W2-M2-D5 END —
