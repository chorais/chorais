"""Tests for the X.4.11.1 canonical replay assertion helpers."""

from __future__ import annotations

from copy import deepcopy
import unittest

from tests.fixtures.canonical_replay_snapshots import REPLAY_SNAPSHOTS, TOP_LEVEL_KEY_ORDER
from tests.full_pipeline.assertions import (
    assert_replay_snapshot_equal,
    assert_replay_snapshot_matches_expected_output,
    assert_replay_snapshot_schema_valid,
    normalize_replay_snapshot,
)
from tests.full_pipeline.test_no_local_replay_assertions_x4111_guard import find_forbidden_replay_patterns


class TestCanonicalReplayAssertionsX4111(unittest.TestCase):
    def test_replay_snapshot_equal_passes_for_identical_snapshots(self) -> None:
        snapshot = deepcopy(REPLAY_SNAPSHOTS["happy_path"])
        assert_replay_snapshot_equal(snapshot, "happy_path")

    def test_replay_snapshot_equal_fails_with_clear_diagnostics(self) -> None:
        snapshot = deepcopy(REPLAY_SNAPSHOTS["happy_path"])
        snapshot["stages"]["provider"]["output"] = {"output": "provider_output_v2"}

        with self.assertRaisesRegex(AssertionError, r"Replay mismatch at stage 'provider'"):
            assert_replay_snapshot_equal(snapshot, "happy_path")

    def test_replay_snapshot_schema_valid_detects_missing_keys(self) -> None:
        snapshot = deepcopy(REPLAY_SNAPSHOTS["happy_path"])
        snapshot.pop("decision")

        with self.assertRaisesRegex(AssertionError, r"invalid decision None"):
            assert_replay_snapshot_schema_valid(snapshot)

    def test_replay_snapshot_matches_expected_output_cross_validates_canons(self) -> None:
        snapshot = deepcopy(REPLAY_SNAPSHOTS["provider_halt"])
        assert_replay_snapshot_matches_expected_output(snapshot, "provider_halt")

    def test_replay_normalization_is_deterministic(self) -> None:
        snapshot = deepcopy(REPLAY_SNAPSHOTS["happy_path"])
        scrambled = {
            "stages": snapshot["stages"],
            "memory": snapshot["memory"],
            "cluster": snapshot["cluster"],
            "persona": snapshot["persona"],
            "final_output": snapshot["final_output"],
            "decision": snapshot["decision"],
            "version": snapshot["version"],
        }

        normalized1 = normalize_replay_snapshot(scrambled)
        normalized2 = normalize_replay_snapshot(scrambled)

        self.assertEqual(normalized1, normalized2)
        self.assertEqual(tuple(normalized1.keys()), TOP_LEVEL_KEY_ORDER)

    def test_no_local_replay_assertions_present(self) -> None:
        self.assertEqual(find_forbidden_replay_patterns(), [])


if __name__ == "__main__":
    unittest.main()