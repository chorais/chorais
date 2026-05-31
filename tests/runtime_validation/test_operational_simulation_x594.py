from __future__ import annotations

import unittest

from chorais.runtime.operational_simulation import OperationalSimulator
from chorais.runtime.replay_contract import (
    BackoffSchedule,
    CanonicalTimestamp,
    ProviderSimulationPlan,
    ReplaySimulationPlan,
    RetrySchedule,
    StasisWindow,
)


class TestOperationalSimulationX594(unittest.TestCase):
    def _plan_fixed(self) -> ReplaySimulationPlan:
        return ReplaySimulationPlan(
            retry_schedule=RetrySchedule(attempts=3, pattern="fixed", intervals_ms=[100, 100, 100]),
            backoff_schedule=BackoffSchedule(pattern="fixed", intervals_ms=[200, 200, 200]),
            stasis_windows=[
                StasisWindow(
                    from_ts=CanonicalTimestamp("2026-01-01T00:00:10Z"),
                    to_ts=CanonicalTimestamp("2026-01-01T00:00:12Z"),
                    reason="retry_backoff_window_active",
                )
            ],
            provider_simulation=ProviderSimulationPlan(events=[]),
        )

    def _plan_exponential(self) -> ReplaySimulationPlan:
        return ReplaySimulationPlan(
            retry_schedule=RetrySchedule(attempts=4, pattern="exponential", intervals_ms=[100, 200, 400, 800]),
            backoff_schedule=BackoffSchedule(pattern="exponential", intervals_ms=[150, 300, 600, 1200]),
            stasis_windows=[
                StasisWindow(
                    from_ts=CanonicalTimestamp("2026-01-01T00:00:20Z"),
                    to_ts=CanonicalTimestamp("2026-01-01T00:00:21Z"),
                    reason="window_a",
                ),
                StasisWindow(
                    from_ts=CanonicalTimestamp("2026-01-01T00:00:30Z"),
                    to_ts=CanonicalTimestamp("2026-01-01T00:00:31Z"),
                    reason="window_b",
                ),
            ],
            provider_simulation=ProviderSimulationPlan(events=[]),
        )

    def test_retry_and_backoff_sequence_respects_plan(self) -> None:
        sim = OperationalSimulator(self._plan_fixed())
        retry = [sim.next_retry_delay_ms(), sim.next_retry_delay_ms(), sim.next_retry_delay_ms(), sim.next_retry_delay_ms()]
        backoff = [
            sim.next_backoff_delay_ms(),
            sim.next_backoff_delay_ms(),
            sim.next_backoff_delay_ms(),
            sim.next_backoff_delay_ms(),
        ]
        self.assertEqual(retry, [100, 100, 100, None])
        self.assertEqual(backoff, [200, 200, 200, None])

    def test_stasis_windows_and_event_chain_are_deterministic(self) -> None:
        sim = OperationalSimulator(self._plan_exponential())

        first = sim.current_stasis_window()
        self.assertIsNotNone(first)
        self.assertEqual(first.reason, "window_a")

        sim.record_operational_event("stasis_enter", "reason=window_a;index=0")
        sim.record_operational_event("stasis_exit", "reason=window_a;index=0")
        second = sim.current_stasis_window()
        self.assertIsNotNone(second)
        self.assertEqual(second.reason, "window_b")

        sim.record_operational_event("stasis_enter", "reason=window_b;index=1")
        sim.record_operational_event("stasis_exit", "reason=window_b;index=1")
        self.assertIsNone(sim.current_stasis_window())

        chain = sim.operational_chain()
        kinds = [row.kind for row in chain.events]
        self.assertEqual(kinds, ["stasis_enter", "stasis_exit", "stasis_enter", "stasis_exit"])

    def test_same_plan_produces_identical_outputs(self) -> None:
        plan = self._plan_exponential()

        first = OperationalSimulator(plan)
        second = OperationalSimulator(plan)

        first_retry = [first.next_retry_delay_ms() for _ in range(5)]
        second_retry = [second.next_retry_delay_ms() for _ in range(5)]
        self.assertEqual(first_retry, second_retry)

        first_backoff = [first.next_backoff_delay_ms() for _ in range(5)]
        second_backoff = [second.next_backoff_delay_ms() for _ in range(5)]
        self.assertEqual(first_backoff, second_backoff)

        for index in range(2):
            window_first = first.current_stasis_window()
            window_second = second.current_stasis_window()
            self.assertIsNotNone(window_first)
            self.assertIsNotNone(window_second)
            self.assertEqual(window_first.reason, window_second.reason)
            first.record_operational_event("stasis_enter", f"index={index}")
            first.record_operational_event("stasis_exit", f"index={index}")
            second.record_operational_event("stasis_enter", f"index={index}")
            second.record_operational_event("stasis_exit", f"index={index}")

        first_events = [(row.at.iso8601_utc, row.kind, row.details) for row in first.operational_chain().events]
        second_events = [(row.at.iso8601_utc, row.kind, row.details) for row in second.operational_chain().events]
        self.assertEqual(first_events, second_events)


if __name__ == "__main__":
    unittest.main()
