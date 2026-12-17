# WS6-A XM8 Interim Drift Ledger 01

- **Ledger ID:** WS6A-XM8-INTERIM-DRIFT-LEDGER-01
- **Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS6A-CLUSTER-EXECUTION-AND-PAUSE-ADJUDICATION-01
- **Baseline manifest:** `tests/fixtures/mvp/lockdown_manifest.json` — membership 398, accepted manifest digest `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`
- **Repository HEAD at ledger open:** `6217047b1753cb224bf1e887cace9e41903f4dbe`
- **Working tree:** accepted EMR-II-A estate (uncommitted); no reverting, no commits, no remote push.
- **Status:** DISCHARGED — consolidated WS6-A re-freeze executed and accepted under AUTHORITY-CHORAIS-MVP-ER-01-WS6A-IMPLEMENTATION-ACCEPTANCE-AND-XM8-ISSUE-01 (§6); all five rows reconciled.

## 1. Starting Manifest Verification (CS-A04, CS-A07..A11, CS-A15, CS-A16)

All ten candidate surfaces from WS6-R-D7 reconciled against the accepted manifest:

| # | File | XM8 status | Pre-edit SHA-256 | WS6-A disposition |
|---|------|-----------|------------------|-------------------|
| 1 | `chord/ir/effective_builder.py` | PINNED (pin-match) | `67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0` | EDIT — cluster lowering integration (carriage key, carriage error, `_ws6a_cluster_carriage_arguments`, `_copy_scena_stages` dispatch) |
| 2 | `chord/bootstrap/chord_to_scena.py` | PINNED (pin-match) | `fc3ec6161f01315416185788814946f84bb7c95598e781dc6568578f3176e9e1` | EDIT — wire `lower_cluster_stages` into `canonical_scena_from_file_ir` |
| 3 | `chorais/runtime/stage_executor.py` | PINNED (pin-match) | `3d98ec99b005a32a01ed160ab18cfff18ea684566bd82c947baa55da97d427cd` | EDIT — canonical cluster-stage dispatch (`_execute_cluster_stage`, ceiling check before fan-out, `first_non_empty` arbitration, provenance key) |
| 4 | `chorais/runtime/runtime_loop.py` | PINNED (pin-match) | `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` | EDIT — strictly additive/narrowly substitutive declarative-only contract-description correction (commission §5.2); bool stays `True` |
| 5 | `chord/bootstrap/assembly_lowering.py` | UNPINNED | `b5861378cf04c017ab7b588c5763aaee12a4938180edf06f9dbaf68fe9d903ed` | EDIT — `lower_cluster_stages` module (conservative no-op unless cluster stages present) |
| 6 | `chord/bootstrap/run_chord.py` | PINNED (pin-match) | `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` | NO EDIT — construction site context only |
| 7 | `chord/conformance/dispositions.py` | UNPINNED | `b9cb245c362a1dd58be71ddbd31158d84e95a3a272569af15384a03388d5d551` | NO EDIT — REJECTED-LOUD cluster rows become stale; recorded in WS6A-D13, outside edit set |
| 8 | `chorais/runtime/cluster_executor.py` | PINNED (pin-match) | `353c27f340841e6bd39d5d7148a7a3c4fbd305fa29ce1f0284968d10383672b8` | NO EDIT — reuse-only (`first_non_empty` semantic anchor) |
| 9 | `chorais/runtime/admissibility.py` | PINNED (pin-match) | `ed242a1325051dbeed22d37a2dbd4aa446726814d6b644e8dc3f3145dde17aee` | NO EDIT — reuse-only (`CeilingEvaluationEngine`, `RuntimeContext`, RGE) |
| 10 | `chorais/runtime/parallel_coordinator.py` | UNPINNED | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` | NO EDIT — reuse-only (WS-4 join machinery) |

Pinned surfaces to be edited: 4 (rows 1–4). Unpinned surfaces to be edited: 1 (row 5). All edits mapped to approved purposes in commission §5.1 (CS-A06). Pause #1 and #2 narrow exceptions apply to this pathway (CS-A07/A08); pause #5 unaffected — consensus engine stays unwired (CS-A09); governance admission and cluster ceilings preserved (CS-A10/A11); Option B composition only — no competing runtime architecture (CS-A12).

## 2. Drift Entries

Append one row per digest transition. Unexplained drift = stop-and-return (commission §21).

| Seq | File | Pinned? | Pre-edit SHA-256 | Post-edit SHA-256 | Authorised purpose (§5.1) | Attributed |
|-----|------|---------|------------------|-------------------|---------------------------|------------|
| 1 | `chord/ir/effective_builder.py` | PINNED | `67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0` | `c0f33e9c949b85a1f3d8afbd650ab6ab1ce3b1a89f569d7ee11a61b8c3601ae4` | Cluster lowering integration — carriage key `__authored_cluster__` (`AUTHORED_CLUSTER_ARGUMENT_KEY`), `ClusterCarriageError`, `_ws6a_cluster_carriage_arguments`, `_copy_scena_stages` dispatch | YES |
| 2 | `chord/bootstrap/chord_to_scena.py` | PINNED | `fc3ec6161f01315416185788814946f84bb7c95598e781dc6568578f3176e9e1` | `76ec5e1bfe3821541b689cab196fba94b1743aa71c2d2014417ecf9ce4373e23` | Wire `lower_cluster_stages` into `canonical_scena_from_file_ir` | YES |
| 3 | `chord/bootstrap/assembly_lowering.py` | UNPINNED | `b5861378cf04c017ab7b588c5763aaee12a4938180edf06f9dbaf68fe9d903ed` | `26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d` | `lower_cluster_stages` module (conservative no-op unless cluster stages present) | YES |
| 4 | `chorais/runtime/stage_executor.py` | PINNED | `3d98ec99b005a32a01ed160ab18cfff18ea684566bd82c947baa55da97d427cd` | `205132ef2b52f7de4836d98ee981311f40eec2f94d7793da09a1587c1462a0b2` | Canonical cluster-stage dispatch — `_execute_cluster_stage`, ceiling gate before fan-out, deterministic `first_non_empty` arbitration, provenance key, carriage-fidelity validation | YES |
| 5 | `chorais/runtime/runtime_loop.py` | PINNED | `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` | `703f13071175cdfb1918630c37094c1d59a720aaad57200d3f728b08dd03d8ae` | §5.2 bounded descriptive correction — module head, `DefaultRuntimeLoop` doc, `run()` doc; contract bool stays `True`; no semantic change | YES |

Post-edit verification (recorded): all five files syntax-parse clean; `chorais.runtime.runtime_loop`, `chorais.runtime.stage_executor`, `chord.ir.effective_builder`, `chord.bootstrap.assembly_lowering`, `chord.bootstrap.chord_to_scena` import successfully; cluster dispatch branch present in `_execute_stage`; `lower_cluster_stages` wired at `chord_to_scena.py` between assembly lowering and output lowering. No file outside §1 rows 1–5 modified.

## 2a. Reconciliation — Consolidated WS6-A Re-freeze (DISCHARGED, 2026-12-16)

Executed under `AUTHORITY-CHORAIS-MVP-ER-01-WS6A-IMPLEMENTATION-ACCEPTANCE-AND-XM8-ISSUE-01` §6 (four existing-entry re-pins conditionally authorised; no new membership — D-7).

- **Starting manifest**: `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`, membership 398 — independently recomputed and verified before edit; recoverable pre-edit copy at `.fugue/preservation/manifest-snapshots/lockdown_manifest.pre-WS6A-REFREEZE-01.json`.
- **Re-pinned (rows 1, 2, 4, 5 — all four PINNED rows)**: manifest `files` entries replaced with complete values from this ledger; complete manifest diff = exactly four changed lines (manifest lines 172, 176, 257, 268); `rebaseline` historical records verified untouched.
- **Row 3 (`chord/bootstrap/assembly_lowering.py`, UNPINNED)**: remains OUTSIDE the manifest per D-7; digest of record `26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d` preserved in the WS6-A evidence doc; new-pin recommendation returned to the Authority (separate membership decision).
- **FINAL MANIFEST DIGEST**: `d7cfbe583140752753f630cf557bbf66c3cb32352ce1fefe7533a2fc2ac04c33` — membership 398, status `locked`, version `X.M.8`.
- **Post-refreeze validation**: XM8 lockdown **3 passed / 404 subtests / 0 failed — fully green, zero SUBFAILs**; chord sanity **166/166**; targeted regression **102 passed + 4 subtests** (WS6-A, WS5-A, EMR suites).
- **Ledger disposition**: all five rows ATTRIBUTED and DISCHARGED; zero unexplained drift. This ledger is closed to further entries; any future WS6-B drift opens a new interim ledger against the `d7cfbe58…` baseline.

## 3. Reconciliation Conditions

- Manifest membership SHALL remain 398 at every lockdown check; any membership change is unexplained drift → stop.
- Post-edit lockdown discrepancies are attributed only against §2 rows.
- The consolidated WS6-A re-freeze request is a SEPARATE Authority act; no manifest modification occurs under this ledger.

## 4. Targeted Regression Baseline (CS-A14)

Recorded below before the first behavioural edit.

| Suite | Command | Baseline result |
|-------|---------|-----------------|
| Cluster executor + cluster semantics (13 files) | `pytest tests/unit/test_cluster_*.py tests/unit/test_execution_cluster.py tests/unit/test_canonical_persona_cluster_failure_x4112.py tests/unit/test_persona_cluster_ordering_independence_x4112.py -q -p no:warnings` | 276 passed, 0 failed |
| WS5-A/B/C persona dispatch, E2E, CLI, P4, materialisation (7 files) | `pytest tests/unit/test_ws5a_*.py tests/unit/test_ws5b_*.py tests/unit/test_ws5c_*.py -q -p no:warnings` | 131 passed, 4 subtests, 0 failed |
| WS-4 parallel + WS-3 binding (9 files) | `pytest tests/unit/test_ws4_*.py tests/unit/test_ws3a_binding_realisation.py tests/unit/test_ws3b_join_result_binding.py tests/unit/test_ws3b_fixture_corpus_fb.py -q -p no:warnings` | 222 passed, 4 subtests, 0 failed |
| EMR journal + replay reuse + XM8 lockdown | `pytest tests/unit/test_emr_*.py tests/mvp/test_xm8_lockdown.py -q -p no:warnings` | 44 passed, 404 subtests, 0 failed |
| Chord sanity negative conformance | `pytest tests/unit/test_chord_sanity_negative_conformance.py -q -p no:warnings` | 23 passed, 0 failed |
| Chord sanity scan | `.venv/bin/python scripts/chord-sanity tests` | 163/163 files, 0 errors |

All baselines green against the accepted EMR-II-A working-tree estate. XM8 lockdown green: 398 members verified, zero unexplained drift at ledger-open.
