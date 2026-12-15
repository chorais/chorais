# D9: Strategy Acceptance Test Matrix (AG-01..AG-18)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

All tests in `tests/unit/test_aggregate_strategy.py` (53 tests + 2 subtests, all
passing). Test classes:

- `TestAggregateStrategyChain` — compiler-chain carriage (AST → StageIR).
- `TestAggregateStrategyAuthoredPathRuntime` — authored-path runtime consumption
  through the existing WS-4 coordinator (in-process sleeping executor).
- `TestAggregateScopeIntegrity` — §7 scope boundaries.
- `TestAggregateStrategyNegativeLanguage` — parser-negative language forms.
- `TestAggregateBindingPins` — binding documentation pins (see D10).
- `TestAggregateProbeEndToEnd` — System Probe delayed_echo end-to-end (Addendum AG-A).
- `TestAggregateStrategyLevel1Timing` — real subprocess timing differentiation (Addendum AG-A).

## Matrix

| ID | Scenario | Tests | Layer | Result |
|---|---|---|---|---|
| AG-01 | No strategy → existing ALL default | `chain::test_ag01_no_strategy_carries_none_default_all`; `authored::test_ag01_default_strategy_is_all` (join_strategy `all`, both deferred participants merged); `probe::test_ag_sp_01_02_default_and_all_complete` | Chain + runtime + Probe | PASS |
| AG-02 | `strategy ALL` | `chain::test_ag02_strategy_all`; `authored::test_ag02_strategy_all`; `probe::test_ag_sp_01_02_default_and_all_complete` (all three delayed_echo participants complete) | Chain + runtime + Probe | PASS |
| AG-03 | `strategy first` — first terminal participant | `chain::test_ag03_strategy_first`; `authored::test_ag03_strategy_first` (winner membership asserted, not wall-clock); `probe::test_ag_sp_03_first`; `timing::test_ag_sp_03t_first_real_subprocess_timing` (B=0.2s wins over A=0.6s/C=0.4s real subprocesses) | Chain + runtime + Probe + timing | PASS |
| AG-04 | `strategy any` — first success | `chain::test_ag04_strategy_any`; `authored::test_ag04_strategy_any`; `probe::test_ag_sp_04_any`; `timing::test_ag_sp_04t_any_real_subprocess_timing` | Chain + runtime + Probe + timing | PASS |
| AG-05 | `strategy quorum_2` | `chain::test_ag05_strategy_quorum_2`; `authored::test_ag05_strategy_quorum_2` (merge of {A,B} in authored order); `probe::test_ag_sp_05_quorum_2` (B,C provide two successes); `timing::test_ag_sp_05t_quorum_2_real_subprocess_timing` | Chain + runtime + Probe + timing | PASS |
| AG-06 | `strategy quorum_3` | `chain::test_ag06_strategy_quorum_3`; `authored::test_ag06_strategy_quorum_3_three_participants`; `probe::test_ag_sp_06_quorum_3`; `timing::test_ag_sp_06t_quorum_3_real_subprocess_timing` (observed completion order `[#1,#2,#0]`) | Chain + runtime + Probe + timing | PASS |
| AG-07 | Impossible quorum → explicit failure | `authored::test_ag07_impossible_quorum_fails_before_execution`; `probe::test_ag_sp_07_impossible_quorum_refused_before_execution`; `timing::test_ag_sp_07t_impossible_quorum_no_subprocess_starts` | Runtime + Probe | PASS |
| AG-08 | Unknown strategy → explicit failure | `authored::test_ag08_unknown_strategy_refused`; `probe::test_ag_sp_08_unknown_strategy_refused`; `timing::test_ag_sp_08t_unknown_strategy_no_subprocess_starts` | Runtime + Probe | PASS |
| AG-09 | Malformed quorum → explicit failure | `authored::test_ag09_malformed_quorum_refused` (quorum with non-numeric arity) | Runtime | PASS |
| AG-10 | Strategy + timeout continue | `chain::test_ag10_timeout_continue_with_strategy` (carriage); `authored::test_ag10_quorum_continue_expiry_fails_explicitly` (expiry = explicit failure) | Chain + runtime | PASS |
| AG-11 | Strategy + timeout partial | `chain::test_ag11_timeout_partial_with_strategy`; `authored::test_ag11_quorum_partial_expiry_completes_with_warning` (partial completion with elapsed evidence) | Chain + runtime | PASS |
| AG-12 | Strategy + timeout freeze | `chain::test_ag12_timeout_freeze_with_strategy`; `authored::test_ag12_quorum_freeze_expiry_fails_explicitly` | Chain + runtime | PASS |
| AG-13 | Empty deferred scope → explicit refusal, body not executed | `scope::test_ag13_empty_scope_refusal_blocks_body`; `scope::test_ag13b_empty_scope_refusal_names_authored_strategy` (diagnostic names authored strategy + participant count = 0) | Runtime | PASS |
| AG-14 | Additional ambient participant attributed | `scope::test_ag14_additional_ambient_participant_is_attributed` | Runtime | PASS |
| AG-15 | Participant refusal — refused subprocess does not start | `scope::test_ag15_refused_participant_classified_and_counted`; `timing::test_ag_sp_07t`/`08t` (zero subprocess starts on refusal) | Runtime + Probe | PASS |
| AG-16 | Repeated execution deterministic | `scope::test_ag16_repeated_execution_deterministic`; `probe::test_ag_sp_12_replay_evidence_stable` | Runtime + Probe | PASS |
| AG-17 | Aggregate body executes only after valid join | `authored::test_ag17_body_executes_only_after_valid_join`; `authored::test_ag17b_body_blocked_on_failed_join` | Runtime | PASS |
| AG-18 | Existing `> wait` NAMED semantics unchanged | `chain::test_ag_wait_and_parallel_qualifiers_unchanged` (wait qualifier AST/IR unchanged); `authored::test_ag18_wait_named_semantics_unchanged` | Chain + runtime | PASS |

## Language-negative coverage (supports AG-01..AG-12 authoring surfaces)

`TestAggregateStrategyNegativeLanguage` (all PASS):

- `test_strategy_before_timeout_rejected` — `> aggregate strategy quorum_2 timeout 1s partial` (wrong clause order) fails at parse; marked golden fixture `tests/golden/errors/aggregate_strategy_before_timeout.chord`.
- `test_lowercase_all_rejected` — `strategy all` (lowercase) fails at parse (vocabulary requires `ALL`/`first`/`any`/`quorum_n` per existing qualifier grammar).
- `test_bare_strategy_rejected` — `> aggregate strategy` with no value fails at parse; marked golden fixture `tests/golden/errors/wait_strategy_qualifier.chord` retains wait-side refusal.
- `test_parenthesised_quorum_rejected` — `strategy quorum(2)` fails at parse; marked golden fixture `tests/golden/errors/aggregate_parenthesised_quorum.chord`.

## Evidence-scope dispositions

1. **End-to-end requirement (Addendum AG-A §4)**: AG-SP tests execute the
   complete chain — Chord source → parser → AST → StageIR → EffectiveIR → scena
   materialisation → runtime deferral → canonical System Probe capability
   resolution → subprocess execution → strategy consumption → join decision →
   result selection → post-join stage body → replay. `ParallelCoordinator.join()`
   is never invoked directly by an acceptance test.
2. **Language boundary recorded (not a gap in AG-01..AG-18 themselves)**: deferred
   Level-S participants cannot carry tool work under the existing
   `_extract_parallel_qualifier` behaviour — tool rows inside a `> parallel`
   stage body become a Level-B `parallel_invocations` block. The Probe
   participants in `TestAggregateProbeEndToEnd` are therefore deferred Level-S
   markers, and real delay-differentiated subprocess timing is proven on the
   Level-I form (`stage Fan : tool > parallel strategy <s>`) in
   `TestAggregateStrategyLevel1Timing`. Both surfaces consume the same
   coordinator strategy code. Recorded as a residual concern in D16.
3. **Timing vs merge order**: per Addendum AG-A §3, `merge_order` is
   deterministic in authored order; real completion order is asserted via the
   `completion_order_observed` evidence field in timing tests. Wall-clock timing
   alone is never used as proof of the join decision.

## Result

**AG-01..AG-18: ALL SATISFIED.** Every positive strategy test originates from
actual Chord source through the authored path. Gate AG-G3 evidence base complete.
