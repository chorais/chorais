"""Golden tests for X.8.7 authoritative shim lifecycle diagnostics.

Validates exact diagnostic output shapes for each lifecycle stage,
and confirms ShimLifecycleViolation carries the exact expected diagnostic.
"""

from __future__ import annotations

import pytest

from chorais.execution.shim_lifecycle_bridge import (
    RegistryShimForbiddenError,
    ShimLifecycleContext,
    ShimLifecycleViolation,
    evaluate_shim_lifecycle_authoritative,
)

# Shared shim entry
SHIM = {"source_type": "shim", "shim_used": True}


def _ctx(stage: str) -> ShimLifecycleContext:
    return ShimLifecycleContext(
        category="governor",
        entry_name="legacy_shim_entry",
        boundary="runtime_hub_construction",
        source_type="shim",
        lifecycle_stage=stage,
    )


# ---------------------------------------------------------------------------
# Golden: active stage
# ---------------------------------------------------------------------------

class TestGoldenActive:
    def test_golden_active_diagnostic(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM, _ctx("active"))
        assert diags == [
            {
                "code": "X8701",
                "severity": "info",
                "category": "governor",
                "entry_name": "legacy_shim_entry",
                "message": "Shim lifecycle stage is Active (authoritative mode)",
                "details": {},
            }
        ]


# ---------------------------------------------------------------------------
# Golden: deprecated stage
# ---------------------------------------------------------------------------

class TestGoldenDeprecated:
    def test_golden_deprecated_diagnostic(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM, _ctx("deprecated"))
        assert diags == [
            {
                "code": "X8702",
                "severity": "warning",
                "category": "governor",
                "entry_name": "legacy_shim_entry",
                "message": "Shim lifecycle stage is Deprecated (authoritative mode)",
                "details": {},
            }
        ]


# ---------------------------------------------------------------------------
# Golden: forbidden stage
# ---------------------------------------------------------------------------

class TestGoldenForbidden:
    def test_golden_forbidden_raises_violation(self) -> None:
        with pytest.raises(RegistryShimForbiddenError) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM, _ctx("forbidden"))
        exc = exc_info.value
        assert exc.entry_name == "legacy_shim_entry"
        assert exc.category == "governor"
        assert exc.diagnostic == {
            "code": "X8703",
            "severity": "error",
            "category": "governor",
            "entry_name": "legacy_shim_entry",
            "message": "Shim lifecycle stage is Forbidden — execution rejected",
            "details": {},
        }

    def test_golden_forbidden_str_repr(self) -> None:
        with pytest.raises(RegistryShimForbiddenError) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM, _ctx("forbidden"))
        text = str(exc_info.value)
        assert "legacy_shim_entry" in text
        assert "governor" in text


# ---------------------------------------------------------------------------
# Golden: removed stage
# ---------------------------------------------------------------------------

class TestGoldenRemoved:
    def test_golden_removed_raises_violation(self) -> None:
        with pytest.raises(ShimLifecycleViolation) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM, _ctx("removed"))
        exc = exc_info.value
        assert exc.stage == "removed"
        assert exc.entry_name == "legacy_shim_entry"
        assert exc.category == "governor"
        assert exc.diagnostic == {
            "code": "X8704",
            "severity": "error",
            "category": "governor",
            "entry_name": "legacy_shim_entry",
            "message": "Shim lifecycle stage is Removed — execution rejected",
            "details": {},
        }


# ---------------------------------------------------------------------------
# Golden: fallback path
# ---------------------------------------------------------------------------

class TestGoldenFallback:
    def test_golden_deprecated_with_fallback(self) -> None:
        ctx = ShimLifecycleContext(
            category="governor",
            entry_name="legacy_shim_entry",
            boundary="runtime_hub_construction",
            source_type="shim",
            lifecycle_stage="deprecated",
            fallback_triggered=True,
        )
        diags = evaluate_shim_lifecycle_authoritative(SHIM, ctx)
        # Sorted: error=0, warning=1, info=2; both warning so sorted by code
        codes = [d["code"] for d in diags]
        assert "X8702" in codes
        assert "X8708" in codes
        fallback_diag = next(d for d in diags if d["code"] == "X8708")
        assert fallback_diag == {
            "code": "X8708",
            "severity": "warning",
            "category": "governor",
            "entry_name": "legacy_shim_entry",
            "message": "Shim fallback path triggered unexpectedly (authoritative mode)",
            "details": {},
        }


# ---------------------------------------------------------------------------
# Golden: unknown stage
# ---------------------------------------------------------------------------

class TestGoldenUnknown:
    def test_golden_unknown_stage(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM, _ctx("superseded"))
        assert len(diags) == 1
        assert diags[0]["code"] == "X8705"
        assert diags[0]["severity"] == "warning"
        assert "superseded" in diags[0]["message"]


# ---------------------------------------------------------------------------
# Golden: projection reproducibility
# ---------------------------------------------------------------------------

class TestGoldenReproducibility:
    def test_active_diagnostic_stable(self) -> None:
        d1 = evaluate_shim_lifecycle_authoritative(SHIM, _ctx("active"))
        d2 = evaluate_shim_lifecycle_authoritative(SHIM, _ctx("active"))
        assert d1 == d2

    def test_deprecated_diagnostic_stable(self) -> None:
        d1 = evaluate_shim_lifecycle_authoritative(SHIM, _ctx("deprecated"))
        d2 = evaluate_shim_lifecycle_authoritative(SHIM, _ctx("deprecated"))
        assert d1 == d2

    def test_forbidden_violation_diagnostic_stable(self) -> None:
        d1 = None
        d2 = None
        try:
            evaluate_shim_lifecycle_authoritative(SHIM, _ctx("forbidden"))
        except RegistryShimForbiddenError as exc:
            d1 = exc.diagnostic
        try:
            evaluate_shim_lifecycle_authoritative(SHIM, _ctx("forbidden"))
        except RegistryShimForbiddenError as exc:
            d2 = exc.diagnostic
        assert d1 is not None
        assert d1 == d2
