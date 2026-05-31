from __future__ import annotations

import json
from pathlib import Path
import unittest

from tests.fixtures.governance import retroactive_x58_alignment_payload
from tests.runtime.fixtures_x58 import canonical_runtime_governance_fixtures as fx


class TestRuntimeGovernanceGoldenX587(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.base = Path(__file__).resolve().parents[1] / "runtime" / "golden_x58"
        cls.categories = cls.base / "categories"
        cls.meta = cls.base / "meta"

    def _read_json(self, path: Path) -> object:
        return json.loads(path.read_text(encoding="utf-8"))

    def test_bundle_matches_authoritative_golden(self) -> None:
        expected = self._read_json(self.base / "bundle_v1.json")
        self.assertEqual(fx.build_fixture_bundle(), expected)

    def test_category_goldens_match_fixture_categories(self) -> None:
        bundle = fx.build_fixture_bundle()
        for category in (
            "identity_fixtures",
            "restartability_fixtures",
            "stasis_fixtures",
            "operational_failure_fixtures",
            "governance_failure_fixtures",
            "provider_capability_fixtures",
            "recursion_concurrency_ceiling_fixtures",
            "runtime_admissibility_fixtures",
            "runtime_audit_fixtures",
        ):
            with self.subTest(category=category):
                expected = self._read_json(self.categories / f"{category}.json")
                self.assertEqual(bundle[category], expected)

    def test_retroactive_x57_golden_matches_fixture_payload(self) -> None:
        expected = self._read_json(self.meta / "retroactive_x57_updates.json")
        self.assertEqual(fx.retroactive_x57_updates(), expected)

    def test_retroactive_x57_gate1_scope_alignment(self) -> None:
        payload = retroactive_x58_alignment_payload()
        self.assertEqual(payload["gate1_scope"], ["persona", "cluster"])

    def test_retroactive_x57_contract_versions_are_locked(self) -> None:
        payload = retroactive_x58_alignment_payload()
        self.assertEqual(payload["effective_ir_contract"], "X.5.7.3")
        self.assertEqual(payload["posture_validation_contract"], "X.5.7.3")
        self.assertEqual(payload["failure_semantics_contract"], "X.5.7.7a")

    def test_retroactive_x57_diagnostics_include_stage_and_source(self) -> None:
        diagnostics_dir = Path(__file__).resolve().parents[1] / "fixtures" / "governance" / "golden" / "diagnostics"
        for path in sorted(diagnostics_dir.glob("*.json")):
            with self.subTest(golden=path.name):
                rows = self._read_json(path)
                self.assertIsInstance(rows, list)
                self.assertGreater(len(rows), 0)
                for row in rows:
                    self.assertIn("stage", row)
                    self.assertIn("source", row)
                    self.assertIsInstance(row["source"], dict)
                    self.assertIn("file", row["source"])
                    self.assertIn("span", row["source"])


if __name__ == "__main__":
    unittest.main()
