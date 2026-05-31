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

render_governance_policies = MODULE.render_governance_policies


class TestX69GovernancePoliciesGolden(unittest.TestCase):
    def test_regenerated_governance_policies_match_committed(self) -> None:
        expected = render_governance_policies()
        base = Path(__file__).resolve().parents[3] / "docs" / "governance"

        for filename, expected_text in sorted(expected.items()):
            with self.subTest(filename=filename):
                actual = (base / filename).read_text(encoding="utf-8")
                self.assertEqual(
                    actual,
                    expected_text,
                    f"Governance policy drift detected for {filename}. Regenerate and commit policy docs.",
                )


if __name__ == "__main__":
    unittest.main()
