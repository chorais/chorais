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

render_x8134_golden_regeneration_canonicalization_snapshot = (
    MODULE.render_x8134_golden_regeneration_canonicalization_snapshot
)
render_x710_x8_conformance_report = MODULE.render_x710_x8_conformance_report


EXPECTED_SNAPSHOT = (
    "{\n"
    '  "behavioral_continuity_status": "pass",\n'
    '  "behavioral_determinism_fingerprints_present": true,\n'
    '  "behavioral_equivalence_class_present": true,\n'
    '  "conformance_gate": {\n'
    '    "failures": [],\n'
    '    "gate_hash": "dc1723203f5de4133954bb18caaa595811175d2c2c242deb64b63bd7bfd2eacb",\n'
    '    "status": "pass"\n'
    '  },\n'
    '  "determinism_fingerprints_present": true,\n'
    '  "diagnostic_aspects": [],\n'
    '  "golden_regeneration_hash_present": true,\n'
    '  "governance_conformance_status": "pass",\n'
    '  "governance_divergence_aspects": [],\n'
    '  "replay_behavioral_equivalence_class_present": true,\n'
    '  "replay_canonicalization_hash_present": true,\n'
    '  "replay_continuity_matrix_hash_present": true,\n'
    '  "replay_determinism_fingerprints_present": true,\n'
    '  "replay_to_golden_continuity_status": "pass",\n'
    '  "stage": "Golden Regeneration Canonicalization Stage (X.8.13.4)",\n'
    '  "status": "pass"\n'
    "}\n"
)

EXPECTED_REPORT_SECTION = """## Golden Regeneration Canonicalization (X.8.13.4)
- canonicalization_status: pass
- golden_regeneration_hash_present: True
- replay_canonicalization_hash_present: True
- replay_continuity_matrix_hash_present: True
- replay_to_golden_continuity_status: pass
- behavioral_equivalence_class_present: True
- replay_behavioral_equivalence_class_present: True
- replay_determinism_fingerprints_present: True
- determinism_fingerprints_present: True
- governance_conformance_status: pass
- governance_divergence_aspects: none
- behavioral_determinism_fingerprints_present: True
- behavioral_continuity_status: pass
- divergence_aspects: none
"""


class TestX8134GoldenRegenerationCanonicalizationGolden(unittest.TestCase):
    def test_x8134_snapshot_matches_expected(self) -> None:
        self.assertEqual(
            render_x8134_golden_regeneration_canonicalization_snapshot(),
            EXPECTED_SNAPSHOT,
        )

    def test_x8134_report_section_matches_expected(self) -> None:
        report = render_x710_x8_conformance_report()
        start = report.index("## Golden Regeneration Canonicalization (X.8.13.4)")
        end = report.index("## Golden Regeneration Binding (X.8.13.4)")
        self.assertEqual(report[start:end].strip(), EXPECTED_REPORT_SECTION.strip())

    def test_x8134_hash_presence_is_true(self) -> None:
        snapshot = render_x8134_golden_regeneration_canonicalization_snapshot()
        self.assertIn('"golden_regeneration_hash_present": true', snapshot)


if __name__ == "__main__":
    unittest.main()
