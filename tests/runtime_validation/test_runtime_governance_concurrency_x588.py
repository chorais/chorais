from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import unittest

from tests.runtime_validation.fixtures.runtime_governance_x588 import evaluate_engine_matrix


class TestRuntimeGovernanceConcurrencyDeterminismX588(unittest.TestCase):
    def test_engine_matrix_is_deterministic_under_concurrency(self) -> None:
        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(lambda _: evaluate_engine_matrix(), range(24)))

        baseline = results[0]
        for row in results[1:]:
            self.assertEqual(row, baseline)


if __name__ == "__main__":
    unittest.main()
