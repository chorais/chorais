from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chorais.cli.main import main


def _valid_source() -> str:
    return """\
profile chorais@1.0 {
  posture: \"chorais@1.0.0\"
  compatibility: { postures [\"chorais@1.0.0\"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > TwoStage@1.0.0 {
  stage Start {
    tool bootstrap(mode: \"safe\")
    goto Done
  }

  stage Done {}

  run {
    chorus: Suite@1.0
  }
}
"""


class TestCliGoldenX104(unittest.TestCase):
    def test_fmt_is_deterministic_and_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "sample.chord"
            source_path.write_text(_valid_source(), encoding="utf-8")

            out1 = io.StringIO()
            err1 = io.StringIO()
            with redirect_stdout(out1), redirect_stderr(err1):
                code1 = main(["fmt", str(source_path)])

            self.assertEqual(code1, 0)
            self.assertEqual(err1.getvalue(), "")

            source_path.write_text(out1.getvalue(), encoding="utf-8")

            out2 = io.StringIO()
            err2 = io.StringIO()
            with redirect_stdout(out2), redirect_stderr(err2):
                code2 = main(["fmt", str(source_path)])

            self.assertEqual(code2, 0)
            self.assertEqual(err2.getvalue(), "")
            self.assertEqual(out1.getvalue(), out2.getvalue())

    def test_lint_returns_structured_deterministic_output(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "sample.chord"
            source_path.write_text(_valid_source(), encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["lint", str(source_path)])

            self.assertEqual(code, 0)
            self.assertEqual(err.getvalue(), "")

            payload = json.loads(out.getvalue())
            self.assertEqual(payload["status"], "ok")
            self.assertIn("diagnostics", payload)

    def test_explain_outputs_all_pipeline_sections(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "sample.chord"
            source_path.write_text(_valid_source(), encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["explain", str(source_path)])

            self.assertEqual(code, 0)
            self.assertEqual(err.getvalue(), "")

            payload = json.loads(out.getvalue())
            self.assertIn("ast", payload)
            self.assertIn("ir", payload)
            self.assertIn("effective_ir", payload)
            self.assertIn("scena", payload)
            self.assertIn("canonical_scena", payload)

    def test_inspect_outputs_metadata_sections(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "sample.chord"
            source_path.write_text(_valid_source(), encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["inspect", str(source_path)])

            self.assertEqual(code, 0)
            self.assertEqual(err.getvalue(), "")

            payload = json.loads(out.getvalue())
            self.assertIn("governance_envelope", payload)
            self.assertIn("profiles", payload)
            self.assertIn("postures", payload)
            self.assertIn("scena", payload)

    def test_graph_outputs_deterministic_text(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "sample.chord"
            source_path.write_text(_valid_source(), encoding="utf-8")

            out1 = io.StringIO()
            err1 = io.StringIO()
            with redirect_stdout(out1), redirect_stderr(err1):
                code1 = main(["graph", str(source_path)])

            out2 = io.StringIO()
            err2 = io.StringIO()
            with redirect_stdout(out2), redirect_stderr(err2):
                code2 = main(["graph", str(source_path)])

            self.assertEqual(code1, 0)
            self.assertEqual(code2, 0)
            self.assertEqual(err1.getvalue(), "")
            self.assertEqual(err2.getvalue(), "")
            self.assertEqual(out1.getvalue(), out2.getvalue())
            self.assertIn("Start -> Done [goto]", out1.getvalue())


if __name__ == "__main__":
    unittest.main()
