"""Unit tests for X.4.9.9 — Deterministic Replay (Full Pipeline).

This module validates replay stability for the full 8-stage core pipeline using
fixed clocks and deterministic fixtures from the X.4.9 harness.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import DETERMINISTIC_REPLAY_SIGNAL
from tests.full_pipeline.assertions import (
    assert_metadata_equal,
    assert_no_nondeterministic_fields,
    assert_replay_snapshot_equal,
    assert_replay_snapshot_matches_expected_output,
    assert_replay_snapshot_schema_valid,
    capture_determinism_surfaces,
    extract_replay_snapshot,
)
from tests.full_pipeline.fixtures.clock import DEFAULT_FIXED_TIME, FixedClock
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _deterministic_signal() -> OrchestratorSignal:
    """Canonical deterministic replay signal."""
    return OrchestratorSignal(
        text=DETERMINISTIC_REPLAY_SIGNAL,
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 4,
                "output_tokens": 0,
                "total_tokens": 4,
                "provider_name": "mock-provider",
            }
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _deterministic_core_scena() -> dict[str, object]:
    """Canonical core-only full pipeline scena for replay determinism."""
    return clone_scenario("deterministic_core")


class TestDeterministicReplayX499(unittest.TestCase):
    """X.4.9.9 full-pipeline replay determinism tests."""

    def test_full_pipeline_replay_is_deterministic(self) -> None:
        scena = _deterministic_core_scena()
        signal = _deterministic_signal()

        run1 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )
        run2 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )

        assert_full_pipeline_equal(run1, run2)
        snapshot1 = extract_replay_snapshot(run1, "replay_snapshot")
        snapshot2 = extract_replay_snapshot(run2, "replay_snapshot")
        assert_replay_snapshot_schema_valid(snapshot1)
        assert_replay_snapshot_equal(snapshot1, "replay_snapshot")
        assert_replay_snapshot_equal(snapshot2, "replay_snapshot")
        assert_replay_snapshot_matches_expected_output(snapshot1, "replay_snapshot")

        self.assertEqual(
            [r.stage.stage_type for r in run1.decision.stage_results],
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
        )

    def test_full_pipeline_replay_is_stable_across_three_runs(self) -> None:
        scena = _deterministic_core_scena()
        signal = _deterministic_signal()

        run1 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )
        run2 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )
        run3 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )

        assert_full_pipeline_equal(run1, run2)
        assert_full_pipeline_equal(run2, run3)
        assert_replay_snapshot_equal(extract_replay_snapshot(run1, "replay_snapshot"), "replay_snapshot")
        assert_replay_snapshot_equal(extract_replay_snapshot(run2, "replay_snapshot"), "replay_snapshot")
        assert_replay_snapshot_equal(extract_replay_snapshot(run3, "replay_snapshot"), "replay_snapshot")

    def test_no_nondeterministic_fields_present(self) -> None:
        scena = _deterministic_core_scena()
        signal = _deterministic_signal()

        run1 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )
        run2 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )

        snapshot1 = capture_determinism_surfaces(run1, label="run1")
        snapshot2 = capture_determinism_surfaces(run2, label="run2")
        canonical_snapshot = extract_replay_snapshot(run1, "replay_snapshot")

        self.assertEqual(snapshot1["replay_snapshot"], snapshot2["replay_snapshot"])
        self.assertEqual(snapshot1["payload"], snapshot2["payload"])
        self.assertEqual(snapshot1["metadata"], snapshot2["metadata"])
        assert_no_nondeterministic_fields(snapshot1)
        assert_replay_snapshot_schema_valid(canonical_snapshot)
        assert_replay_snapshot_equal(canonical_snapshot, "replay_snapshot")

        self.assertEqual(run1.decision.persona_transition, run2.decision.persona_transition)
        self.assertEqual(run1.decision.cluster_transition, run2.decision.cluster_transition)
        self.assertEqual(run1.payload.get("output"), run2.payload.get("output"))

    def test_deterministic_replay_metadata_equality(self) -> None:
        scena = _deterministic_core_scena()
        signal = _deterministic_signal()

        run1 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )
        run2 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )

        assert_metadata_equal(run1.context.metadata, run2.context.metadata)
        for namespace in (
            "ingress",
            "safety",
            "governor",
            "provider",
            "memory",
            "persona",
            "cluster",
            "orchestrator",
        ):
            self.assertIn(namespace, run1.context.metadata)
            self.assertIn(namespace, run2.context.metadata)
            self.assertEqual(run1.context.metadata.get(namespace), run2.context.metadata.get(namespace))

    def test_replay_uses_canonical_snapshot_fixture(self) -> None:
        scena = _deterministic_core_scena()
        signal = _deterministic_signal()

        run = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )

        snapshot = extract_replay_snapshot(run, "replay_snapshot")
        assert_replay_snapshot_schema_valid(snapshot)
        assert_replay_snapshot_equal(snapshot, "replay_snapshot")
        assert_replay_snapshot_matches_expected_output(snapshot, "replay_snapshot")


if __name__ == "__main__":
    unittest.main()
