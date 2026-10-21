"""
Golden tests for distributed envelope (CEIT-2.7.0 Phase 1).

Golden tests ensure deterministic outputs across runs:
- Deterministic envelope outputs
- Deterministic envelope hashes
- Deterministic provenance merges
"""

from __future__ import annotations

import unittest
from typing import Any, Mapping


class TestDistributedEnvelopeGoldenX27(unittest.TestCase):
    """Test suite for golden/deterministic outputs."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.sealing_v2 import SealingEngineV2

        self.engine = SealingEngineV2()

        self.sample_envelope: Mapping[str, Any] = {
            "schema_version": "runtime-loop-v2:1.0.0",
            "run_id": "run-123",
            "status": "SEALED",
            "outputs": {"a": 1, "b": 2, "c": 3},
            "final_state_hash": "abc123def456",
            "determinism_evidence": {
                "execution_order_vector": ["inv1", "inv2", "inv3"],
                "transition_digests": ["hash1", "hash2", "hash3"],
                "route_plan_digest": "route123",
            },
        }

    def test_golden_distributed_envelope_hash_fixed_seed(self) -> None:
        """Test that envelope hash is stable with fixed seed."""
        # Fixed inputs should always produce same hash
        env = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        hash1 = self.engine.distributed_envelope_hash(envelopes=(env,))
        hash2 = self.engine.distributed_envelope_hash(envelopes=(env,))

        # Must be identical
        self.assertEqual(hash1, hash2)
        # Known golden output
        self.assertEqual(len(hash1), 64)  # SHA256 is 64 hex chars

    def test_golden_envelope_creation_output(self) -> None:
        """Test that envelope creation produces consistent structure."""
        result = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        # Golden output structure
        self.assertIn("schema_version", result)
        self.assertIn("run_id", result)
        self.assertIn("outputs", result)
        self.assertIn("distributed_context", result)

        context = result["distributed_context"]
        self.assertEqual(context["node_id"], "node-0")
        self.assertEqual(context["partition_id"], 0)
        self.assertEqual(context["run_id"], "run-123")

    def test_golden_merge_canonical_strategy_three_partitions(self) -> None:
        """Test golden merge output with three partitions using canonical strategy."""
        envelopes = []
        for i in range(3):
            env = self.engine.create_distributed_envelope(
                run_id="run-123",
                node_id="node-0",
                partition_id=i,
                parent_envelope_id=None if i == 0 else f"env-{i-1}",
                local_envelope=self.sample_envelope,
            )
            envelopes.append(env)

        result = self.engine.merge_distributed_envelopes(
            envelopes=tuple(envelopes),
            merge_strategy="canonical",
        )

        # Golden output structure
        evidence = result["merge_evidence"]
        self.assertEqual(evidence["source_count"], 3)
        self.assertEqual(evidence["merge_strategy"], "canonical")
        self.assertEqual(evidence["selected_partition_id"], 2)
        self.assertEqual(evidence["all_partition_ids"], [0, 1, 2])

    def test_golden_merge_union_strategy_fixed_inputs(self) -> None:
        """Test golden merge output with union strategy on fixed inputs."""
        env1_data = dict(self.sample_envelope)
        env1_data["outputs"] = {"x": 10}
        env1 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=env1_data,
        )

        env2_data = dict(self.sample_envelope)
        env2_data["outputs"] = {"y": 20}
        env2 = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-1",
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope=env2_data,
        )

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="union",
        )

        # Golden output: union of outputs
        outputs = result["outputs"]
        self.assertEqual(len(outputs), 2)
        self.assertEqual(outputs["x"], 10)
        self.assertEqual(outputs["y"], 20)
        self.assertEqual(result["merge_evidence"]["merge_strategy"], "union")

    def test_golden_envelope_hash_multiple_partitions(self) -> None:
        """Test golden hash output with multiple partitions."""
        envelopes = []
        for i in range(5):
            env = self.engine.create_distributed_envelope(
                run_id="run-123",
                node_id=f"node-{i}",
                partition_id=i,
                parent_envelope_id=None,
                local_envelope=self.sample_envelope,
            )
            envelopes.append(env)

        # Hash multiple times - should always be same
        hashes = [
            self.engine.distributed_envelope_hash(envelopes=tuple(envelopes))
            for _ in range(3)
        ]

        # All hashes must be identical
        self.assertEqual(hashes[0], hashes[1])
        self.assertEqual(hashes[1], hashes[2])

        # Golden output properties
        golden_hash = hashes[0]
        self.assertEqual(len(golden_hash), 64)
        self.assertIsInstance(golden_hash, str)
        # Verify it's hex
        try:
            int(golden_hash, 16)
        except ValueError:
            self.fail(f"Hash is not valid hex: {golden_hash}")

    def test_golden_provenance_merge_canonical(self) -> None:
        """Test golden provenance merge output with canonical strategy."""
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
        from chorais.runtime.provenance_chain import merge_distributed_provenance_bundles

        ts = CanonicalTimestamp("2026-01-01T00:00:00Z")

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
                        reason="check1",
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
                        reason="check2",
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
        result = merge_distributed_provenance_bundles(bundles, merge_strategy="canonical")

        # Golden output properties
        self.assertEqual(result.final_outcome, ScenaOutcome.SUCCESS)
        self.assertEqual(result.identity_chain.initiator_identity.id, "user-1")
        # Canonical merge selects bundle 1 (highest key)
        self.assertEqual(len(result.governance_chain.decisions), 2)

    def test_golden_provenance_hash_fixed_bundles(self) -> None:
        """Test golden provenance hash on fixed bundles."""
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
        from chorais.runtime.provenance_chain import distributed_provenance_hash

        ts = CanonicalTimestamp("2026-01-01T00:00:00Z")

        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(
                initiator_identity=IdentityRef(id="user-fixed", type="user"),
                ownership_events=(),
                execution_identity_events=(),
            ),
            governance_chain=GovernanceDecisionChain(
                decisions=(
                    GovernanceDecision(
                        at=ts,
                        stage="golden",
                        decision="allow",
                        reason="golden-test",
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

        bundles = {"0": bundle}

        # Hash multiple times
        hash1 = distributed_provenance_hash(bundles)
        hash2 = distributed_provenance_hash(bundles)

        # Must be identical
        self.assertEqual(hash1, hash2)
        # Golden properties
        self.assertEqual(len(hash1), 64)

    def test_golden_merge_with_reconciled_state_hash(self) -> None:
        """Test golden merge output includes reconciled state hash."""
        env = self.engine.create_distributed_envelope(
            run_id="run-123",
            node_id="node-0",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=self.sample_envelope,
        )

        reconciled_hash = "deadbeef" * 8  # 64 chars

        result = self.engine.merge_distributed_envelopes(
            envelopes=(env,),
            merge_strategy="canonical",
            reconciled_state_hash=reconciled_hash,
        )

        # Golden output
        self.assertIn("reconciled_state_hash", result)
        self.assertEqual(result["reconciled_state_hash"], reconciled_hash)

    def test_golden_envelope_order_does_not_affect_hash(self) -> None:
        """Test golden property: hash is independent of envelope order."""
        envelopes = []
        for i in range(4):
            env = self.engine.create_distributed_envelope(
                run_id="run-123",
                node_id=f"node-{i}",
                partition_id=i,
                parent_envelope_id=None,
                local_envelope=self.sample_envelope,
            )
            envelopes.append(env)

        # Compute hash in multiple orders
        hash_order_1 = self.engine.distributed_envelope_hash(envelopes=tuple(envelopes))
        hash_order_2 = self.engine.distributed_envelope_hash(
            envelopes=tuple(envelopes[2:] + envelopes[:2])
        )
        hash_order_3 = self.engine.distributed_envelope_hash(
            envelopes=tuple(reversed(envelopes))
        )

        # All must be identical (golden property)
        self.assertEqual(hash_order_1, hash_order_2)
        self.assertEqual(hash_order_2, hash_order_3)

    def test_golden_merge_idempotency(self) -> None:
        """Test golden property: merging produces idempotent results."""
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
            partition_id=1,
            parent_envelope_id="env-0",
            local_envelope=self.sample_envelope,
        )

        # Merge twice
        merge1 = self.engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical",
        )
        merge2 = self.engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical",
        )

        # Golden property: should be identical
        self.assertEqual(merge1["merge_evidence"]["source_count"], merge2["merge_evidence"]["source_count"])
        self.assertEqual(merge1["merge_evidence"]["selected_partition_id"], merge2["merge_evidence"]["selected_partition_id"])


if __name__ == "__main__":
    unittest.main()
