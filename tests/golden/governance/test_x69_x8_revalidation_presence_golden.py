from __future__ import annotations

from pathlib import Path
import unittest


class TestX69X8RevalidationPresenceGolden(unittest.TestCase):
    def test_x8_revalidation_artifacts_exist(self) -> None:
        base = Path(__file__).resolve().parents[3] / "docs" / "governance"
        required = (
            "x8-revalidation-requirement-x69.md",
            "x8-conformance-report-template-x69.md",
            "x8-drift-analysis-template-x69.md",
            "x9-remediation-ticket-template-x69.md",
            "x8-conformance-report-x69-baseline.md",
            "x8-drift-analysis-x69-baseline.md",
            "x9-remediation-ticket-register-x69.md",
        )
        for filename in required:
            with self.subTest(filename=filename):
                self.assertTrue((base / filename).exists())


if __name__ == "__main__":
    unittest.main()
