"""Golden tests for X.7.7 shim lifecycle diagnostics and serialization.

Updated in X.8.8.12 to use authoritative-only lifecycle evaluation.
"""

from __future__ import annotations

import pytest

from chorais.execution.shim_lifecycle_bridge import (
    RegistryShimForbiddenError,
    ShimLifecycleContext,
    ShimLifecycleViolation,
    default_shim_metadata,
    evaluate_shim_lifecycle_authoritative,
    validate_shim_metadata,
)


def test_golden_shim_metadata_payload_shape() -> None:
    payload = default_shim_metadata(
        shim_source="coerce_runtime_registry_hub",
        lifecycle_stage="deprecated",
        shim_reason="runtime_hub_coercion",
        shim_path="execution.compat.provider_registry_shim.coerce_runtime_registry_hub",
        deprecation_level="warning",
        override_flags={"coercion": True},
    ).canonical_payload()

    assert set(payload.keys()) == {
        "shim_source",
        "shim_version",
        "shim_lifecycle_stage",
        "shim_reason",
        "shim_path",
        "shim_deprecation_level",
        "shim_override_flags",
    }


def test_golden_forbidden_stage_raises_violation() -> None:
    """Authoritative lifecycle raises RegistryShimForbiddenError for forbidden stage."""
    with pytest.raises(RegistryShimForbiddenError) as exc_info:
        evaluate_shim_lifecycle_authoritative(
            {"source_type": "shim", "shim_used": True},
            ShimLifecycleContext(
                category="governor",
                entry_name="legacy_shim_entry",
                boundary="runtime_hub_construction",
                source_type="shim",
                lifecycle_stage="forbidden",
            ),
        )
    violation = exc_info.value
    assert violation.entry_name == "legacy_shim_entry"
    assert violation.category == "governor"
    assert violation.diagnostic["code"] == "X8703"
    assert violation.diagnostic["severity"] == "error"
    assert "Forbidden" in violation.diagnostic["message"]


def test_golden_missing_metadata_diagnostic() -> None:
    """Authoritative validate_shim_metadata emits X8709 for missing shim metadata."""
    diags = validate_shim_metadata(
        {"source_type": "shim"},
        ShimLifecycleContext(
            category="provider",
            entry_name="legacy_provider",
            boundary="runtime_hub_construction",
            source_type="shim",
        ),
    )
    assert diags == [
        {
            "code": "X8709",
            "severity": "warning",
            "category": "provider",
            "entry_name": "legacy_provider",
            "message": "Shim-originated entry is missing canonical shim metadata",
            "details": {},
        }
    ]


def test_golden_projection_reproducible() -> None:
    """Authoritative lifecycle evaluation is deterministic."""
    def run() -> list[dict[str, object]]:
        return evaluate_shim_lifecycle_authoritative(
            {"source_type": "shim", "shim_used": True},
            ShimLifecycleContext(
                category="provider",
                entry_name="legacy_provider",
                boundary="runtime_hub_construction",
                source_type="shim",
                lifecycle_stage="deprecated",
            ),
        )

    assert run() == run() == run()

