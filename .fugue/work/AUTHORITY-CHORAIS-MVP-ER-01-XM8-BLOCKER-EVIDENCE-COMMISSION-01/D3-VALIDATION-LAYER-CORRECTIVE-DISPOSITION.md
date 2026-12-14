# D3: Validation-Layer Corrective Disposition

Commission: AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01
Work Unit A (VA-05..VA-09 focus). Executor: Zed. Date: 2026-12-14.
Classification: PROPOSED CORRECTION — nothing implemented; every item requires separate Authority selection.

## §1 Required recommendation

**TEST RE-BASELINE (Option C — additive split).**

Per commission §2: the finding is **an outdated test/companion expectation
following an accepted fixture re-authoring — not an incorrectly classified
fixture, not a legitimate validation-entry-point difference requiring runtime
change, and not a regression in error propagation.**

## §2 Verified facts underpinning the disposition (recap)

- Pipeline layer taxonomy and authoritative error types: D1 §1.1.
- Current-fixture behaviour matrix: D1 §1.2; D2 §1.4.
- Era-by-era companion truthfulness: D2 §1.4 (companions truthful for the
  187dcde0-era fixtures; single root cause = accepted 12ae3728 re-authoring).
- Consumer contracts: D1 §1.4, D2 §1.5 (golden test compares five fields and
  consumes companions dynamically — it needs no edit; dark matrix asserts
  exception type per fixture).
- Sanity marker contract and L-2 boundary: D1 §1.3.
- Runtime correction is not applicable: both current fixtures produce exactly
  the error their layer authoritatively produces (`chord_to_scena.py` wrapping
  points verified in D1 §1.1). VA-05 is satisfied by demonstrating this rather
  than by accepting any incorrect exception.

## §3 Option assessment

| Option | Description | Assessment |
|---|---|---|
| A | Test-only re-baseline: re-baseline both companions; repoint dark case 3 at the re-authored `validation_error.chord` as `ChordIRError` | **REJECTED** — the dark matrix loses its only `ChordScenaValidationError` case (D2 §2.3); the original fixture's reserved-name failure would have no consumer anywhere in the suite |
| B | Fixture revert: restore `validation_error.chord` to its fd157c67 content so the companion and dark case 3 become truthful again | **REJECTED** — contradicts the accepted fixture-limitations commission outcome (its D4 re-authoring is accepted evidence) and would delete a truthful marker-bearing negative (L-3 enforcement); also leaves `ir_error.chord` still needing companion re-baseline |
| C | **Additive split (RECOMMENDED)** — re-baseline companions to actual; keep the re-authored fixtures as layer-specific negatives; re-introduce the original fixture content as a NEW unmarked file consumed by the dark matrix | Preserves all accepted outcomes, preserves scena-validation coverage, restores all red tests green, keeps each failure layer exercised by exactly one authoritative fixture |
| D | Runtime correction (remap/reorder validation layers so the re-authored fixture fails at scena validation) | **REJECTED** — no defect exists (VA-05/VA-07); any such change would alter the authoritative layer taxonomy and require authority far beyond this commission |

## §4 Proposed change set (itemised — each item separately selectable)

> All items are PROPOSED. Exact contents must be generated at execution time
> from the live exception objects (never hand-transcribed). No file has been
> modified during this commission.

**Item C1 — re-baseline `tests/golden/errors/ir_error.json`.**
Replace with the five-field projection of the actual current exception:
`ChordIRError` / `chord.ir_error` / "Duplicate scena stage name: transition"
/ live `format` / `tests/golden/errors/ir_error.chord`. Shape per D2 §1.5.

**Item C2 — re-baseline `tests/golden/errors/validation_error.json`.**
Replace with the five-field projection of the actual current exception:
`ChordIRError` / `chord.ir_error` / "Chorus 'Suite@1.0' references assembly
'Missing@1.0' (alias 'main') which is not present in the file's assembly
declarations." / live `format` / `tests/golden/errors/validation_error.chord`.

**Item C3 — add NEW unmarked fixture `tests/golden/errors/scena_validation_error.chord`.**
Verbatim content: the fd157c67-era `validation_error.chord` (D2 §1.2, original
block — reserved `stage transition`). Unmarked: it is sanity-positive (parse
OK, `build_file_ir` OK, `IRValidator` OK) because its failure occurs at scena
validation, which sanity does not exercise (accepted L-2 boundary). This file
becomes the authoritative `ChordScenaValidationError` fixture.

**Item C4 — repoint the dark matrix** (`tests/mvp/test_xm7_full_system_validation.py`,
not XM8-pinned — verified absent from `lockdown_manifest.json`):

```python
dark_cases = (
    ("parse_error.chord", ChordParseError),
    ("ir_error.chord", ChordIRError),
    ("scena_validation_error.chord", ChordScenaValidationError),   # repointed
    ("validation_error.chord", ChordIRError),                       # new case (optional but recommended)
)
```

The optional fourth case preserves IR-layer coverage of the re-authored
fixture within the dark matrix. It may be adopted or declined independently.

**Item C5 — no change required** to `tests/test_golden_errors.py`: it consumes
the companions dynamically (D2 §1.5). Recorded so the Authority does not expect
a test-file change.

## §5 VA-08 — positive and negative controls

| Control | Requirement at execution |
|---|---|
| Sanity positive class | `chord-sanity-all` fully green; discovery count 105 → **106** (C3 adds one unmarked = positive-class file); run twice, repeat-stable; both canonical invocations (`chord-sanity-all` and `.venv/bin/python scripts/chord_sanity tests`) report equivalent structural results |
| Sanity negative classes | Re-authored `ir_error.chord` (`@expect_ir_error`) and `validation_error.chord` (`@expect_validation_error`) markers remain truthful (currently green); all other error companions and negatives untouched and green |
| Golden tests | `test_ir_error_matches_golden` and `test_validation_error_matches_golden` green after C1/C2 |
| Dark matrix | All four dark cases pass (three if the optional case is declined) after C3/C4 |
| Full unit regression | Entire suite green (baseline: 10,262 passed / 12 skipped at 6708b89c) |
| Layer distinctness | Each fixture fails at exactly one authoritative layer: parse (`parse_error.chord`), FileIR (`ir_error.chord`), EffectiveIR (`validation_error.chord`), scena validation (`scena_validation_error.chord`) — VA-03/VA-04 preserved |

## §6 VA-09 — regression and XM8/preservation implications

- **C1/C2** → two companion digests change → two XM8 entry re-pins (currently
  manifest-green entries L332/L337 become changed).
- **C3** → one new file → lockdown membership **397 → 398**. The suspended
  six-entry act forbids membership changes; a membership addition requires an
  explicit, separate authority determination.
- **C4** → no manifest impact (dark test not pinned); however `tests/mvp` sits
  outside the recorded unit-regression scope (D6 §3), so execution of the dark
  pipeline tests is a mandatory precondition, not an optional check.
- **Sanity discovery-count ledger** must record the 105 → 106 transition.
- **Consolidated preservation posture** (if Option C adopted in full): the
  suspended six-entry act converts to **nine entry-value re-pins plus one
  membership addition** — 6 (A1–A4, B1, B2) + 2 (companions C1/C2) + 1 (pin
  file, Work Unit B) = 9 value changes, +1 membership (C3). Attribution chains
  remain distinguishable: A (aggregate-strategy + C-7a), B (D-REQ-1 golden
  fixtures), C (companion re-baseline), D (fingerprint re-pin). Alternatively
  C1–C4 may be deferred to a follow-up act, converting the six-entry act to a
  **seven-entry** act (adding only the Work Unit B pin file). The Authority
  selects the posture; both are internally consistent.

## §7 VA-01..VA-09 disposition summary

| ID | Requirement | Disposition |
|---|---|---|
| VA-01 | Historical fixture intent established | D2 §1.2/§1.4/§1.7 (verbatim contents + era-truth table) |
| VA-02 | Actual failure layer demonstrated | D1 §1.2 (direct execution, both entry modes) |
| VA-03 | Expected failure layer established from authoritative contracts | D1 §1.1 wrapping-point table; D3 §5 layer-distinctness control |
| VA-04 | Sanity vs runtime entry-point differences explained | D1 §1.3 + §1.4; L-2 boundary preserved |
| VA-05 | No incorrect exception accepted | §2: pipeline classification verified correct; Option D rejected |
| VA-06 | Correction limited to identified fixtures/tests | §4 items C1–C4 only; C5 explicitly no-change |
| VA-07 | Parser, IR and runtime semantics preserved | No production surface touched by any item |
| VA-08 | Positive and negative controls specified | §5 control table |
| VA-09 | Regression and XM8 implications identified | §6 |
