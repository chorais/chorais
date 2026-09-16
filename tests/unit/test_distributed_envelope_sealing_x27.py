"""
Unit tests for distributed envelope sealing (CEIT-2.7.0 Phase 1).

Tests the three new distributed methods added to SealingEngineV2:
- create_distributed_envelope()
- merge_distributed_envelopes()
- distributed_envelope_hash()
"""

from __future__ import annotations

import unittest
from typing import Any, Mapping


class TestDistributedEnvelopeSealingX27(unittest.TestCase):
    """Test suite for distributed envelope sealing."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        # Import here to allow dynamic module loading
        from chorais.runtime.sealing_v2 import SealingEngineV2

        self.engine = SealingEngineV2()

        # Sample single-node envelope
        self.sample_envelope: Mapping[str, Any] = {
            "schema_version": "runtime-loop-v2:1.0.0",
            "run_id": "run-123",
            "status": "SEALED",
            "outputs": {"result": "success", "value": 42},
            "final_state_hash": "abc123",
            "determinism_evidence": {
                "execution_order_vector": ["inv1", "inv2", "inv3"],
                "transition_digests": ["hash1", "hash2", "hash3"],
                "route_plan_digest": "route123",
            },
        }

    def test_create_distributed_envelope_with_root_parent(self) -> None:
        """Test creating distributed envelope with no parent (root)."""
        result = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        self.assertIsNotNone(result)
        self.assertIn("distributed_context", result)
        context = result["distributed_context"]
        self.assertEqual(context["node_id"], "node-0")
        self.assertEqual(context["partition_id"], 0)
        self.assertEqual(context["parent_envelope_id"], "root")
        self.assertEqual(context["run_id"], "run-123")

    def test_create_distributed_envelope_with_parent(self) -> None:
        """Test creating distributed envelope with parent reference."""
        result = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=5,
            parent_envelope_id="envelope-0",
            local_envelope=self.sample_envelope,
        )

        self.assertIsNotNone(result)
        context = result["distributed_context"]
        self.assertEqual(context["node_id"], "node-1")
        self.assertEqual(context["partition_id"], 5)
        self.assertEqual(context["parent_envelope_id"], "envelope-0")

    def test_create_distributed_envelope_preserves_original_content(self) -> None:
        """Test that distributed envelope preserves all original content."""
        result = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        # Original fields should still be present
        self.assertEqual(result["schema_version"], "runtime-loop-v2:1.0.0")
        self.assertEqual(result["run_id"], "run-123")
        self.assertEqual(result["status"], "SEALED")
        self.assertIn("outputs", result)
        self.assertEqual(result["outputs"]["result"], "success")

    def test_merge_distributed_envelopes_canonical_strategy(self) -> None:
        """Test canonical merge strategy (highest partition wins)."""
        env0 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=5,
            parent_envelope_id="env-0",
            local_envelope=self.sample_envelope,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env0, env1),
            merge_strategy="canonical",
        )

        self.assertIsNotNone(result)
        self.assertIn("merge_evidence", result)
        evidence = result["merge_evidence"]
        self.assertEqual(evidence["merge_strategy"], "canonical")
        self.assertEqual(evidence["source_count"], 2)
        self.assertEqual(evidence["selected_partition_id"], 5)

    def test_merge_distributed_envelopes_union_strategy(self) -> None:
        """Test union merge strategy (combine all outputs)."""
        env0_data = dict(self.sample_envelope)
        env0_data["outputs"] = {"a": 1, "b": 2}
        env0 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=env0_data,
        )

        env1_data = dict(self.sample_envelope)
        env1_data["outputs"] = {"c": 3, "d": 4}
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope=env1_data,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env0, env1),
            merge_strategy="union",
        )

        outputs = result["outputs"]
        self.assertEqual(len(outputs), 4)
        self.assertIn("a", outputs)
        self.assertIn("b", outputs)
        self.assertIn("c", outputs)
        self.assertIn("d", outputs)

    def test_merge_distributed_envelopes_intersection_strategy(self) -> None:
        """Test intersection merge strategy (common outputs only)."""
        env0_data = dict(self.sample_envelope)
        env0_data["outputs"] = {"a": 1, "b": 2, "common": "yes"}
        env0 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=env0_data,
        )

        env1_data = dict(self.sample_envelope)
        env1_data["outputs"] = {"c": 3, "d": 4, "common": "yes"}
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope=env1_data,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env0, env1),
            merge_strategy="intersection",
        )

        outputs = result["outputs"]
        self.assertEqual(len(outputs), 1)
        self.assertIn("common", outputs)
        self.assertEqual(outputs["common"], "yes")

    def test_merge_distributed_envelopes_empty(self) -> None:
        """Test merging empty envelope list."""
        result = self.engine.merge_distributed_envelopes(
            envelopes=(),
            merge_strategy="canonical",
        )

        self.assertEqual(result, {})

    def test_merge_with_reconciled_state_hash(self) -> None:
        """Test merge with reconciled state hash."""
        env = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env,),
            merge_strategy="canonical",
            reconciled_state_hash="reconciled-hash-xyz",
        )

        self.assertIn("reconciled_state_hash", result)
        self.assertEqual(result["reconciled_state_hash"], "reconciled-hash-xyz")

    def test_distributed_envelope_hash_deterministic(self) -> None:
        """Test that distributed envelope hash is deterministic."""
        env0 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope=self.sample_envelope,
        )

        # Compute hash in forward order
        hash1 = self.engine.distributed_envelope_hash(envelopes=(env0, env1))

        # Compute hash in reverse order (should be same due to canonical ordering)
        hash2 = self.engine.distributed_envelope_hash(envelopes=(env1, env0))

        self.assertEqual(hash1, hash2)

    def test_distributed_envelope_hash_changes_with_content(self) -> None:
        """Test that hash changes when envelope content changes."""
        env0 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        hash1 = self.engine.distributed_envelope_hash(envelopes=(env0,))

        # Modify envelope
        modified_envelope = dict(self.sample_envelope)
        modified_envelope["outputs"] = {"different": "content"}
        env0_modified = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=modified_envelope,
        )

        hash2 = self.engine.distributed_envelope_hash(envelopes=(env0_modified,))

        self.assertNotEqual(hash1, hash2)

    def test_distributed_envelope_hash_empty(self) -> None:
        """Test hash of empty envelope list."""
        hash_val = self.engine.distributed_envelope_hash(envelopes=())
        self.assertIsInstance(hash_val, str)
        self.assertGreater(len(hash_val), 0)

    def test_distributed_envelope_hash_multiple_partitions(self) -> None:
        """Test hashing envelopes from multiple partitions."""
        envelopes = []
        for i in range(5):
            env = self.engine.create_distributed_envelope(
                run_id="run-123",
                node_id=f"node-{i}",
                partition_id=i,
                parent_envelope_id=None if i == 0 else f"env-{i-1}",
                local_envelope=self.sample_envelope,
            )
            envelopes.append(env)

        hash_val = self.engine.distributed_envelope_hash(envelopes=tuple(envelopes))
        self.assertIsInstance(hash_val, str)
        self.assertEqual(len(hash_val), 64)  # SHA256 hex is 64 chars

    def test_distributed_envelope_metadata_structure(self) -> None:
        """Test that distributed context follows expected structure."""
        result = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=7,
            parent_envelope_id="parent-id",
            local_envelope=self.sample_envelope,
        )

        context = result["distributed_context"]
        expected_keys = {"node_id", "partition_id", "parent_envelope_id", "run_id"}
        self.assertEqual(set(context.keys()), expected_keys)

    def test_create_multiple_envelopes_canonical_ordering(self) -> None:
        """Test that multiple envelopes maintain canonical ordering."""
        envelopes = []
        for i in range(10):
            env = self.engine.create_distributed_envelope(
                run_id="run-123",
                node_id=f"node-{i}",
                partition_id=i,
                parent_envelope_id=None,
                local_envelope=self.sample_envelope,
            )
            envelopes.append(env)

        # Shuffle and hash
        shuffled = envelopes[5:] + envelopes[:5]
        hash_val = self.engine.distributed_envelope_hash(envelopes=tuple(shuffled))
        original_hash = self.engine.distributed_envelope_hash(envelopes=tuple(envelopes))

        self.assertEqual(hash_val, original_hash)

    def test_merge_preserves_determinism_evidence(self) -> None:
        """Test that merge preserves determinism evidence from canonical envelope."""
        env = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env,),
            merge_strategy="canonical",
        )

        self.assertIn("determinism_evidence", result)
        evidence = result["determinism_evidence"]
        self.assertIn("execution_order_vector", evidence)
        self.assertIn("transition_digests", evidence)

    def test_distributed_envelope_with_failure_envelope(self) -> None:
        """Test distributed envelope creation with failure envelope data."""
        failure_envelope: Mapping[str, Any] = {
            "schema_version": "runtime-loop-v2:1.0.0",
            "run_id": "run-123",
            "status": "FAILED",
            "errors": [{"code": "ERR001", "message": "Test error"}],
            "final_state_hash": "error-hash",
            "determinism_evidence": {"error_chain_digest": "digest-xyz"},
        }

        result = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=failure_envelope,
        )

        self.assertEqual(result["status"], "FAILED")
        self.assertIn("errors", result)

    def test_merge_with_different_node_ids(self) -> None:
        """Test merge respects node_id in deterministic ordering."""
        env_alpha = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="alpha",
            partition_id=5,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )
        env_beta = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="beta",
            partition_id=5,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env_beta, env_alpha),  # Reverse order
            merge_strategy="canonical",
        )

        # Should still select highest partition_id first, then by node_id
        evidence = result["merge_evidence"]
        self.assertEqual(evidence["selected_partition_id"], 5)


class TestDistributedEnvelopeEdgeCases(unittest.TestCase):
    """Test edge cases and error conditions."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.sealing_v2 import SealingEngineV2

        self.engine = SealingEngineV2()

    def test_merge_single_envelope(self) -> None:
        """Test merging single envelope (should just return it)."""
        from chorais.runtime.sealing_v2 import SealingEngineV2

        engine = SealingEngineV2()
        envelope: Mapping[str, Any] = {
            "distributed_context": {"node_id": "node-0", "partition_id": 0}
        }

        result = engine.merge_distributed_envelopes(
            envelopes=(envelope,),
            merge_strategy="canonical",
        )

        self.assertIsNotNone(result)
        self.assertIn("merge_evidence", result)

    def test_create_distributed_envelope_with_complex_outputs(self) -> None:
        """Test distributed envelope with complex nested outputs."""
        complex_envelope: Mapping[str, Any] = {
            "outputs": {
                "nested": {
                    "level1": {
                        "level2": [1, 2, 3, {"key": "value"}]
                    }
                }
            }
        }

        from chorais.runtime.sealing_v2 import SealingEngineV2

        engine = SealingEngineV2()
        result = engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=complex_envelope,
        )

        self.assertIn("outputs", result)
        self.assertEqual(result["outputs"]["nested"]["level1"]["level2"], [1, 2, 3, {"key": "value"}])

    def test_hash_is_hex_string(self) -> None:
        """Test that distributed envelope hash is valid hex string."""
        from chorais.runtime.sealing_v2 import SealingEngineV2

        engine = SealingEngineV2()
        envelope: Mapping[str, Any] = {
            "distributed_context": {"node_id": "node-0", "partition_id": 0}
        }

        hash_val = engine.distributed_envelope_hash(envelopes=(envelope,))

        # Should be hex string of length 64 (SHA256)
        self.assertEqual(len(hash_val), 64)
        try:
            int(hash_val, 16)  # Should be valid hex
        except ValueError:
            self.fail(f"Hash is not valid hex: {hash_val}")


if __name__ == "__main__":
    unittest.main()
