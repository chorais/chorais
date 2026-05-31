from __future__ import annotations

from chorais.execution.x9_enforcement_conformance_report import generate_x9_enforcement_conformance_report

from ._x9_suite_helpers import execute_traced_decision, replay_result_for, trace_payload, governed_metadata, ungoverned_metadata


def test_x96_ungoverned_context_bypasses_without_diagnostics() -> None:
    snapshot = execute_traced_decision(
        call_site="hub",
        category="providers",
        entry_name="ungoverned-entry",
        metadata=ungoverned_metadata(),
    )
    payload = trace_payload(snapshot)
    assert payload["enforcement_decisions"][0]["allowed"] is True
    assert payload["enforcement_diagnostics"] == []


def test_x96_ungoverned_context_excluded_from_conformance_summary() -> None:
    snapshot = execute_traced_decision(
        call_site="hub",
        category="providers",
        entry_name="ungoverned-report",
        metadata=ungoverned_metadata(),
    )
    payload = trace_payload(snapshot)
    report = generate_x9_enforcement_conformance_report(
        payload,
        replay_result_for(payload["enforcement_decisions"]),
        payload["enforcement_decisions"],
    )
    assert report["enforcement_summary"]["total_decisions"] == 0
    assert report["diagnostics_summary"]["total_diagnostics"] == 0


def test_x96_governed_context_fully_enforced() -> None:
    snapshot = execute_traced_decision(
        call_site="loader",
        category="providers",
        entry_name="governed-entry",
        metadata=governed_metadata(),
    )
    payload = trace_payload(snapshot)
    report = generate_x9_enforcement_conformance_report(
        payload,
        replay_result_for(payload["enforcement_decisions"]),
        payload["enforcement_decisions"],
    )
    assert payload["enforcement_decisions"][0]["allowed"] is True
    assert report["enforcement_summary"]["total_decisions"] == 1
