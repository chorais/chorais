from __future__ import annotations

import copy
import unittest
import pytest

from tests.replay_golden.scenarios import positive_cases, run_case
from tests.concurrency.harness import run_concurrent_with_hash_fn, assert_concurrent_determinism_per_case
from chorais.runtime.replay_harness import replay_scena
from chorais.runtime.replay_contract import hash_provenance_bundle, canonical_json


@pytest.mark.slow
class TestConcurrencyStressX5910(unittest.TestCase):
    """5.7 Concurrency Stress Tests: 200 concurrent ops repeated 10 times with no drift."""

    def test_stress_200_concurrent_scena_executions_10_repetitions(self) -> None:
        """Stress test: 200 concurrent scena executions, repeated 10 times."""
        cases = positive_cases()

        for repetition in range(10):
            with self.subTest(repetition=repetition):

                def _run_scena(index: int) -> dict:
                    case_index = index % len(cases)
                    case = cases[case_index]
                    # Deep copy to prevent concurrent mutation
                    isolated_context = copy.deepcopy(case.context)
                    isolated_provenance = copy.deepcopy(case.original_provenance)
                    _, replay_provenance, _ = replay_scena(isolated_context, isolated_provenance)
                    return {
                        "case_index": case_index,
                        "hash": hash_provenance_bundle(replay_provenance)
                    }

                results = run_concurrent_with_hash_fn(
                    _run_scena,
                    lambda data: data["hash"],
                    concurrency=200,
                )
                reports = assert_concurrent_determinism_per_case(
                    results,
                    message=f"Concurrency stress: scena execution drift at repetition {repetition}",
                )
                for case_idx, report in reports.items():
                    self.assertTrue(report.is_deterministic, 
                                  f"Case {case_idx} drift at rep {repetition}")

    def test_stress_200_concurrent_replays_10_repetitions(self) -> None:
        """Stress test: 200 concurrent replays, repeated 10 times."""
        cases = positive_cases()

        for repetition in range(10):
            with self.subTest(repetition=repetition):

                def _run_replay(index: int) -> dict:
                    case_index = index % len(cases)
                    case = cases[case_index]
                    # Deep copy to prevent concurrent mutation
                    isolated_context = copy.deepcopy(case.context)
                    isolated_provenance = copy.deepcopy(case.original_provenance)
                    _, _, report = replay_scena(isolated_context, isolated_provenance)
                    return {
                        "case_index": case_index,
                        "result": canonical_json(
                            {
                                "equivalent": report.equivalent,
                                "hash_equal": report.provenance_hash_equal,
                                "confidence": round(report.confidence.score, 6),
                            }
                        )
                    }

                results = run_concurrent_with_hash_fn(
                    _run_replay,
                    lambda data: data["result"],
                    concurrency=200,
                )
                reports = assert_concurrent_determinism_per_case(
                    results,
                    message=f"Concurrency stress: replay drift at repetition {repetition}",
                )
                for case_idx, report in reports.items():
                    self.assertTrue(report.is_deterministic, 
                                  f"Case {case_idx} replay drift at rep {repetition}")

    def test_stress_interleaved_execution_and_replay_no_drift(self) -> None:
        """Stress test: concurrent scena execution with concurrent replay of same cases."""
        cases = positive_cases()

        def _mixed_exec_and_replay(index: int) -> dict:
            case_index = index % len(cases)
            case = cases[case_index]
            # Deep copy to prevent concurrent mutation
            isolated_context = copy.deepcopy(case.context)
            isolated_provenance = copy.deepcopy(case.original_provenance)

            if index % 2 == 0:
                _, replay_provenance, _ = replay_scena(isolated_context, isolated_provenance)
                return {
                    "case_index": case_index,
                    "operation": "exec",
                    "result": hash_provenance_bundle(replay_provenance)
                }
            else:
                _, _, report = replay_scena(isolated_context, isolated_provenance)
                return {
                    "case_index": case_index,
                    "operation": "replay",
                    "result": round(report.confidence.score, 6)
                }

        results = run_concurrent_with_hash_fn(
            _mixed_exec_and_replay,
            lambda data: f"{data['operation']}:{data['case_index']}:{data['result']}",
            concurrency=200,
        )
        
        # Separate execution and replay results and group by case
        exec_by_case: dict[int, list] = {}
        replay_by_case: dict[int, list] = {}
        
        for result in results:
            case_idx = result.value["case_index"]
            if result.value["operation"] == "exec":
                if case_idx not in exec_by_case:
                    exec_by_case[case_idx] = []
                exec_by_case[case_idx].append(result)
            else:
                if case_idx not in replay_by_case:
                    replay_by_case[case_idx] = []
                replay_by_case[case_idx].append(result)
        
        # Verify execution determinism per case
        for case_idx in exec_by_case:
            exec_hashes = {r.hash_value for r in exec_by_case[case_idx]}
            self.assertEqual(len(exec_hashes), 1, 
                           msg=f"Execution provenance drift for case {case_idx}")
        
        # Verify replay determinism per case
        for case_idx in replay_by_case:
            replay_hashes = {r.value["result"] for r in replay_by_case[case_idx]}
            self.assertEqual(len(replay_hashes), 1,
                           msg=f"Replay confidence drift for case {case_idx}")

    def test_stress_no_provenance_corruption_under_load(self) -> None:
        """Stress test: validate provenance integrity under 200 concurrent ops."""
        cases = positive_cases()

        def _run_and_validate_provenance(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            # Deep copy to prevent concurrent mutation
            isolated_context = copy.deepcopy(case.context)
            isolated_provenance = copy.deepcopy(case.original_provenance)
            _, replay_provenance, _ = replay_scena(isolated_context, isolated_provenance)

            return {
                "case_index": case_index,
                "has_identity_chain": replay_provenance.identity_chain is not None,
                "has_governance_chain": replay_provenance.governance_chain is not None,
                "has_operational_chain": replay_provenance.operational_chain is not None,
                "has_provider_chain": replay_provenance.provider_chain is not None,
                "has_restart_chain": replay_provenance.restart_chain is not None,
                "has_lowering_chain": replay_provenance.lowering_chain is not None,
                "has_final_outcome": replay_provenance.final_outcome is not None,
            }

        results = run_concurrent_with_hash_fn(
            _run_and_validate_provenance,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=200,
        )

        for result in results:
            for key, value in result.value.items():
                if key != "case_index":
                    self.assertTrue(value, msg=f"Missing {key} in provenance under concurrent load")


if __name__ == "__main__":
    unittest.main()
