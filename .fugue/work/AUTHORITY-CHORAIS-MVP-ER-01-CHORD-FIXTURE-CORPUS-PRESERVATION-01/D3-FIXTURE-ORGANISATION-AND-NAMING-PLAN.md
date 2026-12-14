# D3 — Fixture Organisation and Naming Plan

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

## Principles applied

1. **Reuse wins.** The Commission §3 `runtime/…` layout is *proposed*, not a reorganisation mandate.
   Existing established directories are used wherever they already host the relevant class.
2. Real Chord source only; no test-only dialect; no synthetic syntax (every new form verified against
   the canonical parser and the accepted LST/STG evidence before authoring).
3. F-B negatives live in the established negative location and never enter the positive-scan as
   false failures — they use the command's own expected-failure classification.
4. No existing fixture moved, renamed, weakened or re-baselined.

## Placement decisions

| Decision | Rationale |
|---|---|
| New positive fixtures → `tests/fixtures/concurrency/` | Established WS-4 language-fixture location (9 existing siblings); naming follows the sibling convention (`wait_*.chord`, `aggregate_*.chord`, `parallel_*.chord`). No new dir needed. |
| Plugin fixture → `tests/fixtures/runtime/plugins/` (new) | Justified new directory: no existing location under `tests/` hosts canonical plugin/System Probe reference fixtures; matches the Commission §3 proposed `runtime/plugins/` slot. Single-purpose, no reorganisation of existing trees. |
| New parser negatives → `tests/golden/errors/` | Established location of the only marked parse-negative (`parse_error.chord`) and the only directory carrying the `// @expect_parse_error` convention; consumed only by the sanity scan (no harness auto-discovers it — verified), so additions are safe. Naming: `<surface>_<defect>.chord`, mirroring the defect they lock. |

## New corpus files (10)

Positive (F-A):

```
tests/fixtures/concurrency/wait_timeout.chord
tests/fixtures/concurrency/aggregate_timeout.chord
tests/fixtures/concurrency/parallel_join_strategies.chord
tests/fixtures/runtime/plugins/system_probe_reference.chord
```

Negative (F-B, first line `// @expect_parse_error`):

```
tests/golden/errors/wait_invalid_timeout_duration.chord      (LST-27)
tests/golden/errors/wait_invalid_timeout_mode.chord          (LST-28, wait)
tests/golden/errors/aggregate_invalid_timeout_mode.chord     (LST-28, aggregate)
tests/golden/errors/wait_timeout_missing_duration.chord      (LST-29)
tests/golden/errors/parallel_lowercase_strategy_all.chord    (AI-1 / finding G3)
tests/golden/errors/parallel_parenthesised_quorum.chord      (finding G4: QUORUM(2) not adopted)
```

## Explicitly not done

- No movement or renaming of any existing fixture.
- No change to `chord-sanity`, `chord/tools/chord_sanity.py`, grammar, parser, AST, EffectiveIR,
  runtime, System Probe or the XM8 manifest.
- No golden re-baselining.
