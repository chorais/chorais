"""Unit tests for X.7.3 Compatibility Gate."""

from __future__ import annotations

from chorais.compatibility_gate import (
    evaluate_compatibility_shadow,
    validate_version_metadata_shadow,
    evaluate_compatibility_for_resolution,
    SemanticVersionTuple,
)


def test_semantic_version_parsing() -> None:
    """Test semantic version parsing."""
    v = SemanticVersionTuple.parse("1.2.3")
    assert v.major == 1
    assert v.minor == 2
    assert v.patch == 3
    assert str(v) == "1.2.3"


def test_evaluate_compatibility_exact_match() -> None:
    """Test exact version match is compatible."""
    compatible, diagnostics = evaluate_compatibility_shadow(
        required_version="1.2.3",
        candidate_version="1.2.3",
        compatibility_level="strict",
    )
    assert compatible is True
    assert len(diagnostics) == 0


def test_evaluate_compatibility_patch_flexible() -> None:
    """Test patch-flexible allows patch version differences."""
    compatible, diagnostics = evaluate_compatibility_shadow(
        required_version="1.2.0",
        candidate_version="1.2.3",
        compatibility_level="patch_flexible",
    )
    assert compatible is True
    assert len(diagnostics) == 0


def test_evaluate_compatibility_minor_mismatch_strict() -> None:
    """Test strict mode rejects minor version mismatch."""
    compatible, diagnostics = evaluate_compatibility_shadow(
        required_version="1.2.0",
        candidate_version="1.3.0",
        compatibility_level="strict",
    )
    assert compatible is False
    assert any(d["code"] == "X7302" for d in diagnostics)


def test_evaluate_compatibility_major_mismatch_always_fails() -> None:
    """Test major version mismatch always fails."""
    compatible, diagnostics = evaluate_compatibility_shadow(
        required_version="1.2.0",
        candidate_version="2.0.0",
        compatibility_level="patch_flexible",
    )
    assert compatible is False
    assert any(d["code"] == "X7301" for d in diagnostics)


def test_evaluate_compatibility_hard_deprecation() -> None:
    """Test hard deprecation is incompatible."""
    compatible, diagnostics = evaluate_compatibility_shadow(
        required_version="1.2.0",
        candidate_version="1.2.0",
        deprecation_stage="hard_deprecation",
    )
    assert compatible is False
    assert any(d["code"] == "X7305" for d in diagnostics)


def test_evaluate_compatibility_soft_deprecation_warns() -> None:
    """Test soft deprecation produces warning but is compatible."""
    compatible, diagnostics = evaluate_compatibility_shadow(
        required_version="1.2.0",
        candidate_version="1.2.0",
        deprecation_stage="soft_deprecation",
    )
    assert compatible is True
    assert any(d["code"] == "X7306" for d in diagnostics)
    assert any(d["severity"] == "warning" for d in diagnostics)


def test_evaluate_compatibility_removed() -> None:
    """Test removed version is incompatible."""
    compatible, diagnostics = evaluate_compatibility_shadow(
        required_version="1.2.0",
        candidate_version="1.2.0",
        deprecation_stage="removed",
    )
    assert compatible is False
    assert any(d["code"] == "X7304" for d in diagnostics)


def test_validate_version_metadata_missing() -> None:
    """Test missing version metadata detection."""
    diagnostics = validate_version_metadata_shadow("", "TestProvider")
    assert len(diagnostics) > 0
    assert any(d["code"] == "X7310" for d in diagnostics)


def test_validate_version_metadata_malformed() -> None:
    """Test malformed version detection."""
    diagnostics = validate_version_metadata_shadow("not.a.valid.version", "TestProvider")
    assert len(diagnostics) > 0
    assert any(d["code"] == "X7312" for d in diagnostics)


def test_evaluate_compatibility_for_resolution_missing_version() -> None:
    """Test resolution with missing version metadata."""
    diagnostics = evaluate_compatibility_for_resolution(
        "TestProvider",
        None,
        "provider",
    )
    assert len(diagnostics) > 0
    assert any(d["code"] == "X7310" for d in diagnostics)


def test_evaluate_compatibility_for_resolution_with_requirement() -> None:
    """Test resolution with version requirement."""
    diagnostics = evaluate_compatibility_for_resolution(
        "TestProvider",
        "1.2.3",
        "provider",
        required_version="1.2.0",
    )
    # Version is compatible (patch_flexible), so no incompatibility errors
    assert not any(d["severity"] == "error" for d in diagnostics if "Incompatible" in d["message"])


def test_compatibility_diagnostics_are_sorted() -> None:
    """Test that diagnostics are sorted deterministically."""
    # Create multiple diagnostics out of order
    compatible, diags = evaluate_compatibility_shadow(
        required_version="2.0.0",  # Major mismatch
        candidate_version="1.2.0",
        deprecation_stage="soft_deprecation",
    )
    
    # Should have major version error and deprecation warning
    codes = [d["code"] for d in diags]
    assert codes == sorted(codes)


def test_compatibility_diagnostics_deterministic_ordering() -> None:
    """Test diagnostic sorting is truly deterministic."""
    from chorais.compatibility_gate import record_compatibility_diagnostics
    
    target = {"compatibility_diagnostics": []}
    
    diags = [
        {"code": "X7306", "severity": "warning", "category": "deprecation", "entry_name": "C", "message": "msg"},
        {"code": "X7301", "severity": "error", "category": "version", "entry_name": "A", "message": "msg"},
        {"code": "X7302", "severity": "warning", "category": "version", "entry_name": "B", "message": "msg"},
    ]
    
    record_compatibility_diagnostics(target, diags)
    
    codes = [d["code"] for d in target["compatibility_diagnostics"]]
    assert codes == ["X7301", "X7302", "X7306"]  # Sorted by code
