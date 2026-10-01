"""HITL-3 Batch M — M.4.4 S5 dark validation: retirement failure modes.

Dark area of the S5 validation mandate (dark = failure modes, bad inputs,
errors). Proves the retired pseudo-envelope surface fails loudly for any
remaining consumer, with no silent fallback:

- importing the retired module raises ``ModuleNotFoundError`` (direct import
  and ``from ... import ...`` form), and the failed import leaves nothing in
  ``sys.modules``
- the ``cognition`` package stub does not re-export or lazily re-create the
  retired module
- attempting the old handler path on the CLI modules raises ``AttributeError``
- the production bridge-chain surfaces carry no reference to the retired
  module (no production imports remain)
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from typing import Any

import pytest

from chorais.cli import cognition_commands as cognition_commands_module
from chorais.cli import cognition_integration as cognition_integration_module

REPO_ROOT = Path(__file__).resolve().parents[2]

RETIRED_MODULE = "cognition.execution_integration"

# Production bridge-chain surfaces that must carry no retired reference.
BRIDGE_CHAIN_SOURCES = (
    "chorais/runtime/persona_executor.py",
    "chorais/natos/execution_identity.py",
    "cognition/engine/runtime.py",
    "cognition/delegation/contracts.py",
    "chorais/cli/cognition_integration.py",
    "chorais/cli/cognition_commands.py",
    "chorais/cli/main.py",
)

RETIRED_CLI_NAMES = (
    "CognitionSemanticPipeline",
    "CognitionTraceHandler",
    "CognitionIntegrationRegistry",
    "get_cognition_registry",
)


# ---------------------------------------------------------------------------
# Import of the retired module fails loudly
# ---------------------------------------------------------------------------


class TestRetiredImportFailsLoudly:
    def test_direct_import_raises_module_not_found(self) -> None:
        with pytest.raises(ModuleNotFoundError):
            importlib.import_module(RETIRED_MODULE)
        assert RETIRED_MODULE not in sys.modules

    def test_from_import_form_raises_module_not_found(self) -> None:
        source = "from cognition.execution_integration import CognitionSemanticPipeline"
        with pytest.raises(ModuleNotFoundError):
            exec(source, {})

    def test_cognition_package_does_not_reexport_the_module(self) -> None:
        import cognition

        assert not hasattr(cognition, "execution_integration")
        assert RETIRED_MODULE not in sys.modules


# ---------------------------------------------------------------------------
# The old handler path is loud, not silently served
# ---------------------------------------------------------------------------


class TestOldHandlerPathIsLoud:
    @pytest.mark.parametrize("module", [cognition_commands_module, cognition_integration_module])
    def test_retired_names_raise_attribute_error(self, module: Any) -> None:
        for name in RETIRED_CLI_NAMES:
            with pytest.raises(AttributeError):
                getattr(module, name)


# ---------------------------------------------------------------------------
# No production imports remain
# ---------------------------------------------------------------------------


class TestNoProductionImportsRemain:
    @pytest.mark.parametrize("relative_path", BRIDGE_CHAIN_SOURCES)
    def test_bridge_chain_source_has_no_retired_reference(
        self, relative_path: str
    ) -> None:
        source = (REPO_ROOT / relative_path).read_text(encoding="utf-8")
        assert "execution_integration" not in source, relative_path