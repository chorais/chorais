from __future__ import annotations

import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chorais.cli.main import main


class TestScenaCliDarkX1110(unittest.TestCase):
    def test_exec_scena_unknown_run_id_returns_typed_not_found_error(self) -> None:
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(["exec-scena", "missing-run-id", "--json"])

        self.assertEqual(code, 1)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("[chord.integration_error]", err.getvalue())
        self.assertIn("unknown run_id", err.getvalue())

    def test_validate_chord_missing_file_returns_transport_error(self) -> None:
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(["validate-chord", "missing-file.chord", "--json"])

        self.assertEqual(code, 1)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("[chord.integration_error]", err.getvalue())

    def test_validate_chord_malformed_uri_returns_transport_error(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            _ = Path(td) / "ignored.chord"
            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["validate-chord", "http://example.com/file.chord", "--json"])

        self.assertEqual(code, 1)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("[chord.integration_error]", err.getvalue())


if __name__ == "__main__":
    unittest.main()
