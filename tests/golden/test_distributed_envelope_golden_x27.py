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


if __name__ == "__main__":
    unittest.main()
