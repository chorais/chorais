from __future__ import annotations

import pytest

from chorais.execution.admission_runtime import validate_admission_replay_oracle

from ._admission_suite_helpers import dark_cases, execute_traced_decision, execute_coverage_trace, trace_payload


@pytest.mark.parametrize("case", dark_cases(), ids=lambda item: item.code)
def test_x96_trace_replay_matrix_dark_cases(case) -> None:
    snapshot = execute_traced_decision(
        call_site=case.call_site,
        category=case.category,
        entry_name=case.entry_name,
        metadata=case.metadata,
        extra_context=case.extra_context,
    )
    payload = trace_payload(snapshot)

    assert payload["enforcement_decisions"][0]["enforcement_code"] == case.code
    assert payload["enforcement_decisions"][0]["allowed"] is False
    validate_admission_replay_oracle(
        enforcement_decisions=payload["enforcement_decisions"],
        enforcement_diagnostics=payload["enforcement_diagnostics"],
    )


def test_x96_trace_replay_matrix_ordering_preserved() -> None:
    snapshot = execute_coverage_trace()
    payload = trace_payload(snapshot)
    call_sites = [item["call_site"] for item in payload["enforcement_decisions"]]
    assert call_sites == ["hub", "envelope", "admission", "loader", "provider"]


def test_x96_trace_replay_matrix_golden_replay_matches() -> None:
    snapshot = execute_coverage_trace()
    payload = trace_payload(snapshot)
    validate_admission_replay_oracle(
        enforcement_decisions=payload["enforcement_decisions"],
        enforcement_diagnostics=payload["enforcement_diagnostics"],
    )
    assert len(payload["enforcement_diagnostics"]) == 0
