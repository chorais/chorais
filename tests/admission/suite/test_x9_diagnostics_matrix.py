from __future__ import annotations

import pytest

from ._admission_suite_helpers import dark_cases, execute_traced_decision, trace_payload


@pytest.mark.parametrize("case", dark_cases(), ids=lambda item: item.code)
def test_x96_diagnostics_matrix_code_message_sink_snapshot(case) -> None:
    snapshot = execute_traced_decision(
        call_site=case.call_site,
        category=case.category,
        entry_name=case.entry_name,
        metadata=case.metadata,
        extra_context=case.extra_context,
    )
    payload = trace_payload(snapshot)
    diagnostic = payload["enforcement_diagnostics"][0]

    assert diagnostic["code"] == case.code
    assert isinstance(diagnostic["message"], str) and diagnostic["message"].strip()
    assert diagnostic["call_site"] == case.call_site
    assert diagnostic["enforcement_result"] == "rejected"
    assert isinstance(diagnostic["safe_metadata_snapshot"], dict)


def test_x96_diagnostics_matrix_sink_matches_decision_call_site() -> None:
    for case in dark_cases():
        snapshot = execute_traced_decision(
            call_site=case.call_site,
            category=case.category,
            entry_name=f"sink-{case.entry_name}",
            metadata=case.metadata,
            extra_context=case.extra_context,
        )
        payload = trace_payload(snapshot)
        decision = payload["enforcement_decisions"][0]
        diagnostic = payload["enforcement_diagnostics"][0]
        assert decision["call_site"] == diagnostic["call_site"] == case.call_site


def test_x96_diagnostics_matrix_golden_has_no_diagnostics() -> None:
    snapshot = execute_traced_decision(
        call_site="hub",
        category="providers",
        entry_name="golden-diagnostics",
        metadata={
            "governance_contract": {
                "governanceId": "gov-ok",
                "governance_schema_version": "chorais-governance:1.0.0",
            }
        },
    )
    payload = trace_payload(snapshot)
    assert payload["enforcement_decisions"][0]["allowed"] is True
    assert payload["enforcement_diagnostics"] == []
