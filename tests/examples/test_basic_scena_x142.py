from __future__ import annotations

import unittest
from pathlib import Path

from tests.examples._x142_harness import (
    assert_no_freeze_manifest_drift,
    assert_replay_shapes_and_metadata,
    execute_scena_via_frozen_entrypoint,
    load_pipeline_artifacts,
)


EXAMPLE_PATH = Path(__file__).resolve().parents[2] / "examples" / "chord" / "basic.chord"


class TestBasicScenaX142(unittest.TestCase):
    def test_basic_chord_pipeline_and_entrypoint_execution(self) -> None:
        artifacts = load_pipeline_artifacts(EXAMPLE_PATH)
        self.assertFalse(artifacts.validated_scena.has_errors)

        first = execute_scena_via_frozen_entrypoint(artifacts.scena_ir)
        second = execute_scena_via_frozen_entrypoint(artifacts.scena_ir)

        assert_replay_shapes_and_metadata(first)
        self.assertEqual(first["replay_entries"], second["replay_entries"])

        tool_names = [entry["tool_name"] for entry in first["replay_entries"]]
        self.assertIn("file_read", tool_names)
        self.assertIn("json_validate", tool_names)
        self.assertIn("text_split", tool_names)
        self.assertTrue(any(entry.get("execution_status") == "error" for entry in first["replay_entries"]))

        assert_no_freeze_manifest_drift()


if __name__ == "__main__":
    unittest.main()
