"""Tests for X.5.9.18 — CI Confidence Delta Guardrails.

Validates the ci_confidence_delta helper logic without invoking the shell
script: exercises baseline loading, delta computation, and policy
outcome mapping against the golden fixtures.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from chorais.runtime.canon_confidence import (
    CONFIDENCE_DELTA_REJECT_THRESHOLD,
    CONFIDENCE_DELTA_REVIEW_THRESHOLD,
    confidence_delta,
    confidence_delta_policy_outcome,
)
from chorais.runtime.replay_contract import (
    CanonConfidenceDegradation,
    CanonConfidenceFactor,
    CanonConfidenceScore,
    CONFIDENCE_MODEL_VERSION,
)
from tests.replay_golden.scenarios import positive_cases, run_case
from tests.replay_golden.utils import FIXTURE_ROOT


def _load_baseline(case_name: str) -> CanonConfidenceScore | None:
    path = FIXTURE_ROOT / case_name / "canon_confidence.json"
    if not path.exists():
        return None
    data = json.loads(path.read_text())
    return CanonConfidenceScore(
        score=float(data["score"]),
        factors=[
            CanonConfidenceFactor(
                key=f["key"],
                weight=float(f["weight"]),
                contribution=float(f["contribution"]),
            )
            for f in data.get("factors", [])
        ],
        degradation_reasons=[
            CanonConfidenceDegradation(reason=d["reason"], impact=float(d["impact"]))
            for d in data.get("degradation_reasons", [])
        ],
        confidence_model_version=data.get("confidence_model_version", CONFIDENCE_MODEL_VERSION),
    )


class TestCIConfidenceDeltaGuardrails(unittest.TestCase):
    def test_all_positive_golden_scenarios_within_reject_threshold(self) -> None:
        """Live confidence scores must not diverge from baselines by > reject threshold."""
        for case in positive_cases():
            baseline = _load_baseline(case.name)
            if baseline is None:
                self.skipTest(f"No baseline fixture for {case.name!r}")
            run = run_case(case)
            current = run.report.confidence  # type: ignore[attr-defined]
            delta = confidence_delta(baseline, current)
            self.assertLessEqual(
                delta,
                CONFIDENCE_DELTA_REJECT_THRESHOLD,
                msg=(
                    f"Scenario {case.name!r}: confidence delta {delta:.4f} exceeds "
                    f"rejection threshold {CONFIDENCE_DELTA_REJECT_THRESHOLD}"
                ),
            )

    def test_allow_outcome_for_zero_delta(self) -> None:
        score_a = CanonConfidenceScore(
            score=0.9,
            factors=[],
            degradation_reasons=[],
            confidence_model_version=CONFIDENCE_MODEL_VERSION,
        )
        score_b = CanonConfidenceScore(
            score=0.9,
            factors=[],
            degradation_reasons=[],
            confidence_model_version=CONFIDENCE_MODEL_VERSION,
        )
        self.assertEqual(confidence_delta_policy_outcome(score_a, score_b), "allow")

    def test_review_required_outcome_for_moderate_delta(self) -> None:
        score_a = CanonConfidenceScore(
            score=0.9,
            factors=[],
            degradation_reasons=[],
            confidence_model_version=CONFIDENCE_MODEL_VERSION,
        )
        score_b = CanonConfidenceScore(
            score=0.9 - (CONFIDENCE_DELTA_REVIEW_THRESHOLD + 0.01),
            factors=[],
            degradation_reasons=[],
            confidence_model_version=CONFIDENCE_MODEL_VERSION,
        )
        self.assertEqual(confidence_delta_policy_outcome(score_a, score_b), "review_required")

    def test_reject_outcome_for_large_delta(self) -> None:
        score_a = CanonConfidenceScore(
            score=1.0,
            factors=[],
            degradation_reasons=[],
            confidence_model_version=CONFIDENCE_MODEL_VERSION,
        )
        score_b = CanonConfidenceScore(
            score=1.0 - (CONFIDENCE_DELTA_REJECT_THRESHOLD + 0.01),
            factors=[],
            degradation_reasons=[],
            confidence_model_version=CONFIDENCE_MODEL_VERSION,
        )
        self.assertEqual(confidence_delta_policy_outcome(score_a, score_b), "reject")

    def test_all_golden_fixture_baselines_are_loadable(self) -> None:
        for case in positive_cases():
            baseline = _load_baseline(case.name)
            self.assertIsNotNone(baseline, msg=f"Missing baseline fixture for {case.name!r}")
            assert baseline is not None
            self.assertGreaterEqual(baseline.score, 0.0)
            self.assertLessEqual(baseline.score, 1.0)


if __name__ == "__main__":
    unittest.main()
