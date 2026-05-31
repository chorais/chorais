from __future__ import annotations

import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest


MODULE_PATH = Path(__file__).resolve().parents[1] / "x69_asset_generators.py"
SPEC = spec_from_file_location("x69_asset_generators", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load x69_asset_generators module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

render_architecture_diagrams = MODULE.render_architecture_diagrams


class TestX69ArchitectureDiagramsGolden(unittest.TestCase):
    def test_regenerated_architecture_diagrams_match_committed(self) -> None:
        expected = render_architecture_diagrams()
        target = (
            Path(__file__).resolve().parents[3]
            / "docs"
            / "architecture"
            / "x6-canonical-registry-architecture-governance-diagrams.md"
        )
        actual = target.read_text(encoding="utf-8")
        self.assertEqual(
            actual,
            expected,
            "Architecture diagram drift detected. Regenerate and commit canonical diagrams.",
        )


if __name__ == "__main__":
    unittest.main()
