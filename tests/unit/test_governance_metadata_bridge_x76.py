"""Unit tests for X.7.6 governance metadata bridge."""

from __future__ import annotations

import importlib

from chorais.execution.governance_metadata_bridge import (
    GovernanceBridgeContext,
    attach_governance_metadata,
    project_governance_metadata,
    record_governance_diagnostics,
    validate_governance_metadata_authoritative,
)


def test_project_governance_metadata_from_ir_map() -> None:
    metadata = project_governance_metadata(
        {
            "identity": {"persona_identity": "Analyst"},
            "governance": {
                "governance_constraints": ["safe_output"],
                "governance_override_semantics": ["explicit_only"],
            },
            "behavioral": {"behavioral_constraints": ["no_self_modify"]},
            "lifecycle": {"deprecation": {"stage": "active"}},
            "ethics": {"ethical_constraints": ["do_no_harm"]},
            "forensics": {"audit_chain": ["boot"]},
            "compatibility": {"level": "strict"},
        },
        GovernanceBridgeContext(
            category="persona",
            entry_name="Analyst@1.0",
            source_type="effective_ir",
            layer="workspace_overlay",
        ),
    )

    payload = metadata.canonical_payload()
    assert payload["identity"]["persona_identity"] == "Analyst"
    assert payload["compatibility"]["compatibility_level"] == "strict"
    assert payload["envelope"]["governance_constraints"] == ["safe_output"]


def test_validate_governance_metadata_authoritative_missing_metadata() -> None:
    diags = validate_governance_metadata_authoritative(
        {"category": "provider", "entry_name": "openai"},
        diagnostic_mode=True,
    )
    assert any(d["code"] == "X8830" for d in diags)


def test_validate_governance_metadata_authoritative_malformed_mapping() -> None:
    diags = validate_governance_metadata_authoritative(
        {
            "category": "provider",
            "entry_name": "openai",
            "metadata_extensions": {"governance_contract": {"identity": {}}},
        },
        diagnostic_mode=True,
    )
    assert any(d["code"] == "X8831" for d in diags)


def test_validate_governance_metadata_authoritative_contract_violations() -> None:
    metadata = project_governance_metadata(
        {"governance": {}, "compatibility": {}},
        GovernanceBridgeContext(
            category="provider",
            entry_name="openai",
            source_type="entry_point",
            layer="loader_admission",
        ),
    )

    # Make it contract-invalid by replacing canonical payload fields.
    bad = metadata.canonical_payload()
    bad["governance_schema_version"] = "not-a-version"
    bad["provenance_aware"] = False

    diags = validate_governance_metadata_authoritative(
        {
            "category": "provider",
            "entry_name": "openai",
            "metadata_extensions": {"governance_contract": bad},
        },
        diagnostic_mode=True,
    )
    assert any(d["code"] == "X8831" for d in diags)


def test_validate_governance_metadata_authoritative_shim_anomaly() -> None:
    metadata = project_governance_metadata(
        {"governance": {}, "compatibility": {}},
        GovernanceBridgeContext(
            category="governor",
            entry_name="coerce_runtime_registry_hub",
            source_type="compat_shim",
            layer="loader_admission",
        ),
    )
    diags = validate_governance_metadata_authoritative(metadata, diagnostic_mode=True)
    assert any(d["code"] == "X8837" for d in diags)


def test_attach_governance_metadata_to_mapping() -> None:
    target: dict = {}
    metadata = project_governance_metadata(
        {"governance": {}, "compatibility": {}},
        GovernanceBridgeContext(category="provider", entry_name="openai"),
    )
    attach_governance_metadata(target, metadata)
    assert "metadata_extensions" in target
    assert "governance_contract" in target["metadata_extensions"]


def test_project_governance_metadata_omits_schema_version_for_ungoverned_flow() -> None:
    metadata = project_governance_metadata(
        {"governance": {}, "compatibility": {}},
        GovernanceBridgeContext(
            category="provider",
            entry_name="openai",
            governance_schema_version=None,
        ),
    )

    assert "governance_schema_version" not in metadata.canonical_payload()["extensions"]


def test_attach_governance_metadata_to_object_metadata_extensions() -> None:
    class Entry:
        def __init__(self) -> None:
            self.metadata_extensions: dict = {}

    entry = Entry()
    metadata = project_governance_metadata(
        {"governance": {}, "compatibility": {}},
        GovernanceBridgeContext(category="provider", entry_name="openai"),
    )
    attach_governance_metadata(entry, metadata)
    assert "governance_contract" in entry.metadata_extensions


def test_record_governance_diagnostics_sorting() -> None:
    target = {"governance_diagnostics": []}
    diagnostics = [
        {"code": "X8837", "severity": "warning", "category": "provider", "entry_name": "z", "message": "m", "details": {}},
        {"code": "X8830", "severity": "error", "category": "provider", "entry_name": "a", "message": "m", "details": {}},
    ]
    record_governance_diagnostics(target, diagnostics)
    bucket = target["governance_diagnostics"]
    assert bucket[0]["entry_name"] == "a"


def test_adapter_importable_in_isolation() -> None:
    module = importlib.import_module("chorais.execution.governance_metadata_bridge")
    assert hasattr(module, "project_governance_metadata")
    assert not hasattr(module, "validate_governance_metadata_shadow")
