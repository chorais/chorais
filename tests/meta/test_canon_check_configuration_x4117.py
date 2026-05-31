"""Meta-tests for X.4.11.7 Canon Confidence CI target configuration."""

from __future__ import annotations

import os
import re
import subprocess
import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
CANON_CHECK_SCRIPT = SCRIPTS_DIR / "run_canon_check.py"
DOCS_DIR = REPO_ROOT / "docs" / "testing"
CANON_DOC = DOCS_DIR / "canon.md"


@unittest.skipIf(
    os.environ.get("CHORUS_CANON_STATUS_DISCOVERY") == "1",
    "Skipping canon-check configuration tests inside canon-status discovery run",
)
@unittest.skipUnless(
    os.environ.get("CI") == "1",
    "Canon-check configuration tests skipped outside CI (set CI=1 to run)",
)
class TestCanonCheckConfigurationX4117(unittest.TestCase):
    """Verify Canon Confidence CI target is configured correctly."""

    _cached_proc: subprocess.CompletedProcess[str] | None = None

    @classmethod
    def _run_canon_check(cls) -> subprocess.CompletedProcess[str]:
        if cls._cached_proc is None:
            cls._cached_proc = subprocess.run(
                [sys.executable, str(CANON_CHECK_SCRIPT)],
                cwd=str(REPO_ROOT),
                capture_output=True,
                text=True,
                timeout=1800,
            )
        return cls._cached_proc

    def test_run_canon_check_script_exists_and_is_executable(self) -> None:
        """scripts/run_canon_check.py is present and executable."""
        self.assertTrue(CANON_CHECK_SCRIPT.exists(), f"Script not found: {CANON_CHECK_SCRIPT}")
        self.assertTrue(CANON_CHECK_SCRIPT.is_file(), f"Not a file: {CANON_CHECK_SCRIPT}")
        # Check if it's executable (on POSIX) or just readable
        self.assertTrue(CANON_CHECK_SCRIPT.stat().st_mode & 0o111 or sys.platform == "win32",
                       f"Script not executable: {CANON_CHECK_SCRIPT}")

    def test_canon_check_script_is_python3(self) -> None:
        """Script has proper Python3 shebang."""
        with open(CANON_CHECK_SCRIPT, "r") as f:
            first_line = f.readline().strip()
        self.assertTrue(first_line.startswith("#!") and "python" in first_line,
                       f"Invalid shebang: {first_line}")

    def test_canon_documentation_exists(self) -> None:
        """Canon documentation exists at docs/testing/canon.md."""
        self.assertTrue(CANON_DOC.exists(), f"Documentation not found: {CANON_DOC}")
        with open(CANON_DOC, "r") as f:
            content = f.read()
        self.assertIn("Canon Confidence", content, "Documentation should mention Canon Confidence")
        self.assertIn("PASS", content, "Documentation should explain PASS state")
        self.assertIn("FAIL", content, "Documentation should explain FAIL state")

    def test_canon_test_set_includes_fixtures(self) -> None:
        """Canon test set includes at least one canonical fixtures test."""
        fixtures_dir = REPO_ROOT / "tests" / "fixtures"
        test_files = list(fixtures_dir.glob("test_canonical_*.py"))
        self.assertGreater(len(test_files), 0, "No canonical fixture tests found")

    def test_canon_test_set_includes_full_pipeline(self) -> None:
        """Canon test set includes at least one full-pipeline test."""
        full_pipeline_dir = REPO_ROOT / "tests" / "full_pipeline"
        test_files = list(full_pipeline_dir.glob("test_*.py"))
        self.assertGreater(len(test_files), 0, "No full-pipeline tests found")

    def test_canon_test_set_includes_critical_units(self) -> None:
        """Canon test set includes at least one critical unit test."""
        unit_dir = REPO_ROOT / "tests" / "unit"
        critical_files = list(unit_dir.glob("test_orchestrator_*.py"))
        self.assertGreater(len(critical_files), 0, "No critical unit tests found")

    def test_generate_canon_status_script_exists(self) -> None:
        """generate_canon_status.py script exists (used by canon-check)."""
        script = SCRIPTS_DIR / "generate_canon_status.py"
        self.assertTrue(script.exists(), f"Script not found: {script}")

    def test_makefile_has_canon_check_target(self) -> None:
        """Makefile has 'make canon-check' target."""
        makefile = REPO_ROOT / "Makefile"
        self.assertTrue(makefile.exists(), f"Makefile not found: {makefile}")
        with open(makefile, "r") as f:
            content = f.read()
        self.assertIn("canon-check", content, "Makefile should have canon-check target")

    def test_canon_check_outputs_confidence_message(self) -> None:
        """Running canon-check produces a Canon Confidence message."""
        proc = self._run_canon_check()
        output = proc.stdout + proc.stderr
        # Should contain Canon Confidence message
        self.assertIn("Canon Confidence:", output,
                     "Output should contain Canon Confidence message")
        # Should match pattern "Canon Confidence: (PASS|FAIL)"
        pattern = r"Canon Confidence:\s+(PASS|FAIL)"
        self.assertRegex(output, pattern, f"Output should match pattern: {pattern}")

    def test_canon_check_exit_code_reflects_status(self) -> None:
        """canon-check exits 0 on PASS, non-zero on FAIL."""
        proc = self._run_canon_check()
        output = proc.stdout + proc.stderr

        match = re.search(r"Canon Confidence:\s+(PASS|FAIL)", output)
        self.assertIsNotNone(match, "canon-check output should report Canon Confidence status")

        if match.group(1) == "PASS":
            self.assertEqual(proc.returncode, 0, "canon-check should exit 0 on PASS")
        else:
            self.assertNotEqual(proc.returncode, 0, "canon-check should exit non-zero on FAIL")

    def test_canon_confidence_message_format(self) -> None:
        """Canon Confidence message follows expected format."""
        proc = self._run_canon_check()
        output = proc.stdout + proc.stderr
        
        # Expected format: "Canon Confidence: (PASS|FAIL) - NNN tests, N failure(s)"
        pattern = r"Canon Confidence:\s+(PASS|FAIL)\s*-\s*\d+\s+tests"
        self.assertRegex(output, pattern,
                        f"Message should match format: {pattern}")

    def test_canon_documentation_explains_ci_integration(self) -> None:
        """Documentation explains how to integrate with CI."""
        with open(CANON_DOC, "r") as f:
            content = f.read()
        self.assertIn("CI", content.upper(), "Documentation should mention CI integration")
        self.assertIn("GitHub Actions", content, "Documentation should show example CI setup")

    def test_critical_units_listed_in_generate_canon_status(self) -> None:
        """Critical units are explicitly listed in generate_canon_status.py."""
        script = SCRIPTS_DIR / "generate_canon_status.py"
        with open(script, "r") as f:
            content = f.read()
        # Should list the critical unit test modules
        self.assertIn("test_orchestrator", content, "Should reference orchestrator tests")
        self.assertIn("test_canonical", content, "Should reference canonical tests")


@unittest.skipIf(
    os.environ.get("CHORUS_CANON_STATUS_DISCOVERY") == "1",
    "Skipping canon-check failure-mode tests inside canon-status discovery run",
)
class TestCanonCheckInFailureMode(unittest.TestCase):
    """Test canon-check behavior when tests fail."""

    _cached_proc: subprocess.CompletedProcess[str] | None = None

    @classmethod
    def _run_canon_check(cls) -> subprocess.CompletedProcess[str]:
        if cls._cached_proc is None:
            cls._cached_proc = subprocess.run(
                [sys.executable, str(CANON_CHECK_SCRIPT)],
                cwd=str(REPO_ROOT),
                capture_output=True,
                text=True,
                timeout=1800,
            )
        return cls._cached_proc


if __name__ == "__main__":
    unittest.main()
