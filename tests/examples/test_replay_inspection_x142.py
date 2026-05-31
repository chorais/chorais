from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from examples.chord.replay_inspection_runner import validate_replay_json_file
from tests.examples._x142_harness import (
    assert_no_freeze_manifest_drift,
    assert_replay_shapes_and_metadata,
    execute_scena_via_frozen_entrypoint,
    load_pipeline_artifacts,
)


EXAMPLE_PATH = Path(__file__).resolve().parents[2] / "examples" / "chord" / "replay_inspection.chord"


class TestReplayInspectionX142(unittest.TestCase):
    def test_replay_inspection_pipeline_and_strict_runner_validation(self) -> None:
        artifacts = load_pipeline_artifacts(EXAMPLE_PATH)
        self.assertFalse(artifacts.validated_scena.has_errors)

        result = execute_scena_via_frozen_entrypoint(artifacts.scena_ir)
        assert_replay_shapes_and_metadata(result)

        with tempfile.TemporaryDirectory() as tmp_dir:
            replay_path = Path(tmp_dir) / "replay.json"
            replay_path.write_text(json.dumps(result["replay_entries"], sort_keys=True, indent=2), encoding="utf-8")
            validation = validate_replay_json_file(replay_path, strict_replay=True)

        self.assertEqual(validation["status"], "ok")
        self.assertTrue(validation["strict_replay"])

        assert_no_freeze_manifest_drift()


if __name__ == "__main__":
    unittest.main()
