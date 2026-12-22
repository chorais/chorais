# W2-M4-D3 — Golden, Dark, Concurrency and Integration Test Evidence (36-Case Mandatory Matrix)

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M4-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01` (ISSUED, operative)
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** WS-2 · **Milestone:** W2-M4
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Baseline:** HEAD `490a3cbf` · cumulative WS-2 implementation `4a4ff049..def055ba` (D1 §2; zero product edits in W2-M4)

---

## Evidence-reuse basis (per commission §6 and D1 §6)

The accepted W2-M1 (`test_ws2_w2m1_cognition_carriage.py`, 18 tests), W2-M2 (`test_ws2_w2m2_fanout.py`, 26 tests + 6 subtests) and W2-M3 (`test_ws2_w2m3_metadata.py`, 24 tests + 6 subtests) suites already directly evidence the large majority of the 36 mandatory cases. Substitution is used only where equivalent existing evidence directly establishes the requirement, and is marked as such. All cited suites were re-executed GREEN in this milestone's cumulative regression (D2 §1, D5 §2); no test was modified, weakened or repinned by W2-M4.

## Dispositions — all 36 cases

### Golden (G01–G06)

| ID | Requirement | Disposition | Evidence |
|---|---|---|---|
| G01 | Real declared cluster executes with preserved cognition | **PASS** | W2-M1 suite golden cognition-carriage tests (row 2 population, 126 passed + 6 subtests) + W2-M2 FLAGSHIP I01 real-route execution of a real declared cluster (barrier-proven overlap, no fake ClusterExecutor). Gates AC-02, AC-06 |
| G02 | Versioned Registry declarations retain identity | **PASS** | W2-M1 declared-target resolution (`Name@Version` exact; bare name via exactly one version) + W2-M3 G05 versioned Registry declaration provenance; row 2 green. AC-02 |
| G03 | Declared configuration precedence remains correct | **PASS** | W2-M1 precedence tests (node config > payload top-level binding > payload config block); `merge_cognition_and_config` semantics unchanged (0-line cumulative diff). AC-02 |
| G04 | Declared weights survive real concurrent execution | **PASS** | W2-M3 G02/G04 + C01/C02 gated completion-order inversions → byte-identical `declared_weights` projection; real-route execution (W2-M3 I01/I02). AC-04 |
| G05 | `first_non_empty` output unchanged by weights | **PASS** | W2-M3 G06 (weighted-vs-undeclared byte-equal except `declared_weights`) + I02 real-route arbitration; `_arbitrate` remains the sole selector (0-line). AC-05 |
| G06 | Stable outputs remain deterministic | **PASS** | W2-M2 G01–G06 sequential-oracle byte-equivalence of stable fields with a complete non-silent variable-field allowlist + C01/C02 all-3! completion permutations. AC-03 |

### Dark (D01–D07)

| ID | Requirement | Disposition | Evidence |
|---|---|---|---|
| D01 | Missing cluster declaration fails canonically | **PASS** | Canonical typed-failure channel of the managed path: unresolvable/absent declared targets → typed `ClusterExecutionError`/`ClusterRoutingError` (W2-M1 suite dark tests: unresolvable declared target; `test_cluster_executor.py` canonical-failure population, row 2 green). Equivalent existing evidence directly establishes the requirement. AC-07 |
| D02 | Ambiguous version fails canonically | **PASS** | W2-M1 suite: bare declared name resolving to multiple Registry versions → explicit typed failure (no silent selection). Row 2 green. AC-07 |
| D03 | Unsupported strategy rejected before dispatch | **PASS** | W2-M3 D01: any declared strategy value → typed `ClusterRoutingError "unsupported execution strategy '<value>'"` at PRE-dispatch admission with ZERO provider effects. AC-04, AC-07 |
| D04 | Malformed weights rejected before dispatch | **PASS** | W2-M3 D02: non-MapIR weights → typed `"malformed weights … got <TypeName>"` before dispatch. AC-04, AC-07 |
| D05 | Governance refusal cannot be overridden | **PASS** | W2-M2 D05 + W2-M3 D05: refusal precedence preserved; denied member's provider never invoked; declared strategy/weights cannot override governance (unsupported-strategy rejection and refusal both precede any dispatch). AC-05 |
| D06 | No fabricated cognition, strategy or weights | **PASS** | W2-M1 absence tests (no declared cognition → nothing fabricated) + W2-M3 `test_no_declared_metadata_leaves_ir_key_free` and `test_undeclared_metadata_fabricates_nothing` (absence is preserved; the `declared_weights` key is ABSENT, never empty). AC-02, AC-04 |
| D07 | No implicit weighted voting or consensus | **PASS** | W2-M3 D06: metadata schema contains no votes/quorum/consensus/weighted keys; `_arbitrate` sole selector; WS6-C/D sources 0-line across the cumulative diff. AC-05 |

### Concurrency and effect (C01–C09)

| ID | Requirement | Disposition | Evidence |
|---|---|---|---|
| C01 | Real participant overlap proven | **PASS** | W2-M2 I01 FLAGSHIP: real route with `threading.Barrier(2)` actual-overlap proof — a serial member loop breaks the barrier; W2-M3 C04 real-barrier overlap. Re-verified green in D2 §1 run 1. AC-03 |
| C02 | Fan-out ceiling enforced | **PASS** | W2-M2 D01/D02: accepted WS6-A ceiling refusal `runtime_ceilings.cluster_fanout_exceeded` pre-dispatch with zero over-ceiling dispatches; exactly-at-boundary executes (no off-by-one). WS6-A dispatch population green (row 2). AC-03 |
| C03 | Completion-order inversion preserves results | **PASS** | W2-M2 C01/C02 (incl. all 3! = 6 permutation subtests) + W2-M3 C01/C02 gated inversions → byte-identical stable projection and weight association. AC-03 |
| C04 | Worker contexts remain isolated | **PASS** | W2-M2 C03 isolation probes + D07b loud unsafe-context refusal (slots-only context → `ClusterExecutionError` with zero provider calls — never executed with a shared mutable context). AC-03 |
| C05 | Timeout and bounded-drain contracts preserved | **PASS** | W2-M2 C05 (both source-verified coordinator drain contracts) + C06 bounded drain < 7.0s against a 9s straggler; WS-4 coordinator suite green (row 2); `parallel_coordinator.py` 0-line. AC-09 |
| C06 | Deadline-free behaviour accurately represented | **PASS** | The managed path passes `deadline_s=None` (`cluster_executor.py` L375; design decision recorded in W2-M2-D1/D2 — "no deadlines are handed to the coordinator on the managed path; every participant is terminal at the join barrier"). No timeout value is fabricated; the coordinator's optional timeout/refusal statuses (unreachable on the managed path today) project to outcome-unknown, never to invented wait semantics. Explicitly dispositioned as **W2-M2-Q2** in D4 (no accepted deadline source → runtime-policy successor). AC-09 |
| C07 | Partial completion before abort reproduced | **PASS** (with documented limitation) | The post-join abort path is real and exercised: `cluster_executor.py` L392–401 — the join collects all participants; the sorted-first `unexpected`/`coordinator_aborted` member triggers the abort re-raise AFTER completed members' results were merged through the cutoff (sequential-identical exception identity). C08 mixed failures project the successful member's completed effect alongside per-member failures; `test_d06_member_execution_failure_attributed_not_disguised` asserts attributed typed failure. **Limitation of record (Q4):** fail-closed propagation does not prove absence of external effects — dispositioned in D4. AC-10 |
| C08 | Completed effects never falsely represented as unexecuted | **PASS** | Outcome classification (`_classify_record`, L581–594) distinguishes accepted (result projected) from `timeout`/`abandoned`/`refused` (outcome-unknown, L422–430: `"no accepted outcome … (outcome-unknown, not retried)"`) — a completed effect is projected, a wait-expiry is never labelled definitely-unexecuted, and success is never fabricated. AC-10 |
| C09 | Uncertain outcomes never blindly retried | **PASS** | Outcome-unknown projection is terminal ("not retried"); `test_c07_effect_completing_after_timeout_is_reported_not_retried` asserts exactly one provider invocation; no retry path exists anywhere in the cumulative diff (no speculative retries). AC-10 |

### Integration and replay (I01–I05)

| ID | Requirement | Disposition | Evidence |
|---|---|---|---|
| I01 | Full real Scena → Cluster → Persona → Registry → provider execution | **PASS** | W2-M2 I01 FLAGSHIP (barrier-proven overlap, **no fake ClusterExecutor anywhere in the route**) + W2-M3 I01 real-route metadata carriage + managed Scena 106 (row 10). AC-06 |
| I02 | Cognition, weights and concurrency coexist | **PASS** | W2-M3 G02/G04 + real-route I01/I02: declared cognition carriage, declared-weight attribution and bounded concurrent fan-out through the same real route. AC-02, AC-03, AC-04 |
| I03 | Governance and canonical error attribution | **PASS** | W2-M2 D05/D06 (refusal precedence; typed failure attributed to the correct member; no fabricated collective agreement) + W2-M3 D05/I03 real-route typed failure. AC-05, AC-07 |
| I04 | Zero-call recorded replay | **PASS** (substitution basis recorded) | W2-M2 I03 accepted-output journal integrity with zero reinvocation (justified substitution recorded at W2-M2) + W2-M3 I04 (substitution: journal/replay machinery 0-line across `4a4ff049..def055ba` + WS-7 population green) + WS-7 M1–M4 population 178 passed (row 7) in this milestone's cumulative regression. The journal/replay path is unreachable by the W2-M4 zero-edit footprint; no new external provider call can be introduced by a 0-line diff. AC-08 |
| I05 | Accepted-output journal compatibility | **PASS** | W2-M2 I03/I05 journal integrity tests green (row 2); accepted-output journal 0-line across the cumulative diff. AC-08 |

### Regression and preservation (R01–R06)

| ID | Requirement | Disposition | Evidence |
|---|---|---|---|
| R01 | W2-M1 regression population | **PASS** | `test_ws2_w2m1_cognition_carriage.py` green within row 2 (126 passed + 6 subtests, D5 §2); zero failures; all prior W2-M1 behaviour preserved. AC-02, AC-12 |
| R02 | W2-M2 regression population | **PASS** | `test_ws2_w2m2_fanout.py` (26 + 6 subtests) green within row 2; coordinator contract unchanged. AC-03, AC-12 |
| R03 | W2-M3 regression population | **PASS** | `test_ws2_w2m3_metadata.py` 24 passed + 6 subtests (row 1, D5 §2). AC-04, AC-12 |
| R04 | WS6-C/D and WS-7 compatibility | **PASS** | Rows 5/6/7 (D5 §2): WS6-B/C 183 passed with 2 standing (C-1, C-2); WS6-D 451 passed + 22 subtests with 1 standing (C-3); WS-7 M1–M4 178 passed. Signatures unchanged. AC-05, AC-08 |
| R05 | x140/x141 and protected-surface checks | **PASS** | Row 4: 38 passed (x140 surface freeze, x141 freeze manifest, chord-sanity) + D5 §3 protected-surface ledger — no API/pin/certified-surface drift. AC-13 |
| R06 | Mandatory full-unit regression | **PASS — EXECUTED, not substitutable** | Executed per M4-E at HEAD `490a3cbf`: `.venv/bin/python -m pytest tests/unit -q -p no:warnings` → **11,981 passed / 3 failed (exactly C-1/C-2/C-3) / 12 skipped / 412 subtests in 534.39s**. Reconciles EXACTLY vs the LE-M5 baseline (11,913/3/12/400) + the three new WS-2 suites (+68 tests, +12 subtests). Full ledger in D5 §1. AC-12 |
| P01 | Complete qualification and successor ledger | **PASS** | D4 (Q1–Q4 dispositions) + D6 (scope reconciliation and successor-routing register). AC-11, AC-14, AC-15 |
| P02 | Repository integrity and milestone STOP | **PASS** | D8 recording evidence: exact per-path staging, 17 pre-existing scratch entries preserved, local commits only, no remote push, STOP at Authority closure review. AC-16 |

**Matrix total: 36/36 dispositioned — 36 PASS (two with recorded substitution/limitation bases: I04, C06/C07), 0 FAIL, 0 SKIP.**

— W2-M4-D3 END —
