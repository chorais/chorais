from __future__ import annotations

import pytest

from chorais.execution.admission_runtime import validate_admission_replay_oracle
from chorais.scena.execution_envelope import RuntimeBindingContext, ScenaExecutionEnvelopeError, _run_admission_for_envelope

from ._admission_suite_helpers import FakeRuntimeHub, conformance_report_from_snapshot, execute_traced_decision, trace_payload


def test_x96_envelope_enforcement_rejects_x9e005() -> None:
    envelope_diags: list[dict[str, object]] = []
    with pytest.raises(ScenaExecutionEnvelopeError, match=r"admission gate blocked scena execution"):
        _run_admission_for_envelope(
            run_id="x96-envelope-dark",
            binding_context=RuntimeBindingContext(hub=FakeRuntimeHub({}), attach_diagnostic=envelope_diags.append),
            metadata_extensions={
                "governance_contract": {
                    "governanceId": "gov-envelope-dark",
                    "governance_schema_version": "chorais-governance:0.9.0",
                }
            },
        )
    assert envelope_diags and envelope_diags[0].get("code") == "X9.E005"


def test_x96_envelope_trace_replay_alignment() -> None:
    snapshot = execute_traced_decision(
        call_site="envelope",
        category="scenas",
        entry_name="envelope-dark-trace",
        metadata={
            "governance_contract": {
                "governanceId": "gov-envelope-dark",
                "governance_schema_version": "chorais-governance:0.9.0",
            }
        },
    )
    payload = trace_payload(snapshot)
    validate_admission_replay_oracle(
        enforcement_decisions=payload["enforcement_decisions"],
        enforcement_diagnostics=payload["enforcement_diagnostics"],
    )
    assert payload["enforcement_decisions"][0]["enforcement_code"] == "X9.E005"


def test_x96_envelope_conformance_report_counts_rejection() -> None:
    snapshot = execute_traced_decision(
        call_site="envelope",
        category="scenas",
        entry_name="envelope-report-dark",
        metadata={
            "governance_contract": {
                "governanceId": "gov-envelope-dark",
                "governance_schema_version": "chorais-governance:0.9.0",
            }
        },
    )
    report = conformance_report_from_snapshot(snapshot)
    assert report["enforcement_summary"]["rejected"] == 1
    assert report["enforcement_summary"]["by_code"]["X9.E005"] == 1
