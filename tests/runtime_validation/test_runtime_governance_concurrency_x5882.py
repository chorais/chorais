from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import unittest

from tests.runtime.fixtures_x58 import canonical_runtime_governance_fixtures as fx
from tests.runtime_validation.fixtures.runtime_governance_x5882_helpers import (
    run_admissibility_case,
    run_lowering_case,
    run_restart_case,
)


class TestRuntimeGovernanceConcurrencyDeterminismX5882(unittest.TestCase):
    def _assert_identical_runs(self, producer) -> None:
        with ThreadPoolExecutor(max_workers=8) as pool:
            rows = list(pool.map(lambda _: producer(), range(12)))
        baseline = rows[0]
        for row in rows[1:]:
            self.assertEqual(row, baseline)

    def test_admissibility_concurrency_determinism(self) -> None:
        row = fx.runtime_admissibility_fixtures()[0]
        self._assert_identical_runs(lambda: run_admissibility_case(row, case_seed="conc:admissibility"))

    def test_ceiling_concurrency_determinism(self) -> None:
        row = fx.recursion_concurrency_ceiling_fixtures()[1]
        self._assert_identical_runs(lambda: run_admissibility_case(row, case_seed="conc:ceiling"))

    def test_provider_concurrency_determinism(self) -> None:
        row = fx.provider_capability_fixtures()[1]
        self._assert_identical_runs(lambda: run_admissibility_case(row, case_seed="conc:provider"))

    def test_restart_concurrency_determinism(self) -> None:
        row = fx.restartability_fixtures()[1]
        self._assert_identical_runs(lambda: run_restart_case(row, case_seed="conc:restart"))

    def test_lowering_concurrency_determinism(self) -> None:
        row = fx.runtime_admissibility_fixtures()[0]
        self._assert_identical_runs(
            lambda: run_lowering_case(row, case_seed="conc:lowering", force_violation=True)
        )


if __name__ == "__main__":
    unittest.main()
