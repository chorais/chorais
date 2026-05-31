"""Integration tests for X.7.7 shim lifecycle bridge surfaces."""

from __future__ import annotations

from pathlib import Path

from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ChordFileIR
from chord.stdlib.loader import StdlibRegistry


def test_stdlib_registry_boundary_validate_records_shim_diagnostics() -> None:
    registry = StdlibRegistry()
    registry._authoritative_boundary_validate(
        category="governor",
        key="legacy_shim_overlay",
        payload={"name": "legacy_shim_overlay", "version": "1.0.0"},
        source=Path("workspace"),
    )
    assert any(d["code"] == "X8701" for d in registry.shim_diagnostics)


def test_effective_builder_boundary_capture_records_shim_diagnostics() -> None:
    builder = EffectiveIRBuilder(ChordFileIR(personas={}, clusters={}, assemblies={}))
    builder._capture_boundary_diagnostics(
        boundary="effective_ir_scena_registry_merge",
        category="governor",
        entry_id="legacy_shim_entry",
        version="1.0.0",
        payload={"name": "legacy_shim_entry", "version": "1.0.0"},
    )
    assert any(d["code"] == "X8701" for d in builder.shim_diagnostics)
