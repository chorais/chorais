"""Unit tests for X.8.7 shim lifecycle authoritative enforcement.

Covers:
- ShimLifecycleViolation exception class and fields
- evaluate_shim_lifecycle_authoritative for all stage cases
- Shadow mode removal (evaluate_shim_lifecycle_shadow not accessible)
"""

from __future__ import annotations

import pytest

from chorais.execution.shim_lifecycle_bridge import (
    RegistryShimForbiddenError,
    ShimLifecycleContext,
    ShimLifecycleViolation,
    evaluate_shim_lifecycle_authoritative,
)

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

SHIM_ENTRY = {"source_type": "shim", "shim_used": True}
NON_SHIM_ENTRY = {"source_type": "workspace", "name": "regular_provider"}


def _ctx(stage: str, *, fallback: bool = False) -> ShimLifecycleContext:
    return ShimLifecycleContext(
        category="providers",
        entry_name="test_entry",
        boundary="test_boundary",
        source_type="shim",
        lifecycle_stage=stage,
        fallback_triggered=fallback,
    )


# ---------------------------------------------------------------------------
# X.8.7.1 — ShimLifecycleViolation exception
# ---------------------------------------------------------------------------

class TestShimLifecycleViolation:
    def test_is_runtime_error(self) -> None:
        exc = ShimLifecycleViolation(
            stage="forbidden",
            entry_name="test_entry",
            category="providers",
            diagnostic={"code": "X8703", "message": "Forbidden"},
        )
        assert isinstance(exc, RuntimeError)

    def test_fields_populated(self) -> None:
        diag = {"code": "X8703", "severity": "error", "message": "Forbidden"}
        exc = ShimLifecycleViolation(
            stage="forbidden",
            entry_name="my_entry",
            category="pipes",
            diagnostic=diag,
        )
        assert exc.stage == "forbidden"
        assert exc.entry_name == "my_entry"
        assert exc.category == "pipes"
        assert exc.diagnostic == diag

    def test_str_includes_stage_and_entry(self) -> None:
        exc = ShimLifecycleViolation(
            stage="removed",
            entry_name="old_provider",
            category="providers",
            diagnostic={"code": "X8704", "message": "Removed"},
        )
        text = str(exc)
        assert "removed" in text
        assert "old_provider" in text
        assert "providers" in text

    def test_str_includes_diagnostic_message(self) -> None:
        exc = ShimLifecycleViolation(
            stage="forbidden",
            entry_name="e",
            category="c",
            diagnostic={"code": "X8703", "message": "Forbidden — execution rejected"},
        )
        assert "Forbidden — execution rejected" in str(exc)

    def test_can_be_raised_and_caught(self) -> None:
        with pytest.raises(ShimLifecycleViolation) as exc_info:
            raise ShimLifecycleViolation(
                stage="removed",
                entry_name="entry",
                category="cat",
                diagnostic={"code": "X8704"},
            )
        assert exc_info.value.stage == "removed"

    def test_importable_from_module(self) -> None:
        import importlib
        mod = importlib.import_module("chorais.execution.shim_lifecycle_bridge")
        assert hasattr(mod, "ShimLifecycleViolation")
        assert "ShimLifecycleViolation" in mod.__all__


# ---------------------------------------------------------------------------
# X.8.7.2 — evaluate_shim_lifecycle_authoritative
# ---------------------------------------------------------------------------

class TestAuthoritativeEvaluationActive:
    def test_active_returns_info_no_raise(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("active"))
        assert len(diags) == 1
        assert diags[0]["code"] == "X8701"
        assert diags[0]["severity"] == "info"

    def test_active_message(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("active"))
        assert "Active" in diags[0]["message"]
        assert "authoritative" in diags[0]["message"]

    def test_active_has_category_and_entry_name(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("active"))
        assert diags[0]["category"] == "providers"
        assert diags[0]["entry_name"] == "test_entry"


class TestAuthoritativeEvaluationDeprecated:
    def test_deprecated_returns_warning_no_raise(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("deprecated"))
        assert len(diags) == 1
        assert diags[0]["code"] == "X8702"
        assert diags[0]["severity"] == "warning"

    def test_deprecated_message(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("deprecated"))
        assert "Deprecated" in diags[0]["message"]
        assert "authoritative" in diags[0]["message"]


class TestAuthoritativeEvaluationForbidden:
    def test_forbidden_raises(self) -> None:
        with pytest.raises(RegistryShimForbiddenError):
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("forbidden"))

    def test_forbidden_raises_with_x8703(self) -> None:
        with pytest.raises(RegistryShimForbiddenError) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("forbidden"))
        assert exc_info.value.diagnostic["code"] == "X8703"

    def test_forbidden_exception_stage(self) -> None:
        with pytest.raises(RegistryShimForbiddenError):
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("forbidden"))

    def test_forbidden_exception_fields_complete(self) -> None:
        with pytest.raises(RegistryShimForbiddenError) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("forbidden"))
        exc = exc_info.value
        assert exc.entry_name == "test_entry"
        assert exc.category == "providers"
        assert exc.diagnostic["severity"] == "error"

    def test_forbidden_uppercase_normalised(self) -> None:
        """Stage comparison must be case-insensitive."""
        with pytest.raises(RegistryShimForbiddenError):
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("FORBIDDEN"))


class TestAuthoritativeEvaluationRemoved:
    def test_removed_raises(self) -> None:
        with pytest.raises(ShimLifecycleViolation):
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("removed"))

    def test_removed_raises_with_x8704(self) -> None:
        with pytest.raises(ShimLifecycleViolation) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("removed"))
        assert exc_info.value.diagnostic["code"] == "X8704"

    def test_removed_exception_stage(self) -> None:
        with pytest.raises(ShimLifecycleViolation) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("removed"))
        assert exc_info.value.stage == "removed"

    def test_removed_uppercase_normalised(self) -> None:
        with pytest.raises(ShimLifecycleViolation):
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("REMOVED"))


class TestAuthoritativeEvaluationUnknown:
    def test_unknown_stage_returns_warning_no_raise(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("superseded"))
        assert len(diags) == 1
        assert diags[0]["code"] == "X8705"
        assert diags[0]["severity"] == "warning"

    def test_empty_stage_treated_as_active(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx(""))
        assert diags[0]["code"] == "X8701"

    def test_whitespace_stage_treated_as_active(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("   "))
        assert diags[0]["code"] == "X8701"


class TestAuthoritativeEvaluationFallback:
    def test_fallback_adds_x8708(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("active", fallback=True))
        codes = [d["code"] for d in diags]
        assert "X8708" in codes

    def test_fallback_with_deprecated_both_present(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("deprecated", fallback=True))
        codes = [d["code"] for d in diags]
        assert "X8702" in codes
        assert "X8708" in codes


class TestAuthoritativeEvaluationNonShim:
    def test_non_shim_returns_empty(self) -> None:
        ctx = ShimLifecycleContext(
            category="providers",
            entry_name="regular_provider",
            boundary="test",
            source_type="workspace",
            lifecycle_stage="forbidden",  # even forbidden returns empty for non-shim
        )
        diags = evaluate_shim_lifecycle_authoritative(NON_SHIM_ENTRY, ctx)
        assert diags == []

    def test_non_shim_forbidden_no_raise(self) -> None:
        ctx = ShimLifecycleContext(
            category="providers",
            entry_name="regular_provider",
            boundary="test",
            source_type="workspace",
            lifecycle_stage="forbidden",
        )
        # Must NOT raise — entry is not a shim
        diags = evaluate_shim_lifecycle_authoritative(NON_SHIM_ENTRY, ctx)
        assert diags == []


class TestAuthoritativeExportedInAll:
    def test_in_all(self) -> None:
        import chorais.execution.shim_lifecycle_bridge as mod
        assert "evaluate_shim_lifecycle_authoritative" in mod.__all__


# ---------------------------------------------------------------------------
# Shadow mode removal (X.8.8.15)
# ---------------------------------------------------------------------------

class TestShadowModeRemoval:
    def test_shadow_function_not_in_all(self) -> None:
        import chorais.execution.shim_lifecycle_bridge as mod
        assert "evaluate_shim_lifecycle_shadow" not in mod.__all__

    def test_shadow_function_not_importable(self) -> None:
        with pytest.raises(ImportError):
            from chorais.execution.shim_lifecycle_bridge import evaluate_shim_lifecycle_shadow  # noqa: F401

    def test_shadow_metadata_function_not_in_all(self) -> None:
        import chorais.execution.shim_lifecycle_bridge as mod
        assert "validate_shim_metadata_shadow" not in mod.__all__

    def test_shadow_metadata_function_not_importable(self) -> None:
        with pytest.raises(ImportError):
            from chorais.execution.shim_lifecycle_bridge import validate_shim_metadata_shadow  # noqa: F401

    def test_authoritative_codes_in_x87xx_namespace(self) -> None:
        for stage in ("active", "deprecated"):
            diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx(stage))
            for d in diags:
                assert d["code"].startswith("X87"), f"Expected X87xx code, got {d['code']}"
