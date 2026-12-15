# D4 — L-3 Negative-Conformance Implementation

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01 · Work Unit C
**Outcome:** L-3 RESOLVED, CLOSURE RECOMMENDED — expected failures are genuinely enforced

## §6.4 Fixture-integrity finding (the key implementation judgement)

Before changing the sanity mechanism, the two golden error fixtures were
inspected, and git archaeology was performed:

| Fixture | Found state | Intended state (XM7 validation report, `docs/spec/chord/chord-full-system-mvp-validation-report-xm7.md`) |
|---|---|---|
| `tests/golden/errors/ir_error.chord` | `// @expect_ir_error` + bare `assembly Main@1.0 {}` (no trailing newline). Parses, lowers AND validates cleanly — marker inert. Originally (v0.14.0b1, `fd157c67`) an assembly + chorus composition; commit `187dcde0` ("Tests brought forward as langauage and runtime has evolved") stripped the chorus. The degradation is post-hoc, not original intent. | An IR-layer failure fixture. |
| `tests/golden/errors/validation_error.chord` | Full scena/chorus/assembly composition, **no marker at all**; passes every layer. Unchanged since v0.14.0b1; the XM7-era error it recorded ("scena validation error") no longer reproduces under the accepted language. | A domain-validation failure fixture. |

**Judgement applied (flagged for Authority review):** rather than weakening
enforcement or deleting the markers (both prohibited by Commission §11.2), the
fixtures were re-authored to their declared intent using layer-negative
constructs verified by live probes against the accepted language:

- `ir_error.chord` → duplicate scena stage name (`stage transition` twice).
  Probe-verified: parse OK, `build_file_ir` raises `ValueError: Duplicate
  scena stage name: transition`. The `@expect_ir_error` marker becomes
  truthful.
- `validation_error.chord` → chorus references an undeclared assembly
  (`main Missing@1.0`). Probe-verified: parse OK, lower OK,
  `IRValidator.validate_file` raises `ChorusAssemblyReferenceError`. The
  `@expect_validation_error` marker was added to make the declaration
  truthful.

This is a minimal intent-restoring correction, loudly recorded here with
before/after digests (`EVIDENCE-FIXTURE-DIGESTS.txt`); it is NOT a substantive
re-baseline (ST-02) — no accepted language semantics, parser behaviour or
domain-validation contract was changed. The alternative (report-only and
stop) would leave the corpus permanently red once markers are enforced.
**The re-authored fixtures are XM8-pinned: their two manifest entries now
drift and require a narrow Authority re-pin (see D8/D11, ST-09).**

## Sanity mechanism extension (`chord/tools/chord_sanity.py`)

`check_file` now classifies the first-line marker against
`^// @expect_(parse|ir|validation)_error$`:

| Marker | PASS condition | FAIL conditions |
|---|---|---|
| `@expect_parse_error` (unchanged) | parse raises | parses → `UnexpectedSuccess` |
| `@expect_ir_error` | parse OK, `build_file_ir` raises | parse fails → `WrongLayer`; lower OK → `UnexpectedSuccess` |
| `@expect_validation_error` | parse OK, lower OK, `IRValidator.validate_file` raises `IRValidationError` | parse fails → `WrongLayer`; lower fails → `WrongLayer`; validate OK → `UnexpectedSuccess`; validate raises non-`IRValidationError` → `ValidationError` (never passes on an unrelated exception) |
| any other `// @expect_*` first line | — | immediate `UnsupportedExpectationMarker` (multiple/combined markers do not match the strict regex and receive the same explicit diagnostic) |

Existing parser-negative behaviour is byte-for-byte unchanged.

## Conformance evidence (L3-01..L3-12)

New family `tests/unit/test_chord_sanity_negative_conformance.py` — **23 passed**:

| Test | Result |
|---|---|
| L3-01 (real parser-negative fixture passes) | PASS |
| L3-02 (parse-negative unexpectedly parses → FAIL `UnexpectedSuccess`) | PASS |
| L3-03 (expected IR failure → PASS) | PASS |
| L3-04 (IR failure absent → FAIL `UnexpectedSuccess`) | PASS |
| L3-05 (expected validation failure → PASS) | PASS |
| L3-06 (validation failure absent → FAIL `UnexpectedSuccess`) | PASS |
| L3-07 (a/b/c: wrong-layer → FAIL `WrongLayer`) | PASS ×3 |
| L3-08 (unknown marker; multiple markers → `UnsupportedExpectationMarker`) | PASS ×2 |
| L3-09 (positive fixture passes) | PASS |
| L3-10 (mixed corpus aggregate 5/5) | PASS |
| L3-11 (repeated execution stable) | PASS |
| L3-12 (9 golden error fixtures, incl. re-authored, all pass) | PASS |

## Stop-condition check

ST-01 not fired: IR/validation negatives are enforced without any change to
parser or lowering semantics (`chord/ir/*` digests unchanged — see
`EVIDENCE-PROTECTED-DIGESTS.txt`). ST-02 not fired: no substantive
re-baselining (intent-restoring correction above, fully attributed).

**Outcome: L-3 RESOLVED — expected failures are genuinely enforced at the
correct layer, with a green canonical corpus (95/95).**
