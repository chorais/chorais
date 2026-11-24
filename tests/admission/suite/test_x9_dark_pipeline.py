from __future__ import annotations

import pytest

from chorais.execution.admission_runtime import validate_admission_replay_oracle

from ._admission_suite_helpers import (
    bind_temp_log,
    conformance_report_from_snapshot,
    dark_cases,
    execute_traced_decision,
    trace_payload,
)


@pytest.mark.parametrize("case", dark_cases(), ids=lambda item: item.code)
def test_x96_dark_pipeline_rejects_per_code(monkeypatch, tmp_path, case) -> None:
    tmp_log = bind_temp_log(monkeypatch, tmp_path, f"x96-dark-{case.code}.md")
    snapshot = execute_traced_decision(
        call_site=case.call_site,
        category=case.category,
        entry_name=case.entry_name,
        metadata=case.metadata,
        extra_context=case.extra_context,
    )
    payload = trace_payload(snapshot)
    decisions = payload["enforcement_decisions"]
    diagnostics = payload["enforcement_diagnostics"]

    assert len(decisions) == 1
    assert len(diagnostics) == 1
    assert decisions[0]["allowed"] is False
    assert decisions[0]["enforcement_code"] == case.code
    assert decisions[0]["call_site"] == case.call_site
    assert diagnostics[0]["code"] == case.code
    assert diagnostics[0]["call_site"] == case.call_site
    assert tmp_log.exists()

    validate_admission_replay_oracle(
        enforcement_decisions=decisions,
        enforcement_diagnostics=diagnostics,
    )


def test_x96_dark_pipeline_report_counts_all_rejections() -> None:
    total_rejections = 0
    for case in dark_cases():
        snapshot = execute_traced_decision(
            call_site=case.call_site,
            category=case.category,
            entry_name=case.entry_name,
            metadata=case.metadata,
            extra_context=case.extra_context,
        )
        report = conformance_report_from_snapshot(snapshot)
        assert report["enforcement_summary"]["rejected"] == 1
        assert report["enforcement_summary"]["by_code"][case.code] == 1
        assert report["diagnostics_summary"]["by_code"][case.code] == 1
        total_rejections += report["enforcement_summary"]["rejected"]
    assert total_rejections == 5


def test_x96_dark_pipeline_no_drift_input_metadata() -> None:
    case = dark_cases()[2]
    metadata = {
        "governance_contract": {
            "governanceId": "gov-drift",
            "governance_schema_version": "chorais-governance:0.9.0",
        }
    }
    baseline = {
        "governance_contract": {
            "governanceId": "gov-drift",
            "governance_schema_version": "chorais-governance:0.9.0",
        }
    }
    _ = execute_traced_decision(
        call_site=case.call_site,
        category=case.category,
        entry_name="drift-case",
        metadata=metadata,
        extra_context=case.extra_context,
    )
    assert metadata == baseline
