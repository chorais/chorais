# D4 — New and Reused Chord Fixture Corpus

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

Every new fixture was verified against the canonical parser before and after authoring
(positives parse; negatives reject). Full-file inventory in D1; post-change scan counts in D7.

## New positive fixtures (F-A)

### `tests/fixtures/concurrency/wait_timeout.chord`
Level-S wait timeout authoring (RC-WS4-6 accepted forms): `> wait FanA timeout 500ms continue`,
`> wait FanB timeout 1s partial`, `> wait FanC timeout 1s freeze`, plus the multi-target form
`> wait FanA, FanD timeout 500ms continue` — over four Level-S parallel marker stages.
Evidence lineage: LST-03/04/05 + LST-04 multi-target variant.

### `tests/fixtures/concurrency/aggregate_timeout.chord`
Level-S aggregate timeout authoring ×3: `> aggregate timeout 500ms continue`,
`> aggregate timeout 1s partial`, `> aggregate timeout 1s freeze`, with parallel workers.
Evidence lineage: LST-06/07/08.

### `tests/fixtures/concurrency/parallel_join_strategies.chord`
Join-strategy authoring at Level-I: `strategy first` (with `timeout 1s continue`),
`strategy any`, `strategy named`, `strategy quorum_2` (with `timeout 15s continue`).
Evidence lineage: STG-02..04, P4-03..P4-06. ALL is represented corpus-wide as the documented
default (absent strategy); `strategy all` is parser-refused (negative fixture below).

### `tests/fixtures/runtime/plugins/system_probe_reference.chord`
Canonical System Probe references — all four WS-1 probe operations with their evidenced
invocation signatures and `provider_id: "probe@0.1.0"`:
`system_name(provider_id: …)`, `greet(value: "Calum", provider_id: …)`,
`read_fixture(provider_id: …)`, `delayed_echo(identifier: …, delay: 0.1, provider_id: …)`.
Signatures copied verbatim from WS-1 Phase-4 evidence
(`tests/unit/test_ws1_phase4_canonical_execution.py`, `test_ws4_probe_conformance.py` `decho()`).

## New negative fixtures (F-B, `// @expect_parse_error`)

| File | Locked refusal | Evidence |
|---|---|---|
| `wait_invalid_timeout_duration.chord` | `> wait Fan timeout abc continue` rejected | LST-27 |
| `wait_invalid_timeout_mode.chord` | `> wait Fan timeout 1s yolo` rejected | LST-28 |
| `aggregate_invalid_timeout_mode.chord` | `> aggregate timeout 1s yolo` rejected | LST-28 |
| `wait_timeout_missing_duration.chord` | `> wait Fan timeout continue` (mode without duration) rejected | LST-29 |
| `parallel_lowercase_strategy_all.chord` | `strategy all` rejected — `all` is a reserved token; ALL is authored as the absent-strategy default | STG evidence, AI-1, finding G3 |
| `parallel_parenthesised_quorum.chord` | `strategy quorum(2)` rejected — QUORUM(2) not adopted; `quorum_<n>` convention authoritative | Strategy determination, finding G4 |

These lock the accepted grammar surface **from below**: a future parser rebuild that loosens any of
these refusals turns `chord-sanity-all` red via `UnexpectedSuccess` (demonstrated, D2 §5).

## Reused corpus (no modification)

All 85 pre-change files are reused unmodified, including the established WS-4 set
(`parallel_timeout.chord` carries the Level-I timeout ×3 coverage; `barrier.chord` and
`parallel_strategy.chord` carry supported-with-limitation coverage — see D6) and the WS-1 surface
(`golden/invocations`, `golden/tool_anchor`, persona fixtures).
