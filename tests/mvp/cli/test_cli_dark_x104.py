from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

# Diagnostics commands (explain/inspect) were re-homed to the chord language CLI
# alongside fmt/lint/graph per ADR-0081 (cli boundary split) and ADR-0073
# (cli diagnostics entrypoints).
from chord.cli import main


def _invalid_source() -> str:
    return """\
profile chorais@1.0 {
  posture: \"chorais@1.0.0\"
  compatibility: { postures [\"chorais@1.0.0\"] }
}

scena > Broken@1.0.0 {
  stage Start {
    tool bootstrap(mode: \"safe\")
"""


def _no_scena_source() -> str:
    return """\
profile chorais@1.0 {
  posture: \"chorais@1.0.0\"
  compatibility: { postures [\"chorais@1.0.0\"] }
}

assembly Main@1.0 {}
"""


class TestCliDarkX104(unittest.TestCase):
    def test_fmt_invalid_source_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "bad.chord"
            source_path.write_text(_invalid_source(), encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["fmt", str(source_path)])

            self.assertEqual(code, 1)
            self.assertEqual(out.getvalue(), "")
            self.assertIn("[chord.error]", err.getvalue())

    def test_lint_invalid_source_reports_fail(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "bad.chord"
            source_path.write_text(_invalid_source(), encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["lint", str(source_path)])

            self.assertEqual(code, 1)
            self.assertEqual(err.getvalue(), "")
            payload = json.loads(out.getvalue())
            self.assertEqual(payload["status"], "fail")
            self.assertTrue(payload["diagnostics"])

    def test_explain_invalid_source_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "bad.chord"
            source_path.write_text(_invalid_source(), encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["explain", str(source_path)])

            self.assertEqual(code, 1)
            # ADR-0073 diagnostics contract: error is reported on stdout.
            self.assertEqual(err.getvalue(), "")
            self.assertIn("[error]", out.getvalue())
            self.assertIn("[chord.parse_error]", out.getvalue())

    def test_inspect_missing_file_reports_io_error(self) -> None:
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(["inspect", "scena", "missing-file.chord"])

        self.assertEqual(code, 1)
        # ADR-0073 diagnostics contract: error is reported on stdout.
        self.assertEqual(err.getvalue(), "")
        self.assertIn("[error]", out.getvalue())
        self.assertIn("[Errno 2]", out.getvalue())
        self.assertIn("missing-file.chord", out.getvalue())

    def test_graph_without_scena_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "no_scena.chord"
            source_path.write_text(_no_scena_source(), encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["graph", str(source_path)])

            self.assertEqual(code, 1)
            self.assertEqual(out.getvalue(), "")
            self.assertIn("[chord.error]", err.getvalue())


if __name__ == "__main__":
    unittest.main()
