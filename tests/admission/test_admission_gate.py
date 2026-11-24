from __future__ import annotations

import copy
from typing import Any

import pytest

from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.admission_contract import (
    ADMISSION_ENFORCEMENT_CODE,
    run_admission_gate,
)
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    attach_boundary_metadata,
    construct_registry_entry,
)


class _StubRegistry:
    def __init__(self, entries: dict[str, RegistryEntry] | None = None) -> None:
        self._entries = dict(entries or {})

    def get_entry(self, name: str) -> RegistryEntry:
        return self._entries[name]

    def get(self, name: str) -> Any:
        return self._entries[name].adapter_config.get("adapter")

    def list(self) -> list[str]:
        return sorted(self._entries)

    def capabilities(self, name: str) -> dict[str, Any]:
        if name not in self._entries:
            raise KeyError(name)
        return {}


def _build_entry(
    *,
    governance_schema_version: str | None,
    include_governance_contract: bool = False,
    governed_marker: str | None = None,
) -> RegistryEntry:
    metadata_extensions: dict[str, Any] = {
        "ir_probe": {
            "shape": "canonical-probe",
            "nodes": ["stage-1", "stage-2"],
        }
    }
    if include_governance_contract or governance_schema_version is not None:
        governance_contract: dict[str, Any] = {}
        if governed_marker:
            governance_contract["governanceId"] = governed_marker
        if governance_schema_version is not None:
            governance_contract["governance_schema_version"] = governance_schema_version
        metadata_extensions["governance_contract"] = governance_contract

    context = BoundaryContext(
        boundary="admission_test",
        category="provider",
        namespace="workspace",
        entry_id="demo",
        source="tests.admission",
        metadata=metadata_extensions,
    )
    entry = construct_registry_entry(
        {"name": "demo", "version": "1.0.0", "adapter": object()},
        context,
    )
    return attach_boundary_metadata(entry, context)


def _build_hub(monkeypatch: pytest.MonkeyPatch, provider_entry: RegistryEntry) -> RuntimeRegistryHub:
    monkeypatch.setattr(RuntimeRegistryHub, "_collect_boundary_diagnostics", lambda self: None)
    monkeypatch.setattr(
        RuntimeRegistryHub,
        "_run_canonical_evaluators_for_registry_entry",
        lambda self, **kwargs: None,
    )

    providers = _StubRegistry({"demo": provider_entry})
    empty = _StubRegistry({})
    return RuntimeRegistryHub(
        providers=providers,
        memory=empty,
        safety=empty,
        personas=empty,
        clusters=empty,
        pipes=empty,
        workspace=empty,
        scenas=empty,
    )


def test_admission_enforcement_gate_golden_allows_and_appends_session_log(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-session-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    entry = _build_entry(governance_schema_version="chorais-governance:1.0.0")
    before_metadata = copy.deepcopy(entry.metadata_extensions)
    hub = _build_hub(monkeypatch, entry)

    result = hub.get_entry("providers", "demo")

    assert result.id == "demo"
    assert result.metadata_extensions == before_metadata
    assert tmp_log.exists()
    text = tmp_log.read_text(encoding="utf-8")
    assert f"enforcement_code={ADMISSION_ENFORCEMENT_CODE}" in text
    assert "decision=allowed" in text
    assert "call_site=hub" in text
    assert not any(item.get("code") == ADMISSION_ENFORCEMENT_CODE for item in hub.boundary_diagnostics)


def test_admission_enforcement_gate_dark_rejects_and_halts_pipeline(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-session-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    entry = _build_entry(
        governance_schema_version=None,
        include_governance_contract=True,
        governed_marker="policy-admission-dark",
    )
    before_metadata = copy.deepcopy(entry.metadata_extensions)
    hub = _build_hub(monkeypatch, entry)

    with pytest.raises(PermissionError, match="admission gate blocked providers:demo"):
        hub.get_entry("providers", "demo")

    assert entry.metadata_extensions == before_metadata
    assert any(item.get("code") == ADMISSION_ENFORCEMENT_CODE for item in hub.boundary_diagnostics)
    text = tmp_log.read_text(encoding="utf-8")
    assert "decision=rejected" in text
    assert "Missing governance_schema_version" in text


def test_admission_enforcement_gate_is_deterministic() -> None:
    context = {"call_site": "hub", "category": "providers", "entry_name": "demo"}
    metadata = {
        "governance_contract": {
            "governance_schema_version": "chorais-governance:1.0.0",
        }
    }

    first = run_admission_gate(context, metadata)
    second = run_admission_gate(context, metadata)

    assert first == second
    assert first.allowed is True
    assert first.diagnostics == []
    assert first.enforcement_code == ADMISSION_ENFORCEMENT_CODE


def test_admission_enforcement_gate_does_not_drift_ir_or_metadata(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Any,
) -> None:
    tmp_log = tmp_path / "admission-session-log.md"
    monkeypatch.setattr("chorais.execution.admission_runtime._ADMISSION_LOG_PATH", tmp_log)

    allowed_entry = _build_entry(governance_schema_version="chorais-governance:1.0.0")
    rejected_entry = _build_entry(
        governance_schema_version=None,
        include_governance_contract=True,
        governed_marker="policy-admission-dark",
    )
    allowed_snapshot = copy.deepcopy(allowed_entry.metadata_extensions)
    rejected_snapshot = copy.deepcopy(rejected_entry.metadata_extensions)

    allowed_hub = _build_hub(monkeypatch, allowed_entry)
    rejected_hub = _build_hub(monkeypatch, rejected_entry)

    allowed_result = allowed_hub.get_entry("providers", "demo")
    assert allowed_result.metadata_extensions == allowed_snapshot

    with pytest.raises(PermissionError):
        rejected_hub.get_entry("providers", "demo")
    assert rejected_entry.metadata_extensions == rejected_snapshot
