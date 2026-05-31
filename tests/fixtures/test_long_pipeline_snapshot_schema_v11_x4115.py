"""X.4.11.5 validation tests for long-pipeline replay snapshot schema v1.1."""

from __future__ import annotations

from copy import deepcopy
import unittest

from tests.fixtures.canonical_long_pipeline import LONG_PIPELINE_20, LONG_PIPELINE_50
from tests.fixtures.canonical_replay_snapshots import (
    REPLAY_SNAPSHOTS,
    SNAPSHOT_LONG_PIPELINE_20,
    SNAPSHOT_LONG_PIPELINE_50,
)
from tests.full_pipeline.assertions import assert_replay_snapshot_schema_valid, normalize_replay_snapshot


class TestLongPipelineSnapshotSchemaV11X4115(unittest.TestCase):
    def test_long_pipeline_snapshots_use_indexed_stage_keys(self) -> None:
        for snapshot in (SNAPSHOT_LONG_PIPELINE_20, SNAPSHOT_LONG_PIPELINE_50):
            for stage_key in snapshot["stages"].keys():
                self.assertRegex(stage_key, r"^\d{2,}:.+")

    def test_long_pipeline_snapshots_expose_stage_sequence(self) -> None:
        self.assertIn("stage_sequence", SNAPSHOT_LONG_PIPELINE_20)
        self.assertIn("stage_sequence", SNAPSHOT_LONG_PIPELINE_50)
        self.assertEqual(SNAPSHOT_LONG_PIPELINE_20["stage_sequence"], LONG_PIPELINE_20)
        self.assertEqual(SNAPSHOT_LONG_PIPELINE_50["stage_sequence"], LONG_PIPELINE_50)

    def test_stage_sequence_matches_indexed_keys(self) -> None:
        for snapshot in (SNAPSHOT_LONG_PIPELINE_20, SNAPSHOT_LONG_PIPELINE_50):
            stage_keys = list(snapshot["stages"].keys())
            self.assertEqual(len(stage_keys), len(snapshot["stage_sequence"]))
            for index, stage_key in enumerate(stage_keys):
                self.assertEqual(stage_key.split(":", 1)[1], snapshot["stage_sequence"][index])

    def test_v10_snapshots_do_not_have_stage_sequence(self) -> None:
        for key, snapshot in REPLAY_SNAPSHOTS.items():
            if key in {"long_pipeline_20", "long_pipeline_50", "multi_turn", "error_storm"}:
                continue
            self.assertNotIn("stage_sequence", snapshot)

    def test_schema_validation_accepts_v10_and_v11(self) -> None:
        assert_replay_snapshot_schema_valid(REPLAY_SNAPSHOTS["happy_path"])
        assert_replay_snapshot_schema_valid(REPLAY_SNAPSHOTS["long_pipeline_20"])
        assert_replay_snapshot_schema_valid(REPLAY_SNAPSHOTS["long_pipeline_50"])

    def test_normalization_handles_v10_and_v11_consistently(self) -> None:
        v10 = deepcopy(REPLAY_SNAPSHOTS["happy_path"])
        v11 = deepcopy(REPLAY_SNAPSHOTS["long_pipeline_20"])

        normalized_v10_first = normalize_replay_snapshot(v10)
        normalized_v10_second = normalize_replay_snapshot(v10)
        self.assertEqual(normalized_v10_first, normalized_v10_second)

        normalized_v11_first = normalize_replay_snapshot(v11)
        normalized_v11_second = normalize_replay_snapshot(v11)
        self.assertEqual(normalized_v11_first, normalized_v11_second)
        self.assertEqual(normalized_v11_first["stage_sequence"], LONG_PIPELINE_20)
        self.assertEqual(list(normalized_v11_first["stages"].keys())[0], f"01:{LONG_PIPELINE_20[0]}")


if __name__ == "__main__":
    unittest.main()
