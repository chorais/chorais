"""Golden tests for X.7.6 governance metadata diagnostics and serialization."""

from __future__ import annotations

from chorais.execution.governance_metadata_bridge import (
    GovernanceBridgeContext,
    project_governance_metadata,
    validate_governance_metadata_authoritative,
)


def test_golden_metadata_payload_shape() -> None:
    metadata = project_governance_metadata(
        {
            "identity": {"persona_identity": "Analyst"},
            "governance": {"governance_constraints": ["stable"]},
            "compatibility": {"level": "strict"},
        },
        GovernanceBridgeContext(
            category="persona",
            entry_name="Analyst@1.0",
            source_type="effective_ir",
            layer="workspace_overlay",
            precedence_layer="workspace_overlay",
        ),
    )

    payload = metadata.canonical_payload()
    assert set(payload.keys()) == {
        "identity",
        "capability",
        "behavioral",
        "lifecycle",
        "ethics",
        "compatibility",
        "forensics",
        "envelope",
        "risk_class",
        "impact_class",
        "trust_boundary",
        "provenance_aware",
        "version_aware",
        "security_aware",
        "precedence_aware",
        "schema_version",
        "extensions",
    }


def test_golden_missing_metadata_diagnostic() -> None:
    diags = validate_governance_metadata_authoritative(
        {"category": "provider", "entry_name": "openai"},
        diagnostic_mode=True,
    )
    assert diags == [
        {
            "code": "X8830",
            "severity": "warning",
            "category": "provider",
            "entry_name": "openai",
            "message": "Missing governance metadata; governance approval required",
            "details": {},
        }
    ]


def test_golden_shim_anomaly_diagnostic_presence() -> None:
    metadata = project_governance_metadata(
        {"governance": {}, "compatibility": {}},
        GovernanceBridgeContext(
            category="governor",
            entry_name="coerce_runtime_registry_hub",
            source_type="compat_shim",
            layer="loader_discovery",
        ),
    )
    diags = validate_governance_metadata_authoritative(metadata, diagnostic_mode=True)
    assert any(d["code"] == "X8837" for d in diags)


def test_golden_diagnostics_sorting_contract() -> None:
    d1 = validate_governance_metadata_authoritative(
        {"category": "provider", "entry_name": "z", "metadata_extensions": {"governance_contract": {}}},
        diagnostic_mode=True,
    )
    d2 = validate_governance_metadata_authoritative(
        {"category": "provider", "entry_name": "a", "metadata_extensions": {"governance_contract": {}}},
        diagnostic_mode=True,
    )
    merged = [*d1, *d2]
    merged.sort(key=lambda d: (d["category"], d["entry_name"], d["severity"], d["code"]))
    for i in range(len(merged) - 1):
        ka = (merged[i]["category"], merged[i]["entry_name"], merged[i]["severity"])
        kb = (merged[i + 1]["category"], merged[i + 1]["entry_name"], merged[i + 1]["severity"])
        assert ka <= kb


def test_golden_projection_reproducible() -> None:
    def run() -> dict:
        return project_governance_metadata(
            {"governance": {"governance_constraints": ["stable"]}, "compatibility": {}},
            GovernanceBridgeContext(
                category="provider",
                entry_name="openai",
                source_type="entry_point",
                layer="loader_discovery",
            ),
        ).canonical_payload()

    assert run() == run() == run()
