from __future__ import annotations

from typing import Any

from tests.fastlane._fastlane_helpers import drift_fingerprints_from_bundle, run_golden_bundle
from tests.admission.suite._admission_suite_helpers import bind_temp_log


def test_fastlane_golden_pipeline_end_to_end(monkeypatch: Any, tmp_path: Any) -> None:
    bind_temp_log(monkeypatch, tmp_path, filename="fastlane-golden.log")
    bundle = run_golden_bundle()

    assert bundle.enforcement_payload["enforcement_decisions"]
    assert bundle.enforcement_payload["enforcement_diagnostics"] == []
    assert bundle.replay_payload["replay_matches_trace"] is True
    assert bundle.replay_payload["replay_matches_enforcement"] is True
    assert bundle.admission_report["enforcement_summary"]["rejected"] == 0
    assert bundle.admission_report["determinism"]["deterministic"] is True
    assert bundle.envelope_payload["enforcement_diagnostics"] == []

    assert bundle.x8_report["section"] == "Canonical Conformance Report"
    assert bundle.x8_report["governance_schema_version"] == "chorais-governance:1.0.0"
    assert bundle.x8_report["integrity_validation"]["validation_status"] == "pass"


def test_fastlane_golden_pipeline_no_ir_or_metadata_drift(monkeypatch: Any, tmp_path: Any) -> None:
    bind_temp_log(monkeypatch, tmp_path, filename="fastlane-golden-drift.log")
    first = run_golden_bundle()
    second = run_golden_bundle()

    assert first.chord == second.chord
    assert first.x8_report == second.x8_report
    assert first.admission_report == second.admission_report
    assert first.enforcement_payload == second.enforcement_payload

    assert drift_fingerprints_from_bundle(first) == drift_fingerprints_from_bundle(second)

    log_text = (tmp_path / "fastlane-golden-drift.log").read_text(encoding="utf-8")
    assert "call_site=hub" in log_text
    assert "call_site=envelope" in log_text
