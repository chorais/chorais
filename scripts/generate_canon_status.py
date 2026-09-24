#!/usr/bin/env python3
"""Generate and maintain canonical branch-health status for X.4.11.3.

This script is the canonical data source for session-log branch verification and
canon confidence reporting.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LOG_PATH = REPO_ROOT / "conversation_history" / "BRANCH-0_core-runtime" / "X0-initial-tasks" / "X.1-x2-ebnf-ir" / "2026-03-31-branch-0-task-x4-runtime-integration-session-log.md"

BEGIN_MARKER = "<!-- BEGIN CURRENT BRANCH VERIFICATION -->"
END_MARKER = "<!-- END CURRENT BRANCH VERIFICATION -->"
DATA_PREFIX = "<!-- CANON_STATUS_DATA: "
DATA_SUFFIX = " -->"

HISTORICAL_HEADING = "## Historical Baseline (Archived)"


@dataclass(frozen=True)
class SuiteStatus:
    name: str
    command: list[str]
    total: int
    failures: int
    errors: int
    skipped: int
    passing: bool
    failing_tests: list[str]
    raw_summary: str


@dataclass(frozen=True)
class CanonStatus:
    timestamp_utc: str
    timestamp_local: str
    commit: str
    overall: SuiteStatus
    fixtures: SuiteStatus
    full_pipeline: SuiteStatus
    critical_units: SuiteStatus
    canon_confidence: str
    canon_confidence_message: str


def _run_command(args: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["CHORUS_CANON_STATUS_DISCOVERY"] = "1"
    return subprocess.run(
        args,
        cwd=str(cwd or REPO_ROOT),
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )


def _parse_unittest_output(output: str) -> tuple[int, int, int, int, list[str], str]:
    total = 0
    failures = 0
    errors = 0
    skipped = 0

    ran_match = re.search(r"Ran\s+(\d+)\s+tests?\s+in\s+[0-9.]+s", output)
    if ran_match:
        total = int(ran_match.group(1))

    failed_tests: list[str] = []
    for line in output.splitlines():
        if line.startswith("FAIL: ") or line.startswith("ERROR: "):
            failed_tests.append(line.split(": ", 1)[1].strip())

    final_line = ""
    for line in reversed(output.splitlines()):
        stripped = line.strip()
        if stripped.startswith("OK") or stripped.startswith("FAILED"):
            final_line = stripped
            break

    if final_line.startswith("FAILED"):
        fail_match = re.search(r"failures=(\d+)", final_line)
        err_match = re.search(r"errors=(\d+)", final_line)
        skip_match = re.search(r"skipped=(\d+)", final_line)
        failures = int(fail_match.group(1)) if fail_match else 0
        errors = int(err_match.group(1)) if err_match else 0
        skipped = int(skip_match.group(1)) if skip_match else 0
    elif final_line.startswith("OK"):
        skip_match = re.search(r"skipped=(\d+)", final_line)
        skipped = int(skip_match.group(1)) if skip_match else 0

    return total, failures, errors, skipped, failed_tests, final_line


def _run_unittest_suite(name: str, unittest_args: list[str]) -> SuiteStatus:
    command = [sys.executable, "-m", "unittest", *unittest_args]
    proc = _run_command(command)
    merged_output = f"{proc.stdout}\n{proc.stderr}".strip()
    total, failures, errors, skipped, failed_tests, final_line = _parse_unittest_output(merged_output)
    passing = proc.returncode == 0 and failures == 0 and errors == 0
    return SuiteStatus(
        name=name,
        command=command,
        total=total,
        failures=failures,
        errors=errors,
        skipped=skipped,
        passing=passing,
        failing_tests=failed_tests,
        raw_summary=final_line,
    )


def _git_commit_short_sha() -> str:
    proc = _run_command(["git", "rev-parse", "--short", "HEAD"])
    if proc.returncode != 0:
        return "nogit"
    value = proc.stdout.strip()
    return value or "nogit"


def generate_canon_status() -> CanonStatus:
    now_local = datetime.now().astimezone()
    timestamp_local = now_local.strftime("%Y-%m-%d %H:%M %Z")
    timestamp_utc = now_local.astimezone(timezone.utc).isoformat()

    overall = _run_unittest_suite("Test Discovery", ["discover", "-s", "tests", "-p", "test_*.py"])
    fixtures = _run_unittest_suite("Canon Fixtures", ["discover", "-s", "tests/fixtures", "-p", "test_*.py"])
    full_pipeline = _run_unittest_suite(
        "Full-Pipeline Suite",
        ["discover", "-s", "tests/full_pipeline", "-p", "test_*.py"],
    )
    critical_units = _run_unittest_suite(
        "Critical Unit Tests",
        [
            "tests.unit.test_orchestrator_cross_subsystem_progression_x486",
            "tests.unit.test_canonical_persona_cluster_failure_x4112",
            "tests.unit.test_identity_state_isolation_x4112",
            "tests.unit.test_persona_cluster_ordering_independence_x4112",
            "tests.full_pipeline.test_deterministic_replay_x499",
            "tests.full_pipeline.test_canonical_replay_assertions_x4111",
        ],
    )

    confidence_pass = all((fixtures.passing, full_pipeline.passing, critical_units.passing, overall.passing))
    if confidence_pass:
        confidence = "PASS"
        message = (
            f"Canon Confidence: PASS - {overall.total} tests, 0 failures "
            f"(fixtures + full-pipeline + critical units)"
        )
    else:
        confidence = "FAIL"
        failing_suite = next(
            (
                suite.name
                for suite in (fixtures, full_pipeline, critical_units, overall)
                if not suite.passing
            ),
            "unknown",
        )
        total_failures = overall.failures + overall.errors
        message = (
            f"Canon Confidence: FAIL - {overall.total} tests, {total_failures} failure(s) "
            f"(see failing suite: {failing_suite})"
        )

    return CanonStatus(
        timestamp_utc=timestamp_utc,
        timestamp_local=timestamp_local,
        commit=_git_commit_short_sha(),
        overall=overall,
        fixtures=fixtures,
        full_pipeline=full_pipeline,
        critical_units=critical_units,
        canon_confidence=confidence,
        canon_confidence_message=message,
    )


def _suite_percent_text(suite: SuiteStatus) -> str:
    return "100% passing" if suite.passing else "failing"


def _serialize_status_data(status: CanonStatus) -> dict[str, Any]:
    return {
        "timestamp_utc": status.timestamp_utc,
        "timestamp_local": status.timestamp_local,
        "commit": status.commit,
        "overall": asdict(status.overall),
        "fixtures": asdict(status.fixtures),
        "full_pipeline": asdict(status.full_pipeline),
        "critical_units": asdict(status.critical_units),
        "canon_confidence": status.canon_confidence,
        "canon_confidence_message": status.canon_confidence_message,
    }


def render_current_branch_verification(status: CanonStatus) -> str:
    data_json = json.dumps(_serialize_status_data(status), sort_keys=True)
    lines = [
        BEGIN_MARKER,
        "## Current Branch Verification (Auto-Generated)",
        "",
        f"- Timestamp: {status.timestamp_local}",
        f"- Commit: {status.commit}",
        (
            f"- Test Discovery: {status.overall.total} run, "
            f"{status.overall.failures + status.overall.errors} failures, {status.overall.skipped} skipped"
        ),
        f"- Canon Fixtures: {_suite_percent_text(status.fixtures)}",
        f"- Full-Pipeline Suite: {_suite_percent_text(status.full_pipeline)}",
        f"- Critical Unit Tests: {_suite_percent_text(status.critical_units)}",
        "",
        status.canon_confidence_message,
        f"{DATA_PREFIX}{data_json}{DATA_SUFFIX}",
        END_MARKER,
    ]
    return "\n".join(lines)


def _render_historical_baseline_block() -> str:
    return "\n".join(
        [
            HISTORICAL_HEADING,
            "",
            "- Legacy baseline snapshot: 1974 tests passing (captured after X.4.7.4).",
            "- Current branch health is authoritative only in Current Branch Verification (Auto-Generated).",
            "",
        ]
    )


def update_session_log(log_path: Path, status: CanonStatus) -> None:
    if not log_path.exists():
        raise FileNotFoundError(f"session log not found: {log_path}")

    original = log_path.read_text(encoding="utf-8")
    block = render_current_branch_verification(status)

    if BEGIN_MARKER in original and END_MARKER in original:
        updated = re.sub(
            rf"{re.escape(BEGIN_MARKER)}[\s\S]*?{re.escape(END_MARKER)}",
            block,
            original,
            count=1,
        )
    else:
        anchor = "## Log Maintenance Protocol"
        if anchor in original:
            updated = original.replace(anchor, f"{block}\n\n{anchor}", 1)
        else:
            updated = f"{block}\n\n{original}"

    if HISTORICAL_HEADING not in updated:
        anchor = "## Session Summary (End of Day)"
        baseline_block = _render_historical_baseline_block()
        if anchor in updated:
            updated = updated.replace(anchor, f"{baseline_block}{anchor}", 1)
        else:
            updated = f"{updated.rstrip()}\n\n{baseline_block}"

    log_path.write_text(updated, encoding="utf-8")


def extract_embedded_status_data(log_text: str) -> dict[str, Any]:
    pattern = re.escape(DATA_PREFIX) + r"(.*?)" + re.escape(DATA_SUFFIX)
    match = re.search(pattern, log_text)
    if not match:
        raise ValueError("missing embedded canon status data in session log")
    return json.loads(match.group(1))


def verify_session_log_current(log_path: Path, fresh_status: CanonStatus, max_age_hours: int = 24) -> tuple[bool, list[str]]:
    if not log_path.exists():
        return False, [f"session log missing at {log_path}"]

    text = log_path.read_text(encoding="utf-8")
    if BEGIN_MARKER not in text or END_MARKER not in text:
        return False, ["Current Branch Verification block is missing from session log"]

    try:
        embedded = extract_embedded_status_data(text)
    except ValueError as exc:
        return False, [str(exc)]

    expected = _serialize_status_data(fresh_status)
    diagnostics: list[str] = []

    for field in ("commit", "canon_confidence"):
        if embedded.get(field) != expected.get(field):
            diagnostics.append(f"{field} mismatch: expected={expected.get(field)!r} actual={embedded.get(field)!r}")

    for scope in ("overall", "fixtures", "full_pipeline", "critical_units"):
        e_scope = expected[scope]
        a_scope = embedded.get(scope, {})
        for key in ("total", "failures", "errors", "skipped"):
            if a_scope.get(key) != e_scope.get(key):
                diagnostics.append(
                    f"{scope}.{key} mismatch: expected={e_scope.get(key)!r} actual={a_scope.get(key)!r}"
                )

    ts_value = embedded.get("timestamp_utc")
    try:
        ts = datetime.fromisoformat(ts_value)
        age_hours = (datetime.now(timezone.utc) - ts.astimezone(timezone.utc)).total_seconds() / 3600.0
        if age_hours > max_age_hours:
            diagnostics.append(
                f"timestamp stale: expected <= {max_age_hours}h old, actual={age_hours:.1f}h"
            )
    except Exception:
        diagnostics.append(f"timestamp parse failure: actual={ts_value!r}")

    ok = len(diagnostics) == 0
    if not ok:
        diagnostics.append("Run `make canon-status` before committing.")
    return ok, diagnostics


def _print_json(status: CanonStatus) -> None:
    print(json.dumps(_serialize_status_data(status), indent=2, sort_keys=True))


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate canon status and maintain session log.")
    parser.add_argument("--json", action="store_true", help="Print status payload as JSON")
    parser.add_argument("--update-log", action="store_true", help="Update session log with auto-generated block")
    parser.add_argument("--verify-log", action="store_true", help="Fail if session log is stale or mismatched")
    parser.add_argument("--log-path", default=str(DEFAULT_LOG_PATH), help="Session log path")
    args = parser.parse_args()

    status = generate_canon_status()

    if args.json:
        _print_json(status)

    log_path = Path(args.log_path)
    if args.update_log:
        update_session_log(log_path, status)

    if args.verify_log:
        ok, diagnostics = verify_session_log_current(log_path, status)
        if not ok:
            for line in diagnostics:
                print(line)
            return 1

    if not args.json and not args.update_log and not args.verify_log:
        print(render_current_branch_verification(status))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
