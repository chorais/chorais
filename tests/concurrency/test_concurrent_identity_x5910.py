from __future__ import annotations

import copy
import unittest
import pytest

from tests.replay_golden.scenarios import positive_cases, run_case
from tests.concurrency.harness import run_concurrent_with_hash_fn, assert_concurrent_determinism_per_case
from chorais.runtime.replay_contract import canonical_json


@pytest.mark.slow
class TestConcurrentIdentityX5910(unittest.TestCase):
    """3.3 Identity Determinism Under Concurrency: identity chains remain stable and do not leak across scena."""

    def test_concurrent_identity_chains_identical(self) -> None:
        cases = positive_cases()

        def _run_and_extract_identity(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            return {
                "case_index": case_index,
                "initiator": run.replay_provenance.identity_chain.initiator_identity.id,
                "ownership_events": [
                    {
                        "to_identity": evt.to_identity.id,
                        "reason": evt.reason,
                    }
                    for evt in run.replay_provenance.identity_chain.ownership_events
                ],
                "execution_events": [
                    {
                        "identity": evt.identity.id,
                        "scope": evt.scope,
                        "reason": evt.reason,
                    }
                    for evt in run.replay_provenance.identity_chain.execution_identity_events
                ],
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_identity,
            lambda identity: canonical_json({k: v for k, v in identity.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Identity chain nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} identity chain nondeterminism")

    def test_concurrent_no_identity_leakage_across_scena(self) -> None:
        cases = positive_cases()

        def _run_and_check_isolation(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            initiator_matches_expected = run.replay_provenance.identity_chain.initiator_identity.id == case.original_provenance.identity_chain.initiator_identity.id
            return {
                "case_index": case_index,
                "initiator_matches_expected": initiator_matches_expected,
                "ownership_count": len(run.replay_provenance.identity_chain.ownership_events),
            }

        results = run_concurrent_with_hash_fn(
            _run_and_check_isolation,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Identity isolation nondeterminism")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} identity isolation nondeterminism")

    def test_concurrent_identity_ordering_deterministic(self) -> None:
        cases = positive_cases()

        def _run_and_order_identity_events(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            ownership_order = [evt.to_identity.id for evt in run.replay_provenance.identity_chain.ownership_events]
            execution_order = [evt.identity.id for evt in run.replay_provenance.identity_chain.execution_identity_events]
            return {
                "case_index": case_index,
                "ownership": ownership_order,
                "execution": execution_order,
            }

        results = run_concurrent_with_hash_fn(
            _run_and_order_identity_events,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Identity event ordering nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} identity event ordering nondeterminism")

    def test_concurrent_permission_drift_deterministic(self) -> None:
        cases = positive_cases()

        def _run_and_check_drift(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            drift_markers = {
                "case_index": case_index,
                "owner_inactive": any(
                    "owner_inactive" in evt.reason for evt in run.replay_provenance.identity_chain.ownership_events
                ),
                "identity_invalid": any(
                    "identity_invalid" in evt.reason for evt in run.replay_provenance.identity_chain.execution_identity_events
                ),
            }
            return drift_markers

        results = run_concurrent_with_hash_fn(
            _run_and_check_drift,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Permission drift nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} permission drift nondeterminism")


if __name__ == "__main__":
    unittest.main()
