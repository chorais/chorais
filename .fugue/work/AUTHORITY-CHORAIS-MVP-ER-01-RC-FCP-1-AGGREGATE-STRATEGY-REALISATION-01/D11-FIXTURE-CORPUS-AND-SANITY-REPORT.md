# D11: Chord Fixture Corpus and Sanity Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

## 1. New fixtures (9)

### Positive corpus — `tests/fixtures/concurrency/` (F-A structural conformance)

All full-document profile/assembly/chorus/scena format, chained markers
(Fan → Alt → Join), aggregate bodies goto-only (see residual boundary in D16).

| Fixture | Represents |
|---|---|
| `aggregate_strategy_all.chord` | `> aggregate strategy ALL` over deferred participants |
| `aggregate_strategy_first.chord` | `> aggregate strategy first` |
| `aggregate_strategy_any.chord` | `> aggregate strategy any` |
| `aggregate_strategy_quorum.chord` | `> aggregate strategy quorum_2` |
| `aggregate_strategy_timeout.chord` | `> aggregate timeout 1s partial strategy quorum_2` (clause-order per grammar) |

### Documented runtime-negative, structurally positive

| Fixture | Represents |
|---|---|
| `aggregate_strategy_unknown.chord` | `> aggregate strategy unknown_strat` — parses (grammar accepts qualifier), refused at runtime (`AG-08` family). Mirrors the accepted L-5 `fanout`/`race` treatment of `parallel_strategy.chord`. |

### Marked parser-negatives — `tests/golden/errors/` (F-B, `@expect_parse_error`)

| Fixture | Represents |
|---|---|
| `aggregate_parenthesised_quorum.chord` | `strategy quorum(2)` — parenthesised arity rejected |
| `aggregate_strategy_before_timeout.chord` | `strategy` before `timeout` clause — order rejected |
| `wait_strategy_qualifier.chord` | `> wait ... strategy ...` — wait qualifier extension refused (D3 §4 preserved) |

## 2. Classification integrity

- Positive fixtures: parse → AST → StageIR → EffectiveIR (structural F-A).
- Marked negatives: `@expect_parse_error` enforced by the sanity mechanism
  (L-3 mechanism from the corrective commission); all three fail at the parser
  layer as declared.
- `aggregate_strategy_unknown.chord` is **structurally valid and deliberately
  included in the passing corpus**; its runtime refusal is proven by AG-08 /
  AG-SP-08 tests, not by the sanity scan. It is not classified as a
  parser-negative and does not weaken any check.

## 3. Sanity execution

Both invocations run (L-1 supported wrapper + canonical underlying command):

- `.venv/bin/python scripts/chord-sanity-all`
- `.venv/bin/python scripts/chord-sanity tests`

| Metric | Pre-change baseline (D1) | Post-change | Repeat run |
|---|---|---|---|
| Files discovered | 95 | 104 | 104 |
| Evaluated | 95 | 104 | 104 |
| Passed | 95 | 104 | 104 |
| Failed | 0 | 0 | 0 |

Discovered count (104) = intended inventory (95 accepted baseline + 9 new
fixtures). **No silent skips**: discovered == evaluated == inventory in both
invocations, both runs equivalent and stable (FC-13 / FC-16 / L1-AC-03).

## 4. Parser-rebuild regression (§11.2)

- All previously accepted positive fixtures remain valid after the authorised
  grammar extension (95/95 baseline fixtures still pass).
- All accepted marked negatives remain invalid. No existing negative fixture's
  status changed: the grammar amendment (`scenaAggregateQualifier` gaining an
  optional `scenaStrategyQualifier`) did not make any previously-invalid
  construct valid — verified by the unchanged 95-fixture population passing
  identically and the three new marked negatives failing as declared.
- No fixture was removed, weakened, rewritten, or hidden from discovery.

## 5. Existing-convention conformance (§11)

- New concurrency fixtures placed in the existing `tests/fixtures/concurrency/`
  directory (no new directories).
- Marked negatives placed in the existing `tests/golden/errors/` location used
  by the L-3 expected-failure mechanism.
- Aggregate bodies carry goto rows only: tool rows inside aggregate bodies
  produce `runtime.stage.invocations_unexecuted` under the existing runtime, so
  the corpus avoids fabricating an unsupported capability (D10 AB-11).

## Result

**Corpus complete for the authorised language surface; sanity 104/104 on both
invocations, repeat-stable; negative separation intact.** Gates AG-G7 and
FC-G2/G3 evidence current.
