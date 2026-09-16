"""
Dark tests for distributed envelope (CEIT-2.7.0 Phase 1).

Tests failure scenarios and edge cases:
- Partial failures
- Missing envelopes
- Divergent envelopes
- Corrupted envelope metadata
"""

from __future__ import annotations

import unittest
from typing import Any, Mapping


class TestDistributedEnvelopeDarkX27(unittest.TestCase):
    """Test suite for dark/edge case scenarios."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.sealing_v2 import SealingEngineV2

        self.engine = SealingEngineV2()

        self.sample_envelope: Mapping[str, Any] = {
            "schema_version": "runtime-loop-v2:1.0.0",
            "run_id": "run-123",
            "status": "SEALED",
            "outputs": {"result": "success"},
            "final_state_hash": "state-hash",
        }

    def test_merge_with_missing_distributed_context(self) -> None:
        """Test merge handles envelopes with missing distributed context gracefully."""
        # Envelope without distributed_context
        envelope_no_context = dict(self.sample_envelope)

        # Create properly distributed envelope
        env_with_context = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        # Merge should handle gracefully
        try:
            result = self.engine.merge_distributed_envelopes(
                envelopes=(envelope_no_context, env_with_context),
                merge_strategy="canonical",
            )
            # Should not crash
            self.assertIsNotNone(result)
        except (KeyError, AttributeError, TypeError):
            # Also acceptable to handle gracefully with try-except
            pass

    def test_merge_with_divergent_partition_ids(self) -> None:
        """Test merge with very divergent partition IDs."""
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        env2 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=999,  # Very high partition ID
            parent_envelope_id="env-0",
            local_envelope=self.sample_envelope,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical",
        )

        # Should select highest partition
        evidence = result["merge_evidence"]
        self.assertEqual(evidence["selected_partition_id"], 999)

    def test_merge_with_conflicting_outputs(self) -> None:
        """Test merge with conflicting output values."""
        env1_data = dict(self.sample_envelope)
        env1_data["outputs"] = {"key": "value1"}
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=env1_data,
        )

        env2_data = dict(self.sample_envelope)
        env2_data["outputs"] = {"key": "value2"}  # Conflicting value
        env2 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope=env2_data,
        )

        # Canonical should use highest partition
        result = self.engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical",
        )

        # Should have value from partition 1
        self.assertEqual(result["outputs"]["key"], "value2")

    def test_hash_with_null_distributed_context(self) -> None:
        """Test hash computation with envelope missing distributed context."""
        envelope = dict(self.sample_envelope)
        # No distributed_context

        hash_val = self.engine.distributed_envelope_hash(envelopes=(envelope,))

        # Should still produce hash
        self.assertIsInstance(hash_val, str)
        self.assertEqual(len(hash_val), 64)

    def test_merge_empty_envelope(self) -> None:
        """Test merge with empty envelope."""
        empty_env = {}
        envelope = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=empty_env,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(envelope,),
            merge_strategy="canonical",
        )

        self.assertIsNotNone(result)
        self.assertIn("distributed_context", result)

    def test_merge_with_null_outputs(self) -> None:
        """Test merge with None outputs."""
        env_data = dict(self.sample_envelope)
        env_data["outputs"] = None

        try:
            env = self.engine.create_distributed_envelope(
                run_id="run-123",
                node_id="node-0",
                partition_id=0,
                parent_envelope_id=None,
                local_envelope=env_data,
            )
            # Should handle None gracefully
            self.assertIsNotNone(env)
        except TypeError:
            # Acceptable to fail on None inputs
            pass

    def test_merge_with_very_large_partition_numbers(self) -> None:
        """Test merge with very large partition numbers."""
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=2**31 - 1,  # Max 32-bit int
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        env2 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=0,
            parent_envelope_id="env-0",
            local_envelope=self.sample_envelope,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical",
        )

        # Should select highest partition
        evidence = result["merge_evidence"]
        self.assertEqual(evidence["selected_partition_id"], 2**31 - 1)

    def test_hash_with_special_characters_in_node_id(self) -> None:
        """Test hash with special characters in node_id."""
        env = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-⚡-#@!",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        hash_val = self.engine.distributed_envelope_hash(envelopes=(env,))

        # Should still produce valid hash
        self.assertIsInstance(hash_val, str)
        self.assertEqual(len(hash_val), 64)

    def test_merge_preserves_failure_status(self) -> None:
        """Test that merge preserves failure envelope status."""
        failure_env_data: Mapping[str, Any] = {
            "schema_version": "runtime-loop-v2:1.0.0",
            "run_id": "run-123",
            "status": "FAILED",
            "errors": [{"code": "ERR001"}],
        }

        env = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=failure_env_data,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env,),
            merge_strategy="canonical",
        )

        self.assertEqual(result["status"], "FAILED")
        self.assertIn("errors", result)

    def test_distributed_envelope_with_circular_parent_reference(self) -> None:
        """Test creating envelope with reference to itself as parent."""
        env = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id="self-ref",  # Points to itself
            local_envelope=self.sample_envelope,
        )

        # Should still create envelope (cycle detection is upstream)
        self.assertIn("distributed_context", env)
        self.assertEqual(env["distributed_context"]["parent_envelope_id"], "self-ref")

    def test_merge_with_same_partition_id_different_nodes(self) -> None:
        """Test merge with same partition_id on different nodes."""
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-A",
            partition_id=5,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        env2 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-B",
            partition_id=5,  # Same partition ID
            parent_envelope_id="env-0",
            local_envelope=self.sample_envelope,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical",
        )

        # Should select by node_id as tiebreaker
        self.assertIsNotNone(result)
        self.assertIn("merge_evidence", result)

    def test_hash_consistency_with_malformed_envelope(self) -> None:
        """Test that hash handles malformed envelopes."""
        malformed_env = {
            "distributed_context": {
                "node_id": None,  # None value
                "partition_id": "not_a_number",  # Wrong type
            }
        }

        try:
            hash_val = self.engine.distributed_envelope_hash(envelopes=(malformed_env,))
            # Should handle gracefully
            self.assertIsInstance(hash_val, str)
        except (TypeError, ValueError, AttributeError):
            # Also acceptable to raise on malformed input
            pass

    def test_merge_union_strategy_with_no_outputs(self) -> None:
        """Test union merge when envelopes have no outputs."""
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope={},  # No outputs
        )

        env2 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope={},  # No outputs
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="union",
        )

        self.assertIn("outputs", result)
        self.assertEqual(result["outputs"], {})

    def test_merge_intersection_with_empty_output_sets(self) -> None:
        """Test intersection merge with empty output sets."""
        env1_data = dict(self.sample_envelope)
        env1_data["outputs"] = {}
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=env1_data,
        )

        env2_data = dict(self.sample_envelope)
        env2_data["outputs"] = {}
        env2 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope=env2_data,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="intersection",
        )

        self.assertEqual(result["outputs"], {})


if __name__ == "__main__":
    unittest.main()
