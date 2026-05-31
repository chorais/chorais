"""Golden tests for X.7.4 Discovery Security Gate — deterministic diagnostics and serialization.

These tests pin the exact structure of security diagnostics and metadata payloads
produced by the shadow gate, ensuring that governance logs remain stable across
code changes.
"""

from __future__ import annotations

from chorais.discovery_security_gate import (
    DiscoverySecurityMetadata,
    SecuritySignatureStatus,
    SecurityTamperStatus,
    SecurityTrustLevel,
    build_plugin_security_metadata,
    build_shim_security_metadata,
    build_stdlib_security_metadata,
    evaluate_security_shadow,
)


# ---------------------------------------------------------------------------
# Golden: stdlib entry — no diagnostics, TRUSTED metadata
# ---------------------------------------------------------------------------


def test_golden_stdlib_no_diagnostics() -> None:
    """Stdlib entry produces zero diagnostics."""
    result = evaluate_security_shadow(
        "core.Analyst",
        "persona",
        source_type="stdlib",
        discovery_mechanism="stdlib_ingestion",
        loader_layer="stdlib_loader",
    )
    assert result.accepted is True
    # Only X7410 can fire if discovery_mechanism is known; we set it so none fires
    assert result.diagnostics == ()


def test_golden_stdlib_metadata_payload() -> None:
    """Stdlib metadata canonical payload has exact expected shape."""
    meta = build_stdlib_security_metadata("core.Analyst@1.0")
    payload = meta.canonical_payload()
    assert payload == {
        "trust_level": "trusted",
        "trust_reason": "stdlib_first_party:core.Analyst@1.0",
        "signature_status": "missing",
        "signature_algorithm": None,
        "tamper_status": "clear",
        "source_type": "stdlib",
        "discovery_mechanism": "stdlib_ingestion",
        "loader_layer": "stdlib_loader",
        "federation_trust_anchor": None,
    }


# ---------------------------------------------------------------------------
# Golden: plugin entry — X7402 warning, X7410 info
# ---------------------------------------------------------------------------


def test_golden_plugin_diagnostics_structure() -> None:
    """Plugin entry produces exactly X7402 + X7410 diagnostics in sorted order."""
    result = evaluate_security_shadow(
        "openai-plugin",
        "provider",
        source_type="entry_point",
        discovery_mechanism="unknown",
        loader_layer="entry_point_scan",
    )
    assert result.accepted is True
    assert len(result.diagnostics) == 2

    # sorted by (category, entry_name, code)
    codes = [d.code for d in result.diagnostics]
    assert codes == sorted(codes)

    sig_diag = result.diagnostics[0]
    assert sig_diag.code == "X7402"
    assert sig_diag.severity == "warning"
    assert sig_diag.category == "provider"
    assert sig_diag.entry_name == "openai-plugin"

    disc_diag = result.diagnostics[1]
    assert disc_diag.code == "X7410"
    assert disc_diag.severity == "info"


def test_golden_plugin_metadata_payload() -> None:
    """Plugin metadata canonical payload has exact expected shape."""
    meta = build_plugin_security_metadata("openai-plugin", "chorus.providers")
    payload = meta.canonical_payload()
    assert payload == {
        "trust_level": "authorized",
        "trust_reason": "plugin_entry_point:chorus.providers:openai-plugin",
        "signature_status": "missing",
        "signature_algorithm": None,
        "tamper_status": "clear",
        "source_type": "entry_point",
        "discovery_mechanism": "entry_point_scan",
        "loader_layer": "entry_point_scan",
        "federation_trust_anchor": None,
    }


# ---------------------------------------------------------------------------
# Golden: shim entry — X7404 + X7410
# ---------------------------------------------------------------------------


def test_golden_shim_diagnostics_structure() -> None:
    """Shim entry produces exactly X7404 + X7410 diagnostics in sorted order."""
    result = evaluate_security_shadow(
        "coerce_hub",
        "governor",
        source_type="shim",
        discovery_mechanism="unknown",
        loader_layer="coerce_runtime_registry_hub",
    )
    assert result.accepted is True
    codes = [d.code for d in result.diagnostics]
    assert "X7404" in codes
    assert "X7410" in codes
    assert codes == sorted(codes)

    shim_diag = next(d for d in result.diagnostics if d.code == "X7404")
    assert shim_diag.severity == "warning"
    assert shim_diag.category == "governor"
    assert shim_diag.details["enforcement_ticket"] == "X.7.7"


def test_golden_shim_metadata_payload() -> None:
    """Shim metadata canonical payload has exact expected shape."""
    meta = build_shim_security_metadata(
        "coerce_runtime_registry_hub",
        shim_source_type="compat_shim",
        loader_layer="coerce_runtime_registry_hub",
    )
    payload = meta.canonical_payload()
    assert payload == {
        "trust_level": "guest",
        "trust_reason": "shim_originated:coerce_runtime_registry_hub",
        "signature_status": "missing",
        "signature_algorithm": None,
        "tamper_status": "clear",
        "source_type": "compat_shim",
        "discovery_mechanism": "shim_coercion",
        "loader_layer": "coerce_runtime_registry_hub",
        "federation_trust_anchor": None,
    }


# ---------------------------------------------------------------------------
# Golden: tamper-detected entry — rejected, X7403 error
# ---------------------------------------------------------------------------


def test_golden_tamper_detected_diagnostics() -> None:
    """Tamper-detected entry produces X7403 error and is rejected."""
    result = evaluate_security_shadow(
        "tampered-entry",
        "provider",
        source_type="workspace",
        discovery_mechanism="loader_ingestion",
        loader_layer="workspace_loader",
        provenance={"tamper_status": "DETECTED"},
    )
    assert result.accepted is False
    assert len(result.diagnostics) == 1

    diag = result.diagnostics[0]
    assert diag.code == "X7403"
    assert diag.severity == "error"
    assert diag.category == "provider"
    assert diag.entry_name == "tampered-entry"
    assert "MUST NOT" in diag.message
    assert diag.details.get("hard_block") is True


# ---------------------------------------------------------------------------
# Golden: untrusted source type — X7401 + X7410
# ---------------------------------------------------------------------------


def test_golden_untrusted_source_diagnostics() -> None:
    """Unknown source type produces X7401 warning and UNTRUSTED trust level."""
    result = evaluate_security_shadow(
        "exotic-thing",
        "memory",
        source_type="exotic_source",
        discovery_mechanism="unknown",
        loader_layer="unknown",
    )
    assert result.accepted is True
    assert result.security_metadata.trust_level == SecurityTrustLevel.UNTRUSTED

    codes = [d.code for d in result.diagnostics]
    assert "X7401" in codes
    assert "X7410" in codes
    assert codes == sorted(codes)

    untrusted_diag = next(d for d in result.diagnostics if d.code == "X7401")
    assert untrusted_diag.severity == "warning"
    assert "exotic_source" in untrusted_diag.message


# ---------------------------------------------------------------------------
# Golden: as_dict serialization shape
# ---------------------------------------------------------------------------


def test_golden_as_dict_top_level_keys() -> None:
    """SecurityGateResult.as_dict() has stable top-level keys."""
    result = evaluate_security_shadow(
        "my-provider",
        "provider",
        source_type="workspace",
        discovery_mechanism="loader_ingestion",
        loader_layer="workspace_loader",
    )
    d = result.as_dict()
    assert set(d.keys()) == {"accepted", "security_metadata", "diagnostics"}


def test_golden_security_metadata_dict_keys() -> None:
    """DiscoverySecurityMetadata.canonical_payload() has stable keys."""
    meta = DiscoverySecurityMetadata(
        trust_level=SecurityTrustLevel.AUTHORIZED,
        signature_status=SecuritySignatureStatus.MISSING,
        tamper_status=SecurityTamperStatus.CLEAR,
        source_type="workspace",
        discovery_mechanism="loader_ingestion",
        loader_layer="workspace_loader",
    )
    payload = meta.canonical_payload()
    assert set(payload.keys()) == {
        "trust_level",
        "trust_reason",
        "signature_status",
        "signature_algorithm",
        "tamper_status",
        "source_type",
        "discovery_mechanism",
        "loader_layer",
        "federation_trust_anchor",
    }


def test_golden_diagnostic_dict_keys() -> None:
    """SecurityGateDiagnostic serialized dict has stable keys."""
    result = evaluate_security_shadow(
        "openai", "provider", source_type="entry_point",
        discovery_mechanism="entry_point_scan",
    )
    diag_dicts = result.as_dict()["diagnostics"]
    assert len(diag_dicts) > 0
    for d in diag_dicts:
        assert set(d.keys()) == {
            "code", "severity", "category", "entry_name", "message", "source_type", "details"
        }


# ---------------------------------------------------------------------------
# Golden: deterministic reproducibility across calls
# ---------------------------------------------------------------------------


def test_golden_same_inputs_produce_same_diagnostic_codes() -> None:
    """Same inputs always produce identical diagnostic code sequence."""
    def run() -> list[str]:
        result = evaluate_security_shadow(
            "my-plugin",
            "provider",
            source_type="entry_point",
            discovery_mechanism="unknown",
        )
        return [d.code for d in result.diagnostics]

    assert run() == run() == run()


def test_golden_same_inputs_produce_same_metadata_payload() -> None:
    """Same inputs always produce identical canonical metadata payload."""
    def run() -> dict:
        meta = build_plugin_security_metadata("test-plugin", "chorus.providers")
        return meta.canonical_payload()

    assert run() == run() == run()
