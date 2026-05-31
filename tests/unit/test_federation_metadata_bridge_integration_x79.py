"""Integration tests for X.7.9 federation metadata across runtime surfaces."""

from __future__ import annotations

from pathlib import Path

from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ChordFileIR
from chord.stdlib.loader import StdlibRegistry
from chorais.execution.federation_metadata_bridge import (
    FederationContext,
    attach_federation_metadata,
    project_federation_metadata,
    validate_federation_metadata,
)


def test_loader_shadow_boundary_attaches_federation_metadata() -> None:
    registry = StdlibRegistry()
    registry._authoritative_boundary_validate(
        category="persona",
        key="Analyst@1.0",
        payload={"name": "Analyst", "version": "1.0.0"},
        source=Path("standard_library/personas/analyst/1.0.0/analyst.chord"),
        namespace_hint="stdlib",
    )

    assert "persona:Analyst@1.0" in registry.federation_metadata


def test_discovery_surface_entry_attaches_plugin_federation_metadata() -> None:
    entry = {
        "category": "provider",
        "entry_name": "openai",
        "provenance_metadata": {"source_type": "plugin"},
        "governance_metadata": {"extensions": {"source_type": "entry_point"}},
    }
    context = FederationContext(
        category="provider",
        entry_name="openai",
        source_id="entry_point:openai",
        source_type="plugin",
        source_uri="pkg.provider:Adapter",
        boundary="discovery_ingestion",
    )
    attach_federation_metadata(entry, project_federation_metadata(context))
    diags = validate_federation_metadata(entry, context)

    assert not any(d["severity"] == "error" for d in diags)


def test_runtime_hub_surface_entry_attaches_workspace_federation_metadata() -> None:
    entry = {
        "category": "persona",
        "entry_name": "Analyst@1.0",
        "provenance_metadata": {"source_type": "workspace"},
        "governance_metadata": {"extensions": {"source_type": "workspace"}},
    }
    context = FederationContext(
        category="persona",
        entry_name="Analyst@1.0",
        source_id="runtime_hub:persona:Analyst@1.0",
        source_type="workspace",
        source_uri="runtime_registry_hub://persona/Analyst@1.0",
        boundary="runtime_hub_construction",
    )
    attach_federation_metadata(entry, project_federation_metadata(context))
    diags = validate_federation_metadata(entry, context)

    assert not any(d["severity"] == "error" for d in diags)


def test_effective_builder_boundary_capture_emits_federation_diagnostics() -> None:
    builder = EffectiveIRBuilder(ChordFileIR(personas={}, clusters={}, assemblies={}))
    builder._capture_boundary_diagnostics(
        boundary="effective_ir_scena_registry_merge",
        category="governor",
        entry_id="overlay_entry",
        version="1.0.0",
        payload={"name": "overlay_entry", "version": "1.0.0"},
    )

    assert "governor:overlay_entry" in builder.federation_metadata


def test_shim_surface_attaches_shim_legacy_trust_level() -> None:
    entry = {
        "category": "provider",
        "entry_name": "legacy_provider",
        "provenance_metadata": {"source_type": "shim"},
        "governanceMetadata": {"extensions": {"source_type": "shim"}},
    }
    context = FederationContext(
        category="provider",
        entry_name="legacy_provider",
        source_id="compat_shim:legacy_provider",
        source_type="shim",
        source_uri="execution.compat.provider_registry_shim",
        boundary="runtime_hub_coercion",
        governance_schema_version="chorais-governance:1.0.0",
    )
    attach_federation_metadata(entry, project_federation_metadata(context))
    diags = validate_federation_metadata(entry, context)

    contract = entry["metadata_extensions"]["federation_contract"]
    assert contract["governance_schema_version"] == "chorais-governance:1.0.0"
    assert contract["trust_level"] == "shim-legacy"
    assert not any(d["severity"] == "error" for d in diags)
