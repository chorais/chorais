from __future__ import annotations

import copy
import unittest
import pytest

from tests.replay_golden.scenarios import positive_cases, run_case
from tests.concurrency.harness import run_concurrent_with_hash_fn, assert_concurrent_determinism_per_case
from chorais.runtime.replay_contract import canonical_json


@pytest.mark.slow
class TestConcurrentRestartLoweringX5910(unittest.TestCase):
    """3.5 Restart/Lowering Determinism: restart and lowering events remain stable under concurrency."""

    def test_concurrent_restart_events_identical(self) -> None:
        cases = positive_cases()

        def _run_and_extract_restarts(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            return {
                "case_index": case_index,
                "restarts": [
                    {
                        "reason": evt.reason,
                        "authorization_level_changed": evt.authorization_level_changed,
                    }
                    for evt in run.replay_provenance.restart_chain.events
                ]
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_restarts,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Restart event nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} restart event nondeterminism")

    def test_concurrent_lowering_events_identical(self) -> None:
        cases = positive_cases()

        def _run_and_extract_lowerings(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            return {
                "case_index": case_index,
                "lowerings": [
                    {
                        "from_level": evt.from_level,
                        "to_level": evt.to_level,
                        "reason": evt.reason,
                    }
                    for evt in run.replay_provenance.lowering_chain.events
                ]
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_lowerings,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Lowering event nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} lowering event nondeterminism")

    def test_concurrent_restart_ordering_deterministic(self) -> None:
        cases = positive_cases()

        def _run_and_order_restarts(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            restart_count = len(run.replay_provenance.restart_chain.events)
            restart_timestamps = [evt.at.iso8601_utc for evt in run.replay_provenance.restart_chain.events]
            return {
                "case_index": case_index,
                "count": restart_count,
                "timestamps": restart_timestamps,
            }

        results = run_concurrent_with_hash_fn(
            _run_and_order_restarts,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Restart ordering nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} restart ordering nondeterminism")

    def test_concurrent_restart_authorization_changes_deterministic(self) -> None:
        cases = positive_cases()

        def _run_and_check_auth_changes(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            auth_changes = [evt.authorization_level_changed for evt in run.replay_provenance.restart_chain.events]
            has_auth_change = any(auth_changes)
            return {
                "case_index": case_index,
                "changes": auth_changes,
                "has_any_change": has_auth_change,
                "change_count": sum(1 for c in auth_changes if c),
            }

        results = run_concurrent_with_hash_fn(
            _run_and_check_auth_changes,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Authorization change nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} authorization change nondeterminism")

    def test_concurrent_lowering_level_transitions_deterministic(self) -> None:
        cases = positive_cases()

        def _run_and_extract_level_transitions(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            return {
                "case_index": case_index,
                "transitions": [
                    {
                        "from": evt.from_level,
                        "to": evt.to_level,
                    }
                    for evt in run.replay_provenance.lowering_chain.events
                ]
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_level_transitions,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Lowering level transition nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} lowering level transition nondeterminism")


if __name__ == "__main__":
    unittest.main()
