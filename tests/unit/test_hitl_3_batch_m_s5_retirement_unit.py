"""HITL-3 Batch M — M.4.4 S5 unit validation: pseudo-envelope retirement.

Unit area of the S5 validation mandate. Proves the D-10/R6/R9 retirement is
complete and honest at the module level:

- ``cognition.execution_integration`` no longer exists as an importable module.
- The CLI Mode B surfaces carry no reference to the retired module and expose
  none of its retired names (S7 already replaced the handlers; S5 removes the
  module behind them).
- The trimmed Phase 8B.9 integration test file retains only its live
  surfaces (Abyss / Governance / Mesh / Provider) — no retired class, no
  retired test class, no retired import.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

import pytest

from chorais.cli import cognition_commands as cognition_commands_module
from chorais.cli import cognition_integration as cognition_integration_module

REPO_ROOT = Path(__file__).resolve().parents[2]

RETIRED_MODULE = "cognition.execution_integration"

RETIRED_NAMES = (
    "CognitionContext",
    "CognitionSemanticPipeline",
    "CognitionTraceHandler",
    "CognitionProfileHandler",
    "CognitionReplayHandler",
    "CognitionDeterminismHandler",
    "CognitionLineageHandler",
    "CognitionDistributedHandler",
    "CognitionIntegrationRegistry",
    "get_cognition_registry",
)

LIVE_8B9_COMPONENTS = (
    "TestAbyssFileStore",
    "TestGovernanceAnalytics",
    "TestMeshPropagation",
    "TestProviderIntegration",
    "TestPhase8B9Integration",
)


# ---------------------------------------------------------------------------
# The retired module is gone
# ---------------------------------------------------------------------------


class TestRetiredModuleGone:
    def test_module_spec_is_none(self) -> None:
        assert importlib.util.find_spec(RETIRED_MODULE) is None

    def test_file_is_gone_from_source_tree(self) -> None:
        assert not (REPO_ROOT / "cognition" / "execution_integration.py").exists()


# ---------------------------------------------------------------------------
# CLI Mode B surfaces carry no retired reference
# ---------------------------------------------------------------------------


class TestCliSurfacesClean:
    @pytest.mark.parametrize(
        "module", [cognition_commands_module, cognition_integration_module]
    )
    def test_no_retired_names_exposed(self, module: Any) -> None:
        for name in RETIRED_NAMES:
            assert not hasattr(module, name), name

    @pytest.mark.parametrize(
        "relative_path",
        [
            "chorais/cli/cognition_commands.py",
            "chorais/cli/cognition_integration.py",
            "chorais/cli/main.py",
        ],
    )
    def test_no_retired_module_reference_in_source(self, relative_path: str) -> None:
        source = (REPO_ROOT / relative_path).read_text(encoding="utf-8")
        assert "execution_integration" not in source, relative_path


# ---------------------------------------------------------------------------
# Trimmed Phase 8B.9 file: surgical excision, live surfaces intact
# ---------------------------------------------------------------------------


class TestTrimmedPhase8B9File:
    @pytest.fixture(scope="class")
    def trimmed_source(self) -> str:
        return (REPO_ROOT / "tests" / "phase8b9_integration_tests.py").read_text(
            encoding="utf-8"
        )

    def test_no_retired_import(self, trimmed_source: str) -> None:
        assert "execution_integration" not in trimmed_source

    def test_no_retired_test_class(self, trimmed_source: str) -> None:
        assert "TestCognitionIntegration" not in trimmed_source

    def test_no_retired_class_names(self, trimmed_source: str) -> None:
        for name in RETIRED_NAMES:
            assert name not in trimmed_source, name

    def test_live_components_retained(self, trimmed_source: str) -> None:
        for name in LIVE_8B9_COMPONENTS:
            assert name in trimmed_source, name