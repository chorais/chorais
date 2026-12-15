# WS3-C D8 — Chord Fixtures and Sanity Report (Gate WS3-C3)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Date: 2026-12-14 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Fixture corpus

Six additive fixtures under the established runtime fixture hierarchy
`tests/fixtures/runtime/ws3c/` (directory convention mirrors `ws3a/` and `ws3b/`):

| Fixture | Purpose (commission §10/§11) | Authored behaviour |
|---|---|---|
| `fc01_input_reference_transform.chord` | Input → transformation → tool | `greet(value: "${inputs.query \| upper}")` |
| `fc02_chained_transformations.chord` | Chained transformations, authored order | `${inputs.query \| trim \| upper}` |
| `fc03_typed_transformation.chord` | Typed (type-changing) transformation | `${inputs.query \| length}` → int |
| `fc04_stage_output_transform.chord` | Stage output transformation | producer `delayed_echo` (authored `Echo`); `${stages.Echo.delayed_echo.output_text \| upper}` |
| `fc05_join_result_transform.chord` | Join-result transformation | Fan parallel any; `${joins.Fan.participants.delayed_echo#1.delayed_echo#1.output_text \| upper}` |
| `fc06_runtime_negative_join_type.chord` | Runtime negative (NOT a parser negative) | `${inputs.query \| join}` — parses and lowers; fails at runtime with `binding.interpolation.failed` before dependent execution |

All fixtures use currently accepted Chord syntax (no grammar change — FC-AC-08 asserts the
pinned parser digest `9d5ba6c2…`). Bare filters and numeric arguments only — quoted filter
arguments are not authorable in Chord source string literals (RC-WS3C-2, recorded in fixture
headers).

## 2. Fixture conformance suite

`tests/unit/test_ws3c_fixture_corpus_fc.py` — **11/11 PASS + 6 subtests**:

- FC-AC-01 parse / FC-AC-02 lower / FC-AC-03 references **and filter chains** survive lowering /
  FC-AC-05 exact file-set (six fixtures, no silent additions or omissions).
- FC-AC-04 sanity checker discovers every fixture (`files_failed == 0`,
  `files_passed == 6`).
- FC-AC-06 runtime negatives have executable tests (eight required negative tests asserted to
  exist in the WS3-C suite).
- FC-AC-07 System Probe evidence linked (SP-C1..C5 markers asserted in the WS3-C suite).
- FC-AC-08 pinned parser digest unchanged.
- Fixture-linked runtime tests: fc01 "CALUM"; fc02 "CALUM" (authored order); fc03 `5` (int,
  `output_type: "int"`); fc04 "ALPHA PAYLOAD" (`identity_source: authored_stage_mapping`);
  fc05 "ALPHA PAYLOAD" (eligible ANY winner); fc06 `binding.interpolation.failed`, zero
  dependent invocations.

## 3. Sanity execution (mandatory command + equivalence)

Commission §11 / §4.5:

- `scripts/chord-sanity-all` → **124/124 passed, 0 failed** (corpus grew 118 → 124; exactly the
  six new fixtures; no silent omission).
- Equivalence invocation: the commission cited `.venv/bin/python scripts/chord_sanity tests`;
  the repository's accepted executable path is `scripts/chord-sanity` (hyphenated;
  `scripts/chord_sanity` does not exist). Recorded canonical invocation used:
  **`.venv/bin/python scripts/chord-sanity tests`** → **124/124 passed** — equivalence confirmed.

## Gate determination

WS3-C3 (expanded Chord fixture corpus remains green): **SATISFIED** — 124/124, both
invocations, no fixture silently omitted.
