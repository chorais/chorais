from __future__ import annotations

from dataclasses import dataclass, field
from types import SimpleNamespace

from chorais.admission_security_gate import run_loader_admission_security_gate_authoritative
from chorais.execution.admission import RegistryExtensionLoader
from chorais.execution.admission_runtime import validate_admission_replay_oracle

from ._admission_suite_helpers import execute_traced_decision, trace_payload


@dataclass
class _FakeEntryPoint:
    name: str
    value: str
    version: str = "1.0.0"
    # A-1 three-source version carrier (ADR-0151): the loader cross-validates
    # the name-encoded version against the supplying distribution metadata.
    dist: SimpleNamespace = field(default_factory=lambda: SimpleNamespace(version="1.0.0"))
    governanceId: str | None = None
    signature_status: str = "verified"
    signature_authority: str = "chorus-runtime"
    provenance_chain: list[str] | None = None

    def load(self) -> object:
        return object()


def test_x96_loader_enforcement_emits_x9e004() -> None:
    result = run_loader_admission_security_gate_authoritative(
        "dark-loader",
        "providers",
        payload={
            "source_type": "entry_point",
            "metadata": {
                "entry_point": "pkg.providers:Adapter",
                "governance_contract": {
                    "governanceId": "gov-loader-dark",
                    "governance_schema_version": "chorais-governance:0.9.0",
                },
            },
            "provenance_chain": ["root"],
            "signature_status": "verified",
            "signature_authority": "chorus-runtime",
        },
    )
    assert result.accepted is False
    assert any(diag.code == "X9.E004" for diag in result.diagnostics)


def test_x96_discovery_enforcement_emits_x9e003() -> None:
    loader = RegistryExtensionLoader(group_prefix="chorus")
    ep = _FakeEntryPoint(
        name="dark_provider@1.0.0",
        value="pkg.providers:Adapter",
        governanceId="gov-dark",
        provenance_chain=["plugin"],
    )
    loader._load_entry_point(ep, "providers", "_providers")
    assert any(item.get("code") == "X9.E003" for item in loader.boundary_diagnostics)


def test_x96_loader_admission_trace_replay_and_report_count() -> None:
    snapshot = execute_traced_decision(
        call_site="loader",
        category="providers",
        entry_name="loader-trace-dark",
        metadata={
            "governance_contract": {
                "governanceId": "gov-bad-loader",
                "governance_schema_version": "chorais-governance:0.9.0",
            }
        },
    )
    payload = trace_payload(snapshot)
    validate_admission_replay_oracle(
        enforcement_decisions=payload["enforcement_decisions"],
        enforcement_diagnostics=payload["enforcement_diagnostics"],
    )
    assert payload["enforcement_decisions"][0]["enforcement_code"] == "X9.E004"
