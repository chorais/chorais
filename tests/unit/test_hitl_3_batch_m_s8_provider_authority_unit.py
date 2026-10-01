"""HITL-3 Batch M — M.4.4 S8 unit validation: provider-invoker authority retirement.

Unit area of the S8 validation mandate. Proves the R2/R3 retirement is
complete and honest at the module level:

- ``cognition.invocation.provider_invoker`` no longer exists as an
  importable module, and the ``cognition/invocation/`` namespace directory
  is gone from the source tree.
- The dedicated test file is gone from the governed cognition test tree.
- ``invoke_provider`` remains importable ONLY from the authoritative
  ``chorais.runtime.provider_runtime`` (F1 name collision resolved) and no
  cognition namespace exposes it.
- No production bridge-chain or provider-authority surface references the
  retired module.
- CEIT discipline (R2 "preserve discipline") remains intact and importable.
"""

from __future__ import annotations

import importlib
import importlib.util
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

# Bridge chain (S3 seam → S4 identity → facade → CLI) + provider-execution
# authority surfaces (R3). None of these may reference the retired module.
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

# R2: "preserve discipline" — the deterministic CEIT-1.8/1.9 discipline
# surfaces remain untouched and importable.
CEIT_DISCIPLINE_MODULES = (
    "cognition.crc.crc_assembler",
    "cognition.crc.execution_wrapper",
    "cognition.crc.replay_envelope",
)

COGNITION_NAMESPACES = (
    "cognition",
    "cognition.engine.runtime",
    "cognition.delegation.contracts",
    "cognition.registry.resolve",
    "cognition.cli.main",
)


# ---------------------------------------------------------------------------
# The retired module is gone
# ---------------------------------------------------------------------------


class TestRetiredModuleGone:
    def test_module_spec_is_none(self) -> None:
        assert _module_spec_is_gone(RETIRED_MODULE)

    def test_invocation_namespace_spec_is_none(self) -> None:
        assert importlib.util.find_spec(RETIRED_NAMESPACE) is None

    def test_module_file_is_gone_from_source_tree(self) -> None:
        assert not (
            REPO_ROOT / "cognition" / "invocation" / "provider_invoker.py"
        ).exists()

    def test_invocation_directory_is_gone_from_source_tree(self) -> None:
        assert not (REPO_ROOT / "cognition" / "invocation").exists()

    def test_dedicated_test_file_is_gone(self) -> None:
        assert not (
            REPO_ROOT / "tests" / "cognition" / "test_provider_invoker.py"
        ).exists()


# ---------------------------------------------------------------------------
# F1 name collision resolved: one invoke_provider authority
# ---------------------------------------------------------------------------


class TestInvokeProviderAuthorityIsSole:
    def test_invoke_provider_importable_from_chorais_runtime(self) -> None:
        from chorais.runtime.provider_runtime import invoke_provider

        assert callable(invoke_provider)

    @pytest.mark.parametrize("module_name", COGNITION_NAMESPACES)
    def test_no_cognition_namespace_exposes_invoke_provider(
        self, module_name: str
    ) -> None:
        module = importlib.import_module(module_name)
        assert not hasattr(module, "invoke_provider"), module_name


# ---------------------------------------------------------------------------
# No production references remain
# ---------------------------------------------------------------------------


class TestNoProductionReferences:
    @pytest.mark.parametrize("relative_path", BRIDGE_CHAIN_AND_PROVIDER_SOURCES)
    def test_source_has_no_retired_module_reference(self, relative_path: str) -> None:
        source = (REPO_ROOT / relative_path).read_text(encoding="utf-8")
        assert "provider_invoker" not in source, relative_path


# ---------------------------------------------------------------------------
# R2: preserve discipline
# ---------------------------------------------------------------------------


class TestCeitDisciplinePreserved:
    @pytest.mark.parametrize("module_name", CEIT_DISCIPLINE_MODULES)
    def test_discipline_module_importable(self, module_name: str) -> None:
        assert importlib.import_module(module_name) is not None

    def test_text_renderer_discipline_intact(self) -> None:
        from cognition.renderer.text_renderer import render_text_mode

        assert callable(render_text_mode)