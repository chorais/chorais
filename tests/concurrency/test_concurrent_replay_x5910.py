from __future__ import annotations

import copy
import unittest
import pytest

from tests.replay_golden.scenarios import positive_cases, run_case
from tests.concurrency.harness import run_concurrent_with_hash_fn, assert_concurrent_determinism_per_case
from chorais.runtime.replay_harness import replay_scena
from chorais.runtime.replay_contract import canonical_json, hash_provenance_bundle


@pytest.mark.slow
class TestConcurrentReplayX5910(unittest.TestCase):
    """3.6 Replay Determinism Under Concurrency: concurrent replays produce identical results."""

    def test_concurrent_replay_provenance_identical(self) -> None:
        cases = positive_cases()

        def _run_concurrent_replay(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            _, replay_provenance, _ = replay_scena(case.context, case.original_provenance)
            return {
                "case_index": case_index,
                "hash": hash_provenance_bundle(replay_provenance)
            }

        results = run_concurrent_with_hash_fn(
            _run_concurrent_replay,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Replay provenance nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} replay provenance nondeterminism")

    def test_concurrent_replay_results_identical(self) -> None:
        cases = positive_cases()

        def _run_and_extract_outcome(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            replay_result, _, _ = replay_scena(case.context, case.original_provenance)
            return {
                "case_index": case_index,
                "final_outcome": replay_result.final_outcome.value,
                "admissibility_decision": replay_result.trace_overlay.admissibility_decision,
                "diagnostic_count": len(replay_result.diagnostics),
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_outcome,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Replay result nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} replay result nondeterminism")

    def test_concurrent_replay_equivalence_reports_identical(self) -> None:
        cases = positive_cases()

        def _run_and_extract_equivalence(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            _, _, report = replay_scena(case.context, case.original_provenance)
            return {
                "case_index": case_index,
                "equivalent": report.equivalent,
                "provenance_hash_equal": report.provenance_hash_equal,
                "mismatch_count": len(report.mismatches),
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_equivalence,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Replay equivalence report nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} replay equivalence report nondeterminism")

    def test_concurrent_replay_confidence_scores_identical(self) -> None:
        cases = positive_cases()

        def _run_and_extract_confidence(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            _, _, report = replay_scena(case.context, case.original_provenance)
            return {
                "case_index": case_index,
                "score": round(report.confidence.score, 6),
                "factor_count": len(report.confidence.factors),
                "degradation_count": len(report.confidence.degradation_reasons),
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_confidence,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Canon confidence nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} canvas confidence nondeterminism")

    def test_concurrent_replay_mismatch_reports_identical(self) -> None:
        cases = positive_cases()

        def _run_and_extract_mismatches(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            _, _, report = replay_scena(case.context, case.original_provenance)
            return {
                "case_index": case_index,
                "mismatches": [
                    {
                        "domain": m.domain.value,
                        "description": m.description,
                    }
                    for m in report.mismatches
                ]
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_mismatches,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Mismatch report nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} mismatch report nondeterminism")


if __name__ == "__main__":
    unittest.main()
