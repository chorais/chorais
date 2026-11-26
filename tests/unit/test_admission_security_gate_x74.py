"""Unit tests for X.7.4 Admission Security Gate."""

from __future__ import annotations

import pytest

from chorais.admission_security_gate import (
    AdmissionSecurityMetadata,
    SecurityGateDiagnostic,
    SecurityGateResult,
    SecuritySignatureStatus,
    SecurityTamperStatus,
    SecurityTrustLevel,
    build_plugin_security_metadata,
    build_shim_security_metadata,
    build_stdlib_security_metadata,
    evaluate_security_shadow,
    merge_security_metadata,
    run_loader_admission_security_gate_authoritative,
    sorted_diagnostics,
    validate_security_metadata_shadow,
)


# ---------------------------------------------------------------------------
# Trust level classification
# ---------------------------------------------------------------------------


def test_stdlib_source_type_classified_as_trusted() -> None:
    result = run_loader_admission_security_gate_authoritative("core.Analyst", "persona", payload={"source_type": "stdlib"})
    assert result.security_metadata.trust_level == SecurityTrustLevel.TRUSTED
    assert result.accepted is True
    no_trust_diags = [d for d in result.diagnostics if d.code == "X7401"]
    assert len(no_trust_diags) == 0


def test_entry_point_source_type_classified_as_authorized() -> None:
    result = run_loader_admission_security_gate_authoritative("openai", "provider", payload={"source_type": "entry_point"})
    assert result.security_metadata.trust_level == SecurityTrustLevel.AUTHORIZED
    assert result.accepted is True


def test_workspace_source_type_classified_as_authorized() -> None:
    result = run_loader_admission_security_gate_authoritative("my-adapter", "memory", payload={"source_type": "workspace"})
    assert result.security_metadata.trust_level == SecurityTrustLevel.AUTHORIZED


def test_shim_source_type_classified_as_guest() -> None:
    result = run_loader_admission_security_gate_authoritative("legacy-backend", "provider", payload={"source_type": "shim"})
    assert result.security_metadata.trust_level == SecurityTrustLevel.GUEST
    assert any(d.code == "X7404" for d in result.diagnostics)


def test_unknown_source_type_classified_as_untrusted() -> None:
    result = run_loader_admission_security_gate_authoritative("mystery-entry", "provider", payload={"source_type": "unknown_exotic"})
    assert result.security_metadata.trust_level == SecurityTrustLevel.UNTRUSTED
    assert any(d.code == "X7401" for d in result.diagnostics)


def test_empty_source_type_classified_as_untrusted() -> None:
    result = run_loader_admission_security_gate_authoritative("mystery-entry", "provider", payload={"source_type": ""})
    assert result.security_metadata.trust_level == SecurityTrustLevel.UNTRUSTED


# ---------------------------------------------------------------------------
# Signature classification
# ---------------------------------------------------------------------------


def test_entry_point_without_signature_emits_x7402_warning() -> None:
    result = run_loader_admission_security_gate_authoritative("my-plugin", "provider", payload={"source_type": "entry_point"})
    sig_diags = [d for d in result.diagnostics if d.code == "X7402"]
    assert len(sig_diags) == 1
    assert sig_diags[0].severity == "warning"
    assert result.accepted is True  # shadow mode: warning does not reject


def test_plugin_without_signature_emits_x7402_warning() -> None:
    result = run_loader_admission_security_gate_authoritative("my-plugin", "provider", payload={"source_type": "plugin"})
    sig_diags = [d for d in result.diagnostics if d.code == "X7402"]
    assert len(sig_diags) == 1
    assert sig_diags[0].severity == "warning"


def test_stdlib_without_signature_no_x7402_warning() -> None:
    result = run_loader_admission_security_gate_authoritative("core.Analyst", "persona", payload={"source_type": "stdlib"})
    sig_diags = [d for d in result.diagnostics if d.code == "X7402"]
    assert len(sig_diags) == 0


def test_workspace_without_signature_no_x7402_warning() -> None:
    result = run_loader_admission_security_gate_authoritative("workspace-adapter", "memory", payload={"source_type": "workspace"})
    sig_diags = [d for d in result.diagnostics if d.code == "X7402"]
    assert len(sig_diags) == 0


def test_provenance_signed_gives_verified_status() -> None:
    provenance = {"signature_status": "SIGNED", "source_type": "entry_point"}
    result = run_loader_admission_security_gate_authoritative(
        "signed-plugin", "provider", payload={"source_type": "entry_point"}, provenance=provenance
    )
    assert result.security_metadata.signature_status == SecuritySignatureStatus.VERIFIED
    sig_diags = [d for d in result.diagnostics if d.code == "X7402"]
    assert len(sig_diags) == 0


def test_provenance_failed_signature_gives_invalid_status_and_error() -> None:
    provenance = {"signature_status": "FAILED", "source_type": "entry_point"}
    result = run_loader_admission_security_gate_authoritative(
        "broken-plugin", "provider", payload={"source_type": "entry_point"}, provenance=provenance
    )
    assert result.security_metadata.signature_status == SecuritySignatureStatus.INVALID
    error_diags = [d for d in result.diagnostics if d.code == "X7402" and d.severity == "error"]
    assert len(error_diags) == 1


# ---------------------------------------------------------------------------
# Tamper classification
# ---------------------------------------------------------------------------


def test_tamper_clear_by_default() -> None:
    result = run_loader_admission_security_gate_authoritative("clean-entry", "provider", payload={"source_type": "workspace"})
    assert result.security_metadata.tamper_status == SecurityTamperStatus.CLEAR
    assert result.accepted is True


def test_tamper_detected_via_provenance_gives_error_and_rejected() -> None:
    provenance = {"tamper_status": "DETECTED"}
    result = run_loader_admission_security_gate_authoritative(
        "tampered-entry", "provider", payload={"source_type": "workspace"}, provenance=provenance
    )
    assert result.security_metadata.tamper_status == SecurityTamperStatus.DETECTED
    assert result.accepted is False  # DETECTED rejects even in shadow mode
    error_diags = [d for d in result.diagnostics if d.code == "X7403" and d.severity == "error"]
    assert len(error_diags) == 1


def test_tamper_suspected_via_provenance_gives_warning() -> None:
    provenance = {"tamper_status": "SUSPECTED"}
    result = run_loader_admission_security_gate_authoritative(
        "suspect-entry", "provider", payload={"source_type": "workspace"}, provenance=provenance
    )
    assert result.security_metadata.tamper_status == SecurityTamperStatus.SUSPECTED
    warn_diags = [d for d in result.diagnostics if d.code == "X7403" and d.severity == "warning"]
    assert len(warn_diags) == 1
    assert result.accepted is True  # SUSPECTED does not reject in shadow mode


def test_tamper_override_detected_rejects() -> None:
    result = run_loader_admission_security_gate_authoritative(
        "entry", "provider", payload={"source_type": "workspace", "tamper_override": "detected"}
    )
    assert result.security_metadata.tamper_status == SecurityTamperStatus.DETECTED
    assert result.accepted is False


# ---------------------------------------------------------------------------
# Shim lifecycle diagnostics
# ---------------------------------------------------------------------------


def test_shim_entry_always_emits_x7404() -> None:
    result = run_loader_admission_security_gate_authoritative("legacy-prov", "provider", payload={"source_type": "shim"})
    shim_diags = [d for d in result.diagnostics if d.code == "X7404"]
    assert len(shim_diags) == 1
    assert shim_diags[0].severity == "warning"


def test_compat_shim_also_emits_x7404() -> None:
    result = run_loader_admission_security_gate_authoritative("coerce-hub", "governor", payload={"source_type": "compat_shim"})
    shim_diags = [d for d in result.diagnostics if d.code == "X7404"]
    assert len(shim_diags) == 1


# ---------------------------------------------------------------------------
# Missing admission mechanism
# ---------------------------------------------------------------------------


def test_missing_admission_mechanism_emits_x7410_info() -> None:
    result = run_loader_admission_security_gate_authoritative(
        "my-entry", "provider", payload={"source_type": "workspace", "admission_mechanism": "unknown"}
    )
    info_diags = [d for d in result.diagnostics if d.code == "X7410"]
    assert len(info_diags) == 1
    assert info_diags[0].severity == "info"


def test_known_admission_mechanism_no_x7410() -> None:
    result = run_loader_admission_security_gate_authoritative(
        "my-entry", "provider",
        payload={"source_type": "workspace", "admission_mechanism": "entry_point_scan"},
    )
    info_diags = [d for d in result.diagnostics if d.code == "X7410"]
    assert len(info_diags) == 0


# ---------------------------------------------------------------------------
# Validate security metadata shadow
# ---------------------------------------------------------------------------


def test_validate_security_metadata_accepts_valid_dataclass() -> None:
    metadata = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        signature_status=SecuritySignatureStatus.MISSING,
        tamper_status=SecurityTamperStatus.CLEAR,
        source_type="workspace",
    )
    diags = validate_security_metadata_shadow(metadata, "my-entry", "provider")
    assert diags == []


def test_validate_security_metadata_detects_invalid_trust_level() -> None:
    bad_payload = {
        "trust_level": "super_trusted",
        "signature_status": "missing",
        "tamper_status": "clear",
        "source_type": "workspace",
    }
    diags = validate_security_metadata_shadow(bad_payload, "bad-entry", "provider")
    assert any(d.code == "X7407" for d in diags)


def test_validate_security_metadata_detects_tamper_detected() -> None:
    payload = {
        "trust_level": "authorized",
        "signature_status": "missing",
        "tamper_status": "detected",
        "source_type": "workspace",
    }
    diags = validate_security_metadata_shadow(payload, "tampered", "provider")
    error_diags = [d for d in diags if d.code == "X7403" and d.severity == "error"]
    assert len(error_diags) == 1


def test_validate_security_metadata_detects_missing_source_type() -> None:
    payload = {
        "trust_level": "authorized",
        "signature_status": "missing",
        "tamper_status": "clear",
        "source_type": "",
    }
    diags = validate_security_metadata_shadow(payload, "no-source", "provider")
    assert any(d.code == "X7409" for d in diags)


def test_validate_security_metadata_detects_none_input() -> None:
    diags = validate_security_metadata_shadow(None, "no-meta", "provider")  # type: ignore
    assert any(d.code == "X7400" for d in diags)


# ---------------------------------------------------------------------------
# Metadata construction helpers
# ---------------------------------------------------------------------------


def test_build_shim_security_metadata() -> None:
    meta = build_shim_security_metadata("coerce_runtime_registry_hub")
    assert meta.trust_level == SecurityTrustLevel.GUEST
    assert meta.signature_status == SecuritySignatureStatus.MISSING
    assert meta.tamper_status == SecurityTamperStatus.CLEAR
    assert meta.source_type == "shim"
    assert "coerce_runtime_registry_hub" in (meta.trust_reason or "")


def test_build_stdlib_security_metadata() -> None:
    meta = build_stdlib_security_metadata("core.Analyst@1.0")
    assert meta.trust_level == SecurityTrustLevel.TRUSTED
    assert meta.source_type == "stdlib"
    assert meta.admission_mechanism == "stdlib_ingestion"


def test_build_plugin_security_metadata() -> None:
    meta = build_plugin_security_metadata("my-plugin", "chorus.providers")
    assert meta.trust_level == SecurityTrustLevel.AUTHORIZED
    assert meta.source_type == "entry_point"
    assert meta.admission_mechanism == "entry_point_scan"
    assert "chorus.providers" in (meta.trust_reason or "")


# ---------------------------------------------------------------------------
# Merge
# ---------------------------------------------------------------------------


def test_merge_does_not_elevate_trust_level() -> None:
    # base=AUTHORIZED, overlay tries to elevate to TRUSTED → denied
    base = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        source_type="workspace",
    )
    overlay = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.TRUSTED,  # higher rank — elevation attempt
        source_type="stdlib",
    )
    merged = merge_security_metadata(base, overlay)
    # Overlay cannot elevate; merged stays at base AUTHORIZED
    assert merged.trust_level == SecurityTrustLevel.AUTHORIZED


def test_merge_can_lower_trust_level() -> None:
    base = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        source_type="workspace",
    )
    overlay = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.GUEST,  # lower
        source_type="shim",
    )
    merged = merge_security_metadata(base, overlay)
    assert merged.trust_level == SecurityTrustLevel.GUEST


def test_merge_takes_worst_tamper_status() -> None:
    base = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        tamper_status=SecurityTamperStatus.CLEAR,
        source_type="workspace",
    )
    overlay = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        tamper_status=SecurityTamperStatus.SUSPECTED,
        source_type="workspace",
    )
    merged = merge_security_metadata(base, overlay)
    assert merged.tamper_status == SecurityTamperStatus.SUSPECTED


def test_merge_preserves_verified_signature() -> None:
    base = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        signature_status=SecuritySignatureStatus.VERIFIED,
        source_type="entry_point",
    )
    overlay = AdmissionSecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        signature_status=SecuritySignatureStatus.MISSING,
        source_type="workspace",
    )
    merged = merge_security_metadata(base, overlay)
    assert merged.signature_status == SecuritySignatureStatus.VERIFIED


# ---------------------------------------------------------------------------
# Deterministic ordering
# ---------------------------------------------------------------------------


def test_diagnostics_sorted_deterministically() -> None:
    result_a = evaluate_security_shadow(
        "zzz-plugin", "provider", source_type="entry_point"
    )
    result_b = evaluate_security_shadow(
        "aaa-plugin", "provider", source_type="entry_point"
    )
    # Each result is independently sorted
    diags_a = list(result_a.diagnostics)
    diags_b = list(result_b.diagnostics)
    # Re-sorting should give same order
    assert diags_a == sorted_diagnostics(list(result_a.diagnostics))
    assert diags_b == sorted_diagnostics(list(result_b.diagnostics))


def test_diagnostics_sort_by_category_then_entry_then_code() -> None:
    diags = [
        SecurityGateDiagnostic("X7402", "warning", "provider", "z-entry", "msg"),
        SecurityGateDiagnostic("X7401", "warning", "memory", "a-entry", "msg"),
        SecurityGateDiagnostic("X7400", "warning", "provider", "a-entry", "msg"),
    ]
    ordered = sorted_diagnostics(diags)
    assert ordered[0].category == "memory"
    assert ordered[1].category == "provider"
    assert ordered[1].entry_name == "a-entry"
    assert ordered[1].code == "X7400"
    assert ordered[2].entry_name == "z-entry"


# ---------------------------------------------------------------------------
# Shadow mode never throws
# ---------------------------------------------------------------------------


def test_does_not_throw_on_none_provenance() -> None:
    result = evaluate_security_shadow("e", "provider", source_type="workspace", provenance=None)
    assert isinstance(result, SecurityGateResult)


def test_does_not_throw_on_empty_provenance() -> None:
    result = evaluate_security_shadow("e", "provider", source_type="workspace", provenance={})
    assert isinstance(result, SecurityGateResult)


def test_as_dict_is_serializable() -> None:
    result = evaluate_security_shadow("e", "provider", source_type="entry_point")
    d = result.as_dict()
    assert isinstance(d, dict)
    assert "accepted" in d
    assert "security_metadata" in d
    assert "diagnostics" in d
    assert isinstance(d["diagnostics"], list)


def test_canonical_payload_stable() -> None:
    meta = build_plugin_security_metadata("my-plugin", "chorus.providers")
    payload_a = meta.canonical_payload()
    payload_b = meta.canonical_payload()
    assert payload_a == payload_b
