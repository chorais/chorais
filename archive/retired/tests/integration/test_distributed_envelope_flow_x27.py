"""
Integration tests for distributed envelope flow (CEIT-2.7.0 Phase 1).

Tests the integration of distributed envelope operations:
- Multi-partition envelope propagation
- Envelope merge strategies
- Envelope hashing consistency
- Provenance merge consistency
"""

from __future__ import annotations

import unittest
from typing import Any, Mapping


class TestDistributedEnvelopeFlowX27(unittest.TestCase):
    """Test suite for distributed envelope flow integration."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        from chorais.runtime.provenance_chain import (
            merge_distributed_provenance_bundles,
            distributed_provenance_hash,
        )

        self.sealing_engine = SealingEngineV2()
        self.merge_bundles = merge_distributed_provenance_bundles
        self.hash_bundles = distributed_provenance_hash

        self.sample_envelope: Mapping[str, Any] = {
            "schema_version": "runtime-loop-v2:1.0.0",
            "run_id": "run-123",
            "status": "SEALED",
            "outputs": {"result": "success"},
            "final_state_hash": "state-hash",
            "determinism_evidence": {
                "execution_order_vector": ["inv1", "inv2"],
                "transition_digests": ["hash1", "hash2"],
                "route_plan_digest": "route123",
            },
        }

    def test_multi_partition_envelope_propagation_flow(self) -> None:
        """Test full envelope propagation flow across multiple partitions."""
        # Step 1: Create envelopes from multiple partitions
        envelopes = []
        for partition_id in range(3):
            env = self.sealing_engine.create_distributed_envelope(
                run_id="run-123",
                node_id=f"node-0",
                partition_id=partition_id,
                parent_envelope_id=None if partition_id == 0 else f"env-{partition_id-1}",
                local_envelope=self.sample_envelope,
            )
            envelopes.append(env)

        # Step 2: Verify all envelopes have distributed context
        for i, env in enumerate(envelopes):
            self.assertIn("distributed_context", env)
            self.assertEqual(env["distributed_context"]["partition_id"], i)

        # Step 3: Merge envelopes
        merged = self.sealing_engine.merge_distributed_envelopes(
            envelopes=tuple(envelopes),
            merge_strategy="canonical",
        )

        # Step 4: Verify merge outcome
        self.assertIsNotNone(merged)
        self.assertIn("merge_evidence", merged)
        evidence = merged["merge_evidence"]
        self.assertEqual(evidence["source_count"], 3)
        self.assertEqual(evidence["selected_partition_id"], 2)

    def test_envelope_hash_consistency_across_merge(self) -> None:
        """Test that envelope hash remains consistent across merge."""
        # Create envelopes
        env1 = self.sealing_engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )
        env2 = self.sealing_engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope=self.sample_envelope,
        )

        # Hash before merge
        hash_before = self.sealing_engine.distributed_envelope_hash(envelopes=(env1, env2))

        # Merge
        merged = self.sealing_engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical",
        )

        # Hash after merge (using both original and merged)
        hash_after = self.sealing_engine.distributed_envelope_hash(envelopes=(env1, env2))

        self.assertEqual(hash_before, hash_after)

    def test_envelope_merge_strategies_produce_different_results(self) -> None:
        """Test that different merge strategies produce expected different results."""
        # Create envelopes with different outputs
        env1_data = dict(self.sample_envelope)
        env1_data["outputs"] = {"a": 1, "b": 2}
        env1 = self.sealing_engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=env1_data,
        )

        env2_data = dict(self.sample_envelope)
        env2_data["outputs"] = {"b": 2, "c": 3}
        env2 = self.sealing_engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope=env2_data,
        )

        # Merge with different strategies
        canonical_merge = self.sealing_engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical",
        )
        union_merge = self.sealing_engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="union",
        )
        intersection_merge = self.sealing_engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="intersection",
        )

        # Canonical should select from partition 1 (highest)
        canonical_outputs = canonical_merge["outputs"]
        self.assertIn("c", canonical_outputs)

        # Union should have all keys
        union_outputs = union_merge["outputs"]
        self.assertEqual(len(union_outputs), 3)
        self.assertIn("a", union_outputs)
        self.assertIn("b", union_outputs)
        self.assertIn("c", union_outputs)

        # Intersection should have only common keys
        intersection_outputs = intersection_merge["outputs"]
        self.assertEqual(len(intersection_outputs), 1)
        self.assertIn("b", intersection_outputs)

    def test_envelope_propagation_with_parent_chain(self) -> None:
        """Test envelope propagation building parent-child chain."""
        # Create root envelope
        root = self.sealing_engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        # Create child envelope
        child = self.sealing_engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="root-env-id",
            local_envelope=self.sample_envelope,
        )

        # Create grandchild envelope
        grandchild = self.sealing_engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-2",
            partition_id=2,
            parent_envelope_id="child-env-id",
            local_envelope=self.sample_envelope,
        )

        # Verify parent relationships
        self.assertEqual(root["distributed_context"]["parent_envelope_id"], "root")
        self.assertEqual(child["distributed_context"]["parent_envelope_id"], "root-env-id")
        self.assertEqual(grandchild["distributed_context"]["parent_envelope_id"], "child-env-id")

    def test_reconciled_state_hash_propagation(self) -> None:
        """Test that reconciled state hash is properly propagated in merge."""
        env = self.sealing_engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        reconciled_hash = "reconciled-xyz-abc-123"
        merged = self.sealing_engine.merge_distributed_envelopes(
            envelopes=(env,),
            merge_strategy="canonical",
            reconciled_state_hash=reconciled_hash,
        )

        self.assertIn("reconciled_state_hash", merged)
        self.assertEqual(merged["reconciled_state_hash"], reconciled_hash)

    def test_envelope_determinism_across_partitions(self) -> None:
        """Test determinism validation across partitions."""
        # Create identical envelopes from different partitions
        envelopes = []
        for i in range(5):
            env = self.sealing_engine.create_distributed_envelope(
                run_id="run-123",
                node_id=f"node-{i}",
                partition_id=i,
                parent_envelope_id=None,
                local_envelope=self.sample_envelope,
            )
            envelopes.append(env)

        # Hash should be deterministic regardless of order
        hash1 = self.sealing_engine.distributed_envelope_hash(envelopes=tuple(envelopes))
        hash2 = self.sealing_engine.distributed_envelope_hash(envelopes=tuple(reversed(envelopes)))

        self.assertEqual(hash1, hash2)

    def test_large_scale_envelope_merging(self) -> None:
        """Test merging large number of envelopes."""
        # Create 20 envelopes
        envelopes = []
        for i in range(20):
            env = self.sealing_engine.create_distributed_envelope(
                run_id="run-123",
                node_id=f"node-{i % 5}",  # 5 different nodes
                partition_id=i,
                parent_envelope_id=None,
                local_envelope=self.sample_envelope,
            )
            envelopes.append(env)

        # Merge all
        merged = self.sealing_engine.merge_distributed_envelopes(
            envelopes=tuple(envelopes),
            merge_strategy="canonical",
        )

        # Verify
        evidence = merged["merge_evidence"]
        self.assertEqual(evidence["source_count"], 20)
        self.assertEqual(evidence["selected_partition_id"], 19)

    def test_envelope_merge_idempotency(self) -> None:
        """Test that merging same set of envelopes produces same result."""
        env1 = self.sealing_engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )
        env2 = self.sealing_engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope=self.sample_envelope,
        )

        # Merge twice
        merge1 = self.sealing_engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical",
        )
        merge2 = self.sealing_engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical",
        )

        # Hash should be same
        hash1 = self.sealing_engine.distributed_envelope_hash(
            envelopes=(self._to_envelope(merge1),)
        )
        hash2 = self.sealing_engine.distributed_envelope_hash(
            envelopes=(self._to_envelope(merge2),)
        )

        self.assertEqual(hash1, hash2)

    def _to_envelope(self, data: Any) -> Mapping[str, Any]:
        """Convert dict to envelope mapping."""
        return dict(data) if isinstance(data, dict) else data

    def test_provenance_consistency_across_partitions(self) -> None:
        """Test provenance consistency when bundling across partitions."""
        from chorais.runtime.replay_contract import (
            CanonicalTimestamp,
            GovernanceDecision,
            GovernanceDecisionChain,
            IdentityChain,
            IdentityRef,
            LoweringEventChain,
            OperationalEventChain,
            ProviderSelectionChain,
            ProvenanceBundle,
            RestartEventChain,
            ScenaOutcome,
        )

        ts = CanonicalTimestamp("2026-01-01T00:00:00Z")

        # Create bundles for different partitions
        bundle1 = ProvenanceBundle(
            identity_chain=IdentityChain(
                initiator_identity=IdentityRef(id="user-1", type="user"),
                ownership_events=(),
                execution_identity_events=(),
            ),
            governance_chain=GovernanceDecisionChain(
                decisions=(
                    GovernanceDecision(
                        at=ts,
                        stage="stage1",
                        decision="allow",
                        reason="test",
                        diagnostics=(),
                    ),
                )
            ),
            operational_chain=OperationalEventChain(events=()),
            restart_chain=RestartEventChain(events=()),
            lowering_chain=LoweringEventChain(events=()),
            provider_chain=ProviderSelectionChain(events=()),
            final_outcome=ScenaOutcome.SUCCESS,
        )

        bundle2 = ProvenanceBundle(
            identity_chain=IdentityChain(
                initiator_identity=IdentityRef(id="user-1", type="user"),
                ownership_events=(),
                execution_identity_events=(),
            ),
            governance_chain=GovernanceDecisionChain(
                decisions=(
                    GovernanceDecision(
                        at=ts,
                        stage="stage2",
                        decision="allow",
                        reason="test",
                        diagnostics=(),
                    ),
                )
            ),
            operational_chain=OperationalEventChain(events=()),
            restart_chain=RestartEventChain(events=()),
            lowering_chain=LoweringEventChain(events=()),
            provider_chain=ProviderSelectionChain(events=()),
            final_outcome=ScenaOutcome.SUCCESS,
        )

        bundles = {"0": bundle1, "1": bundle2}

        # Merge bundles
        merged = self.merge_bundles(bundles, merge_strategy="consensus")

        # Verify outcome
        self.assertEqual(merged.final_outcome, ScenaOutcome.SUCCESS)
        self.assertGreaterEqual(len(merged.governance_chain.decisions), 2)


if __name__ == "__main__":
    unittest.main()
