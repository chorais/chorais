from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import SimpleNamespace
from typing import Any

import pytest

from chorais.admission_security_gate import run_loader_admission_security_gate_authoritative
from chorais.execution.admission import RegistryExtensionLoader
from chorais.execution.admission_runtime import run_admission_gate_with_decision_log
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.errors import ProviderInvocationRuntimeError
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.provider_runtime import invoke_provider
from chorais.runtime.errors import PersonaProviderError
from chorais.scena.execution_envelope import (
    RuntimeBindingContext,
    ScenaExecutionEnvelopeError,
    _run_admission_for_envelope,
)


@dataclass
class _FakeEntryPoint:
    name: str
    value: str
    version: str = "1.0.0"
    # A-1 three-source version carrier (ADR-0151): the loader cross-validates
    # the name-encoded version against the supplying distribution metadata.
    dist: Any = field(default_factory=lambda: SimpleNamespace(version="1.0.0"))
    signature_status: str = "verified"
    signature_authority: str = "chorus-runtime"
    signature_revoked: bool = False
    signature_expired: bool = False
    provenance_chain: list[str] | None = None
    governance_schema_version: str | None = None
    governanceId: str | None = None
    provider_allowlist: list[str] | None = None

    def load(self) -> object:
        return object()


class _StubProviderRegistry:
    def __init__(self, names: list[str]) -> None:
        self._names = list(names)

    def get_capabilities(self, name: str) -> Any:
        return SimpleNamespace(supports_streaming=False, metadata={})

    def list_providers(self) -> list[str]:
        return sorted(self._names)


class _StubRuntimeHub:
    def __init__(self, adapter: Any) -> None:
        self._adapter = adapter
        self.called = False

    def get_provider(self, name: str) -> Any:
        self.called = True
        return self._adapter


def _build_execution_context(*, provider_name: str, allowlist: list[str]) -> ExecutionContext:
    provider_context = ProviderContext(provider_registry={provider_name: object()})
    ctx = ExecutionContext(
        request_id="req-x9",
        timestamp=datetime.now(timezone.utc),
        persona_id="persona-1",
        cluster_id=None,
        assembly_id=None,
        provider_context=provider_context,
        metadata={
            "governanceMetadata": {
                "governanceId": "gov-x9",
                "governance_schema_version": "chorais-governance:1.0.0",
                "provider_allowlist": list(allowlist),
            }
        },
    )
    ctx.registry_hub = SimpleNamespace(providers=_StubProviderRegistry([provider_name]))
    return ctx


def _persona_request_payload() -> dict[str, Any]:
    return {
        "persona": {"name": "Analyst", "version": "1.0.0"},
        "input": "hello",
        "memory": [],
        "provider_config": {"temperature": 0.1, "max_tokens": 16},
        "context": {},
    }


def _assert_canonical_rejection_diag(diag: dict[str, Any], expected_code: str, expected_site: str) -> None:
    assert diag["code"] == expected_code
    assert isinstance(diag["message"], str) and diag["message"].strip()
    assert diag["call_site"] == expected_site
    assert diag["enforcement_result"] == "rejected"
    assert isinstance(diag["safe_metadata_snapshot"], dict)


def test_x93_golden_emits_allowed_log_without_diagnostics(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-diagnostics-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    result = run_admission_gate_with_decision_log(
        call_site="envelope",
        category="scenas",
        entry_name="golden-scena",
        metadata={
            "governance_contract": {
                "governanceId": "gov-golden",
                "governance_schema_version": "chorais-governance:1.0.0",
            }
        },
    )

    assert result.allowed is True
    assert result.diagnostics == []

    text = tmp_log.read_text(encoding="utf-8")
    assert "decision=allowed" in text
    assert "diagnostic_code=NONE" in text
    assert "call_site=envelope" in text


def test_x93_dark_canonical_codes_e001_to_e005(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-diagnostics-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    e001 = run_admission_gate_with_decision_log(
        call_site="hub",
        category="providers",
        entry_name="entry-e001",
        metadata={"governance_contract": {"governanceId": "gov-missing-schema"}},
    )
    assert e001.allowed is False
    _assert_canonical_rejection_diag(dict(e001.diagnostics[0]), "X9.E001", "hub")

    e002 = run_admission_gate_with_decision_log(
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
        extra_context={
            "persona_id": "persona-1",
            "requested_provider": "blocked-provider",
        },
    )
    assert e002.allowed is False
    _assert_canonical_rejection_diag(dict(e002.diagnostics[0]), "X9.E002", "provider")

    reject_schema = {
        "governance_contract": {
            "governanceId": "gov-incompatible",
            "governance_schema_version": "chorais-governance:0.9.0",
        }
    }
    e003 = run_admission_gate_with_decision_log(
        call_site="admission",
        category="providers",
        entry_name="entry-e003",
        metadata=reject_schema,
    )
    e004 = run_admission_gate_with_decision_log(
        call_site="loader",
        category="providers",
        entry_name="entry-e004",
        metadata=reject_schema,
    )
    e005 = run_admission_gate_with_decision_log(
        call_site="envelope",
        category="scenas",
        entry_name="entry-e005",
        metadata=reject_schema,
    )

    _assert_canonical_rejection_diag(dict(e003.diagnostics[0]), "X9.E003", "admission")
    _assert_canonical_rejection_diag(dict(e004.diagnostics[0]), "X9.E004", "loader")
    _assert_canonical_rejection_diag(dict(e005.diagnostics[0]), "X9.E005", "envelope")


def test_x93_determinism_and_no_drift(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-diagnostics-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    metadata = {
        "governance_contract": {
            "governanceId": "gov-det",
            "governance_schema_version": "chorais-governance:0.9.0",
            "provider_allowlist": ["allowed-provider"],
        }
    }
    baseline = {
        "governance_contract": {
            "governanceId": "gov-det",
            "governance_schema_version": "chorais-governance:0.9.0",
            "provider_allowlist": ["allowed-provider"],
        }
    }

    first = run_admission_gate_with_decision_log(
        call_site="loader",
        category="providers",
        entry_name="entry-det",
        metadata=metadata,
    )
    second = run_admission_gate_with_decision_log(
        call_site="loader",
        category="providers",
        entry_name="entry-det",
        metadata=metadata,
    )

    assert first == second
    assert metadata == baseline


def test_x93_sink_routing_admission_loader_envelope(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-diagnostics-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    envelope_diags: list[dict[str, Any]] = []
    with pytest.raises(ScenaExecutionEnvelopeError, match=r"admission gate blocked scena execution"):
        _run_admission_for_envelope(
            run_id="scena-dark",
            binding_context=RuntimeBindingContext(hub=object(), attach_diagnostic=envelope_diags.append),
            metadata_extensions={"governance_contract": {"governanceId": "gov-dark"}},
        )
    assert any(item.get("code") == "X9.E005" for item in envelope_diags)
    assert any(item.get("details", {}).get("call_site") == "envelope" for item in envelope_diags)

    loader = RegistryExtensionLoader(group_prefix="chorus")
    ep = _FakeEntryPoint(
        name="dark_provider@1.0.0",
        value="pkg.providers:Adapter",
        provenance_chain=["root"],
        governanceId="gov-dark",
    )
    loader._load_entry_point(ep, "providers", "_providers")
    admission_x9 = [item for item in loader.boundary_diagnostics if item.get("code") == "X9.E003"]
    assert admission_x9
    assert admission_x9[0].get("details", {}).get("admission_diagnostic", {}).get("call_site") == "admission"

    loader_result = run_loader_admission_security_gate_authoritative(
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
    assert loader_result.accepted is False
    loader_x9 = [diag for diag in loader_result.diagnostics if diag.code == "X9.E004"]
    assert loader_x9
    assert loader_x9[0].details.get("admission_diagnostic", {}).get("call_site") == "loader"


def test_x93_sink_routing_provider_and_persona(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-diagnostics-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    monkeypatch.setattr(
        "chorais.runtime.provider_runtime.ProviderExecutionRuntime.invoke_request",
        lambda self, context, provider_request: {"output": "unexpected", "provider_metadata": {}},
    )

    ctx = _build_execution_context(provider_name="blocked-provider", allowlist=["allowed-provider"])
    with pytest.raises(ProviderInvocationRuntimeError, match=r"admission gate blocked provider"):
        invoke_provider(ctx, "blocked-provider", {"model": "m", "prompt": "hello"})
    provider_diags = ctx.provider_info.get("admission_enforcement_diagnostics", [])
    assert provider_diags
    assert provider_diags[0].get("code") == "X9.E002"
    assert provider_diags[0].get("call_site") == "provider"

    monkeypatch.setattr("chorais.runtime.persona_executor.invoke_provider_backend", lambda *args, **kwargs: None)
    monkeypatch.setattr("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub)

    hub = _StubRuntimeHub(object())
    executor = PersonaExecutor(registry_hub=hub)
    with pytest.raises(PersonaProviderError, match=r"admission gate blocked provider invocation"):
        executor._invoke_provider(
            "blocked-provider",
            "m",
            _persona_request_payload(),
            ctx,
        )

    assert executor.compatibility_diagnostics
    assert executor.compatibility_diagnostics[0].get("code") == "X9.E002"
    assert executor.compatibility_diagnostics[0].get("call_site") == "persona"
