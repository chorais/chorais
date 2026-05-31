from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ensemble.lsp.server import ChoraisLSPServer


class TestWorkspaceLspIntegrationX10N3(unittest.TestCase):
    def test_workspace_assets_appear_in_workspace_symbols(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "chorais.workspace.json").write_text(
                json.dumps(
                    {
                        "personas": [{"persona_id": "workspace-analyst"}],
                        "providers": [{"provider_id": "workspace-provider"}],
                        "pipes": [{"name": "workspace.pipe"}],
                        "scena_templates": [{"template_id": "workspace-template"}],
                        "assemblies": [{"assembly_id": "workspace-assembly"}],
                    },
                    sort_keys=True,
                ),
                encoding="utf-8",
            )

            server = ChoraisLSPServer(workspace_roots=[str(root)])
            symbols = server.workspace_symbols()
            names = {item["name"] for item in symbols}

            self.assertIn("workspace-provider:workspace-provider", names)
            self.assertIn("workspace-persona:workspace-analyst", names)
            self.assertIn("workspace-template:workspace-template", names)
            self.assertIn("workspace-assembly:workspace-assembly", names)


if __name__ == "__main__":
    unittest.main()
