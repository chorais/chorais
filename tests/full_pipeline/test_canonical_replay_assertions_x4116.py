"""Tests for X.4.11.6 Centralised Replay Assertion Surface."""

from __future__ import annotations

from copy import deepcopy
import unittest

from tests.fixtures.canonical_replay_snapshots import REPLAY_SNAPSHOTS, TOP_LEVEL_KEY_ORDER_V11, iter_stages
from tests.full_pipeline.assertions import (
    assert_replay_snapshot_equal,
    normalize_replay_snapshot,
)
from tests.meta.test_no_local_replay_assertions_x4116 import find_forbidden_replay_patterns


class TestCentralisedReplayAssertionsSurfaceX4116(unittest.TestCase):
    """Test canonical replay assertion surface unified across full-pipeline suite."""

    def test_iter_stages_works_for_v10_snapshots(self) -> None:
        """Unified iteration works for v1.0 plain-key snapshots."""
        snapshot = REPLAY_SNAPSHOTS["happy_path"]
        assert snapshot.get("version") == "1.0", "Test fixture should be v1.0"
        
        stages = list(iter_stages(snapshot))
        self.assertGreater(len(stages), 0, "Snapshot should have at least one stage")
        
        # All pairs should be (stage_name, stage_data)
        for stage_name, stage_data in stages:
            self.assertIsInstance(stage_name, str)
            self.assertIsInstance(stage_data, dict)
            self.assertIn("output", stage_data)
            self.assertIn("metadata", stage_data)
    
    def test_iter_stages_works_for_v11_snapshots(self) -> None:
        """Unified iteration works for v1.1 indexed-key snapshots."""
        snapshot = REPLAY_SNAPSHOTS.get("long_pipeline_20")
        if snapshot is None:
            self.skipTest("long_pipeline_20 snapshot not in fixtures")
            return
        
        self.assertEqual(snapshot.get("version"), "1.1", "Fixture should be v1.1")
        self.assertIn("stage_sequence", snapshot)
        
        stages = list(iter_stages(snapshot))
        self.assertGreater(len(stages), 0, "Snapshot should have at least one stage")
        
        # Verify iteration yields stage names from stage_sequence in order
        stage_sequence = snapshot.get("stage_sequence", [])
        iterated_names = [stage_name for stage_name, _ in stages]
        
        # iter_stages yields names from stage_sequence, not indexed keys
        self.assertEqual(iterated_names, stage_sequence)
    
    def test_iter_stages_preserves_execution_order(self) -> None:
        """iter_stages yields stages in deterministic execution order."""
        snapshot = REPLAY_SNAPSHOTS["happy_path"]
        
        # Iterate multiple times and verify order is consistent
        stages1 = list(iter_stages(snapshot))
        stages2 = list(iter_stages(snapshot))
        
        self.assertEqual(
            [name for name, _ in stages1],
            [name for name, _ in stages2],
            "Iteration order should be deterministic"
        )
    
    def test_replay_assertion_surface_is_unified(self) -> None:
        """All canonical helpers compose into a unified assertion surface."""
        # This test verifies the full assertion flow works as a single API
        snapshot_v10 = deepcopy(REPLAY_SNAPSHOTS["happy_path"])
        
        # Normalize (applies to both v1.0 and v1.1)
        normalized = normalize_replay_snapshot(snapshot_v10)
        self.assertIsInstance(normalized, dict)
        
        # Assert equal (against canonical)
        assert_replay_snapshot_equal(normalized, "happy_path")
        
        # Iterate (works for both versions)
        stages = list(iter_stages(normalized))
        self.assertGreater(len(stages), 0)
    
    def test_high_resolution_diff_diagnostics_on_mismatch(self) -> None:
        """assert_replay_snapshot_equal emits high-resolution diagnostics."""
        snapshot = deepcopy(REPLAY_SNAPSHOTS["happy_path"])
        snapshot["decision"] = "halt"  # Intentional mismatch
        
        with self.assertRaises(AssertionError) as ctx:
            assert_replay_snapshot_equal(snapshot, "happy_path")
        
        error_msg = str(ctx.exception)
        # Verify diagnostic output includes key fields
        self.assertIn("decision", error_msg.lower())
        self.assertIn("mismatch", error_msg.lower())
        self.assertIn("expected", error_msg.lower())
        self.assertIn("actual", error_msg.lower())
    
    def test_no_local_replay_assertions_present(self) -> None:
        """Guard test prevents re-introduction of local replay logic."""
        violations = find_forbidden_replay_patterns()
        
        if violations:
            msg = "Forbidden local replay patterns found:\n"
            msg += "\n".join(f"  {v}" for v in violations)
            self.fail(msg)
        
        # Also verify the test can be run standalone
        self.assertEqual(violations, [])
    
    def test_normalization_preserves_v11_schema(self) -> None:
        """Normalization preserves v1.1 indexed keys and stage_sequence."""
        snapshot = REPLAY_SNAPSHOTS.get("long_pipeline_20")
        if snapshot is None:
            self.skipTest("long_pipeline_20 snapshot not in fixtures")
            return
        
        original_version = snapshot.get("version")
        normalized = normalize_replay_snapshot(snapshot)
        
        # Schema version should be preserved
        self.assertEqual(normalized.get("version"), original_version)
        
        # v1.1-specific fields should be preserved
        if original_version == "1.1":
            self.assertIn("stage_sequence", normalized)
            # All stage keys should be indexed
            for stage_key in normalized.get("stages", {}).keys():
                self.assertRegex(stage_key, r"^\d{2,}:", "v1.1 stage keys must be indexed")


if __name__ == "__main__":
    unittest.main()
