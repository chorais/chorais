from __future__ import annotations

import json
from pathlib import Path
import unittest

from tests.runtime_validation.fixtures.runtime_governance_x588 import evaluate_engine_matrix


class TestRuntimeGovernanceEngineGoldenX588(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.golden = (
            Path(__file__).resolve().parents[1]
            / "runtime"
            / "golden_x58"
            / "engine"
            / "engine_execution_matrix_v1.json"
        )

    def test_engine_execution_matrix_matches_golden(self) -> None:
        expected = json.loads(self.golden.read_text(encoding="utf-8"))
        self.assertEqual(evaluate_engine_matrix(), expected)


if __name__ == "__main__":
    unittest.main()
