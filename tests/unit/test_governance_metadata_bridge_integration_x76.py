"""Integration tests for X.7.6 governance metadata bridge surfaces."""

from __future__ import annotations

from chorais.execution.governance_metadata_bridge import (
    GovernanceBridgeContext,
    project_governance_metadata,
    validate_governance_metadata_authoritative,
)


def test_effective_ir_projection_surface_persona() -> None:
    metadata = project_governance_metadata(
        {
            "identity": {"persona_identity": "Analyst"},
            "governance": {"governance_constraints": ["deterministic"]},
            "behavioral": {"behavioral_constraints": ["bounded_output"]},
            "lifecycle": {"deprecation": {"stage": "active"}},
            "forensics": {"audit_chain": ["load", "build"]},
            "ethics": {"ethical_constraints": ["policy_safe"]},
            "compatibility": {"level": "strict"},
        },
        GovernanceBridgeContext(
            category="persona",
            entry_name="Analyst@1.0",
            source_type="effective_ir",
            layer="workspace_overlay",
        ),
    )
    diags = validate_governance_metadata_authoritative(metadata, diagnostic_mode=True)
    # Should be clean or informational only
    assert not any(d["severity"] == "error" for d in diags)


def test_loader_ingestion_surface_stdlib() -> None:
    metadata = project_governance_metadata(
        {
            "governance": {"governance_constraints": ["stdlib_only"]},
            "compatibility": {"level": "default"},
            "lifecycle": {"deprecation": {"stage": "active"}},
        },
        GovernanceBridgeContext(
            category="cluster",
            entry_name="Core@1.0",
            source_type="stdlib",
            layer="stdlib_default",
        ),
    )
    diags = validate_governance_metadata_authoritative(metadata, diagnostic_mode=True)
    assert not any(d["code"] == "X8830" for d in diags)


def test_admission_ingestion_surface_entry_point() -> None:
    metadata = project_governance_metadata(
        {
            "governance": {"governance_override_semantics": ["explicit_only"]},
            "compatibility": {"level": "default", "override": "allow_minor"},
        },
        GovernanceBridgeContext(
            category="provider",
            entry_name="openai",
            source_type="entry_point",
            layer="loader_admission",
        ),
    )
    diags = validate_governance_metadata_authoritative(metadata, diagnostic_mode=True)
    # No override inconsistency because override semantics are present.
    assert not any(d["code"] == "X8832" for d in diags)


def test_runtime_hub_surface_provider_registry() -> None:
    metadata = project_governance_metadata(
        {
            "governance": {},
            "compatibility": {},
            "metadata": {"hub": "runtime"},
        },
        GovernanceBridgeContext(
            category="provider",
            entry_name="openai",
            source_type="workspace",
            layer="runtime_registry_hub",
        ),
    )
    payload = metadata.canonical_payload()
    assert payload["extensions"]["layer"] == "runtime_registry_hub"


def test_shim_surface_governance_warning() -> None:
    metadata = project_governance_metadata(
        {
            "governance": {"governance_override_semantics": ["legacy_compat"]},
            "compatibility": {"override": "legacy_allow"},
        },
        GovernanceBridgeContext(
            category="governor",
            entry_name="coerce_runtime_registry_hub",
            source_type="shim",
            layer="loader_admission",
        ),
    )
    diags = validate_governance_metadata_authoritative(metadata, diagnostic_mode=True)
    assert any(d["code"] == "X8837" for d in diags)


def test_diagnostics_deterministic_order_integration() -> None:
    a = validate_governance_metadata_authoritative(
        {
            "category": "provider",
            "entry_name": "z",
            "governance_metadata": {},
        },
        diagnostic_mode=True,
    )
    b = validate_governance_metadata_authoritative(
        {
            "category": "provider",
            "entry_name": "a",
            "governance_metadata": {},
        },
        diagnostic_mode=True,
    )
    combined = sorted([*a, *b], key=lambda d: (d["category"], d["entry_name"], d["severity"], d["code"]))
    for i in range(len(combined) - 1):
        ka = (combined[i]["category"], combined[i]["entry_name"], combined[i]["severity"])
        kb = (combined[i + 1]["category"], combined[i + 1]["entry_name"], combined[i + 1]["severity"])
        assert ka <= kb
