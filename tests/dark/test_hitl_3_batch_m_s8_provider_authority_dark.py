"""HITL-3 Batch M — M.4.4 S8 dark validation: provider-authority failure modes.

Dark area of the S8 validation mandate (dark = failure modes, bad inputs,
errors). Proves the retired CEIT-1.5 provider-invoker authority fails loudly
for any remaining consumer, with no silent fallback:

- importing the retired module (or its namespace) raises
  ``ModuleNotFoundError`` (direct import and ``from ... import ...`` form)
  and leaves nothing in ``sys.modules``
- the ``cognition`` package does not re-export the retired surface
- no cognition namespace exposes ``invoke_provider``
- the authoritative ``invoke_provider`` signature no longer accepts the
  retired CEIT-1.5 calling convention (``provider_name, cic_data, registry``)
- the production bridge-chain and provider-authority sources carry zero
  references to the retired module
"""

from __future__ import annotations

import importlib
import importlib.util
import inspect
import sys
from pathlib import Path
from typing import Any

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

RETIRED_MODULE = "cognition.invocation.provider_invoker"
RETIRED_NAMESPACE = "cognition.invocation"


def _module_spec_is_gone(name: str) -> bool:
    """True when the module no longer resolves.

    ``find_spec`` raises ``ModuleNotFoundError`` when the parent namespace
    itself is gone — which is itself proof of retirement, so it is treated
    as gone rather than as an error.
    """

    try:
        return importlib.util.find_spec(name) is None
    except ModuleNotFoundError:
        return True

COGNITION_NAMESPACES = (
    "cognition",
    "cognition.engine.runtime",
    "cognition.delegation.contracts",
    "cognition.registry.resolve",
    "cognition.cli.main",
)

BRIDGE_CHAIN_AND_PROVIDER_SOURCES = (
    "chorais/runtime/persona_executor.py",
    "chorais/natos/execution_identity.py",
    "cognition/engine/runtime.py",
    "cognition/delegation/contracts.py",
    "chorais/cli/cognition_integration.py",
    "chorais/cli/cognition_commands.py",
    "chorais/cli/main.py",
    "chorais/runtime/provider_runtime.py",
    "chorais/provider/backend/interface.py",
    "chorais/execution/provider/execution_runtime.py",
)


# ---------------------------------------------------------------------------
# Import of the retired surface fails loudly
# ---------------------------------------------------------------------------


class TestRetiredImportFailsLoudly:
    def test_direct_import_raises_module_not_found(self) -> None:
        with pytest.raises(ModuleNotFoundError):
            importlib.import_module(RETIRED_MODULE)
        assert RETIRED_MODULE not in sys.modules

    def test_from_import_form_raises_module_not_found(self) -> None:
        source = "from cognition.invocation.provider_invoker import invoke_provider"
        with pytest.raises(ModuleNotFoundError):
            exec(source, {})

    def test_namespace_import_raises_module_not_found(self) -> None:
        with pytest.raises(ModuleNotFoundError):
            importlib.import_module(RETIRED_NAMESPACE)
        assert RETIRED_NAMESPACE not in sys.modules

    def test_cognition_package_does_not_reexport_the_surface(self) -> None:
        import cognition

        assert not hasattr(cognition, "invocation")
        assert not hasattr(cognition, "provider_invoker")
        assert RETIRED_NAMESPACE not in sys.modules

    def test_specs_are_none_after_failed_attempts(self) -> None:
        assert _module_spec_is_gone(RETIRED_MODULE)
        assert importlib.util.find_spec(RETIRED_NAMESPACE) is None


# ---------------------------------------------------------------------------
# The retired CEIT-1.5 calling convention is gone
# ---------------------------------------------------------------------------


class TestRetiredSignatureConventionIsGone:
    def test_authoritative_signature_rejects_ceit_shape(self) -> None:
        from chorais.runtime.provider_runtime import invoke_provider

        params = set(inspect.signature(invoke_provider).parameters)
        assert params == {"context", "provider", "request"}
        assert not params & {"provider_name", "cic_data", "registry"}


# ---------------------------------------------------------------------------
# No cognition namespace serves the retired name
# ---------------------------------------------------------------------------


class TestNoCognitionNamespaceExposesInvokeProvider:
    @pytest.mark.parametrize("module_name", COGNITION_NAMESPACES)
    def test_getattr_raises_attribute_error(self, module_name: str) -> None:
        module = importlib.import_module(module_name)
        with pytest.raises(AttributeError):
            getattr(module, "invoke_provider")


# ---------------------------------------------------------------------------
# No production references remain
# ---------------------------------------------------------------------------


class TestNoProductionReferencesRemain:
    @pytest.mark.parametrize("relative_path", BRIDGE_CHAIN_AND_PROVIDER_SOURCES)
    def test_source_has_no_retired_module_reference(
        self, relative_path: str
    ) -> None:
        source = (REPO_ROOT / relative_path).read_text(encoding="utf-8")
        assert "provider_invoker" not in source, relative_path