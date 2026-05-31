from __future__ import annotations

import json
import unittest
from pathlib import Path
from unittest.mock import patch

from chord.bootstrap.run_chord import run_chord_source
from chord.errors import (
    ChordCanonicalisationError,
    ChordExpansionError,
    ChordIRError,
    ChordParseError,
    ChordRuntimeError,
    ChordScenaValidationError,
)

_GOLDEN_ERRORS = Path(__file__).parent / "golden" / "errors"


def _rel(path: Path) -> str:
    return str(path.relative_to(Path.cwd()))


def _load_json(name: str) -> dict:
    return json.loads((_GOLDEN_ERRORS / name).read_text(encoding="utf-8"))


class TestGoldenErrors(unittest.TestCase):
    def test_parse_error_matches_golden(self) -> None:
        path = _GOLDEN_ERRORS / "parse_error.chord"
        with self.assertRaises(ChordParseError) as ctx:
            run_chord_source(path.read_text(encoding="utf-8"), filename=_rel(path))

        expected = _load_json("parse_error.json")
        actual = {
            "type": type(ctx.exception).__name__,
            "code": ctx.exception.code,
            "message": ctx.exception.message,
            "format": str(ctx.exception),
            "filename": ctx.exception.filename,
            "line": ctx.exception.line,
            "column": ctx.exception.column,
            "error_kind": ctx.exception.error_kind,
            "offending_token": ctx.exception.offending_token,
            "expected_tokens": list(ctx.exception.expected_tokens),
            "snippet": ctx.exception.snippet,
        }
        self.assertEqual(actual, expected)

    def test_ir_error_matches_golden(self) -> None:
        path = _GOLDEN_ERRORS / "ir_error.chord"
        with self.assertRaises(ChordIRError) as ctx:
            run_chord_source(path.read_text(encoding="utf-8"), filename=_rel(path))

        expected = _load_json("ir_error.json")
        actual = {
            "type": type(ctx.exception).__name__,
            "code": ctx.exception.code,
            "message": ctx.exception.message,
            "format": str(ctx.exception),
            "filename": ctx.exception.filename,
        }
        self.assertEqual(actual, expected)

    def test_validation_error_matches_golden(self) -> None:
        path = _GOLDEN_ERRORS / "validation_error.chord"
        with self.assertRaises(ChordScenaValidationError) as ctx:
            run_chord_source(path.read_text(encoding="utf-8"), filename=_rel(path))

        expected = _load_json("validation_error.json")
        actual = {
            "type": type(ctx.exception).__name__,
            "code": ctx.exception.code,
            "message": ctx.exception.message,
            "format": str(ctx.exception),
            "filename": ctx.exception.filename,
        }
        self.assertEqual(actual, expected)

    def test_expansion_error_matches_golden(self) -> None:
        with patch("chord.bootstrap.run_chord.chord_to_scena", side_effect=ChordExpansionError("expansion boom", filename="x.chord")):
            with self.assertRaises(ChordExpansionError) as ctx:
                run_chord_source("x", filename="x.chord")

        expected = _load_json("expansion_error.json")
        actual = {
            "type": type(ctx.exception).__name__,
            "code": ctx.exception.code,
            "message": ctx.exception.message,
            "format": str(ctx.exception),
            "filename": ctx.exception.filename,
        }
        self.assertEqual(actual, expected)

    def test_canonicalisation_error_matches_golden(self) -> None:
        with patch("chord.bootstrap.run_chord.chord_to_scena", side_effect=ChordCanonicalisationError("canonical boom", filename="y.chord")):
            with self.assertRaises(ChordCanonicalisationError) as ctx:
                run_chord_source("x", filename="y.chord")

        expected = _load_json("canonicalisation_error.json")
        actual = {
            "type": type(ctx.exception).__name__,
            "code": ctx.exception.code,
            "message": ctx.exception.message,
            "format": str(ctx.exception),
            "filename": ctx.exception.filename,
        }
        self.assertEqual(actual, expected)

    def test_runtime_error_matches_golden(self) -> None:
        source = (Path(__file__).parent / "golden" / "simple" / "input.chord").read_text(encoding="utf-8")
        with patch("chord.bootstrap.run_chord.DefaultRuntimeLoop.run", side_effect=RuntimeError("runtime exploded")):
            with self.assertRaises(ChordRuntimeError) as ctx:
                run_chord_source(source, filename="runtime_fail.chord")

        expected = _load_json("runtime_error.json")
        actual = {
            "type": type(ctx.exception).__name__,
            "code": ctx.exception.code,
            "message": ctx.exception.message,
            "format": str(ctx.exception),
            "filename": ctx.exception.filename,
            "underlying_type": type(ctx.exception.underlying).__name__ if ctx.exception.underlying else None,
        }
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
