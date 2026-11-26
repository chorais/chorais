from __future__ import annotations

from types import SimpleNamespace
import unittest
from unittest.mock import patch

from chord.ir.types import StringIR
from chord.stdlib.loader import StdlibRegistry
from chorais.execution.precedence_engine import PrecedenceResultState


class TestStdlibBuilderPrecedenceX8888(unittest.TestCase):
    def test_overlay_precedence_allows_construction_when_dominant(self) -> None:
        registry = StdlibRegistry()
        registry.replace_registry_overlay(
            "standard_library", {"overlay_path": StringIR("overlays/stdlib")}, identity_version="1.0.0"
        )
        registry.replace_registry_overlay(
            "plugins", {"overlay_path": StringIR("overlays/plugins")}, identity_version="1.0.0"
        )
        registry.replace_registry_overlay(
            "workspace", {"overlay_path": StringIR("overlays/workspace")}, identity_version="1.0.0"
        )
        registry.replace_registry_overlay(
            "scena", {"overlay_path": StringIR("overlays/scena")}, identity_version="1.0.0"
        )

        merged = registry.merged_registry_entries()
        self.assertEqual(
            merged["overlay_path"].adapter_config["adapter"],
            StringIR("overlays/scena"),
        )

    def test_overlay_replace_blocks_on_authoritative_precedence_conflict(self) -> None:
        registry = StdlibRegistry()
        registry.replace_registry_overlay(
            "standard_library", {"overlay_path": StringIR("overlays/stdlib")}, identity_version="1.0.0"
        )

        conflict = SimpleNamespace(
            terminal_state=PrecedenceResultState.ESCALATE,
            authoritative_outcome=None,
            diagnostic_details={"mock_key": "mock_value"},  # Add Diagnostics mock
        )
        with patch("chord.stdlib.loader.PrecedenceArbitrationEngine.arbitrate", return_value=conflict):
            with self.assertRaises(RuntimeError) as ctx:
                registry.replace_registry_overlay(
            "workspace", {"overlay_path": StringIR("overlays/workspace")}, identity_version="1.0.0"
        )

        self.assertIn("authoritative precedence conflict", str(ctx.exception))
        self.assertIn("loader_overlay_replace", str(ctx.exception))
        self.assertIn("Diagnostics", str(ctx.exception))  # Validate diagnostics inclusion

    def test_overlay_materialization_blocks_on_authoritative_precedence_conflict(self) -> None:
        registry = StdlibRegistry()
        registry.replace_registry_overlay(
            "standard_library", {"overlay_path": StringIR("overlays/stdlib")}, identity_version="1.0.0"
        )
        registry.replace_registry_overlay(
            "workspace", {"overlay_path": StringIR("overlays/workspace")}, identity_version="1.0.0"
        )

        conflict = SimpleNamespace(
            terminal_state=PrecedenceResultState.ESCALATE,
            authoritative_outcome=None,
            diagnostic_details={"mock_key": "mock_value"},  # Add Diagnostics mock
        )
        with patch("chord.stdlib.loader.PrecedenceArbitrationEngine.arbitrate", return_value=conflict):
            with self.assertRaises(RuntimeError) as ctx:
                registry.merged_registry_entries()

        self.assertIn("authoritative precedence conflict", str(ctx.exception))
        self.assertIn("loader_overlay_materialize", str(ctx.exception))
        self.assertIn("Diagnostics", str(ctx.exception))  # Validate diagnostics inclusion

    def test_shadow_precedence_path_removed(self) -> None:
        self.assertFalse(hasattr(StdlibRegistry, "_evaluate_precedence_shadow_for_layer"))


if __name__ == "__main__":
    unittest.main()
