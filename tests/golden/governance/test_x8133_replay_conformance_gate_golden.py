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

render_x8133_replay_conformance_gate_snapshot = MODULE.render_x8133_replay_conformance_gate_snapshot


EXPECTED_SNAPSHOT = """{
  "gate": {
    "behavioral_equivalence_class_present": true,
    "continuity_matrix_summary": {
      "diagnostic_count": 0,
      "scenarios_diverged": 0,
      "scenarios_pass": 3,
      "scenarios_total": 3
    },
    "divergence_aspects": [],
    "failures": [],
    "gate_hash": "0448fc2f20a0aa488dbe4969cc46457c315be0c5dd12a172f0e8724a1ee33358",
    "gate_status": "pass",
    "governance_conformance_status": "pass",
    "matrix_determinism_fingerprint_present": true,
    "replay_canonicalization_hash_present": true,
    "replay_determinism_fingerprint_present": true,
    "replay_to_golden_continuity_status": "pass",
    "security_posture_status": "pass"
  },
  "section": "Replay Conformance Gate (X.8.13.3)"
}
"""


class TestX8133ReplayConformanceGateGolden(unittest.TestCase):
    def test_replay_conformance_gate_snapshot_matches_expected(self) -> None:
        self.assertEqual(
            render_x8133_replay_conformance_gate_snapshot(),
            EXPECTED_SNAPSHOT,
        )


if __name__ == "__main__":
    unittest.main()
