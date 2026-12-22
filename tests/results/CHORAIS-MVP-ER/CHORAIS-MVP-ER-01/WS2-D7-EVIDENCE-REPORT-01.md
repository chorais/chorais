# WS2-D7 — Evidence Report (Baseline, References, Footprint, Preservation, Recommendation)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS2-SCOPE-REBASE-AND-TOOL-PLACEMENT-ASSESSMENT-01
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22

## 1. Baseline

| Item | Value |
|---|---|
| Assessment start HEAD | `e3feade3` (instrument recording commit; baseline of record `61a14091` per commission) |
| Branch | `main` |
| Prior commit chain | `b088ad28` CLE ratification → `a2f3b7f4` CLE rename → `3b0873f3` LE-M5 acceptance → `2fd56e79` CLE-SR-01 → `61a14091` Commission-02 → `e3feade3` this instrument |
| Product changes during assessment | **None** — read-only source inspection + tightly scoped test executions only |

## 2. File/line references (all verified at `e3feade3`)

Cognition loss: `chorais/runtime/cluster_executor.py:54-57,123-193,254`; `chorais/runtime/assembly_executor.py:463,486`; `chorais/runtime/scena_executor.py:776-796`. Ref-extraction: `cluster_executor.py:172-197`. Bindings reader: `cluster_executor.py:228`. Canonical carriages: `chord/ir/effective_builder.py:192,3985-4010`; `chorais/runtime/stage_executor.py:1117-1230 (persona), 6971-7200 (cluster), 3888/3912 (parallel join), 4167 (parallel work), 4337 (agreement source), 5225-5528 (weighted validation)`. Parallel coordinator: `chorais/runtime/parallel_coordinator.py:14-23,56,82-83,436`. Managed-path entry: `chorais/runtime/execution_engine.py:39,67,79-97,366`. Frozen surface: `tests/unit/test_runtime_api_surface_freeze_x140.py:64`. Version gate: `chorais/execution/admission.py:20-23,143-175,764-767`. FCQR: `.fugue/future/fcqr/INDEX.md:143,146,147,148`. ECOS-J posture: `.fugue/state/ecos/tranche-map.md:11978` ("ECOS-G/H/I/J successor structure RATIFIED (none opened)").

## 3. Scoped test executions (no modification)

| Population | Result |
|---|---|
| `tests/test_roundtrip_validation_g26.py` | 2 failed / 273 passed (attributed: WS-LE dark fixtures d01/d13 lack the `@expect_ir_error` marker convention; test-estate gap) |
| `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` | 1 failed / 4 passed (attributed: WS-LE M3 `foreach_blocks` additive carriage moved ir+eff diagnostic fingerprints; digest-inversion verified both previous pins reproduce exactly; scena pin unchanged) |
| `tests/mvp/test_xm8_lockdown.py` | 32 failed subtests / 379 passed subtests — standing attributed DS18 stale-manifest qualification |
| Batch O cluster tests, admission/registry/M5s3, safety x442 | 63 / 34 / 26 passed — healed since WS3-C |
| ClusterRoutingError repro (inline script) | Reproduced: `Cluster routing resolved zero personas` for the exact scena-route ClusterIR shape |

**Sweep-population determination:** the LE-M5 full-unit sweep invoked `pytest tests/unit` (WSLE-M5 report line 152). `test_roundtrip_validation_g26.py` and `tests/fastlane/` are outside that population → **no discrepancy** against the recorded LE-M5 result (11,913 passed / 3 failed / 12 skipped / 400 subtests). Both findings are recorded as attributed test-estate observations outside the sweep population.

## 4. Recording footprint (this return)

| Path | Content |
|---|---|
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-D1-CURRENT-STATE-FINDINGS-MATRIX-01.md` | D1 |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-D2-FOCAL-EVIDENCE-01.md` | D2 |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-D3-PLUGIN-TOOL-PLACEMENT-MATRIX-01.md` | D3 |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-D4-REBASING-DETERMINATION-01.md` | D4 |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-D5-BOUNDED-MILESTONES-01.md` | D5 |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-D6-DECISION-REGISTER-AND-DRAFT-COMMISSION-01.md` | D6 (draft commission NOT RELEASED) |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-D7-EVIDENCE-REPORT-01.md` | D7 (this file) |
| `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-...-WS2-SCOPE-REBASE-AND-TOOL-PLACEMENT-ASSESSMENT-01/WS2-SCOPE-REBASE-ASSESSMENT-RETURN-01.md` | Executor return |
| `session-log.md` (MVP-ER) | Dated additive assessment-return section |

Exact per-path staging; no `git add -A`; local commit only; **no remote push**.

## 5. Scratch and preservation status

Pre-existing untracked scratch preserved untouched (`BLOCK-FIXTURES/`, `WSLE-M*-FIXTURES/`, `WS7-M6-FIXTURES/` outputs, `MVP-R2-FIXTURES/work/`, `tests/fixtures/breakthrough/sky_blue.chord.txt`). No test, fixture, product, pin, manifest or certified-surface file modified. Root `chord-test-all-failures.json` read-only. All thirteen standing pauses and Pause #12 unchanged; XM8 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 / LOCKED; parser pins `8602cb31`/`ab94d675`/`f1bf628f`; reserved-word pin 118; FCQR R-31/R-32 OPEN/DEFERRED; CLE `CHORD-LANGUAGE-EXTENSIONS` OPEN / DESIGNED / RATIFIED / NOT STARTED; WS-LE NOT CLOSED, pre-closure preservation DRAFT/NOT ISSUED/NOT EXECUTED.

## 6. Outstanding matters for Authority

1. **D-REG-1..D-REG-6** decisions (WS2-D6 §1) — none self-executed.
2. The post-WS-3 triage commission remains **unissued** (directed 2026-12-14) — surfaced as a specific missing Authority decision, not silently expanded.
3. The unexamined remainder of the WS3-C-era 40-file failure population is **UNVERIFIED**; classification of the 33-red residual as SUPERSEDED applies to the count, not the obligation.
4. Roundtrip marker-convention gap (WS-LE dark fixtures) and fastlane pin movement are recorded; both are test-estate items with recorded sanctioned dispositions (programme-close deferral per AD-10/E3); no action taken.
5. Filing-mode variance from Commission-02 (WS-6D chain in programme history vs WS-7/WS-LE population in results) remains open, unchanged.

## 7. Recommendation

**GREEN** — the assessment is complete and evidence-based; WS-2 rebasing is feasible without protected-surface damage; the draft implementation commission is suitable for Authority adjudication after WS-LE gates.

Specifically: **GREEN / REQUEST: ADJUDICATE D-REG-1 AND SEQUENCING; NO WS-2 IMPLEMENTATION RELEASE.**

— WS2-D7 END —
