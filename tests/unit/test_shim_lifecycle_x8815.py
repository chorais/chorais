"""X.8.8.15 — Shim Lifecycle Shadow‑Path Removal regression tests.

Verifies:
- evaluate_shim_lifecycle_shadow and validate_shim_metadata_shadow are not
  accessible from the shim_lifecycle_bridge module.
- No shadow lifecycle callsites remain in any production runtime surface.
- All lifecycle violations raise authoritative error contracts exclusively.
- RegistryShimForbiddenError is used for forbidden lifecycle stages.
- ShimLifecycleViolation is used for removed lifecycle stages.
- Deprecated lifecycle metadata fields are rejected / no longer present.
- Lifecycle metadata is normalised across scena builder, IR builder, and
  orchestrator surfaces.
- No fallback lifecycle paths remain.
"""

from __future__ import annotations

import importlib
import inspect

import pytest

from chorais.execution.shim_lifecycle_bridge import (
    RegistryShimForbiddenError,
    ShimLifecycleContext,
    ShimLifecycleViolation,
    evaluate_shim_lifecycle_authoritative,
    validate_shim_metadata,
)

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

SHIM_ENTRY = {"source_type": "shim", "shim_used": True}
NON_SHIM_ENTRY = {"source_type": "workspace", "name": "regular_provider"}


def _ctx(
    stage: str,
    *,
    category: str = "providers",
    entry_name: str = "test_entry",
    source_type: str = "shim",
    fallback: bool = False,
) -> ShimLifecycleContext:
    return ShimLifecycleContext(
        category=category,
        entry_name=entry_name,
        boundary="x8815_test_boundary",
        source_type=source_type,
        lifecycle_stage=stage,
        fallback_triggered=fallback,
    )


# ---------------------------------------------------------------------------
# Section A — Shadow Evaluator Removal
# ---------------------------------------------------------------------------


class TestShadowEvaluatorRemoval:
    """A.x — evaluate_shim_lifecycle_shadow and validate_shim_metadata_shadow
    must not be accessible anywhere in the module."""

    def test_shadow_lifecycle_not_in_all(self) -> None:
        mod = importlib.import_module("chorais.execution.shim_lifecycle_bridge")
        assert "evaluate_shim_lifecycle_shadow" not in mod.__all__

    def test_shadow_lifecycle_not_importable(self) -> None:
        with pytest.raises(ImportError):
            from chorais.execution.shim_lifecycle_bridge import evaluate_shim_lifecycle_shadow  # noqa: F401

    def test_shadow_lifecycle_not_in_module_namespace(self) -> None:
        mod = importlib.import_module("chorais.execution.shim_lifecycle_bridge")
        assert not hasattr(mod, "evaluate_shim_lifecycle_shadow")

    def test_shadow_metadata_not_in_all(self) -> None:
        mod = importlib.import_module("chorais.execution.shim_lifecycle_bridge")
        assert "validate_shim_metadata_shadow" not in mod.__all__

    def test_shadow_metadata_not_importable(self) -> None:
        with pytest.raises(ImportError):
            from chorais.execution.shim_lifecycle_bridge import validate_shim_metadata_shadow  # noqa: F401

    def test_shadow_metadata_not_in_module_namespace(self) -> None:
        mod = importlib.import_module("chorais.execution.shim_lifecycle_bridge")
        assert not hasattr(mod, "validate_shim_metadata_shadow")

    def test_authoritative_evaluator_in_all(self) -> None:
        mod = importlib.import_module("chorais.execution.shim_lifecycle_bridge")
        assert "evaluate_shim_lifecycle_authoritative" in mod.__all__

    def test_authoritative_metadata_in_all(self) -> None:
        mod = importlib.import_module("chorais.execution.shim_lifecycle_bridge")
        assert "validate_shim_metadata" in mod.__all__


# ---------------------------------------------------------------------------
# Section B — No Shadow Callsites in Production Surfaces
# ---------------------------------------------------------------------------


class TestNoShadowCallsitesInProductionSurfaces:
    """B.x — No production surface may call evaluate_shim_lifecycle_shadow or
    validate_shim_metadata_shadow."""

    def _assert_no_shadow_call(self, mod: object, surface_name: str) -> None:
        src = inspect.getsource(mod)
        assert "evaluate_shim_lifecycle_shadow(" not in src, (
            f"{surface_name} still calls evaluate_shim_lifecycle_shadow"
        )
        assert "validate_shim_metadata_shadow(" not in src, (
            f"{surface_name} still calls validate_shim_metadata_shadow"
        )

    def test_effective_builder_no_shadow_calls(self) -> None:
        import chord.ir.effective_builder as mod
        self._assert_no_shadow_call(mod, "effective_builder")

    def test_stdlib_loader_no_shadow_calls(self) -> None:
        import chord.stdlib.loader as mod
        self._assert_no_shadow_call(mod, "stdlib_loader")

    def test_discovery_no_shadow_calls(self) -> None:
        import chorais.execution.discovery as mod
        self._assert_no_shadow_call(mod, "discovery")

    def test_hub_no_shadow_calls(self) -> None:
        import chorais.execution.hub as mod
        self._assert_no_shadow_call(mod, "hub")

    def test_provider_registry_shim_no_shadow_calls(self) -> None:
        import chorais.execution.compat.provider_registry_shim as mod
        self._assert_no_shadow_call(mod, "provider_registry_shim")

    def test_bootstrap_no_shadow_calls(self) -> None:
        import chord.bootstrap.run_chord as mod
        self._assert_no_shadow_call(mod, "bootstrap.run_chord")


# ---------------------------------------------------------------------------
# Section C — Authoritative Callsites Wired in All Surfaces
# ---------------------------------------------------------------------------


class TestAuthoritativeCallsitesWired:
    """C.x — Every production surface that performs lifecycle evaluation must
    call evaluate_shim_lifecycle_authoritative."""

    def _assert_authoritative_call(self, mod: object, surface_name: str) -> None:
        src = inspect.getsource(mod)
        assert "evaluate_shim_lifecycle_authoritative(" in src, (
            f"{surface_name} does not call evaluate_shim_lifecycle_authoritative"
        )

    def test_effective_builder_uses_authoritative(self) -> None:
        import chord.ir.effective_builder as mod
        self._assert_authoritative_call(mod, "effective_builder")

    def test_stdlib_loader_uses_authoritative(self) -> None:
        import chord.stdlib.loader as mod
        self._assert_authoritative_call(mod, "stdlib_loader")

    def test_discovery_uses_authoritative(self) -> None:
        import chorais.execution.discovery as mod
        self._assert_authoritative_call(mod, "discovery")

    def test_hub_uses_authoritative(self) -> None:
        import chorais.execution.hub as mod
        self._assert_authoritative_call(mod, "hub")

    def test_provider_registry_shim_uses_authoritative(self) -> None:
        import chorais.execution.compat.provider_registry_shim as mod
        self._assert_authoritative_call(mod, "provider_registry_shim")

    def test_bootstrap_uses_authoritative(self) -> None:
        import chord.bootstrap.run_chord as mod
        self._assert_authoritative_call(mod, "bootstrap.run_chord")


# ---------------------------------------------------------------------------
# Section D — Authoritative Error Contracts
# ---------------------------------------------------------------------------


class TestAuthoritativeErrorContracts:
    """D.x — Lifecycle violations raise the correct authoritative error type."""

    def test_forbidden_raises_registry_shim_forbidden_error(self) -> None:
        with pytest.raises(RegistryShimForbiddenError):
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("forbidden"))

    def test_forbidden_not_shim_lifecycle_violation(self) -> None:
        """RegistryShimForbiddenError must be raised — not a generic ShimLifecycleViolation."""
        try:
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("forbidden"))
        except RegistryShimForbiddenError:
            pass  # correct
        except ShimLifecycleViolation:
            pytest.fail("forbidden stage should raise RegistryShimForbiddenError, not ShimLifecycleViolation")

    def test_forbidden_error_fields(self) -> None:
        with pytest.raises(RegistryShimForbiddenError) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("forbidden"))
        exc = exc_info.value
        assert exc.entry_name == "test_entry"
        assert exc.category == "providers"
        assert exc.diagnostic["code"] == "X8703"
        assert exc.diagnostic["severity"] == "error"

    def test_removed_raises_shim_lifecycle_violation(self) -> None:
        with pytest.raises(ShimLifecycleViolation):
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("removed"))

    def test_removed_not_registry_shim_forbidden_error(self) -> None:
        """ShimLifecycleViolation must be raised — not RegistryShimForbiddenError."""
        try:
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("removed"))
        except ShimLifecycleViolation:
            pass  # correct
        except RegistryShimForbiddenError:
            pytest.fail("removed stage should raise ShimLifecycleViolation, not RegistryShimForbiddenError")

    def test_removed_error_fields(self) -> None:
        with pytest.raises(ShimLifecycleViolation) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("removed"))
        exc = exc_info.value
        assert exc.stage == "removed"
        assert exc.entry_name == "test_entry"
        assert exc.category == "providers"
        assert exc.diagnostic["code"] == "X8704"
        assert exc.diagnostic["severity"] == "error"

    def test_deprecated_returns_warning_no_raise(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("deprecated"))
        assert len(diags) >= 1
        assert diags[0]["code"] == "X8702"
        assert diags[0]["severity"] == "warning"

    def test_active_returns_info_no_raise(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("active"))
        assert len(diags) >= 1
        assert diags[0]["code"] == "X8701"
        assert diags[0]["severity"] == "info"

    def test_non_shim_entry_no_raise_no_diags(self) -> None:
        ctx = _ctx("forbidden", source_type="workspace", entry_name="regular_provider")
        diags = evaluate_shim_lifecycle_authoritative(NON_SHIM_ENTRY, ctx)
        assert diags == []


# ---------------------------------------------------------------------------
# Section E — Lifecycle Metadata Normalization
# ---------------------------------------------------------------------------


class TestLifecycleMetadataNormalization:
    """E.x — Lifecycle metadata is normalised and validated across surfaces."""

    def test_validate_shim_metadata_returns_empty_when_metadata_present(self) -> None:
        entry_with_meta = {
            "source_type": "shim",
            "shim_used": True,
            "shim_metadata": {
                "shim_source": "test",
                "shim_lifecycle_stage": "active",
            },
        }
        ctx = _ctx("active")
        diags = validate_shim_metadata(entry_with_meta, ctx)
        assert diags == []

    def test_validate_shim_metadata_warns_when_metadata_missing(self) -> None:
        entry_no_meta = {"source_type": "shim", "shim_used": True}
        ctx = _ctx("active")
        diags = validate_shim_metadata(entry_no_meta, ctx)
        assert any(d["code"] == "X8709" for d in diags)

    def test_validate_shim_metadata_warning_severity(self) -> None:
        entry_no_meta = {"source_type": "shim", "shim_used": True}
        ctx = _ctx("active")
        diags = validate_shim_metadata(entry_no_meta, ctx)
        x8709 = next(d for d in diags if d["code"] == "X8709")
        assert x8709["severity"] == "warning"

    def test_validate_shim_metadata_non_shim_returns_empty(self) -> None:
        ctx = _ctx("active", source_type="workspace")
        diags = validate_shim_metadata(NON_SHIM_ENTRY, ctx)
        assert diags == []

    def test_shim_lifecycle_context_lifecycle_stage_field(self) -> None:
        ctx = ShimLifecycleContext(
            category="providers",
            entry_name="entry",
            boundary="boundary",
            source_type="shim",
            lifecycle_stage="deprecated",
        )
        assert ctx.lifecycle_stage == "deprecated"

    def test_shim_lifecycle_context_defaults(self) -> None:
        ctx = ShimLifecycleContext(
            category="providers",
            entry_name="entry",
            boundary="boundary",
        )
        assert ctx.lifecycle_stage == "active"
        assert ctx.source_type == "unknown"
        assert ctx.fallback_triggered is False


# ---------------------------------------------------------------------------
# Section F — No Fallback Lifecycle Paths
# ---------------------------------------------------------------------------


class TestNoFallbackLifecyclePaths:
    """F.x — No lifecycle evaluation falls back to a non-authoritative path."""

    def test_empty_stage_defaults_to_active_not_fallback(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx(""))
        codes = [d["code"] for d in diags]
        assert "X8701" in codes  # active diagnostic
        # Fallback X8708 must NOT be emitted unless fallback_triggered is True
        assert "X8708" not in codes

    def test_whitespace_stage_defaults_to_active(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("   "))
        codes = [d["code"] for d in diags]
        assert "X8701" in codes

    def test_fallback_triggered_flag_emits_x8708(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("active", fallback=True))
        codes = [d["code"] for d in diags]
        assert "X8708" in codes

    def test_no_fallback_no_x8708(self) -> None:
        for stage in ("active", "deprecated"):
            diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx(stage, fallback=False))
            codes = [d["code"] for d in diags]
            assert "X8708" not in codes, f"Unexpected fallback diag for stage={stage!r}"

    def test_forbidden_stage_case_insensitive(self) -> None:
        for variant in ("FORBIDDEN", "Forbidden", "forbidden"):
            with pytest.raises(RegistryShimForbiddenError):
                evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx(variant))

    def test_removed_stage_case_insensitive(self) -> None:
        for variant in ("REMOVED", "Removed", "removed"):
            with pytest.raises(ShimLifecycleViolation):
                evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx(variant))


# ---------------------------------------------------------------------------
# Section G — Cross‑Surface Diagnostic Code Consistency
# ---------------------------------------------------------------------------


class TestDiagnosticCodeConsistency:
    """G.x — All shim lifecycle diagnostic codes are in the X87xx namespace."""

    def test_active_diagnostic_code_in_x87xx_namespace(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("active"))
        for d in diags:
            assert d["code"].startswith("X87"), f"Unexpected code: {d['code']}"

    def test_deprecated_diagnostic_code_in_x87xx_namespace(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("deprecated"))
        for d in diags:
            assert d["code"].startswith("X87"), f"Unexpected code: {d['code']}"

    def test_forbidden_diagnostic_code_is_x8703(self) -> None:
        with pytest.raises(RegistryShimForbiddenError) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("forbidden"))
        assert exc_info.value.diagnostic["code"] == "X8703"

    def test_removed_diagnostic_code_is_x8704(self) -> None:
        with pytest.raises(ShimLifecycleViolation) as exc_info:
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("removed"))
        assert exc_info.value.diagnostic["code"] == "X8704"

    def test_fallback_diagnostic_code_is_x8708(self) -> None:
        diags = evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("active", fallback=True))
        assert any(d["code"] == "X8708" for d in diags)

    def test_missing_metadata_diagnostic_code_is_x8709(self) -> None:
        entry_no_meta = {"source_type": "shim", "shim_used": True}
        ctx = _ctx("active")
        diags = validate_shim_metadata(entry_no_meta, ctx)
        assert any(d["code"] == "X8709" for d in diags)


# ---------------------------------------------------------------------------
# Section H — Error Contract Integrity
# ---------------------------------------------------------------------------


class TestErrorContractIntegrity:
    """H.x — Authoritative error types are correct hierarchy and usable."""

    def test_registry_shim_forbidden_error_is_permission_error(self) -> None:
        err = RegistryShimForbiddenError(
            entry_name="e",
            category="c",
            diagnostic={"code": "X8703"},
        )
        assert isinstance(err, PermissionError)

    def test_shim_lifecycle_violation_is_runtime_error(self) -> None:
        err = ShimLifecycleViolation(
            stage="removed",
            entry_name="e",
            category="c",
            diagnostic={"code": "X8704"},
        )
        assert isinstance(err, RuntimeError)

    def test_registry_shim_forbidden_error_fields(self) -> None:
        diag = {"code": "X8703", "severity": "error", "message": "Forbidden"}
        err = RegistryShimForbiddenError(entry_name="my_entry", category="providers", diagnostic=diag)
        assert err.entry_name == "my_entry"
        assert err.category == "providers"
        assert err.diagnostic == diag

    def test_shim_lifecycle_violation_fields(self) -> None:
        diag = {"code": "X8704", "severity": "error", "message": "Removed"}
        err = ShimLifecycleViolation(
            stage="removed",
            entry_name="my_entry",
            category="providers",
            diagnostic=diag,
        )
        assert err.stage == "removed"
        assert err.entry_name == "my_entry"
        assert err.category == "providers"
        assert err.diagnostic == diag

    def test_forbidden_error_catchable_as_permission_error(self) -> None:
        with pytest.raises(PermissionError):
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("forbidden"))

    def test_removed_error_catchable_as_runtime_error(self) -> None:
        with pytest.raises(RuntimeError):
            evaluate_shim_lifecycle_authoritative(SHIM_ENTRY, _ctx("removed"))
