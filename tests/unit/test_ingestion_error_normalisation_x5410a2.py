"""Tests for X.5.4.10.A.2 — Canonical Ingestion Error Normalisation.

Coverage:
- AC1: Canonical error family implemented
- AC2: All pipeline stages wrap errors into canonical types
- AC3: Deterministic formatting
- AC4: Backward compatibility (existing tests must still pass)
- AC5: Tests pass
"""

from __future__ import annotations

import unittest

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import (
    ChordCanonicalisationError,
    ChordExpansionError,
    ChordIngestionError,
    ChordIRError,
    ChordParseError,
    ChordScenaValidationError,
)


# ── Shared helpers ────────────────────────────────────────────────────────────

_PREAMBLE = """\
profile chorais@1.0 {
    posture: "chorais@1.0.0"
    compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}
"""

# No scena and no chorus: the only missing-scena shape that still raises
# ChordIRError under the default-scena back-compat contract.
_NO_SCENA_NO_CHORUS = """\
profile chorais@1.0 {
    posture: "chorais@1.0.0"
    compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}
"""


def _minimal_scena(name: str = "Test") -> str:
    return _PREAMBLE + f"""\
scena > {name}@1.0.0 {{
  run {{
    chorus: Suite@1.0
  }}
}}
"""


# ── AC1: Error family structure ───────────────────────────────────────────────

class TestChordErrorFamilyStructure(unittest.TestCase):

    def test_all_specific_errors_inherit_chord_ingestion_error(self) -> None:
        """All specific error classes inherit from ChordIngestionError."""
        for cls in (
            ChordParseError,
            ChordIRError,
            ChordScenaValidationError,
            ChordExpansionError,
            ChordCanonicalisationError,
        ):
            self.assertTrue(
                issubclass(cls, ChordIngestionError),
                f"{cls.__name__} does not inherit from ChordIngestionError",
            )

    def test_chord_ingestion_error_inherits_exception(self) -> None:
        """ChordIngestionError inherits from Exception."""
        self.assertTrue(issubclass(ChordIngestionError, Exception))

    def test_error_codes_are_distinct(self) -> None:
        """Each error subclass has a unique code."""
        codes = [
            ChordParseError.code,
            ChordIRError.code,
            ChordScenaValidationError.code,
            ChordExpansionError.code,
            ChordCanonicalisationError.code,
        ]
        self.assertEqual(len(codes), len(set(codes)))

    def test_parse_error_code(self) -> None:
        self.assertEqual(ChordParseError.code, "chord.parse_error")

    def test_ir_error_code(self) -> None:
        self.assertEqual(ChordIRError.code, "chord.ir_error")

    def test_scena_validation_error_code(self) -> None:
        self.assertEqual(ChordScenaValidationError.code, "chord.scena_validation_error")

    def test_expansion_error_code(self) -> None:
        self.assertEqual(ChordExpansionError.code, "chord.expansion_error")

    def test_canonicalisation_error_code(self) -> None:
        self.assertEqual(ChordCanonicalisationError.code, "chord.canonicalisation_error")

    def test_error_stores_message(self) -> None:
        err = ChordIRError("something failed")
        self.assertEqual(err.message, "something failed")

    def test_error_stores_filename(self) -> None:
        err = ChordIRError("msg", filename="my_file.chord")
        self.assertEqual(err.filename, "my_file.chord")

    def test_error_stores_line_and_column(self) -> None:
        err = ChordParseError("msg", line=12, column=4)
        self.assertEqual(err.line, 12)
        self.assertEqual(err.column, 4)

    def test_error_stores_underlying(self) -> None:
        original = ValueError("original")
        err = ChordIRError("wrapper", underlying=original)
        self.assertIs(err.underlying, original)

    def test_error_underlying_defaults_to_none(self) -> None:
        err = ChordIRError("no cause")
        self.assertIsNone(err.underlying)

    def test_scena_validation_error_stores_validation_errors(self) -> None:
        sentinel = object()
        err = ChordScenaValidationError("msg", validation_errors=[sentinel])
        self.assertIn(sentinel, err.validation_errors)

    def test_scena_validation_error_validation_errors_defaults_empty(self) -> None:
        err = ChordScenaValidationError("msg")
        self.assertEqual(err.validation_errors, [])


# ── AC3: Deterministic formatting ─────────────────────────────────────────────

class TestChordErrorFormatting(unittest.TestCase):

    def test_format_message_only(self) -> None:
        """format() with no location or filename."""
        err = ChordIRError("Cannot generate default scena: no choruses declared in source")
        self.assertEqual(
            err.format(),
            '[chord.ir_error] Cannot generate default scena: no choruses declared in source',
        )

    def test_format_with_filename(self) -> None:
        """format() with filename."""
        err = ChordIRError("msg", filename="hello.chord")
        self.assertEqual(err.format(), '[chord.ir_error] msg in "hello.chord"')

    def test_format_with_line_only(self) -> None:
        """format() with line but no column."""
        err = ChordParseError("bad token", line=5)
        self.assertEqual(err.format(), '[chord.parse_error] bad token at line 5')

    def test_format_with_line_and_column(self) -> None:
        """format() with line and column."""
        err = ChordParseError("unexpected }", line=12, column=4)
        self.assertEqual(
            err.format(),
            '[chord.parse_error] unexpected } at line 12:4',
        )

    def test_format_full(self) -> None:
        """format() with message, line, column, and filename."""
        err = ChordParseError("bad token", line=3, column=7, filename="input.chord")
        self.assertEqual(
            err.format(),
            '[chord.parse_error] bad token at line 3:7 in "input.chord"',
        )

    def test_str_equals_format(self) -> None:
        """str(error) must equal error.format() — stable public contract."""
        err = ChordIRError("test message", filename="f.chord")
        self.assertEqual(str(err), err.format())

    def test_format_is_deterministic(self) -> None:
        """Same inputs always produce the same formatted string."""
        err_a = ChordParseError("bad", line=1, column=0, filename="x.chord")
        err_b = ChordParseError("bad", line=1, column=0, filename="x.chord")
        self.assertEqual(err_a.format(), err_b.format())

    def test_format_contains_no_memory_addresses(self) -> None:
        """Formatted output must not contain hex memory addresses."""
        err = ChordIRError("test", underlying=ValueError("orig"))
        formatted = err.format()
        import re
        self.assertIsNone(
            re.search(r"0x[0-9a-fA-F]{4,}", formatted),
            f"Memory address found in: {formatted!r}",
        )

    def test_format_contains_no_python_class_names(self) -> None:
        """Formatted output must not expose Python exception class names."""
        err = ChordIRError("msg", underlying=AttributeError("attr"))
        formatted = err.format()
        self.assertNotIn("AttributeError", formatted)
        self.assertNotIn("ValueError", formatted)


# ── AC2: Pipeline wrapping ────────────────────────────────────────────────────

class TestChordToScenaPipelineWrapping(unittest.TestCase):
    """Verify that each pipeline stage wraps errors into the correct canonical type."""

    # Parse error
    def test_parse_exception_wrapped_as_chord_parse_error(self) -> None:
        """Syntax mismatch is wrapped into ChordParseError with structured fields."""
        source = _PREAMBLE + """\
scena > Broken@1.0.0 {
  stage scena {}
  run { chorus: Suite@1.0 }
}
"""
        with self.assertRaises(ChordParseError) as ctx:
            chord_to_scena(source)

        err = ctx.exception
        self.assertIsInstance(err, ChordIngestionError)
        self.assertEqual(err.code, "chord.parse_error")
        self.assertEqual(err.error_kind, "mismatched_input")
        self.assertIsNotNone(err.line)
        self.assertIsNotNone(err.column)
        self.assertTrue(bool(err.offending_token))
        self.assertTrue(bool(err.expected_tokens))
        self.assertTrue(bool(err.snippet))

    def test_parse_error_is_deterministic(self) -> None:
        """Same malformed input yields stable parse diagnostics."""
        source = _PREAMBLE + """\
scena > Broken@1.0.0 {
  stage scena {}
  run { chorus: Suite@1.0 }
}
"""
        with self.assertRaises(ChordParseError) as first:
            chord_to_scena(source)
        with self.assertRaises(ChordParseError) as second:
            chord_to_scena(source)

        self.assertEqual(first.exception.message, second.exception.message)
        self.assertEqual(first.exception.line, second.exception.line)
        self.assertEqual(first.exception.column, second.exception.column)
        self.assertEqual(first.exception.offending_token, second.exception.offending_token)
        self.assertEqual(first.exception.expected_tokens, second.exception.expected_tokens)
        self.assertEqual(first.exception.snippet, second.exception.snippet)

    def test_parse_error_attaches_filename(self) -> None:
        """filename is attached to ChordParseError when provided."""
        source = _PREAMBLE + """\
scena > Broken@1.0.0 {
  stage scena {}
  run { chorus: Suite@1.0 }
}
"""
        with self.assertRaises(ChordParseError) as ctx:
            chord_to_scena(source, filename="bad.chord")

        self.assertEqual(ctx.exception.filename, "bad.chord")

    # IR error — no scena AND no chorus (default-scena back-compat contract:
    # a chorus with no scena lowers via the default scena instead)
    def test_no_scena_and_no_chorus_raises_chord_ir_error(self) -> None:
        """Source with no scena and no chorus raises ChordIRError."""
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(_NO_SCENA_NO_CHORUS)

        err = ctx.exception
        self.assertEqual(err.code, "chord.ir_error")
        self.assertIn("no choruses declared", err.message)

    def test_ir_error_attaches_filename(self) -> None:
        """ChordIRError has the filename attached."""
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(_NO_SCENA_NO_CHORUS, filename="src.chord")

        self.assertEqual(ctx.exception.filename, "src.chord")

    def test_ir_error_is_chord_ingestion_error(self) -> None:
        """ChordIRError is catchable as ChordIngestionError."""
        with self.assertRaises(ChordIngestionError):
            chord_to_scena(_NO_SCENA_NO_CHORUS)

    def test_no_scena_with_chorus_lowers_via_default_scena(self) -> None:
        """Chorus without scena does not raise; it lowers via the default scena."""
        from chorais.scena.canonical import CanonicalScena

        result = chord_to_scena(_PREAMBLE)

        self.assertIsInstance(result, CanonicalScena)
        self.assertEqual(result.name, "DefaultScena")

    # Validation error
    def test_reserved_stage_name_raises_chord_scena_validation_error(self) -> None:
        """Reserved stage name raises ChordScenaValidationError."""
        source = _PREAMBLE + """\
scena > Reserved@1.0.0 {
  stage transition {
    tool noop()
  }
  run { chorus: Suite@1.0 }
}
"""
        with self.assertRaises(ChordScenaValidationError) as ctx:
            chord_to_scena(source)

        err = ctx.exception
        self.assertEqual(err.code, "chord.scena_validation_error")

    def test_validation_error_has_validation_errors_list(self) -> None:
        """ChordScenaValidationError.validation_errors is non-empty."""
        source = _PREAMBLE + """\
scena > Reserved@1.0.0 {
  stage transition {
    tool noop()
  }
  run { chorus: Suite@1.0 }
}
"""
        with self.assertRaises(ChordScenaValidationError) as ctx:
            chord_to_scena(source)

        self.assertGreater(len(ctx.exception.validation_errors), 0)

    def test_validation_error_is_chord_ingestion_error(self) -> None:
        """ChordScenaValidationError is catchable as ChordIngestionError."""
        source = _PREAMBLE + """\
scena > Reserved@1.0.0 {
  stage transition { tool noop() }
  run { chorus: Suite@1.0 }
}
"""
        with self.assertRaises(ChordIngestionError):
            chord_to_scena(source)

    # No leakage
    def test_no_internal_exception_leaks_past_bridge(self) -> None:
        """No raw ValueError, AttributeError, etc. escapes the bridge."""
        bad_sources = [
            # parse-level exception
            _PREAMBLE + "scena > X@1.0.0 { stage scena {} run { chorus: Suite@1.0 } }\n",
            # ir-level: no scena and no chorus
            _NO_SCENA_NO_CHORUS,
            # validation-level: reserved name
            _PREAMBLE + "scena > Y@1.0.0 { stage transition { tool noop() } run { chorus: Suite@1.0 } }\n",
        ]
        for src in bad_sources:
            try:
                chord_to_scena(src)
            except ChordIngestionError:
                pass  # expected — canonical type
            except Exception as exc:
                self.fail(
                    f"Internal exception leaked: {type(exc).__name__}: {exc}"
                )

    # AC3: formatting on pipeline errors
    def test_validation_error_format_includes_code(self) -> None:
        """ChordScenaValidationError.format() includes the error code."""
        source = _PREAMBLE + """\
scena > Reserved@1.0.0 {
  stage transition { tool noop() }
  run { chorus: Suite@1.0 }
}
"""
        with self.assertRaises(ChordScenaValidationError) as ctx:
            chord_to_scena(source)

        formatted = ctx.exception.format()
        self.assertIn("chord.scena_validation_error", formatted)

    def test_validation_error_format_includes_filename(self) -> None:
        """ChordScenaValidationError.format() includes the filename when provided."""
        source = _PREAMBLE + """\
scena > Reserved@1.0.0 {
  stage transition { tool noop() }
  run { chorus: Suite@1.0 }
}
"""
        with self.assertRaises(ChordScenaValidationError) as ctx:
            chord_to_scena(source, filename="my.chord")

        self.assertIn("my.chord", ctx.exception.format())

    def test_ir_error_format_is_deterministic(self) -> None:
        """ChordIRError.format() is deterministic across multiple calls."""
        err = ChordIRError(
            "Cannot generate default scena: no choruses declared in source",
            filename="f.chord",
        )
        self.assertEqual(err.format(), err.format())

    # Successful path still works (backward compat)
    def test_successful_ingestion_returns_canonical_scena(self) -> None:
        """Happy path still returns CanonicalScena after wrapping is added."""
        from chorais.scena.canonical import CanonicalScena

        result = chord_to_scena(_minimal_scena())
        self.assertIsInstance(result, CanonicalScena)


if __name__ == "__main__":
    unittest.main()
