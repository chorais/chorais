# WSLE-PC-D5 — Language Corpus, Dark-Fidelity, WS-7 and on_error Conformance Report (P-04 / PC-D5)

**Verification HEAD:** `ebbde6d9` · Corpus population verified live from disk + recorded sweep evidence.

## 1. Fixture corpus — verified live (AC-06)

| Population | Required | Verified on disk |
|---|---|---|
| Golden G01..G18 | 18 | **18** (`g01_basic_execution.chord` … `g18_on_error_transition.chord`) |
| Dark D01..D16 | 16 | **16** (`d01_duplicate_let.chord` … `d16_try_catch_finally.chord`) |
| Integration I01..I10 | 10 | **10** (`i01_stage_output_reference.chord` … `i10_multi_feature_journey.chord`) |
| Total | 44 | **44** |
| WS-LE manifest (`tests/fixtures/wsle/language_features/manifest.json`) | 44 entries | **44 entries** |
| Master chord-fixtures manifest (`tests/fixtures/chord-fixtures-manifest.json`) | 196 entries | **196 entries** |
| Manifest addenda | recorded | `WSLE-M5-CHORD-FIXTURE-MANIFEST-ADDENDUM-01.md`, `WSLE-M5-LANGUAGE-FEATURE-CHORD-FIXTURE-CORPUS-ADDENDUM-01.md` present |

## 2. Corpus conformance — covered by the unchanged sweep population

All 44 corpus tests are inside the `tests/unit` sweep population (11,869 + 44 = 11,913). Since the sweep, **no test, fixture or product input has changed** (PC-D4 conditions a–c) — therefore the recorded corpus results remain valid:

- **44/44 corpus scenarios GREEN** as recorded at LE-M5 acceptance.
- CF/CFM checks **PASS** as recorded in `WSLE-M5-FINAL-INTEGRATION-AND-CLOSURE-READINESS-REPORT-01.md` (documented documentation/CF/CFM evidence).
- FM-M9 production conformance satisfied through the same corpus + WS-7 conformance surfaces (pre-M1 §8 item 11 crosswalk, PC-D0).

## 3. Accepted language contracts — single pipeline, no second machinery

Verified as-standing through the unchanged single pipeline grammar → AST → FileIR → EffectiveIR → lowering → evaluator → Canonical Scena:

- **LE-M1** computed indexing (implemented `b9b27bf3`, accepted `450836fa`).
- **LE-M2** immutable `define` publication (`82bf7e3f`).
- **LE-M3** bounded `for each` + persona-scoped `with` (`98595d68`, accepted `5cfd7f6e`).
- **LE-M4** Model A′ authored ERROR-stage reachability + normative `on_error` disposition, incl. failed-but-complete terminal classification (`6ca145a5`, accepted at LE-M5 chain).
- **LE-M5** integration: 28/28 AC GREEN, corpus GREEN (accepted with attributed qualifications at `3b0873f3`).

Dark fidelity: dark-fixture rejections preserved (16/16 correct underlying rejections; marker-convention observation is PC-D6(i) and does not alter rejection correctness).

## 4. WS-7 / on_error semantics — preserved (AC-07)

- **WS-7 canonical errors**: error taxonomy, governance refusal precedence, accepted-output attribution, journal integrity and zero-call recorded replay all carried by unchanged sources (`chorais/runtime/accepted_output_journal.py` last touched LE-M2 by accepted instrument; replay surfaces untouched since pre-M1 anchor).
- **LE-M4 `on_error` compatibility**: existing valid `on_error` files remain executable without rewriting — guarded by the unchanged `tests/unit/test_wsle_m4_error_stage.py` population inside the sweep (incl. `test_eh02_on_error_transition_semantics_preserved`, `test_eh06_original_diagnostic_identity_preserved`).
- No new error taxonomy; no second evaluator/resolver/scheduler; no new syntax.

**PC-D5 disposition: GREEN.**
