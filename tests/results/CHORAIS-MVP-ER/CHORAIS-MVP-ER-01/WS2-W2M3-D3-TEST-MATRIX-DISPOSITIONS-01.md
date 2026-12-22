# W2-M3-D3 — Test-Matrix Dispositions (28 minimum cases)

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Suite:** `tests/unit/test_ws2_w2m3_metadata.py` — **24 passed + 6 subtests** (`python3 -m pytest tests/unit/test_ws2_w2m3_metadata.py -q`, 0.43s). Matrix cases R01–R06, P01–P02 and I04 are suite-execution, regression-population and recording-integrity obligations dispositioned below by recorded evidence (as in W2-M1/W2-M2). **All 28 cases dispositioned.**

## Variable-field allowlist (AC-05 comparison contract)

Stable fields compared byte-identically: member keys and sorted ordering; `selected_persona`; output values; declared identity/version/weights/strategy carriage (IR and metadata); typed error identity; arbitration metadata (all keys incl. `declared_weights`, exact numeric types); logs. Allowlisted variable fields: wall-clock timestamps, duration, worker scheduling traces, actual completion order — none compared; the projection itself is proven completion-order-invariant (C01/C02). No unexpected field changed in any comparison (an unexpected change would have failed the test).

## Dispositions

| ID | Type | Disposition | Evidence |
|---|---|---|---|
| G01 | Golden | **PASS** | `test_g01_single_member_weights_attributed` — one member, weight `{"Analyst@1.0": 3}` attributed verbatim; selection and output unchanged |
| G02 | Golden | **PASS** | `test_g02_member_association_verbatim_exact_numeric_representation` — 3 members, int stays `int`, float stays `float`, sorted declared-key order independent of registration order |
| G03 | Golden | **PASS** | `test_g03_partial_weights_no_fabricated_equal_weights` — only the declared subset attributed; undeclared member gains nothing |
| G04 | Golden | **PASS** | `test_scena_resolve_carries_declared_weights_and_strategy` + `test_declared_cognition_wins_collision_over_top_level_key` — declared `strategy`/`weights` survive Scena dispatch (IR carriage by the resolver the stage actually used), declared cognition wins collision |
| G05 | Golden | **PASS** | `test_g05_versioned_declaration_retains_provenance` — `WeightedCluster@2.0` resolves with version `2.0` and verbatim weights through the scena resolver and the real executor route |
| G06 | Golden | **PASS** | `test_g06_weights_do_not_change_first_non_empty_selection` — weighted run vs undeclared run: identical output, selection, logs and metadata except the added `declared_weights` key; weights favouring the later member do NOT change selection |
| D01 | Dark | **PASS** | `test_declared_strategy_typed_failure_before_any_dispatch` — ANY declared strategy (incl. the literal `first_non_empty`) fails typed "unsupported execution strategy '<value>'" before routing/dispatch; `hub.backend.calls == []` |
| D02 | Dark | **PASS** | `test_malformed_weights_typed_failure_before_any_dispatch` — non-mapping `weights` (ListIR / StringIR) fails typed "malformed weights … got <TypeName>"; zero effects |
| D03 | Dark | **PASS** | `test_undeclared_metadata_fabricates_nothing` + `test_no_declared_metadata_leaves_ir_key_free` — absent declaration → no IR key, `declared_weights` key ABSENT (never empty), schema = accepted W2-M2 five keys |
| D04 | Dark | **PASS** | `test_ambiguous_cluster_target_does_not_silently_select_metadata` — bare cluster name with two declared versions fails typed "ambiguous" naming both versions; no metadata silently selected; zero calls |
| D05 | Dark | **PASS** | `test_governance_refusal_surfaces_with_declared_weights` + `test_declared_strategy_rejection_precedes_all_member_execution` — governance refusal (weights favouring the DENIED member) neither overridden nor selection-changed; refusal attributable; denied provider never invoked; weights still attributed; declared strategy rejection precedes ALL member execution (incl. allowed members), zero effects |
| D06 | Dark | **PASS** | `test_no_implicit_voting_consensus_or_weighted_authority` — metadata keys exactly base five + `declared_weights`; no votes/quorum/consensus/weighted-majority/agreement keys; weights 100:1 for the later member still select the first sorted member |
| C01 | Concurrency | **PASS** | `test_c01_completion_inversion_preserves_weight_association` — Critic completes before Analyst (gated inversion recorded on the backend); each member keeps its declared weight; projection in sorted declared order |
| C02 | Concurrency | **PASS** | `test_c02_repeated_runs_identical_projection_under_permutations` — 3 ungated repeated runs + 2 gated completion-order inversions (`model.c→a→d`, `model.d→c→a`) all produce the byte-identical `{"Alpha@1.0": 1, "Beta@1.0": 1.5, "Gamma@1.0": 2}` projection. **Resolution note:** the initial gated orders used `model.b`, which no three-member member declares (Beta maps to `model.c`); the predecessor W2-M2 C02 (which passes) generates orders from `_ThreeMemberMembers.MODELS`. Corrected to use only invoked models; the failure was a fixture-authoring defect, NOT an implementation defect — the implementation behaved correctly throughout (members timed out under the 5s gate cap because the declared predecessor never ran, exactly as the gate contract intends) |
| C03 | Concurrency | **PASS** | `test_c03_worker_isolation_preserves_metadata_ownership` — no cross-member probe leakage at dispatch, merge-back lands both probes, both members retain declared weights through concurrent execution |
| C04 | Concurrency | **PASS** | `test_c04_bounded_fanout_effective_with_declared_weights` — real concurrent overlap via `threading.Barrier(2)` (serial loop would break the barrier) with declared weights; existing bounded fan-out remains effective |
| I01 | Integration | **PASS** | `test_i01_real_route_metadata_carriage_two_hop` — real `ScenaExecutor → ClusterExecutor → PersonaExecutor → Registry → provider`; hop 1: payload→IR weights carriage by the real resolver; hop 2: attribution through the real executor; both members execute; no fake ClusterExecutor anywhere |
| I02 | Integration | **PASS** | `test_i02_real_route_arbitration_unchanged_under_declared_weights` — full real managed route with weights 100:1 favouring the later member still selects and outputs the first sorted member (`from-analyst`); `first_non_empty` unchanged |
| I03 | Integration | **PASS** | `test_i03_real_route_declared_strategy_typed_failure_zero_provider_effects` — a declared strategy fails typed through the FULL real managed Scena route: `result.status == "failed"`, node failed with the canonical typed payload naming the declared value, and `hub.backend.calls == []` (zero provider invocations anywhere in the route) |
| I04 | Integration | **PASS by SUBSTITUTION** | Zero-call recorded replay. The W2-M3 diff (D2 §1) touches only declaration carriage (scena/assembly resolvers) and executor admission/attribution — the accepted-output journal and replay path (`accepted_output_journal.py`, WS-7 M6 replay machinery) is a **0-line diff**, and `declared_weights` is added to `arbitration_metadata` post-join without altering journal writes or replay reads. Equivalent existing evidence directly establishes the requirement: the WS-7 M1–M4 regression population (178 passed, D5 row 7) executes the journal/replay contracts unchanged, and the managed-scena replay populations (106 passed, D5 row 10) confirm zero-call replay through the touched executor. No new external provider call occurs during accepted replay (nothing in the diff can introduce one; the addition is metadata-only and post-join). Substitution recorded per commission §6 |
| R01 | Regression | **PASS** | W2-M1 cognition/declaration preservation: `test_ws2_w2m1_cognition_carriage.py` in D5 row 2 population — 126 passed + 6 subtests, zero failures |
| R02 | Regression | **PASS** | W2-M2 bounded fan-out: `test_ws2_w2m2_fanout.py` in D5 row 2 population — all 26 tests + 6 subtests green; coordinator contract unchanged |
| R03 | Regression | **PASS** | WS6-C/D + WS-7: D5 rows 5/6/7 — 183 (+2 standing C-1/C-2), 451+22 subtests (+1 standing C-3), 178 |
| R04 | Regression | **PASS** | x140/x141 freeze + protected surfaces: D5 row 4 (38 passed) + D5 §protected-surface ledger — no API/pin/certified-surface drift |
| R05 | Regression | **PASS** | Registry/assembly/Scena/WS5 consumers: D5 rows 3, 8, 10 — 82, 120+4, 106, all green |
| R06 | Regression | **PASS (justified deferral)** | Full-unit sweep DEFERRED with the recorded programme-close trigger — see W2-M3-D5 §1 for the evidence-based justification and trigger of record |
| P01 | Preservation | **PASS** | Exact diff (3 files +107/−0 + new test file), per-path staging (D7), 17 scratch entries preserved untouched, local commits only, no push, rollback = `git revert`/checkout of the single commit (D7) |
| P02 | Preservation | **PASS** | This milestone return (D6) statuses AC-01..AC-14; W2-M4/M4 successors NOT RELEASED; STOP at Authority review |

## Standing-failure visibility (commission AC-12)

C-1 (M7 exempt-surface digest pin), C-2 (persona M7 pin), C-3 (DS18 stale XM8 manifest constant) reproduced in the D5 regression with identical digest-mismatch signatures. In each case the code side produces the LOCKED XM8 digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` while the pin constants hold stale values — the standing qualification, unchanged. No test was skipped, weakened or repinned.

— W2-M3-D3 END —
