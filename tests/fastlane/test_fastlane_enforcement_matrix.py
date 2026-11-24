from __future__ import annotations

import pytest

from tests.fastlane._fastlane_helpers import run_admission_dark_bundle, run_admission_golden_report


@pytest.mark.parametrize("code", ["X9.E001", "X9.E002", "X9.E003", "X9.E004", "X9.E005"])
def test_fastlane_enforcement_matrix_dark_codes(code: str) -> None:
    bundle = run_admission_dark_bundle(code)

    decision = bundle.payload["enforcement_decisions"][0]
    assert decision["enforcement_code"] == code
    assert decision["allowed"] is False
    assert bundle.report["enforcement_summary"]["by_code"][code] == 1


def test_fastlane_enforcement_matrix_golden_all_allowed() -> None:
    payload, replay, report = run_admission_golden_report()

    assert all(item["allowed"] is True for item in payload["enforcement_decisions"])
    assert report["enforcement_summary"]["rejected"] == 0
    assert replay["replay_matches_trace"] is True
