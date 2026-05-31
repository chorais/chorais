from __future__ import annotations

import io
import tempfile
import unittest
import warnings
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chord.cli import _build_parser, main
from chord.emitter import emit_chorus_developer, emit_scena_developer
from chord.errors import ChordParseError
from chord.ir.types import AssemblyRefIR, ChorusIR, ScenaIR, RunChorusIR
from chord.stdlib.loader import StandardLibrary, discover_standard_library


class TestChordErgonomicsEmitterXM5(unittest.TestCase):
    def test_developer_emitter_omits_placeholder_comments(self) -> None:
        chorus = ChorusIR(
            name="Suite",
            version="1.0",
            assemblies={"main": AssemblyRefIR(alias="main", name="Main", version="1.0")},
        )
        rendered = emit_chorus_developer(chorus)

        self.assertNotIn("TODO", rendered)
        self.assertNotIn("placeholder", rendered.lower())

    def test_scena_developer_emitter_omits_scaffolding_comments(self) -> None:
        scena = ScenaIR(
            name="HostEnv",
            version="1.0",
            run=RunChorusIR(name="Suite", version="1.0"),
        )
        rendered = emit_scena_developer(scena)

        self.assertNotIn("# Resource requirements", rendered)
        self.assertNotIn("# Provider configuration", rendered)
        self.assertNotIn("# Ingress definitions", rendered)
        self.assertNotIn("# Run target", rendered)


class TestChordErgonomicsCliXM5(unittest.TestCase):
    def test_cli_help_includes_examples(self) -> None:
        help_text = _build_parser().format_help()

        self.assertIn("Examples:", help_text)
        self.assertIn("chord run path/to/file.chord", help_text)

    def test_cli_ingestion_error_prefix_is_consistent(self) -> None:
        with unittest.mock.patch(
            "chord.cli.run_chord_file",
            side_effect=ChordParseError("bad parse", filename="x.chord"),
        ):
            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["run", "x.chord"])

        self.assertEqual(code, 1)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("[chord.error]", err.getvalue())
        self.assertIn("chord.parse_error", err.getvalue())


class TestChordErgonomicsStdlibXM5(unittest.TestCase):
    def test_missing_stdlib_root_warning_is_actionable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "missing"
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                records = discover_standard_library(missing)

        self.assertEqual(records, [])
        self.assertTrue(caught)
        self.assertIn("stdlib load skipped: root does not exist", str(caught[0].message))

    def test_scena_probe_uses_clear_language(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            scena_root = Path(tmp) / "scena"
            scena_root.mkdir(parents=True, exist_ok=True)

            detected = StandardLibrary.scan_scena_root(scena_path=scena_root)

        self.assertEqual(detected, scena_root)


if __name__ == "__main__":
    unittest.main()
