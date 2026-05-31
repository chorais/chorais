"""Integration tests for X.8.7 authoritative shim lifecycle enforcement.

Verifies that the three production call sites (discovery, hub, compat shim)
correctly use evaluate_shim_lifecycle_authoritative.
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
# Integration: call sites use authoritative function
# ---------------------------------------------------------------------------

class TestDiscoveryAuthoritativeIntegration:
    """Verify discovery.py uses evaluate_shim_lifecycle_authoritative at both call sites."""

    def test_discovery_imports_authoritative(self) -> None:
        import chorais.execution.discovery as mod
        assert hasattr(mod, "evaluate_shim_lifecycle_authoritative")

    def test_discovery_imports_violation(self) -> None:
        import chorais.execution.discovery as mod
        assert hasattr(mod, "ShimLifecycleViolation")

    def test_discovery_does_not_use_shadow_at_call_sites(self) -> None:
        """Verify the source does not call evaluate_shim_lifecycle_shadow at call sites.

        We check by reading the module source — shadow should NOT appear as a call,
        only as a retained symbol (if at all).
        """
        import inspect
        import chorais.execution.discovery as mod
        src = inspect.getsource(mod)
        # Check that no direct calls to evaluate_shim_lifecycle_shadow remain
        assert "evaluate_shim_lifecycle_shadow(" not in src

    def test_discovery_calls_authoritative_at_call_sites(self) -> None:
        import inspect
        import chorais.execution.discovery as mod
        src = inspect.getsource(mod)
        assert "evaluate_shim_lifecycle_authoritative(" in src


class TestHubAuthoritativeIntegration:
    """Verify hub.py uses evaluate_shim_lifecycle_authoritative."""

    def test_hub_imports_authoritative(self) -> None:
        import chorais.execution.hub as mod
        assert hasattr(mod, "evaluate_shim_lifecycle_authoritative")

    def test_hub_imports_violation(self) -> None:
        import chorais.execution.hub as mod
        assert hasattr(mod, "ShimLifecycleViolation")

    def test_hub_does_not_call_shadow(self) -> None:
        import inspect
        import chorais.execution.hub as mod
        src = inspect.getsource(mod)
        assert "evaluate_shim_lifecycle_shadow(" not in src

    def test_hub_calls_authoritative(self) -> None:
        import inspect
        import chorais.execution.hub as mod
        src = inspect.getsource(mod)
        assert "evaluate_shim_lifecycle_authoritative(" in src


class TestCompatShimAuthoritativeIntegration:
    """Verify compat/provider_registry_shim.py uses evaluate_shim_lifecycle_authoritative."""

    def test_compat_shim_imports_authoritative(self) -> None:
        import chorais.execution.compat.provider_registry_shim as mod
        assert hasattr(mod, "evaluate_shim_lifecycle_authoritative")

    def test_compat_shim_imports_violation(self) -> None:
        import chorais.execution.compat.provider_registry_shim as mod
        assert hasattr(mod, "ShimLifecycleViolation")

    def test_compat_shim_does_not_call_shadow(self) -> None:
        import inspect
        import chorais.execution.compat.provider_registry_shim as mod
        src = inspect.getsource(mod)
        assert "evaluate_shim_lifecycle_shadow(" not in src

    def test_compat_shim_calls_authoritative(self) -> None:
        import inspect
        import chorais.execution.compat.provider_registry_shim as mod
        src = inspect.getsource(mod)
        assert "evaluate_shim_lifecycle_authoritative(" in src


# ---------------------------------------------------------------------------
# Shadow removal and authoritative-only behavior
# ---------------------------------------------------------------------------

class TestAuthoritativeOnlyMode:
    def test_shadow_function_removed_from_module(self) -> None:
        with pytest.raises(ImportError):
            from chorais.execution.shim_lifecycle_bridge import evaluate_shim_lifecycle_shadow  # noqa: F401

    def test_shadow_metadata_function_removed_from_module(self) -> None:
        with pytest.raises(ImportError):
            from chorais.execution.shim_lifecycle_bridge import validate_shim_metadata_shadow  # noqa: F401

    def test_forbidden_raises_registry_forbidden_error(self) -> None:
        entry = {"source_type": "shim"}
        ctx = ShimLifecycleContext(
            category="providers",
            entry_name="x",
            boundary="b",
            source_type="shim",
            lifecycle_stage="forbidden",
        )
        with pytest.raises(RegistryShimForbiddenError):
            evaluate_shim_lifecycle_authoritative(entry, ctx)

    def test_all_authoritative_codes_x87xx(self) -> None:
        entry = {"source_type": "shim"}
        for stage in ("active", "deprecated"):
            ctx = ShimLifecycleContext(
                category="providers",
                entry_name="x",
                boundary="b",
                source_type="shim",
                lifecycle_stage=stage,
            )
            diags = evaluate_shim_lifecycle_authoritative(entry, ctx)
            for d in diags:
                assert d["code"].startswith("X87")
