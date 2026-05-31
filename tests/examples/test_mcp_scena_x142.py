from __future__ import annotations

import unittest
from pathlib import Path

from tests.examples._x142_harness import (
    assert_no_freeze_manifest_drift,
    assert_replay_shapes_and_metadata,
    execute_scena_via_frozen_entrypoint,
    load_pipeline_artifacts,
)


EXAMPLE_PATH = Path(__file__).resolve().parents[2] / "examples" / "chord" / "mcp.chord"


class TestMCPScenaX142(unittest.TestCase):
    def test_mcp_pipeline_and_error_mapping_dark_path(self) -> None:
        artifacts = load_pipeline_artifacts(EXAMPLE_PATH)
        self.assertFalse(artifacts.validated_scena.has_errors)

        first = execute_scena_via_frozen_entrypoint(artifacts.scena_ir, mcp_mode="default")
        second = execute_scena_via_frozen_entrypoint(artifacts.scena_ir, mcp_mode="default")

        assert_replay_shapes_and_metadata(first)
        self.assertEqual(first["replay_entries"], second["replay_entries"])

        errors = [
            entry["replay_metadata"]["tool_error"]
            for entry in first["replay_entries"]
            if entry.get("execution_status") == "error"
        ]
        self.assertTrue(any(isinstance(err, dict) and err.get("code") == "runtime.binding.capability_mismatch" for err in errors))
        self.assertTrue(any(entry.get("execution_status") == "success" for entry in first["replay_entries"]))

        assert_no_freeze_manifest_drift()


if __name__ == "__main__":
    unittest.main()
