from __future__ import annotations

from dataclasses import replace
import json
import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

from chorais.execution import run_golden_regeneration_canonicalization_stage, run_replay_canonicalization_stage
from chorais.execution.registry_contract_matrix_runner import compute_conformance_hash, run_contract_matrix


MODULE_PATH = Path(__file__).resolve().parents[1] / "x69_asset_generators.py"
SPEC = spec_from_file_location("x69_asset_generators", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load x69_asset_generators module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

render_x8134_golden_regeneration_binding_snapshot = MODULE.render_x8134_golden_regeneration_binding_snapshot


EXPECTED_SNAPSHOT = """{
  "behavioral_binding": {
    "behavioral_continuity_status": "pass",
    "behavioral_determinism_fingerprints_present": true,
    "behavioral_equivalence_class_present": true,
    "status": "pass"
  },
  "binding_status": "pass",
  "diagnostic_aspects": [],
  "golden_regeneration_hash_present": true,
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
  "section": "Golden Regeneration Binding (X.8.13.4)"
}
"""


class TestX8134GoldenRegenerationBindingGolden(unittest.TestCase):
    def test_binding_snapshot_matches_expected(self) -> None:
        self.assertEqual(render_x8134_golden_regeneration_binding_snapshot(), EXPECTED_SNAPSHOT)

    def test_binding_payload_and_hash_are_deterministic(self) -> None:
        stage_a = run_golden_regeneration_canonicalization_stage()
        stage_b = run_golden_regeneration_canonicalization_stage()

        self.assertEqual(stage_a.conformance_payload(), stage_b.conformance_payload())
        self.assertEqual(stage_a.golden_regeneration_hash, stage_b.golden_regeneration_hash)

    def test_negative_path_classifies_replay_binding_divergence(self) -> None:
        replay_stage = run_replay_canonicalization_stage()
        replay_stage = replace(replay_stage, replay_to_golden_continuity_status="fail")
        stage = run_golden_regeneration_canonicalization_stage(replay_stage=replay_stage)

        self.assertEqual(stage.status, "fail")
        rendered = json.dumps([item.canonical_payload() for item in stage.diagnostic_aspects], sort_keys=True)
        self.assertIn('"phase": "replay_binding"', rendered)
        self.assertIn('"aspect": "replay_to_golden_continuity_status"', rendered)

    def test_binding_payload_contributes_to_conformance_hash(self) -> None:
        summary = run_contract_matrix()["summary"]
        expected_hash = str(summary["hash"])
        payload = dict(summary)
        payload.pop("hash", None)

        self.assertEqual(compute_conformance_hash(payload), expected_hash)

        without_binding = dict(payload)
        stage = dict(without_binding.get("golden_regeneration_canonicalization") or {})
        stage.pop("replay_binding", None)
        stage.pop("governance_binding", None)
        stage.pop("behavioral_binding", None)
        without_binding["golden_regeneration_canonicalization"] = stage
        self.assertNotEqual(compute_conformance_hash(without_binding), expected_hash)


if __name__ == "__main__":
    unittest.main()
