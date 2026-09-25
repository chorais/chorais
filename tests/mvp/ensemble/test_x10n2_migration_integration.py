from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chorais.cli.main import main as core_cli_main
from chorais.execution.discovery import RuntimeRegistryHubBuilder
from ensemble.cli.main import main as ecosystem_cli_main
from ensemble.lsp import build_ecosystem_hub_snapshot
from ensemble.lsp.server import ChoraisLSPServer


def _source() -> str:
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

scena > Integration@1.0.0 {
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


class TestX10N2MigrationIntegration(unittest.TestCase):
    def test_loader_to_hub_integration(self) -> None:
        hub = RuntimeRegistryHubBuilder().with_ensemble_ecosystem_loaders(load_provider_adapters=True).build()

        provider = hub.get_provider("echo-basic")
        persona = hub.get_persona("analyst-core")
        workspace_entries = hub.list_entries("workspace")
        workspace_names = sorted(item.id for item in workspace_entries)

        self.assertTrue(hasattr(provider, "invoke"))
        self.assertEqual(persona.get("persona_id"), "analyst-core")
        self.assertIn("provider_bundle:echo-basic", workspace_names)
        self.assertIn("scena_template:single_stage_bootstrap", workspace_names)

    def test_core_vs_ecosystem_cli_split(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "sample.chord"
            source_path.write_text(_source(), encoding="utf-8")

            core_out = io.StringIO()
            core_err = io.StringIO()
            with redirect_stdout(core_out), redirect_stderr(core_err):
                core_code = core_cli_main(["validate-chord", str(source_path)])

            eco_out = io.StringIO()
            eco_err = io.StringIO()
            with redirect_stdout(eco_out), redirect_stderr(eco_err):
                eco_code = ecosystem_cli_main(["onboard", "--example", "example1_basic"])

            self.assertEqual(core_code, 0)
            self.assertEqual(eco_code, 0)
            self.assertEqual(core_err.getvalue(), "")
            self.assertEqual(eco_err.getvalue(), "")
            core_payload = json.loads(core_out.getvalue())
            self.assertEqual(core_payload["runtime_validation"]["status"], "ok")
            self.assertIn("Curated onboarding examples", eco_out.getvalue())

    def test_lsp_uses_snapshot_loader_data(self) -> None:
        snapshot = build_ecosystem_hub_snapshot()
        server = ChoraisLSPServer()
        symbols = server.workspace_symbols()
        names = {item["name"] for item in symbols}

        self.assertIn("echo-basic", snapshot.providers)
        self.assertIn("analyst-core", snapshot.personas)
        self.assertIn("provider:echo-basic", names)
        self.assertIn("persona:analyst-core", names)


if __name__ == "__main__":
    unittest.main()
