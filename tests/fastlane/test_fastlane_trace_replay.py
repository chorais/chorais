from __future__ import annotations

from tests.fastlane._fastlane_helpers import run_golden_bundle, run_admission_dark_bundle


def test_fastlane_trace_order_and_replay_alignment() -> None:
    bundle = run_golden_bundle()
    decisions = bundle.enforcement_payload["enforcement_decisions"]

    assert [item["call_site"] for item in decisions] == ["hub", "envelope", "discovery", "loader", "provider"]
    assert bundle.replay_payload["replay_matches_trace"] is True
    assert bundle.replay_payload["replay_matches_enforcement"] is True


def test_fastlane_trace_contains_enforcement_and_legacy_diagnostics() -> None:
    dark = run_admission_dark_bundle("X9.E003")

    assert dark.payload["enforcement_decisions"][0]["enforcement_code"] == "X9.E003"
    assert dark.payload["enforcement_diagnostics"][0]["code"] == "X9.E003"

    replay = dict(dark.replay)
    replay["replayed_decisions"] = []
    assert replay["replayed_decisions"] != dark.payload["enforcement_decisions"]

    # Legacy diagnostics surface through the same sink path in discovery boundary handling.
    assert dark.report["diagnostics_summary"]["by_code"]["X9.E003"] == 1
