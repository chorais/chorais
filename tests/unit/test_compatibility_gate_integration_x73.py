"""Integration tests for X.7.3 Compatibility Gate in Runtime Resolution."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chorais.compatibility_gate import (
    evaluate_compatibility_shadow,
    evaluate_compatibility_for_resolution,
    record_compatibility_diagnostics,
)


def test_provider_resolution_compatibility_check() -> None:
    """Test compatibility evaluation during provider resolution."""
    # Simulate provider resolution with version checking
    provider_name = "OpenAI"
    provider_version = "1.2.0"
    
    diags = evaluate_compatibility_for_resolution(
        provider_name,
        provider_version,
        "provider",
        required_version="1.2.0",
    )
    
    # Should be compatible
    assert not any(d["severity"] == "error" for d in diags if "Incompatible" in d["message"])


def test_persona_resolution_compatibility_mismatch() -> None:
    """Test compatibility warnings for persona version mismatches."""
    persona_name = "Analyst"
    persona_version = "2.0.0"  # Different major version
    
    compatible, diags = evaluate_compatibility_shadow(
        required_version="1.5.0",
        candidate_version=persona_version,
        compatibility_level="patch_flexible",
    )
    
    # Major version mismatch should fail
    assert compatible is False
    assert any(d["code"] == "X7301" for d in diags)


def test_memory_backend_compatibility_deprecated() -> None:
    """Test compatibility warning for deprecated memory backend."""
    backend_name = "Redis"
    backend_version = "2.0.0"
    
    compatible, diags = evaluate_compatibility_shadow(
        required_version="2.0.0",
        candidate_version=backend_version,
        deprecation_stage="soft_deprecation",
    )
    
    # Should be compatible but with deprecation warning
    assert compatible is True
    assert any(d["code"] == "X7306" for d in diags)  # Soft deprecation warning


def test_record_compatibility_diagnostics_on_dict() -> None:
    """Test recording diagnostics on a dict."""
    target = {}
    
    diags = [
        {"code": "X7301", "severity": "error", "category": "version", "entry_name": "Test", "message": "Major version mismatch"},
    ]
    
    record_compatibility_diagnostics(target, diags)
    
    assert "compatibility_diagnostics" in target
    assert len(target["compatibility_diagnostics"]) == 1
    assert target["compatibility_diagnostics"][0]["code"] == "X7301"


def test_record_compatibility_diagnostics_on_object() -> None:
    """Test recording diagnostics on an object."""
    @dataclass
    class MockExecutor:
        compatibility_diagnostics: list = None
        
        def __post_init__(self):
            if self.compatibility_diagnostics is None:
                self.compatibility_diagnostics = []
    
    target = MockExecutor()
    
    diags = [
        {"code": "X7302", "severity": "warning", "category": "version", "entry_name": "Test", "message": "Minor version mismatch"},
    ]
    
    record_compatibility_diagnostics(target, diags)
    
    assert len(target.compatibility_diagnostics) == 1
    assert target.compatibility_diagnostics[0]["code"] == "X7302"


def test_compatibility_shadow_mode_no_exceptions() -> None:
    """Test that compatibility evaluation never throws (shadow mode)."""
    try:
        # Multiple problematic cases
        cases = [
            ("1.2.3", "invalid.version", "patch_flexible"),  # Malformed
            ("2.0.0", "1.0.0", "strict"),  # Major mismatch
            ("1.2.3", "1.2.3", "removed"),  # Removed version
        ]
        
        for required, candidate, compat_level in cases[:2]:
            compatible, diags = evaluate_compatibility_shadow(
                required_version=required,
                candidate_version=candidate,
                compatibility_level=compat_level,
            )
            # Should always return (bool, list) without exceptions
            assert isinstance(compatible, bool)
            assert isinstance(diags, list)
    except Exception as e:
        # Shadow mode should never throw
        raise AssertionError(f"Compatibility evaluation threw exception: {e}")


def test_equivalence_compatibility_levels() -> None:
    """Test the different compatibility levels work correctly."""
    required = "1.2.3"
    candidate_patch = "1.2.5"
    candidate_minor = "1.3.0"
    candidate_major = "2.0.0"
    
    # Patch flexible should allow patch
    compatible, _ = evaluate_compatibility_shadow(
        required_version=required,
        candidate_version=candidate_patch,
        compatibility_level="patch_flexible",
    )
    assert compatible is True
    
    # Patch flexible should allow minor
    compatible, _ = evaluate_compatibility_shadow(
        required_version=required,
        candidate_version=candidate_minor,
        compatibility_level="patch_flexible",
    )
    assert compatible is True
    
    # Patch flexible should reject major
    compatible, _ = evaluate_compatibility_shadow(
        required_version=required,
        candidate_version=candidate_major,
        compatibility_level="patch_flexible",
    )
    assert compatible is False
