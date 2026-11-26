from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chorais.cli.main import main as chord_main
from ensemble.cli.main import main as ensemble_main


class TestWorkspaceCliIntegrationX10N3(unittest.TestCase):
    def test_workspace_cli_commands(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "chorais.workspace.json").write_text(
                json.dumps(
                    {
                        "personas": [
                            {"persona_id": "workspace-analyst", "description": "A", "version": "1.0.0"}
                        ],
                        "providers": [{"provider_id": "workspace-provider", "version": "1.0.0"}],
                        "pipes": [],
                        "scena_templates": [{"template_id": "workspace-template", "version": "1.0.0"}],
                        "assemblies": [{"assembly_id": "workspace-assembly", "version": "1.0.0"}],
                    },
                    sort_keys=True,
                ),
                encoding="utf-8",
            )

            out_a = io.StringIO()
            err_a = io.StringIO()
            with redirect_stdout(out_a), redirect_stderr(err_a):
                code_a = chord_main(["workspace-list", "--workspace-root", str(root)])

            out_b = io.StringIO()
            err_b = io.StringIO()
            with redirect_stdout(out_b), redirect_stderr(err_b):
                code_b = chord_main(["workspace-overlays", "--workspace-root", str(root)])

            out_c = io.StringIO()
            err_c = io.StringIO()
            with redirect_stdout(out_c), redirect_stderr(err_c):
                code_c = ensemble_main(["workspace", "--workspace-root", str(root), "--onboard"])

            self.assertEqual(code_a, 0)
            self.assertEqual(code_b, 0)
            self.assertEqual(code_c, 0)
            self.assertEqual(err_a.getvalue(), "")
            self.assertEqual(err_b.getvalue(), "")
            self.assertEqual(err_c.getvalue(), "")

            payload_a = json.loads(out_a.getvalue())
            payload_b = json.loads(out_b.getvalue())
            payload_c = json.loads(out_c.getvalue())

            self.assertIn("workspace-analyst", payload_a["personas"])
            self.assertIn("workspace", payload_b["categories"])
            self.assertIn("workspace-provider", payload_c["providers"])


if __name__ == "__main__":
    unittest.main()
