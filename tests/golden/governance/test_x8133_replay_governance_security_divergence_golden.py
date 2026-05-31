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

render_x8133_replay_governance_security_divergence_snapshot = (
    MODULE.render_x8133_replay_governance_security_divergence_snapshot
)


EXPECTED_SNAPSHOT = """{
  "continuity_status": "diverged",
  "governance_conformance_status": "fail",
  "governance_divergence_aspects": [
    "governance.ingress.execution_allowed",
    "governance.ingress.scena_vs_workspace_level"
  ],
  "replay_conformance_gate": {
    "behavioral_equivalence_class_present": true,
    "continuity_matrix_summary": {
      "diagnostic_count": 9,
      "scenarios_diverged": 3,
      "scenarios_pass": 0,
      "scenarios_total": 3
    },
    "divergence_aspects": [
      "continuity_matrix.scenarios_diverged",
      "governance_conformance_status",
      "replay_stage.succeeded",
      "security_posture_status"
    ],
    "failures": [
      {
        "aspect": "replay_stage.succeeded",
        "divergence_classification": "stage_failure",
        "phase": "replay_canonicalization",
        "scenario_index": null
      },
      {
        "aspect": "continuity_matrix.scenarios_diverged",
        "divergence_classification": "scenario_divergence",
        "phase": "replay_conformance_gate",
        "scenario_index": null
      },
      {
        "aspect": "continuity_matrix.entry.baseline_primary",
        "divergence_classification": "scenario_divergence",
        "phase": "replay_conformance_gate",
        "scenario_index": 0
      },
      {
        "aspect": "continuity_matrix.entry.baseline_signal_normalization",
        "divergence_classification": "scenario_divergence",
        "phase": "replay_conformance_gate",
        "scenario_index": 1
      },
      {
        "aspect": "continuity_matrix.entry.baseline_metadata_posture",
        "divergence_classification": "scenario_divergence",
        "phase": "replay_conformance_gate",
        "scenario_index": 2
      },
      {
        "aspect": "governance_conformance_status",
        "divergence_classification": "policy_violation",
        "phase": "governance_ingress",
        "scenario_index": null
      },
      {
        "aspect": "security_posture_status",
        "divergence_classification": "policy_violation",
        "phase": "security_posture",
        "scenario_index": null
      }
    ],
    "gate_hash": "bcff2b105ca708f2156b67d75de90d4ebb59b6adedc4a3f7198a0c98a90e41eb",
    "gate_status": "fail",
    "governance_conformance_status": "fail",
    "matrix_determinism_fingerprint_present": true,
    "replay_canonicalization_hash_present": true,
    "replay_determinism_fingerprint_present": true,
    "replay_to_golden_continuity_status": "pass",
    "security_posture_status": "fail"
  },
  "security_divergence_aspects": [
    "security_posture.X8440"
  ],
  "security_posture_status": "fail",
  "stage": "Replay Governance and Security Divergence (X.8.13.3)"
}
"""


class TestX8133ReplayGovernanceSecurityDivergenceGolden(unittest.TestCase):
    def test_replay_governance_security_divergence_snapshot_matches_expected(self) -> None:
        self.assertEqual(
            render_x8133_replay_governance_security_divergence_snapshot(),
            EXPECTED_SNAPSHOT,
        )


if __name__ == "__main__":
    unittest.main()
