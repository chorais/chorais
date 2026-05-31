from __future__ import annotations

import copy
import unittest
import pytest

from tests.replay_golden.scenarios import positive_cases, run_case
from tests.concurrency.harness import run_concurrent_with_hash_fn, assert_concurrent_determinism_per_case
from chorais.runtime.replay_contract import canonical_json


@pytest.mark.slow
class TestConcurrentGovernanceX5910(unittest.TestCase):
    """3.4 Governance Determinism Under Concurrency: governance decisions remain stable and deterministic."""

    def test_concurrent_governance_decisions_identical(self) -> None:
        cases = positive_cases()

        def _run_and_extract_governance(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            return {
                "case_index": case_index,
                "decisions": [
                    {
                        "stage": dec.stage,
                        "decision": dec.decision,
                        "reason": dec.reason,
                        "diagnostic_count": len(dec.diagnostics),
                    }
                    for dec in run.replay_provenance.governance_chain.decisions
                ] 
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_governance,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Governance decision nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} governance decision nondeterminism")

    def test_concurrent_governance_decision_ordering_deterministic(self) -> None:
        cases = positive_cases()

        def _run_and_order_decisions(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            decision_stages = [dec.stage for dec in run.replay_provenance.governance_chain.decisions]
            decision_results = [dec.decision for dec in run.replay_provenance.governance_chain.decisions]
            return {
                "case_index": case_index,
                "stages": decision_stages,
                "decisions": decision_results,
            }

        results = run_concurrent_with_hash_fn(
            _run_and_order_decisions,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Governance stage/decision ordering nondeterminism")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} governance stage/decision ordering nondeterminism")

    def test_concurrent_governance_diagnostics_deterministic(self) -> None:
        cases = positive_cases()

        def _run_and_extract_diagnostics(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            diagnostics = [
                {
                    "code": diag.code,
                    "stage": diag.stage,
                    "entity_kind": diag.entity_kind,
                }
                for dec in run.replay_provenance.governance_chain.decisions
                for diag in dec.diagnostics
            ]
            return {
                "case_index": case_index,
                "diagnostics": diagnostics
            }

        results = run_concurrent_with_hash_fn(
            _run_and_extract_diagnostics,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Diagnostic ordering/content nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} diagnostic ordering/content nondeterminism")

    def test_concurrent_admissibility_outcomes_deterministic(self) -> None:
        cases = positive_cases()

        def _run_and_check_admissibility(index: int) -> object:
            case_index = index % len(cases)
            case = cases[case_index]
            run = run_case(case)
            allowed_stages = [dec.stage for dec in run.replay_provenance.governance_chain.decisions if dec.decision == "allow"]
            denied_stages = [dec.stage for dec in run.replay_provenance.governance_chain.decisions if dec.decision == "deny"]
            return {
                "case_index": case_index,
                "all_allowed": all(dec.decision in {"allow", "lower", "stasis"} for dec in run.replay_provenance.governance_chain.decisions),
                "allowed_stages": allowed_stages,
                "denied_stages": denied_stages,
            }

        results = run_concurrent_with_hash_fn(
            _run_and_check_admissibility,
            lambda data: canonical_json({k: v for k, v in data.items() if k != "case_index"}),
            concurrency=50,
        )
        reports = assert_concurrent_determinism_per_case(results, message="Admissibility outcome nondeterminism under concurrency")
        for case_idx, report in reports.items():
            self.assertTrue(report.is_deterministic, f"Case {case_idx} admissibility outcome nondeterminism")


if __name__ == "__main__":
    unittest.main()
