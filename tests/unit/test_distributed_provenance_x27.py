"""
Unit tests for distributed provenance (CEIT-2.7.0 Phase 1).

Tests the two new distributed functions added to provenance_chain:
- merge_distributed_provenance_bundles()
- distributed_provenance_hash()
"""

from __future__ import annotations

import unittest
from typing import Any


class TestDistributedProvenanceX27(unittest.TestCase):
    """Test suite for distributed provenance merging."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.replay_contract import (
            CanonicalTimestamp,
            ExecutionIdentityEvent,
            GovernanceDecision,
            GovernanceDecisionChain,
            IdentityChain,
            IdentityRef,
            LoweringEvent,
            LoweringEventChain,
            OperationalEvent,
            OperationalEventChain,
            ProviderSelectionChain,
            ProvenanceBundle,
            RestartEventChain,
            ScenaOutcome,
        )
        from chorais.runtime.provenance_chain import (
            merge_distributed_provenance_bundles,
            distributed_provenance_hash,
        )

        self.merge_bundles = merge_distributed_provenance_bundles
        self.hash_bundles = distributed_provenance_hash

        # Create sample bundles for testing
        ts = CanonicalTimestamp("2026-01-01T00:00:00Z")
        
        self.sample_bundle = ProvenanceBundle(
            identity_chain=IdentityChain(
                initiator_identity=IdentityRef(id="user-123", type="user"),
                ownership_events=(),
                execution_identity_events=(),
            ),
            governance_chain=GovernanceDecisionChain(
                decisions=(
                    GovernanceDecision(
                        at=ts,
                        stage="admissibility",
                        decision="allow",
                        reason="all_checks_passed",
                        diagnostics=(),
                    ),
                )
            ),
            operational_chain=OperationalEventChain(
                events=(
                    OperationalEvent(
                        at=ts,
                        kind="execution",
                        details="normal_flow",
                    ),
                )
            ),
            restart_chain=RestartEventChain(events=()),
            lowering_chain=LoweringEventChain(events=()),
            provider_chain=ProviderSelectionChain(events=()),
            final_outcome=ScenaOutcome.SUCCESS,
        )

    def test_merge_distributed_bundles_single_bundle(self) -> None:
        """Test merging single provenance bundle."""
        from chorais.runtime.replay_contract import ScenaOutcome

        bundles = {"0": self.sample_bundle}
        
        result = self.merge_bundles(bundles, merge_strategy="canonical")
        
        self.assertIsNotNone(result)
        self.assertEqual(result.final_outcome, ScenaOutcome.SUCCESS)
        self.assertEqual(result.identity_chain.initiator_identity.id, "user-123")

    def test_merge_distributed_bundles_multiple_canonical(self) -> None:
        """Test canonical merge strategy with multiple bundles."""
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
                initiator_identity=IdentityRef(id="user-2", type="user"),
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
        result = self.merge_bundles(bundles, merge_strategy="canonical")

        # Should select highest partition_id (1)
        self.assertEqual(result.identity_chain.initiator_identity.id, "user-2")

    def test_merge_distributed_bundles_consensus_strategy(self) -> None:
        """Test consensus merge strategy (all decisions included)."""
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
                initiator_identity=IdentityRef(id="user-2", type="user"),
                ownership_events=(),
                execution_identity_events=(),
            ),
            governance_chain=GovernanceDecisionChain(
                decisions=(
                    GovernanceDecision(
                        at=ts,
                        stage="stage2",
                        decision="deny",
                        reason="test",
                        diagnostics=(),
                    ),
                )
            ),
            operational_chain=OperationalEventChain(events=()),
            restart_chain=RestartEventChain(events=()),
            lowering_chain=LoweringEventChain(events=()),
            provider_chain=ProviderSelectionChain(events=()),
            final_outcome=ScenaOutcome.FAILED,
        )

        bundles = {"0": bundle1, "1": bundle2}
        result = self.merge_bundles(bundles, merge_strategy="consensus")

        # Should include both decisions
        decisions = result.governance_chain.decisions
        self.assertGreaterEqual(len(decisions), 2)

    def test_merge_empty_bundles(self) -> None:
        """Test merging empty bundle dict."""
        from chorais.runtime.replay_contract import ScenaOutcome

        bundles: dict[str, Any] = {}
        result = self.merge_bundles(bundles, merge_strategy="canonical")

        self.assertIsNotNone(result)
        self.assertEqual(result.final_outcome, ScenaOutcome.SUCCESS)

    def test_distributed_provenance_hash_deterministic(self) -> None:
        """Test that provenance hash is deterministic across orderings."""
        bundles = {
            "0": self.sample_bundle,
            "1": self.sample_bundle,
            "2": self.sample_bundle,
        }

        # Hash in forward order
        hash1 = self.hash_bundles(bundles)

        # Hash same bundles but in different dict order (Python dicts preserve insertion order,
        # so create a new dict with different insertion order)
        bundles_reversed = {"2": self.sample_bundle, "1": self.sample_bundle, "0": self.sample_bundle}
        hash2 = self.hash_bundles(bundles_reversed)

        # Should be same due to canonical ordering
        self.assertEqual(hash1, hash2)

    def test_distributed_provenance_hash_changes_with_content(self) -> None:
        """Test that hash changes when bundle content changes."""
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
                        reason="test1",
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
                        stage="stage1",
                        decision="allow",
                        reason="test2",  # Different reason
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

        hash1 = self.hash_bundles({"0": bundle1})
        hash2 = self.hash_bundles({"0": bundle2})

        self.assertNotEqual(hash1, hash2)

    def test_distributed_provenance_hash_empty(self) -> None:
        """Test hash of empty bundle dict."""
        bundles: dict[str, Any] = {}
        hash_val = self.hash_bundles(bundles)

        self.assertIsInstance(hash_val, str)
        self.assertGreater(len(hash_val), 0)

    def test_distributed_provenance_hash_is_hex(self) -> None:
        """Test that hash is valid hex string."""
        bundles = {"0": self.sample_bundle}
        hash_val = self.hash_bundles(bundles)

        # Should be hex string of length 64 (SHA256)
        self.assertEqual(len(hash_val), 64)
        try:
            int(hash_val, 16)  # Should be valid hex
        except ValueError:
            self.fail(f"Hash is not valid hex: {hash_val}")

    def test_merge_preserves_outcome(self) -> None:
        """Test that merge preserves final outcome from selected bundle."""
        from chorais.runtime.replay_contract import ScenaOutcome

        bundles = {"0": self.sample_bundle}
        result = self.merge_bundles(bundles, merge_strategy="canonical")

        self.assertEqual(result.final_outcome, ScenaOutcome.SUCCESS)

    def test_merge_multiple_governance_decisions(self) -> None:
        """Test merging bundles with multiple governance decisions."""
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

        ts1 = CanonicalTimestamp("2026-01-01T00:00:00Z")
        ts2 = CanonicalTimestamp("2026-01-01T00:00:01Z")
        
        bundle1 = ProvenanceBundle(
            identity_chain=IdentityChain(
                initiator_identity=IdentityRef(id="user", type="user"),
                ownership_events=(),
                execution_identity_events=(),
            ),
            governance_chain=GovernanceDecisionChain(
                decisions=(
                    GovernanceDecision(
                        at=ts1,
                        stage="stage1",
                        decision="allow",
                        reason="test",
                        diagnostics=(),
                    ),
                    GovernanceDecision(
                        at=ts2,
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

        bundles = {"0": bundle1}
        result = self.merge_bundles(bundles, merge_strategy="canonical")

        decisions = result.governance_chain.decisions
        self.assertEqual(len(decisions), 2)


if __name__ == "__main__":
    unittest.main()
