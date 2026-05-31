from __future__ import annotations

import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

from chorais.execution.registry_contract_matrix_runner import assemble_canonical_conformance_report, run_contract_matrix


MODULE_PATH = Path(__file__).resolve().parents[1] / "x69_asset_generators.py"
SPEC = spec_from_file_location("x69_asset_generators", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load x69_asset_generators module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

render_x710_x8_conformance_report = MODULE.render_x710_x8_conformance_report
render_x8136_canonical_conformance_report = MODULE.render_x8136_canonical_conformance_report


class TestX8136CanonicalConformanceReportGolden(unittest.TestCase):
    def test_report_text_is_deterministic(self) -> None:
        a = render_x8136_canonical_conformance_report()
        b = render_x8136_canonical_conformance_report()
        self.assertEqual(a, b)

    def test_report_structured_payload_is_deterministic(self) -> None:
        summary = run_contract_matrix()["summary"]
        a = assemble_canonical_conformance_report(summary=summary).render_structured_report()
        b = assemble_canonical_conformance_report(summary=summary).render_structured_report()
        self.assertEqual(a, b)

        self.assertEqual(a["integrity_validation"], b["integrity_validation"])
        self.assertEqual(a["integrity_validation"]["validation_status"], "pass")

    def test_report_payload_contains_required_canonical_fields(self) -> None:
        summary = run_contract_matrix()["summary"]
        payload = assemble_canonical_conformance_report(summary=summary).render_structured_report()

        self.assertEqual(payload["section"], "Canonical Conformance Report")
        self.assertEqual(payload["governance_schema_version"], "chorais-governance:1.0.0")
        self.assertEqual(
            payload["unified_canonical_conformance_hash"]["conformance_hash"],
            summary["canonical_conformance_hash"]["conformance_hash"],
        )
        self.assertTrue(payload["canonical_conformance_hash_gate"]["present"])
        self.assertEqual(payload["stage_statuses"]["x8131"], "pass")
        self.assertEqual(payload["stage_statuses"]["x8132"], "pass")
        self.assertEqual(payload["stage_statuses"]["x8133"], "pass")
        self.assertEqual(payload["stage_statuses"]["x8134"], "pass")
        self.assertEqual(payload["gate_statuses"]["behavioral"], "pass")
        self.assertEqual(payload["gate_statuses"]["replay"], "pass")
        self.assertEqual(payload["gate_statuses"]["golden"], "pass")
        self.assertEqual(payload["gate_statuses"]["canonical_hash_gate"], "pass")
        self.assertTrue(payload["determinism_fingerprints"]["scena_determinism"]["fingerprint_present"])
        self.assertTrue(payload["determinism_fingerprints"]["behavioral_determinism"]["fingerprint_present"])
        self.assertTrue(payload["determinism_fingerprints"]["replay_determinism"]["fingerprint_present"])
        self.assertTrue(payload["determinism_fingerprints"]["golden_determinism"]["fingerprint_present"])
        self.assertEqual(
            payload["continuity_matrix_summaries"]["replay_continuity_matrix_summary"]["scenarios_total"],
            3,
        )
        self.assertEqual(payload["governance_security_enforcement"]["governance_conformance_status"], "pass")
        self.assertEqual(payload["governance_security_enforcement"]["security_posture_conformance_status"], "pass")
        self.assertEqual(payload["governance_security_enforcement"]["golden_governance_conformance_status"], "pass")
        self.assertEqual(payload["integrity_validation"]["validation_status"], "pass")
        self.assertTrue(payload["integrity_validation"]["report_valid"])

    def test_governance_convergence_binding_fields_present(self) -> None:
        summary = run_contract_matrix()["summary"]
        payload = assemble_canonical_conformance_report(summary=summary).render_structured_report()
        binding = payload["governance_convergence_binding"]

        self.assertIn("x86_documentation_normalization", binding)
        self.assertIn("x87_precedence_arbitration", binding)
        self.assertIn("x88_revalidation", binding)
        self.assertIn("x89_governance_ledger", binding)
        self.assertEqual(
            binding["x87_precedence_arbitration"]["authoritative_conformance_identity"],
            payload["unified_canonical_conformance_hash"]["conformance_hash"],
        )
        self.assertEqual(
            binding["x87_precedence_arbitration"]["authoritative_gate_of_record"],
            payload["canonical_conformance_hash_gate"]["gate_hash"],
        )
        self.assertFalse(binding["x88_revalidation"]["volatile_fields_present"])

    def test_section_order_in_x8_report_places_conformance_before_notes(self) -> None:
        report = render_x710_x8_conformance_report()
        x8135_idx = report.index("## Canonical Conformance Hash Gate (X.8.13.5)")
        x8136_idx = report.index("## Canonical Conformance Report")
        notes_idx = report.index("## Notes")

        self.assertLess(x8135_idx, x8136_idx)
        self.assertLess(x8136_idx, notes_idx)

    def test_validation_section_order_in_text_report(self) -> None:
        report = render_x8136_canonical_conformance_report()
        integrity_idx = report.index("- Conformance Integrity Summary:")
        validation_idx = report.index("- Integrity Validation:")

        self.assertLess(integrity_idx, validation_idx)


if __name__ == "__main__":
    unittest.main()
