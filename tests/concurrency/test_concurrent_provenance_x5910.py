from __future__ import annotations

import copy
import unittest
import pytest

from tests.replay_golden.scenarios import positive_cases, run_case
from tests.concurrency.harness import run_concurrent_with_hash_fn, assert_concurrent_determinism_per_case
from chorais.runtime.replay_contract import hash_provenance_bundle


@pytest.mark.slow
class TestConcurrentProvenanceX5910(unittest.TestCase):
    """3.2 Provenance Capture Determinism: concurrent provenance hashing and serialization produces identical results."""

    def test_concurrent_provenance_hashing_deterministic(self) -> None:
        cases = positive_cases()

        def _run_and_hash_provenance(index: int) -> dict:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            return {
                "case_index": case_index,
                "hash": hash_provenance_bundle(run.replay_provenance)
            }

        results = run_concurrent_with_hash_fn(
            _run_and_hash_provenance,
            lambda d: d["hash"],
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Provenance hash nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic)
            self.assertEqual(len(report.unique_hashes), 1)

    def test_concurrent_provenance_no_event_interleaving(self) -> None:
        cases = positive_cases()

        def _run_and_count_events(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            governance_count = len(run.replay_provenance.governance_chain.decisions)
            operational_count = len(run.replay_provenance.operational_chain.events)
            provider_count = len(run.replay_provenance.provider_chain.events)
            return {
                "case_index": case_index,
                "governance": governance_count,
                "operational": operational_count,
                "provider": provider_count,
            }

        results = run_concurrent_with_hash_fn(
            _run_and_count_events,
            lambda d: str(sorted((k, v) for k, v in d.items() if k != "case_index")),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Event count nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic)

    def test_concurrent_provenance_timestamps_stable(self) -> None:
        cases = positive_cases()

        def _run_and_extract_timestamps(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            timestamps = [dec.at.iso8601_utc for dec in run.replay_provenance.governance_chain.decisions]
            return {
                "case_index": case_index,
                "timestamps": sorted(timestamps)
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_timestamps,
            lambda d: str(d["timestamps"]),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Timestamp nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic)

    def test_concurrent_provenance_provider_events_stable_order(self) -> None:
        cases = positive_cases()

        def _run_and_order_providers(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            provider_ids = [event.provider_id for event in run.replay_provenance.provider_chain.events]
            return {
                "case_index": case_index,
                "provider_ids": provider_ids
            }

        results = run_concurrent_with_hash_fn(
            _run_and_order_providers,
            lambda d: str(d["provider_ids"]),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Provider event ordering nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic)


if __name__ == "__main__":
    unittest.main()
