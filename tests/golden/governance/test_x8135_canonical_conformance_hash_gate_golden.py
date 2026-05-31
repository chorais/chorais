from __future__ import annotations

import json
import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

from chorais.execution.registry_contract_matrix_runner import (
    evaluate_canonical_conformance_hash_gate,
    run_contract_matrix,
)


MODULE_PATH = Path(__file__).resolve().parents[1] / "x69_asset_generators.py"
SPEC = spec_from_file_location("x69_asset_generators", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load x69_asset_generators module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

render_x8135_canonical_conformance_hash_gate_snapshot = (
    MODULE.render_x8135_canonical_conformance_hash_gate_snapshot
)
render_x710_x8_conformance_report = MODULE.render_x710_x8_conformance_report


EXPECTED_SNAPSHOT = """{
    "canonicalization_stage_statuses": {
        "x8131": "pass",
        "x8132": "pass",
        "x8133": "pass",
        "x8134": "pass"
    },
    "conformance_gate_statuses": {
        "behavioral": "pass",
        "golden": "pass",
        "replay": "pass"
    },
    "continuity_matrices": {
        "behavioral_continuity_summary": {
            "gate_failure_count": 0,
            "gate_status": "pass",
            "status": "pass"
        },
        "golden_continuity_summary": {
            "failure_count": 0,
            "gate_status": "pass",
            "status": "pass"
        },
        "replay_continuity_matrix_summary": {
            "diagnostic_count": 0,
            "scenarios_diverged": 0,
            "scenarios_pass": 3,
            "scenarios_total": 3
        }
    },
    "determinism_fingerprints": {
        "behavioral_determinism": {
            "determinism_hash_present": true,
            "equivalence_class_present": true,
            "fingerprint_present": true,
            "golden_hash_present": true,
            "replay_hash_present": true
        },
        "golden_determinism": {
            "fingerprint_present": true
        },
        "replay_determinism": {
            "fingerprint_present": true
        },
        "scena_determinism": {
            "fingerprint_present": true
        }
    },
    "divergence_aspects": [],
    "gate_hash_present": true,
    "gate_status": "pass",
    "governance_security": {
        "golden_governance_conformance_status": "pass",
        "golden_governance_divergence_aspects": [],
        "governance_conformance_status": "pass",
        "governance_divergence_aspects": [],
        "security_divergence_aspects": [],
        "security_posture_conformance_status": "pass"
    },
    "section": "Canonical Conformance Hash Gate (X.8.13.5)",
    "structural_presence_fields": {
        "envelope_hash_present": true,
        "registry_hash_present": true,
        "replay_succeeded": true,
        "scena_determinism_fingerprint_present": true,
        "scena_hash_present": true
    }
}
"""


class TestX8135CanonicalConformanceHashGateGolden(unittest.TestCase):
    def test_snapshot_matches_expected(self) -> None:
        normalized = json.dumps(json.loads(EXPECTED_SNAPSHOT), indent=2, sort_keys=True) + "\n"
        self.assertEqual(render_x8135_canonical_conformance_hash_gate_snapshot(), normalized)

    def test_gate_hash_is_deterministic(self) -> None:
        a = run_contract_matrix()["summary"]["canonical_conformance_hash_gate"]["gate_hash"]
        b = run_contract_matrix()["summary"]["canonical_conformance_hash_gate"]["gate_hash"]
        c = run_contract_matrix()["summary"]["canonical_conformance_hash_gate"]["gate_hash"]
        self.assertEqual(a, b)
        self.assertEqual(b, c)

    def test_x8136_section_present_without_gate_drift(self) -> None:
        report = render_x710_x8_conformance_report()
        self.assertIn("## Canonical Conformance Hash Gate (X.8.13.5)", report)
        self.assertIn("## Canonical Conformance Report", report)

        summary = run_contract_matrix()["summary"]
        gate_hash = summary["canonical_conformance_hash_gate"]["gate_hash"]
        self.assertIn(f"- canonical_conformance_hash_gate_hash: {gate_hash}", report)

    def test_negative_path_divergence_classification(self) -> None:
        summary = run_contract_matrix()["summary"]
        payload = dict(summary["canonical_conformance_hash"]["payload"])
        stage_statuses = dict(payload["stage_statuses"])
        stage_statuses["x8134"] = "fail"

        conformance_gate_statuses = dict(payload["gate_statuses"])
        conformance_gate_statuses["golden"] = "fail"

        determinism_fingerprints = dict(payload["determinism_fingerprints"])
        golden = dict(determinism_fingerprints.get("golden_determinism") or {})
        golden["fingerprint_present"] = False
        determinism_fingerprints["golden_determinism"] = golden

        evaluated = evaluate_canonical_conformance_hash_gate(
            structural_presence_fields=dict(
                (
                    payload["canonicalization_stages"]["structural_determinism"].get(
                        "structural_presence_fields"
                    )
                    or {}
                )
            ),
            canonicalization_stage_statuses=stage_statuses,
            conformance_gate_statuses=conformance_gate_statuses,
            determinism_fingerprints=determinism_fingerprints,
            continuity_matrices=dict(payload["continuity_matrices"]),
            governance_security_enforcement=dict(payload["governance_security_enforcement"]),
            divergence_aspects=["golden_regeneration_hash"],
        )

        self.assertEqual(evaluated.status, "fail")
        rendered = [item.canonical_payload() for item in evaluated.failures]
        self.assertTrue(any(item["divergence_classification"] == "stage_status_failure" for item in rendered))
        self.assertTrue(any(item["divergence_classification"] == "gate_status_failure" for item in rendered))
        self.assertTrue(
            any(item["divergence_classification"] == "determinism_fingerprint_missing" for item in rendered)
        )


if __name__ == "__main__":
    unittest.main()
