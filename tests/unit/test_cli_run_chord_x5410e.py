from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from chord.cli import main
from chord.errors import ChordParseError


def _valid_source() -> str:
    return """\
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > OneStage@1.0.0 {
  stage Start {
    tool bootstrap(mode: \"safe\")
  }

  run {
    chorus: Suite@1.0
  }
}
"""


class TestChordCliRunX5410E(unittest.TestCase):
    def test_cli_run_success_outputs_json(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "sample.chord"
            source_path.write_text(_valid_source(), encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["run", str(source_path)])

        self.assertEqual(code, 0)
        self.assertEqual(err.getvalue(), "")

        payload = json.loads(out.getvalue())
        self.assertIn("status", payload)
        self.assertIn("termination_reason", payload)

    def test_cli_run_uses_encoding_arg(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "sample.chord"
            source_path.write_text(_valid_source(), encoding="utf-8")

            with patch("chord.cli.run_chord_file") as mocked:
                mocked.return_value = {"status": "terminated", "termination_reason": "ok"}

                out = io.StringIO()
                err = io.StringIO()
                with redirect_stdout(out), redirect_stderr(err):
                    code = main(["run", str(source_path), "--encoding", "utf-8"])

            self.assertEqual(code, 0)
            mocked.assert_called_once_with(str(source_path), encoding="utf-8")

    def test_cli_run_ingestion_error_returns_1(self) -> None:
        with patch("chord.cli.run_chord_file", side_effect=ChordParseError("bad parse", filename="x.chord")):
            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["run", "x.chord"])

        self.assertEqual(code, 1)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("[chord.error]", err.getvalue())
        self.assertIn("chord.parse_error", err.getvalue())


if __name__ == "__main__":
    unittest.main()
