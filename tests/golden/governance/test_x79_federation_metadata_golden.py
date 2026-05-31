"""Golden tests for X.7.9 federation metadata determinism."""

from __future__ import annotations

import json

from chorais.execution.federation_metadata_bridge import (
    FederationContext,
    attach_federation_metadata,
    project_federation_metadata,
    validate_federation_metadata,
)


def test_golden_federation_metadata_serialization_deterministic() -> None:
    context = FederationContext(
        category="provider",
        entry_name="openai",
        source_id="workspace:openai",
        source_type="workspace",
        source_uri="workspace/providers/openai.py",
        boundary="loader_ingestion",
    )
    entry: dict[str, object] = {}
    attach_federation_metadata(entry, project_federation_metadata(context))

    contract = entry["metadata_extensions"]["federation_contract"]
    rendered = json.dumps(contract, sort_keys=True, separators=(",", ":"))
    rendered2 = json.dumps(contract, sort_keys=True, separators=(",", ":"))
    assert rendered == rendered2


def test_golden_federation_diagnostics_deterministic() -> None:
    context = FederationContext(
        category="provider",
        entry_name="openai",
        source_id="workspace:openai",
        source_type="workspace",
        source_uri="workspace/providers/openai.py",
        boundary="runtime_hub_construction",
    )
    diags = validate_federation_metadata({}, context)

    assert diags == [
        {
            "code": "X7900",
            "severity": "warning",
            "category": "provider",
            "entry_name": "openai",
            "message": "Missing federation metadata",
            "details": {},
        }
    ]


def test_golden_ungoverned_federation_metadata_omits_schema_version() -> None:
    context = FederationContext(
        category="provider",
        entry_name="openai",
        source_id="workspace:openai",
        source_type="workspace",
        source_uri="workspace/providers/openai.py",
        boundary="runtime_hub_construction",
        governance_schema_version=None,
    )
    entry: dict[str, object] = {}
    attach_federation_metadata(entry, project_federation_metadata(context))

    rendered = json.dumps(
        entry["metadata_extensions"]["federation_contract"],
        sort_keys=True,
        separators=(",", ":"),
    )
    assert "governance_schema_version" not in rendered
