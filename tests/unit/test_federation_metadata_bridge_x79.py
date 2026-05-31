"""Unit tests for X.7.9 federation metadata bridge."""

from __future__ import annotations

import importlib

from chorais.execution.federation_metadata_bridge import (
    FederationContext,
    attach_federation_metadata,
    merge_federation_metadata,
    project_federation_metadata,
    record_federation_diagnostics,
    validate_federation_metadata,
)


def test_project_and_attach_federation_metadata() -> None:
    entry: dict[str, object] = {}
    context = FederationContext(
        category="provider",
        entry_name="openai",
        source_id="workspace:openai",
        source_type="workspace",
        source_uri="workspace/providers/openai.py",
        boundary="loader_ingestion",
    )
    metadata = project_federation_metadata(context)
    attach_federation_metadata(entry, metadata)

    contract = entry["metadata_extensions"]["federation_contract"]
    assert contract["source_type"] == "workspace"
    assert contract["trust_level"] == "local"


def test_project_federation_metadata_omits_schema_version_for_ungoverned_flow() -> None:
    context = FederationContext(
        category="provider",
        entry_name="openai",
        source_id="workspace:openai",
        source_type="workspace",
        source_uri="workspace/providers/openai.py",
        boundary="loader_ingestion",
        governance_schema_version=None,
    )

    metadata = project_federation_metadata(context)
    assert "governance_schema_version" not in metadata


def test_merge_federation_metadata_preserves_lineage() -> None:
    base = {
        "source_id": "stdlib:a",
        "source_type": "stdlib",
        "source_uri": "standard_library/a",
        "trust_level": "local",
        "precedence_policy": "local-default",
        "conflict_policy": "local-default",
        "federation_boundary": "local",
        "extension_points": [],
        "source_lineage": ["stdlib:a"],
    }
    overlay = {
        "source_id": "workspace:a",
        "source_type": "workspace",
        "source_uri": "workspace/a",
        "trust_level": "local",
        "precedence_policy": "local-default",
        "conflict_policy": "local-default",
        "federation_boundary": "local",
        "extension_points": [],
        "source_lineage": ["workspace:a"],
    }

    merged = merge_federation_metadata(base, overlay, merge_point="overlay_merge")
    assert merged["source_id"] == "workspace:a"
    assert "stdlib:a" in merged["source_lineage"]
    assert "workspace:a" in merged["source_lineage"]


def test_validate_federation_metadata_missing_contract() -> None:
    context = FederationContext(
        category="provider",
        entry_name="openai",
        source_id="workspace:openai",
        source_type="workspace",
        source_uri="workspace/providers/openai.py",
        boundary="runtime_hub_construction",
    )
    diags = validate_federation_metadata({}, context)
    assert any(d["code"] == "X7900" for d in diags)


def test_record_federation_diagnostics_sorting() -> None:
    target = {"federation_diagnostics": []}
    diagnostics = [
        {"code": "X7905", "severity": "warning", "category": "provider", "entry_name": "z", "message": "m", "details": {}},
        {"code": "X7902", "severity": "error", "category": "provider", "entry_name": "a", "message": "m", "details": {}},
    ]
    record_federation_diagnostics(target, diagnostics)
    bucket = target["federation_diagnostics"]
    assert bucket[0]["entry_name"] == "a"


def test_adapter_importable_in_isolation() -> None:
    module = importlib.import_module("chorais.execution.federation_metadata_bridge")
    assert hasattr(module, "project_federation_metadata")
    assert not hasattr(module, "validate_federation_metadata_shadow")
