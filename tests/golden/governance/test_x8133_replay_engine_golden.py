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

render_x8133_replay_engine_snapshot = MODULE.render_x8133_replay_engine_snapshot


EXPECTED_SNAPSHOT = """{
  "behavioral_equivalence_match": true,
  "continuity_status": "pass",
  "determinism_fingerprint_present": true,
  "diagnostic_count": 0,
  "engine_api": "RuntimeReplayEngine.run",
  "golden": {
    "conformance_gate_passed": true,
    "handoff_status": "pass"
  },
  "governance": {
    "conformance_status": "pass",
    "divergence_aspect_count": 0
  },
  "replay": {
    "envelope_hash_present": true,
    "phase_completed": "envelope_reconstruction",
    "succeeded": true
  },
  "security": {
    "divergence_aspect_count": 0,
    "posture_status": "pass"
  }
}
"""


class TestX8133ReplayEngineGolden(unittest.TestCase):
    def test_replay_engine_snapshot_matches_expected(self) -> None:
        self.assertEqual(
            render_x8133_replay_engine_snapshot(),
            EXPECTED_SNAPSHOT,
        )


if __name__ == "__main__":
    unittest.main()
