from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ensemble.workspace.loader import WorkspaceAssetLoader


class TestWorkspaceLoaderGoldenX10N3(unittest.TestCase):
    def test_workspace_manifest_loads_deterministically(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            manifest_path = root / "chorais.workspace.json"
            manifest_path.write_text(
                json.dumps(
                    {
                        "personas": [{"persona_id": "workspace-analyst", "description": "A"}],
                        "providers": [{"provider_id": "workspace-provider", "capabilities": {"supported_models": ["m1"]}}],
                        "pipes": [],
                        "scena_templates": [{"template_id": "workspace-template", "source": "scena > T@1.0.0 {}"}],
                        "assemblies": [{"assembly_id": "workspace-assembly"}],
                    },
                    sort_keys=True,
                    indent=2,
                ),
                encoding="utf-8",
            )

            loader_a = WorkspaceAssetLoader(workspace_roots=[root])
            loader_a.load()
            loader_b = WorkspaceAssetLoader(workspace_roots=[root])
            loader_b.load()

            self.assertEqual(loader_a.to_summary(), loader_b.to_summary())
            self.assertEqual(loader_a.list_persona_ids(), ("workspace-analyst",))
            self.assertEqual(loader_a.list_provider_ids(), ("workspace-provider",))
            self.assertEqual(loader_a.list_scena_template_ids(), ("workspace-template",))
            self.assertEqual(loader_a.list_assembly_ids(), ("workspace-assembly",))


if __name__ == "__main__":
    unittest.main()
