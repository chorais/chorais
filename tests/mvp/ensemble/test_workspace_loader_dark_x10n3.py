from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ensemble.workspace.loader import WorkspaceAssetLoader, WorkspaceAssetValidationError


class TestWorkspaceLoaderDarkX10N3(unittest.TestCase):
    def test_malformed_workspace_manifest_raises(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "chorais.workspace.json").write_text(
                json.dumps({"personas": "not-a-list"}, sort_keys=True),
                encoding="utf-8",
            )
            loader = WorkspaceAssetLoader(workspace_roots=[root])
            with self.assertRaises(WorkspaceAssetValidationError):
                loader.load()

    def test_duplicate_asset_ids_raise(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "chorais.workspace.json").write_text(
                json.dumps(
                    {
                        "personas": [
                            {"persona_id": "dup"},
                            {"persona_id": "dup"},
                        ]
                    },
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            loader = WorkspaceAssetLoader(workspace_roots=[root])
            with self.assertRaises(WorkspaceAssetValidationError):
                loader.load()


if __name__ == "__main__":
    unittest.main()
