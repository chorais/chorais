from __future__ import annotations

import json
import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

from chorais.execution.registry_contract_matrix_runner import (
    evaluate_canonical_conformance_hash,
    run_contract_matrix,
)


MODULE_PATH = Path(__file__).resolve().parents[1] / "x69_asset_generators.py"
SPEC = spec_from_file_location("x69_asset_generators", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load x69_asset_generators module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

render_x8135_canonical_conformance_hash_snapshot = (
    MODULE.render_x8135_canonical_conformance_hash_snapshot
)
render_x710_x8_conformance_report = MODULE.render_x710_x8_conformance_report


EXPECTED_SNAPSHOT = """{
    "canonical_conformance_hash_present": true,
    "canonical_conformance_hash_status": "pass",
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
    "gate_statuses": {
        "x8132_behavioral_gate": "pass",
        "x8133_replay_gate": "pass",
        "x8134_golden_gate": "pass"
    },
    "governance_security_enforcement": {
        "golden_governance_conformance_status": "pass",
        "golden_governance_divergence_aspects": [],
        "governance_conformance_status": "pass",
        "governance_divergence_aspects": [],
        "security_divergence_aspects": [],
        "security_posture_conformance_status": "pass"
    },
    "stage_statuses": {
        "x8131": "pass",
        "x8132": "pass",
        "x8133": "pass",
        "x8134": "pass"
    },
    "status": "pass",
    "structural_presence_fields": {
        "envelope_hash_present": true,
        "registry_hash_present": true,
        "replay_succeeded": true,
        "scena_determinism_fingerprint_present": true,
        "scena_hash_present": true
    },
    "unified_conformance_hash": "4253aa8c08db15ea315fb522346d292bc60b045aae665145eb2e57a7608344e9",
    "unified_conformance_hash_present": true
}
"""


class TestX8135CanonicalConformanceHashGolden(unittest.TestCase):
    def test_snapshot_matches_expected(self) -> None:
        normalized = json.dumps(json.loads(EXPECTED_SNAPSHOT), indent=2, sort_keys=True) + "\n"
        self.assertEqual(render_x8135_canonical_conformance_hash_snapshot(), normalized)

    def test_unified_hash_is_deterministic(self) -> None:
        a = run_contract_matrix()["summary"]["canonical_conformance_hash"]["conformance_hash"]
        b = run_contract_matrix()["summary"]["canonical_conformance_hash"]["conformance_hash"]
        c = run_contract_matrix()["summary"]["canonical_conformance_hash"]["conformance_hash"]
        self.assertEqual(a, b)
        self.assertEqual(b, c)

    def test_x8136_section_present_without_x8135_drift(self) -> None:
        report = render_x710_x8_conformance_report()
        self.assertIn("## Canonical Conformance Hash (X.8.13.5)", report)
        self.assertIn("## Canonical Conformance Hash Gate (X.8.13.5)", report)
        self.assertIn("## Canonical Conformance Report", report)

        summary = run_contract_matrix()["summary"]
        unified_hash = summary["canonical_conformance_hash"]["conformance_hash"]
        self.assertIn(f"- unified_hash: {unified_hash}", report)

    def test_negative_path_divergence_classification(self) -> None:
        summary = run_contract_matrix()["summary"]
        broken_replay = dict(summary["replay_canonicalization"])
        broken_replay["replay_canonicalization_hash"] = ""
        broken_replay["status"] = "fail"

        evaluated = evaluate_canonical_conformance_hash(
            x8131_structural_determinism=summary["x8131_structural_determinism"],
            x8132_behavioral_matrix=summary["x8132_behavioral_matrix"],
            replay_canonicalization=broken_replay,
            replay_conformance_gate=summary["replay_conformance_gate"],
            golden_regeneration_canonicalization=summary["golden_regeneration_canonicalization"],
            golden_regeneration_conformance_gate=summary["golden_regeneration_conformance_gate"],
        )

        self.assertEqual(evaluated.status, "fail")
        rendered = [item.canonical_payload() for item in evaluated.failures]
        self.assertTrue(any(item["divergence_classification"] == "stage_status_failure" for item in rendered))
        self.assertTrue(any(item["divergence_classification"] == "missing_required_field" for item in rendered))


if __name__ == "__main__":
    unittest.main()
