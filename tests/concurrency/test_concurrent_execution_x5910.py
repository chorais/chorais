from __future__ import annotations

from dataclasses import asdict
import copy
import unittest
import pytest

from tests.replay_golden.scenarios import positive_cases
from tests.concurrency.harness import run_concurrent_with_hash_fn, assert_concurrent_determinism
from chorais.runtime.replay_harness import replay_scena
from chorais.runtime.replay_contract import serialize_provenance_bundle, canonical_json


@pytest.mark.slow
class TestConcurrentExecutionX5910(unittest.TestCase):
    """3.1 Execution Interleaving Determinism: multiple scena executing concurrently produce identical provenance."""

    def test_concurrent_scena_execution_produces_identical_provenance(self) -> None:
        cases = positive_cases()

        def _run_scena(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            # Deep copy to prevent concurrent mutation across workers
            isolated_context = copy.deepcopy(case.context)
            isolated_provenance = copy.deepcopy(case.original_provenance)
            _, replay_provenance, _ = replay_scena(isolated_context, isolated_provenance)
            return {"case_index": case_index, "provenance": serialize_provenance_bundle(replay_provenance)}

        results = run_concurrent_with_hash_fn(
            _run_scena,
            lambda data: canonical_json(data),
            concurrency=50,
        )
        
        # Group results by case_index and verify each case is deterministic
        by_case: dict[int, list] = {}
        for result in results:
            case_idx = result.value["case_index"]
            if case_idx not in by_case:
                by_case[case_idx] = []
            by_case[case_idx].append(result)
        
        # Verify each case produces identical results when run multiple times concurrently
        for case_idx in sorted(by_case.keys()):
            case_results = by_case[case_idx]
            hashes = {r.hash_value for r in case_results}
            self.assertEqual(len(hashes), 1, 
                           f"Case {case_idx} provenance nondeterminism: {hashes}")
            self.assertGreater(len(case_results), 0)

    def test_concurrent_scena_do_not_contaminate_identity(self) -> None:
        cases = positive_cases()

        def _run_and_check_identity(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            # Deep copy to prevent concurrent mutation across workers
            isolated_context = copy.deepcopy(case.context)
            isolated_provenance = copy.deepcopy(case.original_provenance)
            _, replay_provenance, _ = replay_scena(isolated_context, isolated_provenance)
            return {
                "case_index": case_index,
                "initiator": replay_provenance.identity_chain.initiator_identity.id,
                "ownership_count": len(replay_provenance.identity_chain.ownership_events),
                "execution_count": len(replay_provenance.identity_chain.execution_identity_events),
            }

        results = run_concurrent_with_hash_fn(
            _run_and_check_identity,
            lambda data: canonical_json(data),
            concurrency=50,
        )
        
        # Group results by case_index and verify each case is deterministic
        by_case: dict[int, list] = {}
        for result in results:
            case_idx = result.value["case_index"]
            if case_idx not in by_case:
                by_case[case_idx] = []
            by_case[case_idx].append(result)
        
        # Verify each case produces identical results when run multiple times concurrently
        for case_idx in sorted(by_case.keys()):
            case_results = by_case[case_idx]
            hashes = {r.hash_value for r in case_results}
            self.assertEqual(len(hashes), 1, 
                           f"Case {case_idx} produced non-deterministic results: {hashes}")
            self.assertGreater(len(case_results), 0)

    def test_concurrent_scena_produce_identical_governance_decisions(self) -> None:
        cases = positive_cases()

        def _run_and_extract_decisions(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            # Deep copy to prevent concurrent mutation across workers
            isolated_context = copy.deepcopy(case.context)
            isolated_provenance = copy.deepcopy(case.original_provenance)
            _, replay_provenance, _ = replay_scena(isolated_context, isolated_provenance)
            return {
                "case_index": case_index,
                "decisions": [
                    {
                        "stage": dec.stage,
                        "decision": dec.decision,
                        "reason": dec.reason,
                    }
                    for dec in replay_provenance.governance_chain.decisions
                ]
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_decisions,
            lambda data: canonical_json(data),
            concurrency=50,
        )
        
        # Group results by case_index and verify each case is deterministic
        by_case: dict[int, list] = {}
        for result in results:
            case_idx = result.value["case_index"]
            if case_idx not in by_case:
                by_case[case_idx] = []
            by_case[case_idx].append(result)
        
        # Verify each case produces identical results when run multiple times concurrently
        for case_idx in sorted(by_case.keys()):
            case_results = by_case[case_idx]
            hashes = {r.hash_value for r in case_results}
            self.assertEqual(len(hashes), 1, 
                           f"Case {case_idx} governance decisions nondeterminism: {hashes}")
            self.assertGreater(len(case_results), 0)

    def test_concurrent_scena_no_ordering_nondeterminism(self) -> None:
        cases = positive_cases()

        def _run_and_check_ordering(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            # Deep copy to prevent concurrent mutation across workers
            isolated_context = copy.deepcopy(case.context)
            isolated_provenance = copy.deepcopy(case.original_provenance)
            _, replay_provenance, _ = replay_scena(isolated_context, isolated_provenance)
            operational_kinds = [event.kind for event in replay_provenance.operational_chain.events]
            return {"case_index": case_index, "operational_kinds": operational_kinds}

        results = run_concurrent_with_hash_fn(
            _run_and_check_ordering,
            lambda data: canonical_json(data),
            concurrency=50,
        )
        
        # Group results by case_index and verify each case is deterministic
        by_case: dict[int, list] = {}
        for result in results:
            case_idx = result.value["case_index"]
            if case_idx not in by_case:
                by_case[case_idx] = []
            by_case[case_idx].append(result)
        
        # Verify each case produces identical results when run multiple times concurrently
        for case_idx in sorted(by_case.keys()):
            case_results = by_case[case_idx]
            hashes = {r.hash_value for r in case_results}
            self.assertEqual(len(hashes), 1, 
                           f"Case {case_idx} operational ordering nondeterminism: {hashes}")
            self.assertGreater(len(case_results), 0)


if __name__ == "__main__":
    unittest.main()
