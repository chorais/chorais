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

render_x8132_runtime_golden_regeneration_snapshot = MODULE.render_x8132_runtime_golden_regeneration_snapshot


EXPECTED_SNAPSHOT = """{
  "artifact_hash_present": true,
  "conformance_gate": {
    "failure_count": 0,
    "gate_hash_present": true,
    "gate_passed": true,
    "gate_status": "pass"
  },
  "continuity_hash_present": true,
  "handoff": {
    "behavioral_determinism_hash_present": true,
    "behavioral_equivalence_class_present": true,
    "behavioral_golden_hash_present": true,
    "behavioral_replay_hash_present": true,
    "continuity_status": "pass"
  },
  "replay": {
    "envelope_hash_present": true,
    "phase_completed": "envelope_reconstruction",
    "succeeded": true
  }
}
"""


class TestX8132RuntimeGoldenRegenerationGolden(unittest.TestCase):
    def test_runtime_golden_regeneration_snapshot_matches_expected(self) -> None:
        self.assertEqual(
            render_x8132_runtime_golden_regeneration_snapshot(),
            EXPECTED_SNAPSHOT,
        )


if __name__ == "__main__":
    unittest.main()
