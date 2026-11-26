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

render_x710_matrix_conformance_snapshot = MODULE.render_x710_matrix_conformance_snapshot
render_x710_x8_conformance_report = MODULE.render_x710_x8_conformance_report


EXPECTED_SNAPSHOT = """{
  "contract_statuses": {
    "X.6.0": "fail",
    "X.6.1": "pass",
    "X.6.2": "fail",
    "X.6.3": "fail",
    "X.6.4": "fail",
    "X.6.5": "fail",
    "X.6.6": "fail",
    "X.6.7": "pass",
    "X.6.8": "fail",
    "X.6.9": "fail"
  },
  "drift_totals": {
    "error": 0,
    "info": 0,
    "warning": 8
  },
  "first_diagnostic": {
    "category": "contract_matrix",
    "code": "X7801",
    "details": {
      "coverage": {
        "coverage_ratio": 0.0,
        "groups_failed": 1,
        "groups_passed": 0,
        "groups_total": 1
      },
      "drift_count": 1
    },
    "entry_name": "X.6.0",
    "message": "Contract X.6.0 conformance status: fail",
    "severity": "warning"
  },
  "hash": "74a32e309426c2bd707cbbb6a758246f2ca92401575fbdff99e1779288f77839",
  "last_diagnostic": {
    "category": "contract_matrix",
    "code": "X7801",
    "details": {
      "coverage": {
        "coverage_ratio": 0.0,
        "groups_failed": 1,
        "groups_passed": 0,
        "groups_total": 1
      },
      "drift_count": 1
    },
    "entry_name": "X.6.9",
    "message": "Contract X.6.9 conformance status: fail",
    "severity": "warning"
  },
  "metadata": {
    "compatibility": {
      "contracts": 2,
      "failed": 2,
      "passed": 0
    },
    "federation": {
      "contracts": 2,
      "failed": 2,
      "passed": 0
    },
    "governance": {
      "contracts": 4,
      "failed": 3,
      "passed": 1
    },
    "precedence": {
      "contracts": 2,
      "failed": 2,
      "passed": 0
    },
    "provenance": {
      "contracts": 2,
      "failed": 1,
      "passed": 1
    },
    "security": {
      "contracts": 2,
      "failed": 2,
      "passed": 0
    },
    "shim": {
      "contracts": 2,
      "failed": 2,
      "passed": 0
    }
  }
}
"""


class TestX710MatrixConformanceGolden(unittest.TestCase):
    def test_matrix_conformance_snapshot_matches_expected(self) -> None:
        self.assertEqual(render_x710_matrix_conformance_snapshot(), EXPECTED_SNAPSHOT)

    def test_x8_conformance_report_matches_generator(self) -> None:
        target = (
            Path(__file__).resolve().parents[3]
            / "docs"
            / "governance"
            / "x8-conformance-report-x69-baseline.md"
        )
        self.assertEqual(target.read_text(encoding="utf-8"), render_x710_x8_conformance_report())

    def test_x8136_section_present_in_x8_report(self) -> None:
        report = render_x710_x8_conformance_report()
        self.assertIn("## Canonical Conformance Report", report)
        self.assertLess(report.index("## Canonical Conformance Hash Gate (X.8.13.5)"), report.index("## Canonical Conformance Report"))
        self.assertLess(report.index("## Canonical Conformance Report"), report.index("## Notes"))


if __name__ == "__main__":
    unittest.main()