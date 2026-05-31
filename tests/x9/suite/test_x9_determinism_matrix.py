from __future__ import annotations

from chorais.execution.x9_enforcement_conformance_report import generate_x9_enforcement_conformance_report

from ._x9_suite_helpers import execute_traced_decision, replay_result_for, trace_payload


def test_x96_determinism_matrix_same_input_same_decisions() -> None:
    snapshot_a = execute_traced_decision(
        call_site="loader",
        category="providers",
        entry_name="det-a",
        metadata={
            "governance_contract": {
                "governanceId": "gov-det",
                "governance_schema_version": "chorais-governance:0.9.0",
            }
        },
    )
    snapshot_b = execute_traced_decision(
        call_site="loader",
        category="providers",
        entry_name="det-a",
        metadata={
            "governance_contract": {
                "governanceId": "gov-det",
                "governance_schema_version": "chorais-governance:0.9.0",
            }
        },
    )

    payload_a = trace_payload(snapshot_a)
    payload_b = trace_payload(snapshot_b)
    assert payload_a == payload_b


def test_x96_determinism_matrix_same_input_same_report() -> None:
    snapshot = execute_traced_decision(
        call_site="provider",
        category="providers",
        entry_name="blocked-provider",
        metadata={
            "governance_contract": {
                "governanceId": "gov-auth",
                "governance_schema_version": "chorais-governance:1.0.0",
                "provider_allowlist": ["allowed-provider"],
            }
        },
        extra_context={"persona_id": "persona-1", "requested_provider": "blocked-provider"},
    )
    payload = trace_payload(snapshot)
    decisions = payload["enforcement_decisions"]
    replay_result = replay_result_for(decisions)

    report_a = generate_x9_enforcement_conformance_report(payload, replay_result, decisions)
    report_b = generate_x9_enforcement_conformance_report(payload, replay_result, decisions)
    assert report_a == report_b


def test_x96_determinism_matrix_diagnostics_stable() -> None:
    snapshot = execute_traced_decision(
        call_site="discovery",
        category="providers",
        entry_name="det-diag",
        metadata={
            "governance_contract": {
                "governanceId": "gov-bad-discovery",
                "governance_schema_version": "chorais-governance:0.9.0",
            }
        },
    )
    payload = trace_payload(snapshot)
    assert payload["enforcement_diagnostics"][0]["code"] == "X9.E003"
    assert payload["enforcement_diagnostics"][0]["call_site"] == "discovery"
