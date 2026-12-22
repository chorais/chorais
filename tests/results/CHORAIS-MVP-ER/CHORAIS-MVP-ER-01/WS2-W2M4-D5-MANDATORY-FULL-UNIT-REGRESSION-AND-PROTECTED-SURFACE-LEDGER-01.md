# W2-M4-D5 — Mandatory Full-Unit Regression and Protected-Surface Ledger

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M4-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01` (ISSUED, operative) · Part II M4-E
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** WS-2 · **Milestone:** W2-M4
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Test HEAD:** `490a3cbf` on `main` (no product file modified by W2-M4 — the tested tree is exactly the cumulative WS-2 implementation `4a4ff049..def055ba`)

---

## 1. Mandatory full-unit regression (M4-E — Q3 discharge evidence)

| Field | Value |
|---|---|
| Command of record | `.venv/bin/python -m pytest tests/unit -q -p no:warnings` (governing command per WSLE-M5 D12) |
| Python | 3.12.13 (`.venv/bin/python`) |
| pytest | 9.2.0 |
| Platform | macOS, branch `main` |
| HEAD | `490a3cbf` |
| Started | 2026-12-22 13:51:01 +0000 |
| Completed | 2026-12-22 13:59:55 +0000 |
| Duration | 534.39s (0:08:54) |
| **Result** | **11,981 passed / 3 failed / 12 skipped / 412 subtests passed** |
| Run validity | Single uninterrupted run to completion; no collection error, no interruption; not rerun because valid on first execution |
| Raw output | `WS2-W2M4-FIXTURES/full-unit-run-01.txt` (untracked scratch, preserved) |

### 1.1 Failure identities and signatures (exactly the three standing attributed failures)

| ID | Test identity | Signature (unchanged) |
|---|---|---|
| C-1 | `test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline` | `'4bc5e5d6b080fb8973583fcabd26cdd9dc6c34dd882b4c1cd703165a28a24971' != 'a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65'` (line 559) |
| C-2 | `test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_persona_executor_amendment_recorded` | `'f07bb2e6aa91bfff14f9bd7994c142aa75db56cadf3ffb986d08a8c984c034d8' != '12490bbe2b26517602e197556e3032fcd964138551715b94de3e9205f74be5c7'` (line 573) |
| C-3 | `test_ws6d_d5_multiround_deliberation.py::TestWs6dD5MultiroundDeliberation::test_ds18_xm8_manifest_unchanged` | `'43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b' != '88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922'` (line 1045; pinned LOCKED XM8 digest = expected side) |

**Zero new failures. Zero unexplained drift.** No test was weakened, excluded, skipped or repinned to obtain this result (zero test-file edits in W2-M4; the three failures were left exactly as standing attributed qualifications — Q1, D4).

### 1.2 Baseline comparison and collection accounting

| Population | Passed | Failed | Skipped | Subtests |
|---|---|---|---|---|
| LE-M5 full-unit baseline (of record, WSLE-M5 D12) | 11,913 | 3 (C-1/C-2/C-3) | 12 | 400 |
| **W2-M4 full-unit (this run)** | **11,981** | **3 (exactly C-1/C-2/C-3)** | **12** | **412** |
| Delta | **+68** | **0** | **0** | **+12** |

**Collection-change attribution:** zero `chorais/` changes and zero test-code changes between the LE-M5 commit `15d0a2ce` and the W2-M1 entry baseline `4a4ff049` (verified at D1 §6), and zero test-code changes in W2-M4. The only collection delta vs LE-M5 is exactly the three new WS-2 suites: +18 (`test_ws2_w2m1_cognition_carriage.py`) +26 (`test_ws2_w2m2_fanout.py`) +24 (`test_ws2_w2m3_metadata.py`) = **+68 tests**; +6 (W2-M2) +6 (W2-M3) = **+12 subtests**; the new suites contribute zero skips, so the 12 skipped are the unchanged standing skip population. **The arithmetic reconciles exactly — 11,913 + 68 = 11,981; 400 + 12 = 412 — with zero unexplained drift.**

This is the **first full-unit regression across the cumulative WS-2 implementation** (W2-M1 + W2-M2 + W2-M3 together) and discharges W2-M2-Q3 (D4 §Q3).

## 2. Targeted population ledger (supplementary; row-level evidence for D3 R-rows)

| # | Population | Files / scope | Result | Failures |
|---|---|---|---|---|
| 1 | New W2-M3 suite | `tests/unit/test_ws2_w2m3_metadata.py` | **24 passed + 6 subtests** | 0 |
| 2 | W2-M1 + W2-M2 + cluster executor + WS-4 coordinator + WS6-A | `test_ws2_w2m1_cognition_carriage.py`, `test_ws2_w2m2_fanout.py`, `test_cluster_executor.py`, `test_ws4_parallel_coordinator.py`, `test_ws6a_cluster_dispatch.py` | **126 passed + 6 subtests** | 0 |
| 3 | Assembly / execution consumers | `test_assembly_executor.py`, `test_execution_cluster.py`, `test_execution_assembly.py`, `test_runtime_context.py`, `test_execution_persona.py`, `test_canonical_persona_cluster_failure_x4112.py`, `test_identity_state_isolation_x4112.py`, `test_persona_cluster_ordering_independence_x4112.py`, `test_ir_persona_cluster_builder.py` | **84 passed** | 0 |
| 4 | x140/x141 freeze + chord-sanity | `test_runtime_api_surface_freeze_x140.py`, `test_runtime_api_freeze_x141.py`, `test_chord_sanity_negative_conformance.py` | **38 passed** | 0 |
| 5 | WS6-B + WS6-C (6 files) | `test_ws6b_collective_results.py`; `test_ws6c_{alias_binding, emr_collective_replay, governed_agreement, m7_fix_native_format_correction, member_resolution_table, r28_multiple_outputs}.py` | **183 passed** | 2 — **C-1, C-2 (standing)** |
| 6 | WS6-D (11 files) | `test_ws6d_{d1_institutional_identity, d2l1_grammar, d2l2_uses, d2l3_expressions, d2l4_conditionals, d2l5_indexing, d3_csp, d4a_weighted_agreement, d4b_cce_integration, d5_multiround_deliberation, d6_institutional_provenance_and_replay}.py` | **451 passed + 22 subtests** | 1 — **C-3 (standing)** |
| 7 | WS-7 M1–M4 | `test_ws7_m1_governance_evidence.py`, `test_ws7_m2_error_taxonomy.py`, `test_ws7_m3_error_propagation.py`, `test_ws7_m4_ad5_compatibility.py`, `test_ws7_m4_stage_router.py` | **178 passed** | 0 |
| 8 | WS5 consumers | `test_ws5a_persona_dispatch.py`, `test_ws5a_persona_e2e.py`, `test_ws5a_sf3b_cli_conformance.py`, `test_ws5b_p4_e2e.py`, `test_ws5c_{nso_native_structured_output, pmr_persona_materialisation, schema_carriage}.py` | **131 passed + 4 subtests** | 0 |
| 9 | WS3 corpora (FA–FD) | `test_ws3{a,b,c,d}_fixture_corpus_f{a,b,d…}.py` | **42 passed + 44 subtests** | 0 |
| 10 | Managed Scena | `tests/mvp/scena/` | **106 passed** | 0 |
| | **TOTAL** | | **1,363 passed + 82 subtests** | **3 failed = exactly C-1/C-2/C-3** |

Raw outputs: `WS2-W2M4-FIXTURES/targeted-row-0{1..9}-*.txt` and `targeted-row-10-managed-scena.txt` (untracked scratch, preserved).

**Row-level delta attribution vs the W2-M3-D5 predecessor ledger (1,350 passed + 82 subtests):**

- Rows 1, 2, 4, 5, 6, 7, 9, 10 reconcile **exactly** (24+6; 126+6; 38; 183+2 standing; 451+22+1 standing; 178; 42+44; 106).
- **Row 3: 84 vs 82 (+2)** — population-definition delta, not drift: the six base files collect 76 tests and the three `x4112` files collect 8 (76 + 8 = 84); W2-M3's shorthand row enumerated a 6-test subset of the x4112 population (76 + 6 = 82). All 84 green; the same files are green inside the full-unit run.
- **Row 8: 131 vs 120 (+11)** — population-definition delta, not drift: W2-M4's explicit enumeration includes `test_ws5a_sf3b_cli_conformance.py` (**exactly 11 tests**, collection-verified), which W2-M3's "ws5a dispatch/e2e" description (dispatch + e2e = 45 tests) did not include. All 131 green.
- Net targeted delta +13 = +2 + +11, both attributed to wider explicit enumeration at W2-M4, zero failures either way.

**Precedence note (Part I §3 honesty):** the targeted populations (1,363 + 82) and the full-unit population (11,981 / 3 / 12 / 412) are **different populations and are not presented as interchangeable**. The milestone-authoritative regression is the full-unit run in §1; this ledger is supplementary row-level evidence.

## 3. Protected-surface ledger

| Surface | State of record | Verification this milestone | Drift |
|---|---|---|---|
| XM8 manifest — 405 members, LOCKED, digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` | LOCKED / unchanged | Read-only via standing C-3 reproduction (pinned digest is the assertion's expected side; no pin touched) | **NONE** |
| Parser pins `8602cb31` / `ab94d675` / `f1bf628f`; reserved-word pin 118 | unchanged | Language populations green (row 9: 42 + 44 subtests); chord-sanity green (row 4) | **NONE** |
| M7 pins (C-1/C-2 subject matter) | unchanged | C-1/C-2 reproduced with unchanged signatures; no assertion or baseline touched | **NONE** |
| x140/x141 frozen API contracts | unchanged | Row 4: x140 surface-freeze + x141 freeze-manifest suites green (38 passed incl. chord-sanity) | **NONE** |
| `parallel_coordinator.py` / `_arbitrate` / WS6-C/D / accepted-output journal / WS-7 replay machinery | unchanged | 0-line across `4a4ff049..def055ba` (D1 §2); WS6-C/D and WS-7 populations green (rows 5–7) | **NONE** |
| Thirteen standing pauses incl. Pause #12 | binding | No new checkpoint/restart implementation; no cancellation-policy change | **NONE** |
| FCQR R-31/R-32 | OPEN / DEFERRED | Standing dispositions preserved | **NONE** |
| CLE `CHORD-LANGUAGE-EXTENSIONS` | OPEN / DESIGNED / RATIFIED / NOT STARTED | No CLE work performed | **NONE** |
| Certified surfaces | unchanged | Zero product edits in W2-M4 (D2 §3) | **NONE** |

**W2-M4 product footprint: ZERO files modified.** The cumulative WS-2 implementation remains exactly `4a4ff049..def055ba` (3 runtime files +889/−48). No §9 STOP condition is triggered by regression or protected-surface evidence.

— W2-M4-D5 END —
