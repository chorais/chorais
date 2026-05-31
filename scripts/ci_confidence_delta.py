#!/usr/bin/env python
"""CI Confidence Delta Guardrail.

Compares live canon-confidence scores (computed from current replay golden
scenarios) against the persisted baseline fixtures.  Fails the CI check
when any scenario exceeds the rejection threshold.

Exit codes:
  0 — all scenarios within acceptable delta (allow or review-warn)
  1 — one or more scenarios exceed the rejection threshold
"""
from __future__ import annotations

import json
import sys
from dataclasses import asdict
from pathlib import Path

# Allow execution from project root with:
#   python scripts/ci_confidence_delta.py
_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_ROOT))

from tests.replay_golden.scenarios import positive_cases, run_case
from tests.replay_golden.utils import FIXTURE_ROOT, canonical_confidence_payload
from chorais.runtime.canon_confidence import (
    CONFIDENCE_DELTA_REVIEW_THRESHOLD,
    CONFIDENCE_DELTA_REJECT_THRESHOLD,
    confidence_delta_policy_outcome,
    confidence_delta,
)
from chorais.runtime.replay_contract import (
    CanonConfidenceScore,
    CanonConfidenceFactor,
    CanonConfidenceDegradation,
    CONFIDENCE_MODEL_VERSION,
)


def _load_baseline_score(case_name: str) -> CanonConfidenceScore | None:
    fixture_path = FIXTURE_ROOT / case_name / "canon_confidence.json"
    if not fixture_path.exists():
        return None
    data = json.loads(fixture_path.read_text())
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
            CanonConfidenceDegradation(
                reason=d["reason"],
                impact=float(d["impact"]),
            )
            for d in data.get("degradation_reasons", [])
        ],
        confidence_model_version=data.get("confidence_model_version", CONFIDENCE_MODEL_VERSION),
    )


def main() -> int:
    cases = positive_cases()
    failures: list[str] = []
    warnings: list[str] = []

    print("[ci-confidence-delta] Running confidence delta check against golden baselines...\n")

    for case in cases:
        baseline = _load_baseline_score(case.name)
        if baseline is None:
            print(f"  [SKIP]  {case.name!r}: no baseline fixture found")
            continue

        run = run_case(case)
        report = run.report  # type: ignore[attr-defined]
        current = report.confidence

        delta = confidence_delta(baseline, current)
        outcome = confidence_delta_policy_outcome(baseline, current)

        marker = {"allow": "[OK]  ", "review_required": "[WARN]", "reject": "[FAIL]"}[outcome]
        print(
            f"  {marker}  {case.name!r}: "
            f"baseline={baseline.score:.4f}  live={current.score:.4f}  "
            f"delta={delta:.4f}  outcome={outcome}"
        )

        if outcome == "reject":
            failures.append(case.name)
        elif outcome == "review_required":
            warnings.append(case.name)

    print()
    if warnings:
        print(
            f"[ci-confidence-delta] WARNING: {len(warnings)} scenario(s) exceed review threshold "
            f"(>{CONFIDENCE_DELTA_REVIEW_THRESHOLD}): {warnings}"
        )
    if failures:
        print(
            f"[ci-confidence-delta] FAIL: {len(failures)} scenario(s) exceed rejection threshold "
            f"(>{CONFIDENCE_DELTA_REJECT_THRESHOLD}): {failures}"
        )
        return 1

    print("[ci-confidence-delta] All scenarios within acceptable confidence delta bounds.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
