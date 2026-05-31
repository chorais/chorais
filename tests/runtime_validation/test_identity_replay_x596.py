from __future__ import annotations

from dataclasses import replace
import unittest

import tests.runtime_validation.test_replay_harness_x593 as replay_harness_fixture

from chorais.runtime.replay_contract import (
    CanonicalTimestamp,
    ExecutionIdentityEvent,
    IdentityChain,
    IdentityRef,
    OwnershipEvent,
    ProviderSimulationEvent,
    ProviderSimulationPlan,
    ReplayMismatchDomain,
)
from chorais.runtime.replay_harness import replay_scena


class TestIdentityReplayX596(unittest.TestCase):
    def _context_and_provenance(self):
        fixture = replay_harness_fixture.TestReplayHarnessX593()
        context = fixture._context()
        provenance = fixture._baseline_provenance()
        return context, provenance

    def test_positive_identity_replay_multiple_transitions(self) -> None:
        context, original = self._context_and_provenance()

        identity_chain = IdentityChain(
            initiator_identity=IdentityRef(id="user.alex", type="user"),
            ownership_events=[
                OwnershipEvent(
                    at=CanonicalTimestamp("2026-01-01T00:00:00Z"),
                    from_identity=None,
                    to_identity=IdentityRef(id="user.ops", type="user"),
                    reason="ownership_transfer",
                ),
                OwnershipEvent(
                    at=CanonicalTimestamp("2026-01-01T00:00:02Z"),
                    from_identity=IdentityRef(id="user.ops", type="user"),
                    to_identity=IdentityRef(id="user.audit", type="user"),
                    reason="ownership_transfer",
                ),
            ],
            execution_identity_events=[
                ExecutionIdentityEvent(
                    at=CanonicalTimestamp("2026-01-01T00:00:01Z"),
                    identity=IdentityRef(id="svc.runtime.ops", type="service"),
                    scope="scena",
                    reason="ownership_transfer",
                ),
                ExecutionIdentityEvent(
                    at=CanonicalTimestamp("2026-01-01T00:00:03Z"),
                    identity=IdentityRef(id="svc.runtime.audit", type="service"),
                    scope="assembly",
                    reason="execution_shift",
                ),
            ],
        )
        context = replace(context, identity_chain=identity_chain)
        original = replace(original, identity_chain=identity_chain)

        replay_result, replay_provenance, report = replay_scena(context, original)
        self.assertTrue(report.equivalent)
        self.assertEqual(replay_provenance.identity_chain, identity_chain)
        self.assertGreaterEqual(report.confidence.score, 0.90)
        self.assertEqual(replay_result.audit_record.identity.initiator_identity, "user.alex")

    def test_negative_identity_chain_mismatches(self) -> None:
        context, original = self._context_and_provenance()

        mutated_ownership = replace(
            original,
            identity_chain=replace(
                original.identity_chain,
                ownership_events=[
                    replace(
                        original.identity_chain.ownership_events[0],
                        to_identity=IdentityRef(id="user.other", type="user"),
                    )
                ],
            ),
        )
        _, _, ownership_report = replay_scena(context, mutated_ownership)
        self.assertFalse(ownership_report.equivalent)
        self.assertTrue(any(m.domain == ReplayMismatchDomain.IDENTITY_CHAIN for m in ownership_report.mismatches))

        mutated_execution = replace(
            original,
            identity_chain=replace(
                original.identity_chain,
                execution_identity_events=[
                    replace(
                        original.identity_chain.execution_identity_events[0],
                        identity=IdentityRef(id="svc.runtime.other", type="service"),
                    )
                ],
            ),
        )
        _, _, execution_report = replay_scena(context, mutated_execution)
        self.assertFalse(execution_report.equivalent)

        removed_event = replace(
            original,
            identity_chain=replace(original.identity_chain, execution_identity_events=[]),
        )
        _, _, removed_report = replay_scena(context, removed_event)
        self.assertFalse(removed_report.equivalent)

        added_event = replace(
            original,
            identity_chain=replace(
                original.identity_chain,
                execution_identity_events=[
                    *original.identity_chain.execution_identity_events,
                    ExecutionIdentityEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:10Z"),
                        identity=IdentityRef(id="svc.runtime.extra", type="service"),
                        scope="sub_assembly",
                        reason="extra",
                    ),
                ],
            ),
        )
        _, _, added_report = replay_scena(context, added_event)
        self.assertFalse(added_report.equivalent)

        scope_changed = replace(
            original,
            identity_chain=replace(
                original.identity_chain,
                execution_identity_events=[
                    replace(original.identity_chain.execution_identity_events[0], scope="assembly")
                ],
            ),
        )
        _, _, scope_report = replay_scena(context, scope_changed)
        self.assertFalse(scope_report.equivalent)
        self.assertLess(scope_report.confidence.score, 0.90)

    def test_identity_drift_restart_and_lowering_reproduced(self) -> None:
        context, original = self._context_and_provenance()

        drift_chain = IdentityChain(
            initiator_identity=context.identity_chain.initiator_identity,
            ownership_events=[
                replace(context.identity_chain.ownership_events[0], reason="owner_inactive")
            ],
            execution_identity_events=[
                replace(context.identity_chain.execution_identity_events[0], reason="identity_invalid")
            ],
        )
        context = replace(
            context,
            identity_chain=drift_chain,
            scena_snapshot=replace(
                context.scena_snapshot,
                permission_drift_detected=True,
                restart_count=1,
                lowered=True,
            ),
            simulation_plan=replace(
                context.simulation_plan,
                provider_simulation=ProviderSimulationPlan(
                    events=[ProviderSimulationEvent(at_attempt=1, outcome="success")]
                ),
            ),
        )
        original = replace(original, identity_chain=drift_chain)

        replay_result, _, report = replay_scena(context, original)
        codes = {diag.code for diag in replay_result.diagnostics}
        stages = {decision.stage for decision in replay_result.governance_decisions.decisions}

        self.assertIn("RESTART_AUTHORIZATION_LEVEL_CHANGED", codes)
        self.assertIn("drift_decision", stages)
        self.assertIn("lowering_decision", stages)
        self.assertFalse(report.equivalent)
        self.assertLess(report.confidence.score, 0.90)


if __name__ == "__main__":
    unittest.main()
