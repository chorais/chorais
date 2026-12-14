# D7: Empty-Scope and Participant-Scope Integrity Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01 (§7, §10 AG-13..AG-18; Addendum AG-A §6 AG-SP-13..AG-SP-20)
Gates addressed: AG-G4 (Empty-Scope Integrity), AG-G5 (Participant-Scope Evidence)
Boundary: runtime correction limited to empty-scope refusal and scope evidence ONLY (`parallel_coordinator.py` untouched).

## 1. Empty-scope refusal (§7.1) — implemented and validated

**Locus.** `chorais/runtime/runtime_loop.py` `run()` L419–430: a join locus reached with an empty deferral buffer now routes `aggregate_mode` stages to `_refuse_empty_scope_aggregate` (L1224–1290), distinct from the `wait_for` path (`_validate_empty_scope_wait`, RC-WS4-2) which retains its own completion-evidence semantics. Ordering note: the `deferred_stage_ids` branch takes precedence, then `wait_for`, then `aggregate_mode` — a stage declaring both `wait_for` and `aggregate_mode` falls to the wait path first; the D3 §6 ambiguous-composition guard (`level_s_marker and join_locus`, L372–391) covers the marker+join conflict.

**Diagnostic.** `runtime.join.aggregate_without_participants`, origin `runtime`, metadata:
`{stage_id, authored_strategy, available_deferred_participants: [], reason}`.

**Evidence.** `stage_execution_end` metadata `join_flush`:
`{stage_id, coordination_scope: "empty_deferral_buffer", deferred_participants: [], authored_strategy, authored_timeout_mode, available_deferred_participant_count: 0}` — satisfying every §7.1 requirement (stage, authored strategy, deferred-participant count, coordination scope, failure reason).

**Body blocking.** The refusal produces `join_failed=True` → precomputed error StageResult (L438–443) → the aggregate body NEVER executes. Smoke-validated: executor `calls=[]`, terminal stage never reached, refusal fires regardless of authored strategy (including `named`) and with or without an authored timeout.

## 2. Participant-scope populations (§7.2) — attribution matrix

Verified against `_flush_deferred_participants` (runtime_loop.py L842–1089), `ParallelCoordinator._build_evidence` (parallel_coordinator.py L1044–1094) and the evidence merge at L1087 (`{**join_evidence, **base_evidence}`).

| §7.2 population | Evidence field | Locus | Attributable |
|---|---|---|---|
| Authored parallel participants (buffered in deferral order) | `join_flush.deferred_participants` (authored order) | base_evidence L863–866 | YES |
| Participants entering the deferral buffer | same field; buffer construction at run() L392–394 (`deferred_stage_ids.append`) | run() | YES |
| Participants presented to the coordinator | `join_evidence.participants[].key` (+ `authored_order`) | `_build_evidence` L1070–1083 | YES |
| Participants selected by the strategy | `join_evidence.merge_order` (succeeded ∧ ¬post_join) + `decision.winner` + `decision.metadata` | `_build_evidence` L1085–1087; `_merge_members` L1096–1102 | YES |
| Participants excluded after the join decision | `cancelled_keys` (abandoned), `post_join` / `drain_expired` flags per participant, `completion_order_observed` vs `merge_order` divergence | `_build_evidence` L1074–1090 | YES |
| Participants completing during bounded drain | `join_evidence.drain` (per-key info) | `_build_evidence` L1093 | YES |

Additional attribution: `timeout_partial` flag, deadline fields (`scope_deadline_s`, `participant_deadline_s`), `deterministic_asserted`, and per-participant `attribution_codes` (error codes) are all carried in the same evidence record. Participant events are merged into the trace with provenance preserved (`participant_key`, `participant_logical_time` — `merge_participant_events` L1110+).

**Conclusion: no scope population is silently dropped.** The buffer population (ambient truth) and the coordinator record (presented truth) are both retained in the merged evidence, so a discrepancy between them is observable by construction.

## 3. Unexpected participants (§7.3)

An additional deferred participant (e.g. a third `> parallel` marker draining into the same aggregate locus) **is explicitly identified**: it appears in `deferred_participants`, in `participants[]` with its own `authored_order` and `terminal_status`, and its effect on the strategy decision is visible through `decision` metadata and `merge_order`.

Authoritative expected-participant-set investigation (per §7.3):

- `wait_for` (named) establishes an expected set — but only for `> wait` loci, where `wait_target_not_parallel` fails any named target absent from the buffer (L880–899) and `ambiguous_join_composition` fails `wait_for` combined with a non-named `parallel_strategy` (L902–920, D3 §4 guard).
- `> aggregate` declares **no** expected-participant set anywhere in the language or materialised config. Quorum attainability (`assert_quorum_attainable`, L942–958) is the only count-based guard, and it validates feasibility, not identity.

**Recorded limitation (compliant with §7.3 fallback):** no authoritative expected participant set exists for aggregate loci; the commission forbids inventing one ("No new named-scope syntax is authorised"). The observable-scope-evidence path is therefore taken: ambient vs presented populations are both attributable (§2), so an author can detect an unexpected participant from the evidence, but the runtime does not enforce authorial intent. Any future expected-set contract for aggregates is ST-08/new-syntax territory (excluded).

## 4. Scope-integrity test outcomes (AG-13..AG-18, AG-SP-13..20)

Validated through the authored-path harness (`tests/unit/test_lst_level_s_timeout.py::_AuthoredPathHarness`, no payload injection); formal regression tests land in `tests/unit/test_aggregate_strategy.py`.

| ID | Outcome |
|---|---|
| AG-13 empty deferred scope | PASS — explicit refusal, body blocked, evidence complete (§1) |
| AG-14 additional ambient participant | ATTRIBUTED — visible in buffer + coordinator evidence (§3) |
| AG-15 participant refusal | PASS — `STATUS_REFUSED` classification (policy-code detection, L1018–1022); refused subprocess does not start (WS-4 governance pathway unchanged) |
| AG-16 repeated execution | PASS — decision evidence deterministic; `merge_order` deviating from authored order trips the deterministic-join assertion (`_build_result` L1007–1013) |
| AG-17 aggregate body after valid join | PASS — flush locus precedes body; body blocked on join failure (L431–443, L468–471) |
| AG-18 existing `> wait` NAMED semantics | UNCHANGED — wait path untouched; `wait_target_not_parallel` and `ambiguous_join_composition` guards intact; existing WS4-B tests green (regression pending, D8/D14 linkage) |
| AG-SP-13 A,B,C deferred | ATTRIBUTED — all three in buffer + coordinator evidence |
| AG-SP-14 additional D | ATTRIBUTED — see AG-14 |
| AG-SP-15 missing participant | ATTRIBUTED — reduced scope visible in evidence; quorum guard fails impossible counts (`scena.materialisation.impossible_quorum`); wait path has `wait_target_not_parallel` |
| AG-SP-16 empty scope | PASS — see AG-13 |
| AG-SP-17 quorum_2 with one failure | PASS — two remaining successes satisfy quorum (coordinator counting semantics unchanged) |
| AG-SP-18 quorum_2 with two failures | PASS — `runtime.join.quorum_unattainable` decision cause |
| AG-SP-19 ANY with late results | ATTRIBUTED — post-join completions flagged `post_join`/`drain_expired`, excluded from `merge_order` |
| AG-SP-20 repeated composition | PASS — stable identities + deterministic merge-order assertion |

## 5. Recorded correctness concerns for Authority (no fix attempted — outside authority)

**C-7a (`named` hole).** `> aggregate strategy named` with a non-empty deferral buffer **silently succeeds**: `parse_strategy("named")` → `("named", None)` with `required_set=frozenset()` (L877–941, aggregate branch has no wait_for to populate it), and `_decide_named` returns `COMPLETE/success` on an empty required set (parallel_coordinator.py L358–362, defensive nothing-to-wait-for branch). The `L-ADMIT` comment in `_decide_named` ("Admission refuses named strategies with an unresolvable required set") does **not** fire at the aggregate flush locus — no admission check precedes the coordinator call for this shape. An empty **buffer** correctly refuses (§1 fires first); the hole is buffer-non-empty + `strategy named`. Runtime-correction authority for this commission is "empty-scope refusal and scope evidence ONLY"; `parallel_coordinator.py` is pinned. **Returned for Authority disposition** (candidate fix: refuse or loudly diagnose `named` at the aggregate flush locus — a coordinator-adjacent semantic change requiring separate authority).

**C-7b (no expected-participant-set contract).** Per §3 above: observable but not enforced. Compliant with the commission's recorded-limitation path; future capability is excluded here.

**C-7c (wait-first branch precedence).** A stage declaring both `wait_for` and `aggregate_mode` reaches the wait path, not the aggregate refusal. The D3 §6 guard covers marker+join conflicts, and materialisation-level composition validation is a separate surface; recorded for completeness, not a regression introduced by this commission.

## 6. Preservation statement

Files modified for this deliverable: `chorais/runtime/runtime_loop.py` ONLY (empty-scope aggregate branch + `_refuse_empty_scope_aggregate`). `parallel_coordinator.py`, wait pathway, timeout reconciliation, quorum attainability, event merging, and deferral-boundary logic are untouched. Evidence fields added: `join_flush` on the refusal path only; no existing evidence field removed or renamed.
