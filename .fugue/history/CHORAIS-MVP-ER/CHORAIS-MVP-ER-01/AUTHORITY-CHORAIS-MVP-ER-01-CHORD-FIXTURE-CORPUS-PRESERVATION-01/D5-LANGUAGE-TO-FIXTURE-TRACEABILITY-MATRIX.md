# D5 — Language-to-Fixture Traceability Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

Commission §7 families mapped to concrete corpus fixtures. "R-lvl" is the realisation level
recorded for the capability (R4 = runtime-realised per WS-4 closure / RC-WS4-6 acceptance).

| Family | Required coverage | Corpus fixtures | R-lvl |
|---|---|---|---|
| Basic execution | valid scena + stage composition | `golden/simple`, `golden/multi_stage`, `scena/minimal`, `scena/full`, `minor/minimal_assembly` | R4 (WS-1) |
| Providers | provider identity + references | `scena/providers`, `golden/host_style` | R4 (WS-1) |
| Tools | zero-arg + parameterised invocation | `golden/invocations`, `golden/tool_anchor` | R4 (WS-1) |
| Plugins | canonical System Probe references | **NEW** `runtime/plugins/system_probe_reference` (+ reused persona/WS-1 fixtures) | R4 (WS-1, probe ops) |
| Sequential | ordered stage execution | `golden/multi_stage`, `testdata/assembly_demo` | R4 |
| Parallel Level-I | actions, fan-out, timeout ×3 | `concurrency/parallel_actions`, `concurrency/parallel_fanout`, `concurrency/parallel_timeout`, `concurrency/full` | R4 (WS-4) |
| Parallel Level-S | marker stages, deferral | `concurrency/parallel_fanout`, `concurrency/full`, all `wait_*` fixtures | R4 (WS-4) |
| Strategies — ALL | default absent-strategy form | `concurrency/parallel_fanout`, `concurrency/wait_join`; refusal locked by **NEW** `golden/errors/parallel_lowercase_strategy_all` | R4 |
| Strategies — FIRST | `strategy first` | **NEW** `concurrency/parallel_join_strategies` | R4 |
| Strategies — ANY | `strategy any` | **NEW** `concurrency/parallel_join_strategies` | R4 |
| Strategies — NAMED | Level-S via wait target set; Level-I `strategy named` | `concurrency/wait_join` (Level-S), **NEW** `concurrency/parallel_join_strategies` (Level-I, runtime-loud limitation) | R4 (Level-S); Level-I materialises, runtime-loud |
| Strategies — QUORUM | `strategy quorum_<n>` | **NEW** `concurrency/parallel_join_strategies` (`quorum_2`); refusal locked by **NEW** `golden/errors/parallel_parenthesised_quorum` | R4 |
| Coordination — wait | bare + target sets | `concurrency/wait_join`, `concurrency/full` | R4 |
| Coordination — aggregate | bare | `concurrency/aggregate`, `concurrency/full` | R4 |
| Coordination — dependency | goto/entry-stage ordering | all scena fixtures (goto chains, `entry_stage`) | R4 |
| Timeout — continue | Level-I and Level-S | `concurrency/parallel_timeout` (L-I), `concurrency/full` (L-I), **NEW** `concurrency/wait_timeout`, `concurrency/aggregate_timeout` (L-S) | R4 |
| Timeout — partial | Level-I and Level-S | `concurrency/parallel_timeout`, `concurrency/full` (L-I), **NEW** `concurrency/wait_timeout`, `concurrency/aggregate_timeout` (L-S) | R4 (corrective WS4-C) |
| Timeout — freeze | Level-I and Level-S | same as partial row | R4 (corrective WS4-C) |
| Governance | authored restrictions | `scena/allow_deny`, `scena/safety`, `golden/governance`, P4-11 governance path in probe conformance | R4 |
| Determinism | existing valid deterministic declarations | `concurrency/deterministic`, `concurrency/barrier` (Seal stage) | R4 (default deterministic aggregation; authored `> deterministic` standalone — RC-WS4-1 limitation preserved) |
| Unsupported constructs | structurally valid, explicit runtime limitation | `concurrency/barrier` (materialisation-loud), `concurrency/parallel_strategy` (`fanout`/`race` parse; runtime-closed vocabulary), `concurrency/parallel_join_strategies` (Level-I named runtime-loud) | limitation recorded |
| Parser negatives (corpus-added dimension) | accepted surface locked from below | **NEW** six marked files in `golden/errors/` + reused `parse_error.chord`, `expansions/invalid/invalid_category.chord` | — |

## Notes

- **Level-S FIRST/ANY/QUORUM authorability:** the wait/aggregate qualifiers carry no strategy
  qualifier in the accepted grammar (verified by parse attempt; commission §5.3 forbade general
  multi-qualifier composition). Level-S join strategy vocabulary is therefore represented by the
  documented forms: ALL = default, NAMED = wait target set. This matches the WS-4 strategy
  determination and is not a corpus gap.
- **`concurrency/parallel_strategy.chord`** (`strategy fanout` / `strategy race`): pre-existing
  fixture, preserved unmodified. The identifiers parse (ScenaStrategyQualifier accepts any
  Identifier) but `fanout`/`race` are outside the runtime closed vocabulary
  (`all/first/any/named/quorum_<n>`), so the stages are runtime-loud. Recorded as a
  supported-with-limitation fixture; not weakened, not deleted.
- A sanity pass proves **structural language conformance only** (parse → AST → IR → EffectiveIR →
  raise round-trip). Runtime realisation claims link to executable evidence in D6.
