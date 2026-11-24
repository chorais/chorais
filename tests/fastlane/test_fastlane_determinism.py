from __future__ import annotations

from tests.fastlane._fastlane_helpers import digest, run_golden_bundle


def test_fastlane_determinism_two_full_runs_match() -> None:
    first = run_golden_bundle()
    second = run_golden_bundle()

    assert first == second


def test_fastlane_determinism_hashes_match() -> None:
    first = run_golden_bundle()
    second = run_golden_bundle()

    assert digest(first.chord) == digest(second.chord)
    assert digest(first.enforcement_payload) == digest(second.enforcement_payload)
    assert digest(first.replay_payload) == digest(second.replay_payload)
    assert digest(first.x8_report) == digest(second.x8_report)
    assert digest(first.admission_report) == digest(second.admission_report)
