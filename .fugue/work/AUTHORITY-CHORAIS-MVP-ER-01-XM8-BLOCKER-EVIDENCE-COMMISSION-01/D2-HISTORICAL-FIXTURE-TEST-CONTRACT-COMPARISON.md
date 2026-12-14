# D2: Historical Fixture and Test Contract Comparison

Commission: AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01
Work Unit A (VA-01, VA-02, VA-03, VA-04 focus). Executor: Zed. Date: 2026-12-14.
Classification: EVIDENCE ONLY — no implementation performed.

## §1 Verified facts (source + execution, 2026-12-14)

### §1.1 Fixture revision chain

Established via `git log --all --oneline -- <path>` per file.
(`git log --follow` misses 187dcde0 for these paths; `--all` was used and is
sufficient. All SHAs below verified by recomputation.)

| File | fd157c67 (tag v0.14.0b1) | 187dcde0 ("Tests brought forward…") | 12ae3728 (fixture-limitations commission) | On-disk at HEAD (6708b89c) |
|---|---|---|---|---|
| `tests/golden/errors/ir_error.chord` | authored | **re-authored** (marker + assembly-only) | re-authored (duplicate-stage) | `89c15117…` |
| `tests/golden/errors/validation_error.chord` | authored | unchanged | re-authored (Missing@1.0) | `583ab009…` |
| `tests/golden/errors/ir_error.json` | authored | unchanged | unchanged | `62ba34b3…` |
| `tests/golden/errors/validation_error.json` | authored | unchanged | unchanged | `7b38ca10…` |

### §1.2 Verbatim fixture contents per era

**`ir_error.chord` @ fd157c67 (original):**

```
assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}
```

**`ir_error.chord` @ 187dcde0 (manifest-pinned era):**

```
// @expect_ir_error
assembly Main@1.0 {}
```

(no trailing newline)

**`ir_error.chord` @ 12ae3728 = current at HEAD:**

```
// @expect_ir_error
assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > Invalid@1.0.0 {
  stage transition {
    tool noop()
  }
  stage transition {
    tool noop()
  }
  run { chorus: Suite@1.0 }
}
```

**`validation_error.chord` @ fd157c67 = @ 187dcde0 (original, unchanged at 187dcde0):**

```
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > Invalid@1.0.0 {
  stage transition {
    tool noop()
  }
  run { chorus: Suite@1.0 }
}
```

**`validation_error.chord` @ 12ae3728 = current at HEAD:** identical to the
original except (a) the added first line `// @expect_validation_error` and
(b) the chorus assembly reference changed from `main Main@1.0` to
`main Missing@1.0`.

### §1.3 Verbatim companion contents (unchanged since fd157c67)

**`ir_error.json`:**

```json
{
  "code": "chord.ir_error",
  "filename": "tests/golden/errors/ir_error.chord",
  "format": "[chord.ir_error] Cannot generate default scena: no choruses declared in source in \"tests/golden/errors/ir_error.chord\"",
  "message": "Cannot generate default scena: no choruses declared in source",
  "type": "ChordIRError"
}
```

**`validation_error.json`:**

```json
{
  "code": "chord.scena_validation_error",
  "filename": "tests/golden/errors/validation_error.chord",
  "format": "[chord.scena_validation_error] [SCENA_STAGE_RESERVED_NAME] Stage name 'transition' is reserved in \"tests/golden/errors/validation_error.chord\"",
  "message": "[SCENA_STAGE_RESERVED_NAME] Stage name 'transition' is reserved",
  "type": "ChordScenaValidationError"
}
```

### §1.4 Era-by-era behavioural truth table

All rows verified at HEAD (6708b89c) by direct `run_chord_source` execution
during this commission (D1 §1.2 for current-fixture rows; the 187dcde0-era
rows were re-verified by direct execution of the verbatim historical contents
on 2026-12-14).

| Fixture content | `run_chord_source` result at HEAD | Companion truthfulness |
|---|---|---|
| `ir_error.chord` @ fd157c67 | **NO ERROR** — pipeline completes | NOT truthful |
| `ir_error.chord` @ 187dcde0 (assembly-only) | `ChordIRError` — "Cannot generate default scena: no choruses declared in source" | **TRUTHFUL** — matches companion message, type and code exactly |
| `ir_error.chord` @ 12ae3728 (current) | `ChordIRError` — "Duplicate scena stage name: transition" | NOT truthful (message and pipeline stage differ; type matches) |
| `validation_error.chord` @ fd157c67 = @ 187dcde0 | `ChordScenaValidationError` — "[SCENA_STAGE_RESERVED_NAME] Stage name 'transition' is reserved" | **TRUTHFUL** — matches companion exactly |
| `validation_error.chord` @ 12ae3728 (current) | `ChordIRError` — "Chorus 'Suite@1.0' references assembly 'Missing@1.0' (alias 'main') which is not present in the file's assembly declarations." | NOT truthful (type, code and message all differ) |

An earlier session note described `ir_error.json` as "doubly stale". **This is
sharpened by the verified era table:** the companion was truthful for the
187dcde0-era fixture (verified by direct execution at HEAD), and became stale
only at 12ae3728 when the fixture was re-authored to the duplicate-stage form.
It was never truthful for the fd157c67-era content (which has a chorus declared
and produces no error at HEAD).

### §1.5 Consumer contracts (verbatim)

**Dark-pipeline expectation** — `tests/mvp/test_xm7_full_system_validation.py:259-270`:

```python
def test_dark_parse_ir_validation_errors(self) -> None:
    dark_cases = (
        ("parse_error.chord", ChordParseError),
        ("ir_error.chord", ChordIRError),
        ("validation_error.chord", ChordScenaValidationError),
    )
    for filename, error_type in dark_cases:
        with self.subTest(filename=filename):
            path = ERROR_ROOT / filename
            with self.assertRaises(error_type):
                run_chord_source(_load_text(path), filename=str(path))
```

**Golden companion contract** — `tests/test_golden_errors.py:56-79` (both
`test_ir_error_matches_golden` and `test_validation_error_matches_golden`)
compare exactly five fields against the companion JSON:

```python
actual = {
    "type": type(ctx.exception).__name__,
    "code": ctx.exception.code,
    "message": ctx.exception.message,
    "format": str(ctx.exception),
    "filename": ctx.exception.filename,
}
self.assertEqual(actual, expected)
```

This matches the companion schema exactly; any companion re-baseline therefore
has a precisely defined five-field shape and requires **no change to the golden
test itself**.

**Sanity marker contract** — recap of D1 §1.3: `@expect_validation_error` =
parse OK + `build_file_ir` OK + `IRValidator().validate_file` raises; sanity
does not exercise EffectiveIR lowering, default-scena generation, or scena
validation (accepted L-2 boundary).

### §1.6 XM8 pin state for the error-fixture surfaces

`tests/fixtures/mvp/lockdown_manifest.json` (`files` map; verified lines
331–337; membership 397; manifest digest `c29c6aeb…`):

| Entry | Pinned value | On-disk at HEAD | State |
|---|---|---|---|
| `tests/golden/errors/ir_error.chord` (L331) | `15f1e03b…` | `89c15117…` | **STALE** — suspended six-entry B1 |
| `tests/golden/errors/ir_error.json` (L332) | `62ba34b3…` | `62ba34b3…` | green digest (stale semantically) |
| `tests/golden/errors/validation_error.chord` (L336) | `ac96e0bf…` | `583ab009…` | **STALE** — suspended six-entry B2 |
| `tests/golden/errors/validation_error.json` (L337) | `7b38ca10…` | `7b38ca10…` | green digest (stale semantically) |

**Verified correspondence:** the pinned `.chord` digests are exactly the
187dcde0-era contents (recomputed from `git show 187dcde0:<path>`:
`15f1e03b…` and `ac96e0bf…` respectively). The manifest, the companions and
the era table are therefore internally consistent: all three describe the same
pre-12ae3728 world. The suspended six-entry B population and the companion
staleness have **one common cause — the 12ae3728 fixture re-authoring** — and
neither blocker is a pipeline defect.

### §1.7 Fixture-limitations commission premise assessment (its D4)

The fixture-limitations commission re-authored both fixtures at 12ae3728 on the
premise that the existing fixtures no longer exercised their documented
failure. Verified against HEAD behaviour:

- **`ir_error.chord` — premise TRUE.** Its fd157c67 content produces no error
  at all at HEAD, and its 187dcde0 content exercised an auxiliary pipeline
  stage (default-scena generation over an assembly-only file) rather than a
  first-class IR failure. Re-authoring to a duplicate-stage fixture was
  justified.
- **`validation_error.chord` — premise FALSE.** Its pre-commission content
  still produced the expected `ChordScenaValidationError` at HEAD. Re-authoring
  was not required for the fixture to fail at the intended layer; the
  re-authored content fails at a **different layer** (EffectiveIR chorus-assembly
  resolution, stage 3) than both the original fixture and its companion
  (scena validation, stage 5).

## §2 Interpretation

1. **Single root cause.** Both red consumers (golden companion tests, dark
   matrix case 3) and both stale manifest pins trace to the accepted 12ae3728
   re-authoring, which changed fixture content and layer without companion or
   manifest reconciliation. The pipeline itself behaves correctly at every
   layer (D1 §1.1 wrapping-point table).
2. **The dark-test red is an expectation staleness, not a regression.** The
   dark matrix's third case asserts `ChordScenaValidationError` for a fixture
   that now fails one layer earlier by design of the accepted re-authoring.
3. **Coverage loss risk.** The dark matrix's third case is currently the only
   `ChordScenaValidationError` coverage in the dark-pipeline suite. Any
   corrective option that merely re-points the case at the re-authored fixture
   (which is IR-layer) discards scena-validation coverage entirely.
4. **Historical-intent boundary.** Behaviour of fixtures at fd157c67-era
   pipeline revisions was not and cannot be re-executed (pre-beta venv
   incompatibility, recorded limitation in D1 §1.6 context); historical intent
   is established from the fd157c67-era contents plus HEAD-era execution of
   those verbatim contents, which is the strongest available evidence and is
   sufficient for VA-01.

## §3 Proposed action

None — this commission is evidence-only. Corrective options are assessed and
itemised in D3 (required recommendation: TEST RE-BASELINE, Option C additive
split).
