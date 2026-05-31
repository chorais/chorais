from __future__ import annotations

import pytest

from chorais.execution.x9_enforcement_conformance_report import generate_x9_enforcement_conformance_report

from ._x9_suite_helpers import dark_cases, execute_coverage_trace, execute_traced_decision, replay_result_for, trace_payload


def test_x96_conformance_report_matrix_golden_fields() -> None:
    snapshot = execute_coverage_trace()
    payload = trace_payload(snapshot)
    report = generate_x9_enforcement_conformance_report(
        payload,
        replay_result_for(payload["enforcement_decisions"]),
        payload["enforcement_decisions"],
    )

    assert set(report.keys()) >= {
        "schema_version",
        "governance_schema_version",
        "enforcement_summary",
        "diagnostics_summary",
        "trace_alignment",
        "replay_alignment",
        "determinism",
        "pipeline_coverage",
    }


def test_x96_conformance_report_matrix_dark_counts() -> None:
    total = {"X9.E001": 0, "X9.E002": 0, "X9.E003": 0, "X9.E004": 0, "X9.E005": 0}
    for case in dark_cases():
        snapshot = execute_traced_decision(
            call_site=case.call_site,
            category=case.category,
            entry_name=case.entry_name,
            metadata=case.metadata,
            extra_context=case.extra_context,
        )
        payload = trace_payload(snapshot)
        report = generate_x9_enforcement_conformance_report(
            payload,
            replay_result_for(payload["enforcement_decisions"]),
            payload["enforcement_decisions"],
        )
        total[case.code] += report["enforcement_summary"]["by_code"][case.code]
    assert total == {"X9.E001": 1, "X9.E002": 1, "X9.E003": 1, "X9.E004": 1, "X9.E005": 1}


@pytest.mark.parametrize("case", dark_cases(), ids=lambda item: item.code)
def test_x96_conformance_report_matrix_dark_alignment(case) -> None:
    snapshot = execute_traced_decision(
        call_site=case.call_site,
        category=case.category,
        entry_name=f"report-{case.entry_name}",
        metadata=case.metadata,
        extra_context=case.extra_context,
    )
    payload = trace_payload(snapshot)
    report = generate_x9_enforcement_conformance_report(
        payload,
        replay_result_for(payload["enforcement_decisions"]),
        payload["enforcement_decisions"],
    )
    assert report["trace_alignment"]["ordering_matches"] is True
    assert report["replay_alignment"]["replay_matches_trace"] is True
    assert report["determinism"]["hash_matches"] is True
