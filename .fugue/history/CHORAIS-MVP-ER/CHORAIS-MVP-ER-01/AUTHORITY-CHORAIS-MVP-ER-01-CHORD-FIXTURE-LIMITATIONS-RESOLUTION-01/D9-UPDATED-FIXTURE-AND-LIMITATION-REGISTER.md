# D9 — Updated Fixture and Limitation Register

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01
**Base:** `FIXTURE-MANIFEST-01.md` (original fixture-corpus commission work dir — preserved
unchanged; this register is the additive update, not a rewrite).

## Corpus state (post-commission, verified 2026-12-14)

- Total `.chord` files: **95** (unchanged names, unchanged locations).
- Sanity (`scripts/chord-sanity-all tests --json`): **exit 0 · 95 scanned / 95 passed / 0 failed / 0 errors**
  (`sanity-post-fixture-fix.json`).
- Marked expected-failure files: **10** — 8 × `@expect_parse_error` (unchanged) +
  1 × `@expect_ir_error` + 1 × `@expect_validation_error` (both now genuinely enforced).

## Classification updates (the only corpus changes)

| Path | Old class | New class | Reason |
|---|---|---|---|
| `tests/golden/errors/ir_error.chord` | F-A (marker inert) | **F-B-IR** | Re-authored to declared intent: duplicate scena stage name → `IRBuilder` failure; `@expect_ir_error` now truthful and enforced. XM8 entry drifts → re-pin requested (D8 §4). |
| `tests/golden/errors/validation_error.chord` | F-A (no marker) | **F-B-VAL** | Re-authored to declared intent: chorus references undeclared assembly → `IRValidator` raises `ChorusAssemblyReferenceError`; `@expect_validation_error` added and enforced. XM8 entry drifts → re-pin requested (D8 §4). |

New marker taxonomy: **F-B-1** parse-negative (`@expect_parse_error`) ·
**F-B-2** IR-negative (`@expect_ir_error`) · **F-B-3** validation-negative
(`@expect_validation_error`). All other rows of `FIXTURE-MANIFEST-01.md`
remain accurate as written, including `tests/fixtures/concurrency/parallel_strategy.chord`
(F-A structural, with `fanout`/`race` runtime-rejected per D6 — structural
validity and runtime acceptance are distinct, per the original commission's
language-validity vs runtime-realisation distinction).

## Legacy strategy classification (L-5, recorded)

| Identifier | Structural (parse/lower) | Runtime |
|---|---|---|
| `ALL` / `FIRST` / `ANY` / `NAMED` / `quorum_<n>` | valid | supported (WS-4 R4) |
| `fanout` / `race` (in `parallel_strategy.chord`) | valid | **refused** — `StrategyError` / `scena.materialisation.unknown_parallel_strategy`, proven by new tests |

## Limitation register (final dispositions)

| Limitation | Disposition | Owner / destination | Technically resolved? |
|---|---|---|---|
| L-1 unsupported sanity invocation | **RESOLVED** | — (D2) | Yes |
| L-2 validation boundary | **ACCEPTED BOUNDARY** | — (D3; 2 gaps recorded: expansions-invalid semantic owner; stale golden `.json` outputs) | Boundary accepted; gaps tracked |
| L-3 negative-conformance enforcement | **RESOLVED** | — (D4) | Yes |
| L-4 Level-S strategy authorability | **DEFERRED WITH OWNER** | **RC-FCP-1** · FCQR Stream G (D5) | No — formally routed |
| L-5 legacy fanout/race fixtures | **RESOLVED** | — (D6) | Yes |

## Outstanding Authority items carried forward (see D11)

1. Narrow two-entry XM8 re-pin (ir_error.chord, validation_error.chord) — ST-09.
2. Disposition of the two stale XM8-matching golden `.json` outputs.
3. Expansions-invalid semantic-fixture test owner (L2 gap) — may be absorbed
   into a future workstream's test authoring; recorded, not silently dropped.
