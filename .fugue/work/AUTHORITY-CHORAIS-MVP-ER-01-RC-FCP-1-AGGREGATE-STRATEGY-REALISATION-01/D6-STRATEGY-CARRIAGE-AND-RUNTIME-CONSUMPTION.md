# D6: Aggregate Strategy Carriage and Runtime Consumption Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed · Date: 2026-12-14

## §6 Carriage chain (implemented)

```
Chord source
  → AggregateQualifierAST.strategy (only when authored)     chord/parser/ast.py
  → StageIR.parallel_strategy                               chord/ir/builder.py
      _extract_level_s_strategy (≈L1668)
  → EffectiveIR copying (existing generic mechanism)        (no schema change)
  → Scena materialisation → stage config parallel_strategy  (existing generic)
  → runtime flush locus consumption                         runtime_loop.py
      _flush_deferred_participants → parse_strategy → ParallelCoordinator.join
  → join decision + evidence → aggregate body execution
```

## §6 Permitted-change accounting

1. **Optional strategy field on the aggregate qualifier AST** — implemented
   (D5). Key `"strategy"`, present only when authored.
2. **Minimal extraction into the existing `StageIR.parallel_strategy`** —
   implemented as `_extract_level_s_strategy(stage_data)` in
   `chord/ir/builder.py`: returns the authored strategy name verbatim (or
   `None`), **vocabulary-neutral** — vocabulary validation stays at the
   runtime flush locus via the existing `parse_strategy`, exactly as the
   Level-I parallel extraction does. `parallel_coordinator.py` is UNCHANGED.
3. **Existing EffectiveIR copying** — reused; **no new EffectiveIR strategy
   schema** (ST-04 not triggered).
4. **Existing generic materialisation** — reused; no materialiser changes.
5. **Existing coordinator strategy parsing** — reused (`parse_strategy`,
   `assert_quorum_attainable`); no coordinator semantic changes (ST-05 not
   triggered).

## §7.1 Empty-scope refusal (runtime, authorised surface)

`chorais/runtime/runtime_loop.py` (`DefaultRuntimeLoop.run` ≈L419, and
`_refuse_empty_scope_aggregate` ≈L1224):

- An aggregate join locus reached with an empty deferral buffer no longer
  silently executes its body. A precomputed error `StageResult` blocks the
  body with canonical error
  **`runtime.join.aggregate_without_participants`** carrying evidence:
  `{stage_id, coordination_scope: "empty_deferral_buffer",
  deferred_participants: [], authored_strategy, authored_timeout_mode,
  available_deferred_participant_count: 0}`.
- Branch order in `run()` preserved: deferred-buffer flush → empty-scope
  `wait_for` validation (RC-WS4-2, unchanged) → empty-scope aggregate refusal
  (new). The D3 §6 marker+join composition guard is untouched.
- Diagnostic identity follows the existing `runtime.join.*` convention
  (mirrors RC-WS4-2's empty-scope wait family).

## §7.2/7.3 Scope evidence

Full participant-population attribution and the unexpected-participant
determination are in **D7** (§7.2 six-population matrix; §7.3 observable-scope
evidence with recorded limitation C-7b, and returned concern C-7a).

## Strategy consumption evidence (summary)

- Authored strategies materially determine join behaviour at the flush locus:
  ALL/first/any/quorum_n select, merge and exclude different participant
  populations (D9 matrix, AG-01..AG-18; all green).
- Static guards fire before any participant execution: impossible quorum
  (`scena.materialisation.impossible_quorum`), unknown strategy
  (`scena.materialisation.unknown_parallel_strategy`), malformed quorum
  (`scena.materialisation.malformed_parallel_strategy`) — with
  no-participant-execution assertions (AG-07/08/09; AG-SP-07/08).
- End-to-end System Probe conformance: D9 §AG-SP and D11 (real subprocesses,
  canonical `run_chord_source` pathway; Addendum §4 satisfied).

## Boundary statement

No new scheduling semantics, join-decision semantics, coordinator strategies
or runtime scheduler were introduced. `> wait` semantics are unchanged
(AG-18 test green; `scenaWaitQualifier` grammar unchanged). The C-7a
(`strategy named` silent success) and C-7b (no expected-participant-set
contract) concerns are returned, not silently absorbed — see D7.
