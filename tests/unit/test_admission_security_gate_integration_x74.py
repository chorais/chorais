"""Integration tests for X.7.4 Admission Security Gate in pipeline paths."""

from __future__ import annotations

from chorais.admission_security_gate import (
    SecurityTrustLevel,
    SecuritySignatureStatus,
    SecurityTamperStatus,
    evaluate_security_shadow,
    build_shim_security_metadata,
    build_stdlib_security_metadata,
    build_plugin_security_metadata,
    validate_security_metadata_shadow,
    attach_security_metadata,
    record_security_diagnostics,
    merge_security_metadata,
    AdmissionSecurityMetadata,
)
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    construct_registry_entry,
    run_admission_security_gate_shadow,
    validate_registry_entry,
)


# ---------------------------------------------------------------------------
# A. Admission pipeline integration
# ---------------------------------------------------------------------------


def test_admission_security_gate_via_boundary_adapter_stdlib() -> None:
    """Security gate fires through boundary adapter for stdlib entries."""
    result = run_admission_security_gate_shadow(
        entry_id="core.Analyst",
        payload={"category": "persona", "source_type": "stdlib"},
        provenance={"source": "stdlib", "source_type": "loader"},
    )
    assert result.accepted is True
    # stdlib should not produce shim or plugin warnings
    shim_warns = [w for w in result.warnings if "shim" in w.lower()]
    assert len(shim_warns) == 0


def test_admission_security_gate_via_boundary_adapter_shim() -> None:
    """Security gate fires through boundary adapter for shim entries."""
    result = run_admission_security_gate_shadow(
        entry_id="coerce-hub",
        payload={"category": "governor"},
        shim_metadata={"active": True},
    )
    assert result.accepted is True
    # Shim warns should be non-empty
    assert len(result.warnings) > 0
    assert any("shim" in w.lower() for w in result.warnings)


def test_admission_security_gate_via_boundary_adapter_plugin_warns() -> None:
    """Plugin entry point missing signature produces X7402 warning."""
    result = run_admission_security_gate_shadow(
        entry_id="my-openai-plugin",
        payload={"category": "provider", "source_type": "entry_point"},
        provenance={"source": "entry_point", "source_type": "entry_point"},
    )
    assert result.accepted is True
    sig_warns = [w for w in result.warnings if "unsigned" in w.lower() or "signature" in w.lower()]
    assert len(sig_warns) > 0


def test_admission_security_gate_tamper_detected_rejects() -> None:
    """Tamper-detected entry is marked as not accepted even in shadow mode."""
    result = run_admission_security_gate_shadow(
        entry_id="tampered-entry",
        payload={"category": "provider", "source_type": "workspace"},
        provenance={"source": "workspace", "tamper_status": "DETECTED"},
    )
    assert result.accepted is False
    assert result.rejection_reason is not None
    assert "tamper" in result.rejection_reason.lower()


def test_registry_entry_construction_and_security_gate_pipeline() -> None:
    """Full pipeline: entry construction → boundary validation → security gate."""
    entry = construct_registry_entry(
        {"name": "test-provider", "version": "1.0.0"},
        BoundaryContext(
            boundary="admission_ingestion",
            category="provider",
            namespace="plugins",
            entry_id="test-provider",
            source="entry_point",
        ),
    )
    boundary_diags = validate_registry_entry(entry)
    assert boundary_diags == []

    gate_result = run_admission_security_gate_shadow(
        entry_id="test-provider",
        payload={"category": "provider", "source_type": "entry_point"},
    )
    assert gate_result.accepted is True
    # Should warn about unsigned plugin
    assert len(gate_result.warnings) > 0


# ---------------------------------------------------------------------------
# B. Loader ingestion integration
# ---------------------------------------------------------------------------


def test_stdlib_loader_security_metadata_is_trusted() -> None:
    """Stdlib loader entries are classified TRUSTED."""
    meta = build_stdlib_security_metadata("core.Analyst@1.0", loader_layer="stdlib_loader")
    assert meta.trust_level == SecurityTrustLevel.TRUSTED
    assert meta.admission_mechanism == "stdlib_ingestion"
    diags = validate_security_metadata_shadow(meta, "core.Analyst@1.0", "persona")
    assert diags == []


def test_workspace_loader_security_metadata_is_authorized() -> None:
    """Workspace loader entries are classified AUTHORIZED."""
    result = evaluate_security_shadow(
        "workspace-persona",
        "persona",
        source_type="workspace",
        admission_mechanism="loader_ingestion",
        loader_layer="workspace_loader",
    )
    assert result.security_metadata.trust_level == SecurityTrustLevel.AUTHORIZED
    assert result.security_metadata.admission_mechanism == "loader_ingestion"


def test_scena_registry_overlay_security_gate() -> None:
    """Scena registry overlay entries are AUTHORIZED."""
    result = evaluate_security_shadow(
        "scena.Reviewer",
        "persona",
        source_type="scena",
        admission_mechanism="scena_registry_overlay",
        loader_layer="scena_loader",
    )
    assert result.security_metadata.trust_level == SecurityTrustLevel.AUTHORIZED
    assert result.security_metadata.source_type == "scena"


def test_plugin_loader_missing_signature_warning_produced() -> None:
    """Plugin loader with missing signature emits X7402 warning without rejection."""
    result = evaluate_security_shadow(
        "load_plugins:my-plugin",
        "provider",
        source_type="entry_point",
        admission_mechanism="entry_point_scan",
        loader_layer="plugin_loader",
    )
    assert result.accepted is True
    sig_diags = [d for d in result.diagnostics if d.code == "X7402"]
    assert len(sig_diags) == 1
    assert sig_diags[0].severity == "warning"


def test_shim_loader_security_gate_lifecycle_warning() -> None:
    """Shim-originated loader entry produces lifecycle and guest-trust diagnostics."""
    result = evaluate_security_shadow(
        "legacy-cluster",
        "cluster",
        source_type="legacy_shim",
        admission_mechanism="shim_coercion",
        loader_layer="coerce_runtime_registry_hub",
    )
    assert result.security_metadata.trust_level == SecurityTrustLevel.GUEST
    shim_diags = [d for d in result.diagnostics if d.code == "X7404"]
    assert len(shim_diags) == 1


# ---------------------------------------------------------------------------
# C. Runtime hub integration
# ---------------------------------------------------------------------------


def test_runtime_hub_construction_security_metadata_attached_to_dict() -> None:
    """Security metadata can be attached to a dict (registry entry simulation)."""
    entry_dict: dict = {}
    meta = build_plugin_security_metadata("openai", "chorus.providers")
    attach_security_metadata(entry_dict, meta)
    assert "security_metadata" in entry_dict
    assert entry_dict["security_metadata"]["trust_level"] == "authorized"


def test_runtime_hub_construction_security_diagnostics_recorded() -> None:
    """Security diagnostics are recorded onto a target object."""
    class MockHub:
        security_diagnostics: list = []

    hub = MockHub()
    result = evaluate_security_shadow(
        "openai", "provider", source_type="entry_point"
    )
    record_security_diagnostics(hub, list(result.diagnostics))
    assert len(hub.security_diagnostics) > 0
    first = hub.security_diagnostics[0]
    assert "code" in first
    assert first["code"] == "X7402"


def test_runtime_hub_security_diagnostics_recorded_into_dict() -> None:
    """Security diagnostics can be recorded into a plain dict."""
    target: dict = {}
    result = evaluate_security_shadow(
        "legacy-prov", "provider", source_type="shim"
    )
    record_security_diagnostics(target, list(result.diagnostics))
    assert "security_diagnostics" in target
    assert len(target["security_diagnostics"]) > 0


def test_runtime_hub_diagnostics_sorted_after_recording_multiple() -> None:
    """Diagnostics remain sorted after multiple record calls."""
    class MockHub:
        security_diagnostics: list = []

    hub = MockHub()
    r1 = evaluate_security_shadow("zzz-plugin", "provider", source_type="entry_point")
    r2 = evaluate_security_shadow("aaa-plugin", "provider", source_type="entry_point")
    record_security_diagnostics(hub, list(r1.diagnostics))
    record_security_diagnostics(hub, list(r2.diagnostics))
    entries = hub.security_diagnostics
    for i in range(len(entries) - 1):
        key_a = (entries[i]["category"], entries[i]["entry_name"], entries[i]["code"])
        key_b = (entries[i + 1]["category"], entries[i + 1]["entry_name"], entries[i + 1]["code"])
        assert key_a <= key_b


# ---------------------------------------------------------------------------
# D. Effective IR / overlay integration
# ---------------------------------------------------------------------------


def test_effective_ir_security_metadata_merge_on_overlay() -> None:
    """Merging base+overlay security metadata in effective IR construction."""
    base_meta = build_stdlib_security_metadata("core.Analyst@1.0")
    overlay_meta = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        signature_status=SecuritySignatureStatus.MISSING,
        tamper_status=SecurityTamperStatus.CLEAR,
        source_type="workspace",
        admission_mechanism="workspace_overlay",
        loader_layer="workspace_loader",
    )
    merged = merge_security_metadata(base_meta, overlay_meta)
    # Overlay AUTHORIZED <= base TRUSTED → overlay wins (no demotion)
    assert merged.trust_level == SecurityTrustLevel.AUTHORIZED
    assert merged.admission_mechanism == "workspace_overlay"
    # Signature: base missing, overlay missing → stays MISSING
    assert merged.signature_status == SecuritySignatureStatus.MISSING


def test_effective_ir_security_metadata_tamper_propagates() -> None:
    """Tamper status propagates from overlay through merge."""
    base_meta = build_stdlib_security_metadata("core.Analyst@1.0")
    overlay_meta = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        signature_status=SecuritySignatureStatus.MISSING,
        tamper_status=SecurityTamperStatus.SUSPECTED,
        source_type="workspace",
        admission_mechanism="workspace_overlay",
        loader_layer="workspace_loader",
    )
    merged = merge_security_metadata(base_meta, overlay_meta)
    assert merged.tamper_status == SecurityTamperStatus.SUSPECTED


def test_scena_overlay_shim_origin_demotes_trust() -> None:
    """Shim-originated scena overlay demotes trust in merge."""
    base_meta = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        source_type="workspace",
    )
    shim_meta = build_shim_security_metadata("legacy_scena_shim")
    merged = merge_security_metadata(base_meta, shim_meta)
    assert merged.trust_level == SecurityTrustLevel.GUEST


# ---------------------------------------------------------------------------
# E. Shim path integration
# ---------------------------------------------------------------------------


def test_coerce_shim_security_metadata_shape() -> None:
    """coerce_runtime_registry_hub shim produces canonical GUEST metadata."""
    meta = build_shim_security_metadata(
        "coerce_runtime_registry_hub",
        shim_source_type="compat_shim",
        loader_layer="coerce_runtime_registry_hub",
    )
    assert meta.trust_level == SecurityTrustLevel.GUEST
    assert meta.admission_mechanism == "shim_coercion"
    assert meta.loader_layer == "coerce_runtime_registry_hub"
    assert meta.source_type == "compat_shim"
    assert meta.tamper_status == SecurityTamperStatus.CLEAR


def test_shim_security_gate_result_accepted_warning_not_error() -> None:
    """Shim gate result is accepted (shadow mode) but has warnings."""
    result = evaluate_security_shadow(
        "coerce_runtime_registry_hub",
        "governor",
        source_type="shim",
        admission_mechanism="shim_coercion",
        loader_layer="coerce_runtime_registry_hub",
    )
    assert result.accepted is True
    warnings = [d for d in result.diagnostics if d.severity == "warning"]
    errors = [d for d in result.diagnostics if d.severity == "error"]
    assert len(warnings) > 0
    assert len(errors) == 0


def test_legacy_provider_shim_emits_x7404() -> None:
    """Legacy provider shim path emits X7404 lifecycle diagnostic."""
    result = evaluate_security_shadow(
        "LegacyProviderAdapterShim",
        "provider",
        source_type="legacy_shim",
        admission_mechanism="shim_coercion",
    )
    shim_diags = [d for d in result.diagnostics if d.code == "X7404"]
    assert len(shim_diags) == 1
    assert "X.7.7" in shim_diags[0].details.get("enforcement_ticket", "")
