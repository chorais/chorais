from __future__ import annotations

from typing import Any

import pytest

from tests.fastlane._fastlane_helpers import run_admission_dark_bundle
from tests.admission.suite._admission_suite_helpers import bind_temp_log


@pytest.mark.parametrize("code", ["X9.E001", "X9.E002", "X9.E003", "X9.E004", "X9.E005"])
def test_fastlane_dark_pipeline_rejects_at_expected_hook(code: str, monkeypatch: Any, tmp_path: Any) -> None:
    bind_temp_log(monkeypatch, tmp_path, filename="fastlane-dark.log")
    bundle = run_admission_dark_bundle(code)

    decision = bundle.payload["enforcement_decisions"][0]
    diagnostic = bundle.payload["enforcement_diagnostics"][0]

    assert decision["allowed"] is False
    assert decision["enforcement_code"] == code
    assert diagnostic["code"] == code
    assert bundle.replay["replay_matches_trace"] is True
    assert bundle.report["enforcement_summary"]["rejected"] == 1
    assert bundle.report["diagnostics_summary"]["total_diagnostics"] == 1


def test_fastlane_dark_pipeline_no_drift_and_log_written(monkeypatch: Any, tmp_path: Any) -> None:
    bind_temp_log(monkeypatch, tmp_path, filename="fastlane-dark-drift.log")

    first = run_admission_dark_bundle("X9.E004")
    second = run_admission_dark_bundle("X9.E004")

    assert first.payload == second.payload
    assert first.replay == second.replay
    assert first.report == second.report

    log_lines = (tmp_path / "fastlane-dark-drift.log").read_text(encoding="utf-8").splitlines()
    assert len([line for line in log_lines if "enforcement_code=X9.E004" in line]) == 2
