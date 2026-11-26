from __future__ import annotations

from chord.ir.types import StringIR
from chord.stdlib.loader import StdlibRegistry


def test_loader_overlay_records_boundary_diagnostics() -> None:
    registry = StdlibRegistry()
    registry.replace_registry_overlay(
        "scena", {"default_profile": StringIR("chorais@1.0")}, identity_version="1.0.0"
    )

    assert registry.boundary_diagnostics
    assert all("code" in item for item in registry.boundary_diagnostics)


def test_loader_overlay_diagnostics_are_deterministically_sorted() -> None:
    registry = StdlibRegistry()
    registry.replace_registry_overlay(
        "workspace",
        {
            "z_key": StringIR("z"),
            "a_key": StringIR("a"),
        },
        identity_version="1.0.0",
    )

    keys = [item["entry_id"] for item in registry.boundary_diagnostics]
    assert keys == sorted(keys)
