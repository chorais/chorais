from __future__ import annotations

from dataclasses import replace
import unittest

import tests.runtime_validation.test_replay_harness_x593 as replay_harness_fixture

from chorais.runtime.provider_simulation import (
    ProviderSimulationMissingAttemptError,
    ProviderSimulationPolicyError,
    ProviderSimulator,
)
from chorais.runtime.replay_contract import (
    ProviderSimulationEvent,
    ProviderSimulationPlan,
    ReplayMismatchDomain,
    hash_provenance_bundle,
)
from chorais.runtime.replay_harness import replay_scena


class TestProviderSimulationX595(unittest.TestCase):
    def test_next_outcome_sequence_all_success(self) -> None:
        sim = ProviderSimulator(
            ProviderSimulationPlan(
                events=[
                    ProviderSimulationEvent(at_attempt=1, outcome="success"),
                    ProviderSimulationEvent(at_attempt=2, outcome="success"),
                ]
            )
        )
        self.assertEqual(sim.next_outcome(1).outcome, "success")
        self.assertEqual(sim.next_outcome(2).outcome, "success")

    def test_missing_attempt_mapping_is_strict_error(self) -> None:
        sim = ProviderSimulator(
            ProviderSimulationPlan(events=[ProviderSimulationEvent(at_attempt=1, outcome="success")])
        )
        with self.assertRaises(ProviderSimulationMissingAttemptError):
            sim.next_outcome(2)

    def test_conflicting_attempt_mapping_is_explicit_error(self) -> None:
        with self.assertRaises(ProviderSimulationPolicyError):
            ProviderSimulator(
                ProviderSimulationPlan(
                    events=[
                        ProviderSimulationEvent(at_attempt=1, outcome="success"),
                        ProviderSimulationEvent(at_attempt=1, outcome="rate_limit"),
                    ]
                )
            )

    def test_transient_then_success_drives_retry_backoff(self) -> None:
        fixture = replay_harness_fixture.TestReplayHarnessX593()
        context = fixture._context()
        original = fixture._baseline_provenance()

        simulation_plan = replace(
            context.simulation_plan,
            provider_simulation=ProviderSimulationPlan(
                events=[
                    ProviderSimulationEvent(at_attempt=1, outcome="transient_failure", details="timeout"),
                    ProviderSimulationEvent(at_attempt=2, outcome="success", details="ok"),
                ]
            ),
        )
        context = replace(context, simulation_plan=simulation_plan)

        replay_result, replay_provenance, report = replay_scena(context, original)
        kinds = [event.kind for event in replay_provenance.operational_chain.events]

        self.assertTrue(any(kind == "retry" for kind in kinds))
        self.assertTrue(any(kind == "backoff" for kind in kinds))
        self.assertTrue(any(kind == "provider_outage" for kind in kinds))
        self.assertEqual(replay_result.final_outcome.value, "stasis")
        self.assertFalse(report.equivalent)

    def test_permanent_failure_and_rate_limit_are_deterministic(self) -> None:
        fixture = replay_harness_fixture.TestReplayHarnessX593()
        context = fixture._context()
        original = fixture._baseline_provenance()

        simulation_plan = replace(
            context.simulation_plan,
            provider_simulation=ProviderSimulationPlan(
                events=[
                    ProviderSimulationEvent(at_attempt=1, outcome="rate_limit", details="429"),
                    ProviderSimulationEvent(at_attempt=2, outcome="permanent_failure", details="fatal"),
                ]
            ),
        )
        context = replace(context, simulation_plan=simulation_plan)

        first_result, first_provenance, first_report = replay_scena(context, original)
        second_result, second_provenance, second_report = replay_scena(context, original)

        self.assertEqual(hash_provenance_bundle(first_provenance), hash_provenance_bundle(second_provenance))
        self.assertEqual(first_result.final_outcome.value, "failed")
        self.assertEqual(second_result.final_outcome.value, "failed")
        self.assertFalse(first_report.equivalent)
        self.assertTrue(
            any(m.domain == ReplayMismatchDomain.PROVIDER_SELECTION for m in first_report.mismatches)
        )
        self.assertLess(first_report.confidence.score, 0.9)
        self.assertEqual(first_report.confidence.score, second_report.confidence.score)


if __name__ == "__main__":
    unittest.main()
