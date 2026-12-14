# WS4-D7-ACCEPTANCE-TEST-RESULTS-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D7; Commission §8 matrix, Gates WS4-A..WS4-G)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§10 STG-01..07 family)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Test population:** `tests/unit/test_ws4_probe_conformance.py` — **24 passed, 0 failed** (~22 s)
**Status:** COMPLETE — Commission §8 acceptance-test matrix fully executed.

---

## 1. Result summary

| Family | Tests | Result |
|---|---|---|
| STG-01..04 strategy carriage (in-process chain: parse → AST → EffectiveIR → materialised canonical stage config) | 8 | **8/8 PASS** |
| Commission P4-01..P4-12 (child-process, canonical `run_chord_source`, real probe subprocesses) | 16 | **16/16 PASS** |

Plus the supporting WS-4 unit families (already green at the L-ADMIT regression): `test_ws4_stage_executor_parallel.py`, `test_ws4_runtime_loop_parallel.py` (14), `test_ws4_parallel_coordinator.py`, and the dated WS-4 admission/fidelity classes.

## 2. Commission §8 matrix mapping

| Test | Scenario | Test id | Outcome highlights |
|---|---|---|---|
| **P4-01** | Sequential A→B→C unchanged | `TestP401SequentialExecution.test_p401_sequential_ordering_unchanged` | Starts strictly in declaration order, each ≥ one delay after the previous start — WS4-A preserved |
| **P4-02** | Parallel A,B,C | `TestP402ParallelFanOut.test_p402_concurrent_execution_overlap` | Overlap proven (earliest printf < first-sleep start + 800 ms; ≈727 ms vs ≈900 ms sequential); distinct identities; individual attribution |
| **P4-03** | ALL join | `test_p403_all_join_completes_after_all_participants`; Level-S mirror `test_p403_all_join_level_s_aggregate_locus` | Completes after every participant; `join_flush` evidence at the aggregate locus shows the same ALL semantics at the loop locus |
| **P4-04** | ANY join | `TestP404AnyJoin.test_p404_any_join_first_success_wins` | First success decides; remaining participants excluded post-join and drained (`abandoned`, post-join outcomes recorded); winner explicit |
| **P4-05** | NAMED | `test_p405_named_join_via_wait_completes_after_required`; guards `test_p405_bare_wait_name_refused_loudly`, `test_p405_level_i_named_strategy_refused_loudly` | `> wait stage_B` completes only after B; bare names and Level-I named refuse loudly with zero starts |
| **P4-06** | QUORUM(2) | `TestP406QuorumJoin.test_p406_quorum_two_of_three` | Completion after any two successes; surplus abandoned post-join; `decision.metadata{quorum_n, success_count}` recorded |
| **P4-07** | Participant timeout | `TestP407ParticipantTimeout.test_p407_timeout_continue_deadline_enforced` | `timeout 500ms continue`: deadline enforced per participant, timed-out participant recorded loudly, stage fails explicitly, drain lets unfinished work finish excluded |
| **P4-08** | Participant failure | `TestP408ParticipantFailure.test_p408_participant_failure_explicit_and_attributed` | Out-of-bounds delay (`99.0`) → explicit failure typing + attribution; healthy participant still completes; stage fails explicitly |
| **P4-09** | Impossible quorum | `TestP409ImpossibleQuorum.test_p409_impossible_quorum_detected_at_materialisation` | `quorum_5` of 3 → loud materialisation failure, zero subprocess starts |
| **P4-10** | Replay | `TestP410ReplayDeterminism.test_p410_replay_join_evidence_stable` | Deterministic join-evidence core identical across repeated runs after stripping environmental values (see D9) |
| **P4-11** | Refusal in parallel | `TestP411GovernanceRefusalInParallel.test_p411_refusal_pre_subprocess_in_parallel_block` | Denied row refused pre-subprocess with attribution; permitted row executes — governance preserved under concurrency |
| **P4-12** | Repeated execution | `test_p412_repeated_any_winner_stability`, `test_p412_repeated_any_winner_stability_outputs` | Stable ANY winner (`tool:delayed_echo#1`) and identical merged user-visible output across runs |

## 3. STG family mapping (Determination §10)

| STG | Carriage tests (in-process) | Runtime/replay/user tests |
|---|---|---|
| STG-01 Parse | `test_stg_default_all_join_chain`, `test_stg_any_strategy_chain`, `test_stg_first_strategy_chain`, `test_stg_quorum_strategy_chain`, `test_stg_timeout_chain`, `test_stg_named_wait_chain`, `test_stg_level_i_named_materialises_strategy` | `test_stg_strategy_all_is_unauthorable_parse_gap` (loud gap recorded) |
| STG-02 AST | same tests (qualifier dict asserted) | — |
| STG-03 EffectiveIR | same tests (`parallel_mode/parallel_strategy/timeout_ms/timeout_mode/wait_for`) | — |
| STG-04 Materialisation | same tests (materialised stage config; `wait_for` tuple normalised) | L-ADMIT admission (`chorais/scena/ast.py`, F4/F4b) |
| STG-05 Runtime consumption | — | P4-02..P4-11 (behaviour changes per strategy) |
| STG-06 Replay | — | P4-10 |
| STG-07 User evidence | — | P4-12 (merged outputs) |

## 4. Gate coverage

| Gate | Evidence |
|---|---|
| WS4-A sequential preserved | P4-01 |
| WS4-B parallel demonstrated | P4-02 (+ executor barrier-concurrency unit) |
| WS4-C ALL/ANY/NAMED/QUORUM | P4-03..P4-06 (+ P4-09 loud quorum guard) |
| WS4-D isolation | D4 (unit + child evidence) |
| WS4-E governance | P4-11, P4-05 guards, P4-09 |
| WS4-F replay | P4-10, P4-12 (D9) |
| WS4-G full matrix executed | this document — 24/24 |

## 5. Notes

- All P4 child-process tests execute through the **canonical** entry (`run_chord_source`) — no test-only invocation route (WS-1 posture maintained).
- The only non-passing authored forms are the two recorded grammar gaps (`strategy all` lowercase; `QUORUM(2)` parenthesised) — both are loud parse failures documented in D12, not test failures.
- WS4-L Outcome A satisfied: no probe extension needed.

---

*Executed 2026-12-13 from the repository root with `.venv/bin/python -m pytest tests/unit/test_ws4_probe_conformance.py -q`. Full-suite regression in D8.*

---

## Dated addendum (2026-12-13): corrective-phase families (Addenda WS4-B/C/D)

Two new conformance families executed 2026-12-13, in addition to the acceptance families above:

- **W2 wait-semantics family** — `tests/unit/test_ws4_wait_semantics_w2.py`, **13 passed** (W2-01..W2-12; W2-05 split a/b). Covers valid-pending waits (W2-01/02), explicit failure on empty coordination scope (W2-03/04), completed-dependency satisfaction via authorised evidence (W2-05a/b), unknown participants (W2-06), refused/timeout propagation (W2-07/08), unchanged sequential behaviour (W2-09), determinism (W2-10), canonical child-process demonstration (W2-11) and governance preservation (W2-12).
- **T3 timeout-mode family** — `tests/unit/test_ws4_timeout_modes_t3.py`, **17 passed** (T3-01..T3-16; T3-14 split a/b/c for Level-S coverage; T3-16 documented in the module docstring as the no-regression gate satisfied by the combined run). Covers participant `continue` preservation, `partial`/`freeze` scope consumption, late-result exclusion, host clamp (T3-09), invalid mode refusal (T3-10), governance refusal under concurrency (T3-11), repeated-execution determinism (T3-12), Level-I/Level-S scopes (T3-13/14) and canonical chain evidence (T3-15).
- **Combined WS-4 run**: the six WS-4 modules — **130 passed, zero failures** (T3 + W2 + probe conformance + runtime-loop + coordinator + stage-executor).
- One real defect found and fixed during T3 execution: the coordinator drain pass silently dropped post-join evidence for stragglers completing between join decision and drain (T3-04); fixed in `parallel_coordinator.py` (permitted surface; ledger §7.3).
- Full-suite regression for the corrective phase: D8 dated addendum (10,136 passed).

Family-by-family detail: `WS4-CD3-COMBINED-ACCEPTANCE-TEST-MATRIX-01.md` (CD3).
