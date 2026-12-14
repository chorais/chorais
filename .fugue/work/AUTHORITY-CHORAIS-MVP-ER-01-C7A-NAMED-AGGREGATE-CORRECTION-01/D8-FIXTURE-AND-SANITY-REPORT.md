# D8: Chord Fixture and Sanity Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01
Executor: Zed. Date: 2026-12-14.

## 1. Additive fixture

`tests/fixtures/concurrency/aggregate_strategy_named.chord` — added under the
existing accepted directory structure (§10). It is a **runtime-negative
documentation fixture**, NOT a parser negative, mirroring the established
`aggregate_strategy_unknown.chord` treatment:

- **Structurally valid** — `strategy named` parses by design (D1 §4: the
  aggregate strategy qualifier accepts an identifier; no grammar change was
  required or authorised). The fixture pins the parse/lower acceptance
  boundary.
- **Runtime-refused** — the scena declares
  `stage Join > aggregate strategy named { goto Report }`; at runtime the
  composition is refused with
  `runtime.join.aggregate_named_strategy_unsupported` before any participant
  execution (C7A-01..14, D3).
- Header documentation records the intent: no synthetic required set, no
  fallback to ALL, `> wait A, B, C` D3 §4 NAMED semantics unchanged, and the
  unit-test reference.

## 2. Sanity results (both invocations, re-verified at D8 writing)

| Invocation | Result | Errors | Exit |
|---|---|---|---|
| `chord-sanity-all` (supported wrapper) | **Files passed: 105** | 0 | 0 |
| `.venv/bin/python scripts/chord-sanity tests` (canonical) | **Files passed: 105** | 0 | 0 |

Both invocations remain equivalent (105/105 = 104 prior + 1 new fixture),
repeat-stable across runs, and report identical counts — consistent with the
L-1 equivalence evidence of the fixture-corpus corrective commission.

## 3. Negative separation integrity

| Class | Status |
|---|---|
| Parser negatives (8 marked) | Remain invalid-at-parse; enforced via the established expected-failure mechanism (L-3). Unchanged by this commission — no grammar/parser surface touched (D2 §5) |
| Runtime negatives (documentation fixtures) | Now include `aggregate_strategy_named.chord` alongside `aggregate_strategy_unknown.chord`: parse-positive, runtime-refused, distinct from parser negatives |
| Positive corpus | 87 + previously additive fixtures all structurally green; no positive fixture weakened, removed or rewritten (§11.2) |
| Unexpected success | None: no fixture changed status in either direction; the corpus grew additively by exactly one file |

## 4. Corpus inventory delta

| Metric | Opening (D1) | Now |
|---|---|---|
| Total `.chord` fixtures | 104 | **105** |
| Parser negatives | unchanged | unchanged |
| Runtime-negative documentation fixtures | +1 (aggregate_strategy_named) | — |
| Sanity result | 104/104 both invocations | **105/105 both invocations** |
