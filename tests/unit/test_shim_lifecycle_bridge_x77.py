"""Unit tests for X.7.7 shim lifecycle bridge."""

from __future__ import annotations
import pytest
from chorais.execution.shim_lifecycle_bridge import ShimLifecycleViolation
from types import SimpleNamespace

import importlib
from unittest.mock import patch

from chorais.execution.shim_lifecycle_bridge import (
    ShimLifecycleContext,
    attach_shim_coupling_metadata,
    attach_shim_metadata,
    default_shim_metadata,
    evaluate_shim_lifecycle_authoritative,
    record_shim_diagnostics,
)
from chorais.execution.precedence_engine import PrecedenceResultState


def test_attach_shim_metadata_and_coupling_to_mapping() -> None:
    entry: dict[str, object] = {"category": "provider", "entry_name": "legacy_provider"}
    metadata = default_shim_metadata(
        shim_source="legacy_provider_shim",
        lifecycle_stage="deprecated",
        shim_reason="legacy_lookup",
        shim_path="tests.unit",
        deprecation_level="warning",
        override_flags={"shim": True},
    )
    attach_shim_metadata(entry, metadata)
    attach_shim_coupling_metadata(entry)

    assert "shim_contract" in entry["metadata_extensions"]
    assert entry["metadata_extensions"]["provenance_contract"]["source_type"] == "shim"
    assert entry["metadata_extensions"]["security_contract"]["trust_level"] == "legacy"
    assert entry["metadata_extensions"]["version_contract"]["compatibility_override"] == "shim"
    assert entry["metadata_extensions"]["governance_contract"]["governance_override"] == "shim"


def test_record_shim_diagnostics_sorting() -> None:
    target = {"shim_diagnostics": []}
    diagnostics = [
        {"code": "X7702", "severity": "warning", "category": "provider", "entry_name": "z", "message": "m", "details": {}},
        {"code": "X7703", "severity": "error", "category": "provider", "entry_name": "a", "message": "m", "details": {}},
    ]
    record_shim_diagnostics(target, diagnostics)
    bucket = target["shim_diagnostics"]
    assert bucket[0]["entry_name"] == "a"


def test_adapter_importable_in_isolation() -> None:
    module = importlib.import_module("chorais.execution.shim_lifecycle_bridge")
    assert hasattr(module, "evaluate_shim_lifecycle_authoritative")


def test_lifecycle_authoritative_blocks_on_precedence_conflict() -> None:
    entry = {"source_type": "shim", "shim_used": True}
    context = ShimLifecycleContext(
        category="provider",
        entry_name="legacy_provider",
        boundary="runtime_hub_construction",
        source_type="shim",
        lifecycle_stage="active",
    )

    with patch("chorais.execution.precedence_engine.PrecedenceArbitrationEngine.arbitrate") as mock_arbitrate:
        mock_arbitrate.return_value = SimpleNamespace(
            terminal_state=PrecedenceResultState.ESCALATE,
            diagnostic_details={"conflict": "mock_conflict"},
        )

        with pytest.raises(ShimLifecycleViolation) as excinfo:
            evaluate_shim_lifecycle_authoritative(entry, context)

        assert "precedence_conflict" in str(excinfo.value)
        assert "mock_conflict" in str(excinfo.value)
