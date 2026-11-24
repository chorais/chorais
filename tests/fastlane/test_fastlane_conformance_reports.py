from __future__ import annotations

from tests.fastlane._fastlane_helpers import digest, run_x8_conformance_report, run_admission_golden_report


def test_fastlane_x8_conformance_report_stability() -> None:
    first = run_x8_conformance_report()
    second = run_x8_conformance_report()

    assert first == second
    assert first["governance_schema_version"] == "chorais-governance:1.0.0"
    assert first["integrity_validation"]["validation_status"] == "pass"


def test_fastlane_admission_conformance_report_stability_and_schema() -> None:
    _, _, first = run_admission_golden_report()
    _, _, second = run_admission_golden_report()

    assert first == second
    assert first["schema_version"] == "x9.enforcement.conformance.1"
    assert first["determinism"]["deterministic"] is True
    assert digest(first) == digest(second)
