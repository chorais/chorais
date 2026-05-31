from __future__ import annotations

from dataclasses import replace
import json
import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

from chorais.execution import (
    evaluate_golden_regeneration_conformance_gate,
    run_golden_regeneration_canonicalization_stage,
    run_replay_canonicalization_stage,
)


MODULE_PATH = Path(__file__).resolve().parents[1] / "x69_asset_generators.py"
SPEC = spec_from_file_location("x69_asset_generators", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load x69_asset_generators module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

render_x8134_golden_regeneration_conformance_gate_snapshot = (
    MODULE.render_x8134_golden_regeneration_conformance_gate_snapshot
)


EXPECTED_SNAPSHOT = """{
  "behavioral_binding": {
    "behavioral_continuity_status": "pass",
    "behavioral_determinism_fingerprints_present": true,
    "behavioral_equivalence_class_present": true,
    "status": "pass"
  },
  "divergence_aspects": [],
  "gate_hash_present": true,
  "gate_status": "pass",
  "golden_canonicalization_hash_present": true,
  "governance_binding": {
    "governance_conformance_status": "pass",
    "governance_divergence_aspects": [],
    "status": "pass"
  },
  "replay_binding": {
    "replay_behavioral_equivalence_class_present": true,
    "replay_canonicalization_hash_present": true,
    "replay_continuity_matrix_hash_present": true,
    "replay_determinism_fingerprints_present": true,
    "replay_to_golden_continuity_status": "pass",
    "status": "pass"
  },
  "section": "Golden Regeneration Conformance Gate (X.8.13.4)"
}
"""


class TestX8134GoldenRegenerationConformanceGateGolden(unittest.TestCase):
    def test_conformance_gate_snapshot_matches_expected(self) -> None:
        self.assertEqual(
            render_x8134_golden_regeneration_conformance_gate_snapshot(),
            EXPECTED_SNAPSHOT,
        )

    def test_conformance_gate_payload_and_hash_are_deterministic(self) -> None:
        stage_a = run_golden_regeneration_canonicalization_stage()
        stage_b = run_golden_regeneration_canonicalization_stage()

        self.assertIsNotNone(stage_a.conformance_gate)
        self.assertIsNotNone(stage_b.conformance_gate)
        self.assertEqual(stage_a.conformance_gate.canonical_payload(), stage_b.conformance_gate.canonical_payload())
        self.assertEqual(stage_a.conformance_gate.gate_hash, stage_b.conformance_gate.gate_hash)

    def test_negative_path_divergence_classification(self) -> None:
        replay_stage = run_replay_canonicalization_stage()
        replay_stage = replace(replay_stage, replay_to_golden_continuity_status="fail")
        stage = run_golden_regeneration_canonicalization_stage(replay_stage=replay_stage)
        gate = evaluate_golden_regeneration_conformance_gate(stage)

        self.assertEqual(gate.status, "fail")
        rendered = json.dumps([item.canonical_payload() for item in gate.failures], sort_keys=True)
        self.assertIn('"phase": "replay_binding"', rendered)
        self.assertIn('"aspect": "replay_to_golden_continuity_status"', rendered)


if __name__ == "__main__":
    unittest.main()
