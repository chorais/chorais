from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from dataclasses import asdict, dataclass, field
from glob import glob
from pathlib import Path

from cognition.engine.runtime import CognitionEngineRuntime
from cognition.verification.session_log import write_tranche_log
from tests.verification._helpers import build_context, build_runtime_models


@dataclass(frozen=True)
class VerificationSuiteResult:
    name: str
    passed: int
    failed: int
    duration_seconds: float
    returncode: int
    output: str


@dataclass(frozen=True)
class VerificationReport:
    total_passed: int
    total_failed: int
    total_duration_seconds: float
    suites: list[VerificationSuiteResult] = field(default_factory=list)
    trace_hashes: list[str] = field(default_factory=list)


def _parse_counts(output: str, returncode: int) -> tuple[int, int]:
    passed_match = re.search(r"(\d+)\s+passed", output)
    failed_match = re.search(r"(\d+)\s+failed", output)

    passed = int(passed_match.group(1)) if passed_match else (1 if returncode == 0 else 0)
    failed = int(failed_match.group(1)) if failed_match else (0 if returncode == 0 else 1)
    return passed, failed


def _run_pytest_suite(name: str, pattern: str) -> VerificationSuiteResult:
    root = Path(__file__).resolve().parents[2]
    matches = sorted(glob(str(root / pattern)))
    if not matches:
        output = f"No tests matched pattern: {pattern}"
        return VerificationSuiteResult(
            name=name,
            passed=0,
            failed=1,
            duration_seconds=0.0,
            returncode=4,
            output=output,
        )

    rel_matches = [str(Path(match).relative_to(root)) for match in matches]
    cmd = [sys.executable, "-m", "pytest", "-q", *rel_matches]
    start = time.perf_counter()
    proc = subprocess.run(cmd, cwd=root, check=False, text=True, capture_output=True)
    duration = time.perf_counter() - start
    output = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
    passed, failed = _parse_counts(output, proc.returncode)
    return VerificationSuiteResult(
        name=name,
        passed=passed,
        failed=failed,
        duration_seconds=duration,
        returncode=proc.returncode,
        output=output,
    )


def _collect_trace_hashes() -> list[str]:
    runtime_a = CognitionEngineRuntime()
    runtime_b = CognitionEngineRuntime()
    personas_a, cluster_a = build_runtime_models(runtime_a)
    personas_b, cluster_b = build_runtime_models(runtime_b)
    context_a = build_context("verification runner")
    context_b = build_context("verification runner")

    result_a = runtime_a.execute(cluster_a, personas_a, context_a)
    result_b = runtime_b.execute(cluster_b, personas_b, context_b)
    return [result_a.trace_hash, result_b.trace_hash]


def run_full_verification() -> VerificationReport:
    suites = [
        _run_pytest_suite("golden", "tests/verification/test_golden_*.py"),
        _run_pytest_suite("dark", "tests/verification/test_dark_*.py"),
        _run_pytest_suite("fastlane", "tests/verification/test_fastlane_*.py"),
    ]

    total_passed = sum(suite.passed for suite in suites)
    total_failed = sum(suite.failed for suite in suites)
    total_duration = sum(suite.duration_seconds for suite in suites)
    trace_hashes = _collect_trace_hashes()

    report = VerificationReport(
        total_passed=total_passed,
        total_failed=total_failed,
        total_duration_seconds=total_duration,
        suites=suites,
        trace_hashes=trace_hashes,
    )

    write_tranche_log(
        "cognition.verification.full-stack",
        {
            "changed_files": [
                "tests/verification/",
                "cognition/verification/runner.py",
                "cognition/verification/session_log.py",
            ],
            "test_results": {
                "passed": total_passed,
                "failed": total_failed,
            },
            "lint_results": {"status": "see tranche execution"},
            "smoke_results": {"status": "included in verification execution"},
            "integration_results": {"status": "included in verification execution"},
            "verification_results": asdict(report),
        },
    )

    return report


def _main() -> int:
    report = run_full_verification()
    print(json.dumps(asdict(report), sort_keys=True, indent=2))
    return 0 if report.total_failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(_main())
