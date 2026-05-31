from __future__ import annotations

from dataclasses import replace
import unittest

import tests.runtime_validation.test_replay_harness_x593 as replay_harness_fixture

from chorais.runtime.replay_contract import (
    CanonicalTimestamp,
    LoweringEvent,
    LoweringEventChain,
    ProviderSimulationEvent,
    ProviderSimulationPlan,
    ReplayMismatchDomain,
    RestartEvent,
    RestartEventChain,
)
from chorais.runtime.replay_harness import replay_scena


class TestRestartLoweringReplayX597(unittest.TestCase):
    def _context_and_provenance(self):
        fixture = replay_harness_fixture.TestReplayHarnessX593()
        return fixture._context(), fixture._baseline_provenance()

    def test_positive_one_restart_no_lowering(self) -> None:
        context, original = self._context_and_provenance()
        context = replace(context, scena_snapshot=replace(context.scena_snapshot, restart_count=1, lowered=False))
        original = replace(
            original,
            restart_chain=RestartEventChain(
                events=[
                    RestartEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:07Z"),
                        reason="restart_triggered",
                        authorization_level_changed=False,
                        details="{}",
                    )
                ]
            ),
            lowering_chain=LoweringEventChain(events=[]),
        )

        _, _, report = replay_scena(context, original)
        self.assertTrue(report.equivalent)
        self.assertGreaterEqual(report.confidence.score, 0.90)

    def test_positive_multiple_restarts(self) -> None:
        context, original = self._context_and_provenance()
        context = replace(context, scena_snapshot=replace(context.scena_snapshot, restart_count=2, lowered=False))
        original = replace(
            original,
            restart_chain=RestartEventChain(
                events=[
                    RestartEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:07Z"),
                        reason="restart_triggered",
                        authorization_level_changed=False,
                        details="{}",
                    ),
                    RestartEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:08Z"),
                        reason="restart_triggered",
                        authorization_level_changed=False,
                        details="{}",
                    ),
                ]
            ),
            lowering_chain=LoweringEventChain(events=[]),
        )

        _, replay_provenance, report = replay_scena(context, original)
        self.assertTrue(report.equivalent)
        self.assertEqual(len(replay_provenance.restart_chain.events), 2)

    def test_positive_lowering_due_permission_drift(self) -> None:
        context, original = self._context_and_provenance()
        context = replace(
            context,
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

        _, replay_provenance, _ = replay_scena(context, original)
        _, _, report = replay_scena(context, replay_provenance)
        self.assertTrue(report.equivalent)
        self.assertGreaterEqual(report.confidence.score, 0.70)

    def test_positive_restart_and_lowering_combination(self) -> None:
        context, original = self._context_and_provenance()
        context = replace(
            context,
            scena_snapshot=replace(context.scena_snapshot, restart_count=2, lowered=True),
            simulation_plan=replace(
                context.simulation_plan,
                provider_simulation=ProviderSimulationPlan(
                    events=[ProviderSimulationEvent(at_attempt=1, outcome="success")]
                ),
            ),
        )
        _, replay_provenance, _ = replay_scena(context, original)
        _, _, report = replay_scena(context, replay_provenance)
        self.assertTrue(report.equivalent)

    def test_negative_restart_authorization_flag_mismatch(self) -> None:
        context, original = self._context_and_provenance()
        context = replace(context, scena_snapshot=replace(context.scena_snapshot, restart_count=1, lowered=False))
        original = replace(
            original,
            restart_chain=RestartEventChain(
                events=[
                    RestartEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:07Z"),
                        reason="restart_triggered",
                        authorization_level_changed=True,
                        details="{}",
                    )
                ]
            ),
            lowering_chain=LoweringEventChain(events=[]),
        )

        _, _, report = replay_scena(context, original)
        self.assertFalse(report.equivalent)
        self.assertTrue(any(m.domain == ReplayMismatchDomain.GOVERNANCE_DECISION for m in report.mismatches))

    def test_negative_missing_or_extra_or_changed_lowering(self) -> None:
        context, original = self._context_and_provenance()

        missing_lowering_original = replace(original, lowering_chain=LoweringEventChain(events=[]))
        _, _, missing_report = replay_scena(context, missing_lowering_original)
        self.assertFalse(missing_report.equivalent)

        extra_lowering_original = replace(
            original,
            lowering_chain=LoweringEventChain(
                events=[
                    original.lowering_chain.events[0],
                    LoweringEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:09Z"),
                        from_level="runtime_lowered",
                        to_level="runtime_lowered",
                        reason="extra",
                    ),
                ]
            ),
        )
        _, _, extra_report = replay_scena(context, extra_lowering_original)
        self.assertFalse(extra_report.equivalent)

        changed_levels_original = replace(
            original,
            lowering_chain=LoweringEventChain(
                events=[
                    replace(
                        original.lowering_chain.events[0],
                        from_level="runtime_active",
                        to_level="runtime_blocked",
                    )
                ]
            ),
        )
        _, _, changed_report = replay_scena(context, changed_levels_original)
        self.assertFalse(changed_report.equivalent)
        self.assertTrue(any(m.domain == ReplayMismatchDomain.GOVERNANCE_DECISION for m in changed_report.mismatches))
        self.assertLess(changed_report.confidence.score, 0.90)


if __name__ == "__main__":
    unittest.main()
