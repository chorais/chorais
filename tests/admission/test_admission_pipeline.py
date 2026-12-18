from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import SimpleNamespace
from typing import Any

import pytest

from chorais.admission_security_gate import run_loader_admission_security_gate_authoritative
from chorais.execution.admission import RegistryExtensionLoader
from chorais.execution.admission_contract import run_admission_gate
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
        request_id="req-1",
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


def test_x92_golden_pipeline_all_hooks(monkeypatch: pytest.MonkeyPatch, tmp_path: Any) -> None:
    tmp_log = tmp_path / "admission-pipeline-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    captured_diag: list[dict[str, Any]] = []
    _run_admission_for_envelope(
        run_id="scena-golden",
        binding_context=RuntimeBindingContext(hub=object(), attach_diagnostic=captured_diag.append),
        metadata_extensions={
            "governance_contract": {
                "governanceId": "gov-envelope",
                "governance_schema_version": "chorais-governance:1.0.0",
            }
        },
    )
    assert captured_diag == []

    loader = RegistryExtensionLoader(group_prefix="chorus")
    ep = _FakeEntryPoint(
        name="golden_provider@1.0.0",
        value="pkg.providers:Adapter",
        provenance_chain=["root"],
        governance_schema_version="chorais-governance:1.0.0",
        governanceId="gov-discovery",
    )
    loader._load_entry_point(ep, "providers", "_providers")
    assert "golden_provider@1.0.0" in loader.providers
    assert not any(item.get("code", "").startswith("X9") for item in loader.boundary_diagnostics)

    loader_result = run_loader_admission_security_gate_authoritative(
        "golden-provider",
        "providers",
        payload={
            "source_type": "entry_point",
            "metadata": {
                "entry_point": "pkg.providers:Adapter",
                "governance_contract": {
                    "governanceId": "gov-loader",
                    "governance_schema_version": "chorais-governance:1.0.0",
                },
            },
            "provenance_chain": ["root"],
            "signature_status": "verified",
            "signature_authority": "chorus-runtime",
        },
    )
    assert loader_result.accepted is True
    assert not any(diag.code.startswith("X9") for diag in loader_result.diagnostics)

    monkeypatch.setattr(
        "chorais.runtime.provider_runtime.ProviderExecutionRuntime.invoke_request",
        lambda self, context, provider_request: {"output": "ok", "provider_metadata": {}},
    )
    provider_ctx = _build_execution_context(provider_name="allowed-provider", allowlist=["allowed-provider"])
    provider_response = invoke_provider(provider_ctx, "allowed-provider", {"model": "m", "prompt": "hello"})
    assert provider_response.output_text == "ok"

    adapter = object()
    hub = _StubRuntimeHub(adapter)
    monkeypatch.setattr(
        "chorais.runtime.persona_executor.invoke_provider_backend",
        lambda adapter, request, context, strict_response=False: {
            "output": "persona-ok",
            "provider_metadata": {"provider": "allowed-provider", "model": "m"},
        },
    )
    monkeypatch.setattr(
        "chorais.runtime.persona_executor.coerce_runtime_registry_hub",
        lambda hub: hub,
    )
    executor = PersonaExecutor(registry_hub=hub)
    persona_ctx = _build_execution_context(provider_name="allowed-provider", allowlist=["allowed-provider"])
    persona_response = executor._invoke_provider(
        "allowed-provider",
        "m",
        _persona_request_payload(),
        persona_ctx,
    )
    assert persona_response.output_text == "persona-ok"

    log_text = tmp_log.read_text(encoding="utf-8")
    assert "call_site=envelope" in log_text
    assert "call_site=admission" in log_text
    assert "call_site=loader" in log_text
    assert "call_site=provider" in log_text
    assert "call_site=persona" in log_text


def test_x92_dark_pipeline_rejects_on_first_hook(monkeypatch: pytest.MonkeyPatch, tmp_path: Any) -> None:
    tmp_log = tmp_path / "admission-pipeline-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    diags: list[dict[str, Any]] = []
    with pytest.raises(ScenaExecutionEnvelopeError, match=r"admission gate blocked scena execution"):
        _run_admission_for_envelope(
            run_id="scena-dark",
            binding_context=RuntimeBindingContext(hub=object(), attach_diagnostic=diags.append),
            metadata_extensions={"governance_contract": {"governanceId": "gov-dark"}},
        )

    assert any(item.get("code") == "X9.E005" for item in diags)
    text = tmp_log.read_text(encoding="utf-8")
    assert "call_site=envelope" in text
    assert "decision=rejected" in text


def test_x92_admission_dark_rejects_before_entry_construction(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-pipeline-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    loader = RegistryExtensionLoader(group_prefix="chorus")
    ep = _FakeEntryPoint(
        name="dark_provider@1.0.0",
        value="pkg.providers:Adapter",
        provenance_chain=["root"],
        governanceId="gov-dark",
    )
    loader._load_entry_point(ep, "providers", "_providers")

    assert "dark_provider" not in loader.providers
    assert any(item.get("code") == "X9.E003" for item in loader.boundary_diagnostics)


def test_x92_loader_dark_rejects_incompatible_governance_schema(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-pipeline-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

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


def test_x92_persona_provider_dark_persona_not_authorized(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-pipeline-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    call_counter = {"provider_backend": 0, "hub_lookup": 0}

    def _should_not_invoke(*args: Any, **kwargs: Any) -> Any:
        call_counter["provider_backend"] += 1
        return {"output": "unexpected"}

    monkeypatch.setattr("chorais.runtime.persona_executor.invoke_provider_backend", _should_not_invoke)

    hub = _StubRuntimeHub(object())
    original_get_provider = hub.get_provider

    def _counted_get_provider(name: str) -> Any:
        call_counter["hub_lookup"] += 1
        return original_get_provider(name)

    hub.get_provider = _counted_get_provider  # type: ignore[assignment]

    monkeypatch.setattr(
        "chorais.runtime.persona_executor.coerce_runtime_registry_hub",
        lambda hub: hub,
    )
    executor = PersonaExecutor(registry_hub=hub)
    ctx = _build_execution_context(provider_name="blocked-provider", allowlist=["allowed-provider"])

    with pytest.raises(PersonaProviderError, match=r"admission gate blocked provider invocation"):
        executor._invoke_provider(
            "blocked-provider",
            "m",
            _persona_request_payload(),
            ctx,
        )

    assert call_counter["provider_backend"] == 0
    assert call_counter["hub_lookup"] == 0

    with pytest.raises(ProviderInvocationRuntimeError, match=r"admission gate blocked provider"):
        invoke_provider(
            ctx,
            "blocked-provider",
            {"model": "m", "prompt": "hello"},
        )


def test_x92_determinism_across_hooks(monkeypatch: pytest.MonkeyPatch, tmp_path: Any) -> None:
    tmp_log = tmp_path / "admission-pipeline-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    payload = {
        "source_type": "entry_point",
        "metadata": {
            "entry_point": "pkg.providers:Adapter",
            "governance_contract": {
                "governanceId": "gov-det",
                "governance_schema_version": "chorais-governance:1.0.0",
            },
        },
        "provenance_chain": ["root"],
        "signature_status": "verified",
        "signature_authority": "chorus-runtime",
    }
    first = run_loader_admission_security_gate_authoritative("det-provider", "providers", payload=payload)
    second = run_loader_admission_security_gate_authoritative("det-provider", "providers", payload=payload)
    assert first.accepted == second.accepted
    assert first.enforcement_action == second.enforcement_action
    assert [d.code for d in first.diagnostics] == [d.code for d in second.diagnostics]

    context = {
        "call_site": "provider",
        "category": "providers",
        "entry_name": "allowed-provider",
        "persona_id": "persona-1",
        "requested_provider": "allowed-provider",
    }
    metadata = {
        "governance_contract": {
            "governanceId": "gov-det",
            "governance_schema_version": "chorais-governance:1.0.0",
            "provider_allowlist": ["allowed-provider"],
        }
    }
    result_a = run_admission_gate(context, metadata)
    result_b = run_admission_gate(context, metadata)
    assert result_a == result_b


def test_x92_no_drift_ir_and_metadata(monkeypatch: pytest.MonkeyPatch, tmp_path: Any) -> None:
    tmp_log = tmp_path / "admission-pipeline-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    envelope_metadata = {
        "ir_probe": {"nodes": ["a", "b"], "shape": "stable"},
        "governance_contract": {
            "governanceId": "gov-nodrift",
            "governance_schema_version": "chorais-governance:1.0.0",
        },
    }
    before_allowed = deepcopy(envelope_metadata)
    _run_admission_for_envelope(
        run_id="scena-nodrift-allowed",
        binding_context=RuntimeBindingContext(hub=object(), attach_diagnostic=lambda *_: None),
        metadata_extensions=envelope_metadata,
    )
    assert envelope_metadata == before_allowed

    rejected_metadata = {
        "ir_probe": {"nodes": ["a", "b"], "shape": "stable"},
        "governance_contract": {"governanceId": "gov-nodrift-rejected"},
    }
    before_rejected = deepcopy(rejected_metadata)
    with pytest.raises(ScenaExecutionEnvelopeError):
        _run_admission_for_envelope(
            run_id="scena-nodrift-rejected",
            binding_context=RuntimeBindingContext(hub=object(), attach_diagnostic=lambda *_: None),
            metadata_extensions=rejected_metadata,
        )
    assert rejected_metadata == before_rejected
