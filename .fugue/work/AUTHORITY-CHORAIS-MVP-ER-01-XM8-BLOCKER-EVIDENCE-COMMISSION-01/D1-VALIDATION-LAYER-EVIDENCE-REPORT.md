# D1: Validation-Layer Evidence Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01
Work Unit A (VA-01..VA-09). Executor: Zed. Date: 2026-12-14.
Classification: EVIDENCE ONLY — no implementation performed.

## §1 Verified facts (source + execution, 2026-12-14)

### §1.1 Ingestion error taxonomy and wrapping points

`run_chord_source` (`chord/bootstrap/run_chord.py:614`) delegates to `chord_to_scena`
(`chord/bootstrap/chord_to_scena.py:354`), whose docstring-declared pipeline is:

| Stage | Operation | Authoritative error type | Wrapping point (verified) |
|---|---|---|---|
| 1 | Parse | `ChordParseError` | `chord_to_scena.py:318-325` |
| 2 | `IRBuilder().build_file_ir(ast)` | `ChordIRError` | `chord_to_scena.py:331-336` |
| 2b | `_generate_default_scena(file_ir)` (only when no scena declared) | `ChordIRError` | `chord_to_scena.py:338-345` |
| 3 | EffectiveIR build | `ChordIRError` | `chord_to_scena.py:199` (wrapping `effective_builder.py:2540` `_resolve_chorus_assembly_ref` via `_validate_chorus_semantics` at `:2588`) |
| 4 | ScenaAST build | `ChordIRError` | `chord_to_scena.py` (not exercised by either blocker fixture) |
| 5 | `validate_scena` | `ChordScenaValidationError` | `chorais/scena/validation/passes/stage_validation.py:151` (`SCENA_STAGE_RESERVED_NAME`) |
| 6–7 | Expand / canonicalise | Expansion / canonicalisation errors | Not exercised |

### §1.2 Fixture behaviour matrix at HEAD (6708b89c)

Every cell verified by direct execution of `run_chord_source` AND by pytest, and
re-verified across two working directories (repo root and `/tmp` cwd). All runs
produce identical results.

| Fixture content | `run_chord_source` result at HEAD | Failure layer |
|---|---|---|
| `ir_error.chord` CURRENT (12ae3728; duplicate `stage transition`, `@expect_ir_error`) | `ChordIRError` — "Duplicate scena stage name: transition" | Stage 2 (FileIR), raised `IRBuilder._build_scena_stages` (`chord/ir/builder.py:1062`) |
| `validation_error.chord` CURRENT (12ae3728; chorus refs `Missing@1.0`, `@expect_validation_error`) | `ChordIRError` — "Chorus 'Suite@1.0' references assembly 'Missing@1.0' (alias 'main') which is not present in the file's assembly declarations." | Stage 3 (EffectiveIR), raised `effective_builder.py:2540`, wrapped `chord_to_scena.py:199` |
| `ir_error.chord` ORIGINAL (fd157c67; assembly + chorus only, no scena, no marker) | **NO ERROR** — pipeline completes | n/a |
| `validation_error.chord` ORIGINAL (fd157c67; `stage transition` reserved-name, no marker) | `ChordScenaValidationError` — "[SCENA_STAGE_RESERVED_NAME] Stage name 'transition' is reserved" | Stage 5 (scena validation) |

### §1.3 Sanity marker contract

`chord/tools/chord_sanity.py`: `@expect_validation_error` = parse OK + `IRBuilder().build_file_ir` OK +
`IRValidator().validate_file` **raises** `IRValidationError`. Sanity does NOT execute the
EffectiveIR-lowering stage, the default-scena generation, or scena validation. This is the
accepted L-2 validation boundary (fixture-limitations commission D3).

### §1.4 Consumer matrix (current state)

| Consumer | `ir_error.chord` | `validation_error.chord` |
|---|---|---|
| `chord-sanity-all` (105/105 green) | Marker `@expect_ir_error` truthful — passes | Marker `@expect_validation_error` truthful — passes |
| `tests/test_golden_errors.py::test_ir_error_matches_golden` | **RED** — companion `ir_error.json` documents "Cannot generate default scena: no choruses declared in source" (the ORIGINAL-fixture-era message) | — |
| `tests/test_golden_errors.py::test_validation_error_matches_golden` | — | **RED** — expects `ChordScenaValidationError`, actual `ChordIRError` |
| `tests/mvp/test_xm7_full_system_validation.py::test_dark_parse_ir_validation_errors` dark_case 2 (`ir_error.chord`, `ChordIRError`) | **PASS** — type-only assertion, `ChordIRError` produced | — |
| Same test, dark_case 3 (`validation_error.chord`, `ChordScenaValidationError`) | — | **RED** — `ChordIRError` produced |

### §1.5 Correction of the inherited divergence hypothesis (important)

The prior session recorded a suspected pytest-vs-bare-Python message divergence for
`ir_error.chord` (pytest: "Cannot generate default scena…", bare: "Duplicate scena
stage name…"). **This hypothesis is refuted.** Verified:

- pytest (`test_ir_error_matches_golden` failure output): "Duplicate scena stage name: transition"
- bare Python, repo cwd: "Duplicate scena stage name: transition"
- bare Python, `/tmp` cwd (editable-finder path resolution exercised): "Duplicate scena stage name: transition"

The editable-install finder
(`__editable___chorus_runtime_0_1_0_finder.py`) maps `chord` exclusively to the repo's
own `chord/` directory; no shadowing portion exists. The earlier observation is
attributed to investigation misattribution during the compacted session (most likely a
probe executed in a `/tmp/fp-bisect-*` worktree holding historical fixture content, or
conflation of the pinned-companion expectation with an observed message). The
"packaging hazard" investigation line is CLOSED with no finding. All bisect worktrees
and scratch probes have been removed.

## §2 Interpretation

- No runtime regression, no exception-propagation defect, and no environment
  divergence exist. Each failure layer raises and wraps correctly per the
  authoritative contracts.
- Both golden-test reds are **contract-staleness**: the pinned companions and the
  dark-test expectation describe fixture/pipeline states that predate the authorised
  fixture re-authoring (12ae3728) and subsequent pipeline evolution.
- The scena-validation failure layer remains fully operational at HEAD — the
  ORIGINAL `validation_error.chord` content still produces `ChordScenaValidationError`
  deterministically. It is simply no longer exercised by any corpus fixture.

## §3 Proposed action

None under this commission (evidence-only). Corrective disposition in D3.

## §4 VA criteria mapping

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| VA-01 | Historical fixture intent established | SATISFIED | §1.2 original-content matrix; D2 §2 git chain |
| VA-02 | Actual failure layer demonstrated | SATISFIED | §1.2 current-content matrix with raise/wrap points |
| VA-03 | Expected failure layer established from authoritative contracts | SATISFIED | §1.1 taxonomy; §1.3 marker contract |
| VA-04 | Sanity and runtime entry-point differences explained | SATISFIED | §1.3 — sanity stops at IRValidator; ingestion chain continues to EffectiveIR/scena validation |
| VA-05 | No incorrect exception accepted merely to make tests pass | SATISFIED | §2 — no remapping proposed; layers remain distinct |
| VA-06 | Proposed correction limited to identified fixtures/tests | SATISFIED | D3 — companions, dark test repoint, additive fixture only |
| VA-07 | Parser, IR and runtime semantics preserved | SATISFIED | No production surface implicated; §1.2 errors raised by pinned, previously-validated code |
| VA-08 | Positive and negative controls specified | SATISFIED | D3 §5 |
| VA-09 | Regression and XM8 implications identified | SATISFIED | D3 §6; D6 |
