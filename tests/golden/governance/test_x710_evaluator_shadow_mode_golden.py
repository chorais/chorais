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

render_x710_evaluator_shadow_mode_snapshot = MODULE.render_x710_evaluator_shadow_mode_snapshot


EXPECTED_SNAPSHOT = """{
  "compatibility": {
    "codes": [
      "X7302"
    ]
  },
  "federation": {
    "codes": []
  },
  "governance": {
    "codes": [
      "X8830"
    ]
  },
  "security": {
    "accepted": true,
    "codes": [
      "X7404"
    ]
  },
  "shim": {
    "codes": [
      "X8702"
    ]
  }
}
"""


class TestX710EvaluatorShadowModeGolden(unittest.TestCase):
    def test_evaluator_shadow_mode_snapshot_matches_expected(self) -> None:
        self.assertEqual(render_x710_evaluator_shadow_mode_snapshot(), EXPECTED_SNAPSHOT)


if __name__ == "__main__":
    unittest.main()