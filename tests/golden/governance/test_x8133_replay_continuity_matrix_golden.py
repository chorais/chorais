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

render_x8133_replay_continuity_matrix_snapshot = MODULE.render_x8133_replay_continuity_matrix_snapshot


EXPECTED_SNAPSHOT = """{
  "engine_api": "RuntimeReplayEngine.run_multi_scenario",
  "entries": [
    {
      "conformance_gate_status": "pass",
      "continuity_status": "pass",
      "determinism_fingerprint_present": true,
      "diagnostic_count": 0,
      "governance_conformance_status": "pass",
      "replay_phase_completed": "envelope_reconstruction",
      "scenario_id": "baseline_primary",
      "security_posture_status": "pass"
    },
    {
      "conformance_gate_status": "pass",
      "continuity_status": "pass",
      "determinism_fingerprint_present": true,
      "diagnostic_count": 0,
      "governance_conformance_status": "pass",
      "replay_phase_completed": "envelope_reconstruction",
      "scenario_id": "baseline_signal_normalization",
      "security_posture_status": "pass"
    },
    {
      "conformance_gate_status": "pass",
      "continuity_status": "pass",
      "determinism_fingerprint_present": true,
      "diagnostic_count": 0,
      "governance_conformance_status": "pass",
      "replay_phase_completed": "envelope_reconstruction",
      "scenario_id": "baseline_metadata_posture",
      "security_posture_status": "pass"
    }
  ],
  "matrix_hash_present": true,
  "summary": {
    "diagnostic_count": 0,
    "scenarios_diverged": 0,
    "scenarios_pass": 3,
    "scenarios_total": 3
  }
}
"""


class TestX8133ReplayContinuityMatrixGolden(unittest.TestCase):
    def test_replay_continuity_matrix_snapshot_matches_expected(self) -> None:
        self.assertEqual(
            render_x8133_replay_continuity_matrix_snapshot(),
            EXPECTED_SNAPSHOT,
        )


if __name__ == "__main__":
    unittest.main()
