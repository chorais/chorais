# D6 — L-5 Legacy Fixture Clarification

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01 · Work Unit E
**Outcome:** L-5 RESOLVED THROUGH FIXTURE-INTENT CLARIFICATION AND NEGATIVE CONFORMANCE

## Fixture inspection

`tests/fixtures/concurrency/parallel_strategy.chord` declares Level-I
`> parallel` stages with `strategy fanout` and `strategy race` — identifiers
outside the accepted runtime strategy vocabulary (ALL, FIRST, ANY, NAMED,
`quorum_<n>`). It parses successfully (structural validity) and is consumed by
`tests/unit/test_ws1_semantic_fidelity_x1a.py::test_strategy_qualifier_carriage`,
which asserts **carriage** of the strategy string into stage configuration —
not runtime acceptance. The fixture is preserved byte-for-byte (digest in
`EVIDENCE-FIXTURE-DIGESTS.txt`; tracked file unmodified).

## Classification established

| Strategy identifier | Status |
|---|---|
| `ALL`, `FIRST`, `ANY`, `NAMED`, `quorum_<n>` | Runtime-supported (WS-4 R4) |
| `fanout`, `race` | Historically authored, parse-valid, **runtime-rejected** — explicit refusal, never silently mapped to ALL or ANY |
| `WOBBLE`, `winner` (arbitrary) | Runtime-rejected |

## Negative-conformance evidence added

1. `tests/unit/test_ws4_parallel_coordinator.py` — `test_parse_strategy_rejects_unknown`
   parametrize extended `["winner"]` → `["winner", "fanout", "race"]`; each
   raises `StrategyError` with code `CODE_UNKNOWN_STRATEGY` (parse/strategy layer).
2. `tests/unit/test_ws4_stage_executor_parallel.py` — two new executor-level
   tests mirroring `test_unknown_strategy_fails_loud`:
   - `test_legacy_fanout_strategy_fails_loud` → `status == "error"`,
     `errors[0]["code"] == "scena.materialisation.unknown_parallel_strategy"`,
     zero invoker requests (refusal before dispatch).
   - `test_legacy_race_strategy_fails_loud` → same assertions.
   Comment in each test records the historical-fixture provenance and the
   no-silent-fallback rule.

Result: 88 passed / 3 subtests across the coordinator, executor and X1A
families — accepted strategy fixtures remain green (L5-AC-05).

## Acceptance criteria

| ID | Result |
|---|---|
| L5-AC-01 | PASS — historical fixture preserved byte-for-byte. |
| L5-AC-02 | PASS — supported vs rejected strategies distinguished (table above, recorded in the updated fixture register D9). |
| L5-AC-03 | PASS — `fanout`/`race` fail explicitly at both strategy-parse and executor layers. |
| L5-AC-04 | PASS — refusal code `scena.materialisation.unknown_parallel_strategy`; no fallback strategy path exists or was added. |
| L5-AC-05 | PASS — accepted strategy fixtures green (full unit suite). |
| L5-AC-06 | PASS — no runtime vocabulary extension; `chorais/**` untouched. |

**Outcome: L-5 RESOLVED — fixture intent clarified, refusal proven, no
historical content removed.**
