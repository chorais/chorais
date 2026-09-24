"""Meta tests for X.4.11.3 canon status generation and session-log format."""

from __future__ import annotations

import importlib.util
import re
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_PATH = REPO_ROOT / "scripts" / "generate_canon_status.py"
SESSION_LOG_PATH = REPO_ROOT / "conversation_history" / "BRANCH-0_core-runtime" / "X0-initial-tasks" / "X.1-x2-ebnf-ir" / "2026-03-31-branch-0-task-x4-runtime-integration-session-log.md"


def _load_module():
    spec = importlib.util.spec_from_file_location("generate_canon_status", SCRIPT_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("unable to load generate_canon_status module")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _fake_suite(module, *, name: str, total: int = 10, failures: int = 0, errors: int = 0, skipped: int = 0):
    return module.SuiteStatus(
        name=name,
        command=["python", "-m", "unittest", name],
        total=total,
        failures=failures,
        errors=errors,
        skipped=skipped,
        passing=(failures == 0 and errors == 0),
        failing_tests=[],
        raw_summary="OK",
    )


class TestCanonStatusGenerationX4113(unittest.TestCase):
    def test_canon_status_script_runs_and_parses_output(self) -> None:
        module = _load_module()

        sample = """
Ran 12 tests in 0.021s
FAILED (failures=1, errors=2, skipped=3)
FAIL: test_a (pkg.mod.TestCase.test_a)
ERROR: test_b (pkg.mod.TestCase.test_b)
"""
        total, failures, errors, skipped, failed_tests, final_line = module._parse_unittest_output(sample)
        self.assertEqual(total, 12)
        self.assertEqual(failures, 1)
        self.assertEqual(errors, 2)
        self.assertEqual(skipped, 3)
        self.assertIn("test_a (pkg.mod.TestCase.test_a)", failed_tests)
        self.assertTrue(final_line.startswith("FAILED"))

    def test_session_log_contains_current_branch_verification_block(self) -> None:
        text = SESSION_LOG_PATH.read_text(encoding="utf-8")
        self.assertIn("## Current Branch Verification (Auto-Generated)", text)
        self.assertIn("<!-- BEGIN CURRENT BRANCH VERIFICATION -->", text)
        self.assertIn("<!-- END CURRENT BRANCH VERIFICATION -->", text)

    def test_session_log_contains_canon_confidence_line(self) -> None:
        text = SESSION_LOG_PATH.read_text(encoding="utf-8")
        self.assertRegex(text, r"Canon Confidence:\s+(PASS|FAIL)\s+-")

    def test_session_log_drift_detection_fails_on_mismatch(self) -> None:
        module = _load_module()

        stale_status = module.CanonStatus(
            timestamp_utc="2026-01-01T00:00:00+00:00",
            timestamp_local="2026-01-01 00:00 UTC",
            commit="abc123",
            overall=_fake_suite(module, name="overall", total=100, failures=1),
            fixtures=_fake_suite(module, name="fixtures", total=10),
            full_pipeline=_fake_suite(module, name="full_pipeline", total=20),
            critical_units=_fake_suite(module, name="critical_units", total=5),
            canon_confidence="FAIL",
            canon_confidence_message="Canon Confidence: FAIL - 100 tests, 1 failure (see failing suite: Test Discovery)",
        )

        fresh_status = module.CanonStatus(
            timestamp_utc="2026-04-02T00:00:00+00:00",
            timestamp_local="2026-04-02 00:00 UTC",
            commit="def456",
            overall=_fake_suite(module, name="overall", total=101, failures=0),
            fixtures=_fake_suite(module, name="fixtures", total=11),
            full_pipeline=_fake_suite(module, name="full_pipeline", total=21),
            critical_units=_fake_suite(module, name="critical_units", total=6),
            canon_confidence="PASS",
            canon_confidence_message="Canon Confidence: PASS - 101 tests, 0 failures (fixtures + full-pipeline + critical units)",
        )

        with tempfile.TemporaryDirectory() as tmp_dir:
            log_path = Path(tmp_dir) / "session_log.md"
            log_path.write_text(module.render_current_branch_verification(stale_status), encoding="utf-8")
            ok, diagnostics = module.verify_session_log_current(log_path, fresh_status)

        self.assertFalse(ok)
        self.assertTrue(any("overall.total mismatch" in line for line in diagnostics))
        self.assertTrue(any("commit mismatch" in line for line in diagnostics))
        self.assertTrue(any("Run `make canon-status` before committing." in line for line in diagnostics))

    def test_historical_baseline_is_preserved_but_not_used(self) -> None:
        text = SESSION_LOG_PATH.read_text(encoding="utf-8")
        self.assertIn("## Historical Baseline (Archived)", text)
        self.assertIn("1974 tests passing", text)


if __name__ == "__main__":
    unittest.main()
