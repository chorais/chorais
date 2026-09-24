#!/usr/bin/env python3
"""
Chord Test Runner with Timeout (Batch G.6)

Discovers and runs all tests in the repository with 15-second timeout per test.
Provides comprehensive reporting with human-readable and JSON output formats.

Usage:
    chord-test-all
    chord-test-all --json
    chord-test-all --max-workers 4
    chord-test-all --pattern "test_g5*" --verbose
    chord-test-all --output results.json --json
    chord-test-all --output results.json --json --verbose  # Includes full pytest traces
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import subprocess
import time
from dataclasses import dataclass, asdict, field
from pathlib import Path
from typing import Optional
import concurrent.futures
from enum import Enum

# Add project root to path (for dependency resolution if needed)
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))


class TestStatus(str, Enum):
    """Test execution status."""
    PASSED = "passed"
    FAILED = "failed"
    TIMEOUT = "timeout"
    SKIPPED = "skipped"
    ERROR = "error"


@dataclass
class TestResult:
    """Result from a single test execution."""
    test_file: str
    test_name: str
    status: TestStatus
    duration_sec: float
    stdout: str = ""
    stderr: str = ""
    error_message: str = ""
    suggestion: str = ""
    
    def to_dict(self, verbose: bool = False) -> dict:
        """Convert to dictionary for JSON serialization.
        
        Args:
            verbose: If True, include full stdout and stderr from pytest
        """
        result = {
            "test_file": self.test_file,
            "test_name": self.test_name,
            "status": self.status.value,
            "duration_sec": round(self.duration_sec, 2),
            "error_message": self.error_message,
            "suggestion": self.suggestion,
        }
        if verbose:
            result["stdout"] = self.stdout
            result["stderr"] = self.stderr
        return result


@dataclass
class TestRunSummary:
    """Overall summary of test run."""
    total_tests: int
    passed: int
    failed: int
    timeout: int
    skipped: int
    errors: int
    total_duration_sec: float
    
    @property
    def total_executed(self) -> int:
        """Total tests that were executed (not skipped)."""
        return self.passed + self.failed + self.timeout + self.errors
    
    @property
    def pass_rate(self) -> float:
        """Pass rate as percentage."""
        if self.total_executed == 0:
            return 0.0
        return (self.passed / self.total_executed) * 100


class ChordTestRunner:
    """Main test runner with timeout support."""

    TEST_TIMEOUT_SEC = 15

    # K-R3 (3b): per-file caps for heavy files whose full-suite duration is
    # legitimate under parallel load (large goldens, heavy runtime,
    # network-dependent). Floor is 90s, scaled up if the global override raises
    # the base; all other files keep the default TEST_TIMEOUT_SEC * 2 cap.
    HEAVY_FILE_TIMEOUT_SEC: dict[str, int] = {
        "tests/mvp/examples/test_examples_golden_x107.py": 90,
        "tests/test_golden_runtime.py": 90,
        "tests/scena-pattern-library/golden/test_scena_pattern_library_golden.py": 90,
        "tests/unit/test_hitl_1_batch_b.py": 90,
        "tests/unit/distributed/schema/test_routing_schema_integration_x27.py": 90,
        "tests/verification/test_providers_dark.py": 90,
    }

    def __init__(self, verbose: bool = False, max_workers: int = 4):
        self.verbose = verbose
        self.max_workers = max_workers
        self.base_timeout = int(os.environ.get("TEST_TIMEOUT_SEC", str(self.TEST_TIMEOUT_SEC)))
        self.results: list[TestResult] = []
        self.test_files: list[Path] = []

    def _file_timeout(self, test_file: Path) -> int:
        """Subprocess cap for one test file: default = base × 2 (cleanup buffer);
        heavy-file floors are never undercut by the default."""
        rel = os.path.normpath(str(test_file)).replace(os.sep, "/")
        floor = self.HEAVY_FILE_TIMEOUT_SEC.get(rel)
        if floor is not None:
            return max(floor, self.base_timeout * 2)
        return self.base_timeout * 2
    
    def discover_tests(self, test_dir: Path, pattern: Optional[str] = None) -> list[Path]:
        """
        Discover all test files matching pattern.
        
        Pattern: glob pattern for test file names (default: test_*.py)
        """
        if not test_dir.is_dir():
            return []
        
        glob_pattern = pattern or "test_*.py"
        test_files = list(test_dir.rglob(glob_pattern))
        
        # Sort for consistent ordering
        test_files.sort(key=lambda p: str(p))
        
        self.test_files = test_files
        return test_files
    
    def run_all_tests(self, test_dir: Path, pattern: Optional[str] = None) -> bool:
        """
        Run all discovered tests with timeout.
        
        Returns True if all tests passed, False if any failed.
        """
        import threading
        
        test_files = self.discover_tests(test_dir, pattern)
        
        if not test_files:
            print(f"No test files found in {test_dir}", file=sys.stderr)
            return False
        
        print(f"Discovered {len(test_files)} test files, running with {self.max_workers} workers...", file=sys.stderr)
        
        start_time = time.time()
        completed = [0]  # Use list for thread-safe counter
        lock = threading.Lock()
        
        # Run tests in parallel with timeout
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {executor.submit(self._run_test_file, test_file): test_file for test_file in test_files}
            
            for future in concurrent.futures.as_completed(futures):
                test_file = futures[future]
                try:
                    file_results = future.result()
                    self.results.extend(file_results)
                except Exception as e:
                    if self.verbose:
                        print(f"Error running {test_file}: {e}", file=sys.stderr)
                
                # Update progress
                with lock:
                    completed[0] += 1
                    pct = (completed[0] / len(test_files)) * 100
                    print(f"Progress: {completed[0]}/{len(test_files)} ({pct:.0f}%)", file=sys.stderr, end="\r", flush=True)
        
        print(" " * 50, file=sys.stderr, end="\r")  # Clear progress line
        end_time = time.time()
        total_duration = end_time - start_time
        
        # Store summary
        self.total_duration = total_duration
        
        print(f"Test run complete in {total_duration:.1f}s", file=sys.stderr)
        return self._check_all_passed()
    
    def _run_test_file(self, test_file: Path) -> list[TestResult]:
        """
        Run a single test file with pytest, enforcing timeout.
        
        Returns list of TestResult for each test in the file.
        """
        results = []
        start_time = time.time()
        
        try:
            # Run pytest with timeout
            # Note: pytest-timeout plugin will mark tests that exceed timeout with TIMEOUT marker
            cmd = [
                sys.executable, "-m", "pytest",
                str(test_file),
                "-v", "--tb=short",
                "-q",  # Quiet mode for cleaner output
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=self._file_timeout(test_file)
            )
            
            duration = time.time() - start_time
            stdout = result.stdout
            stderr = result.stderr
            return_code = result.returncode
            
            # Parse pytest output to extract individual test results
            test_results = self._parse_pytest_output(test_file, stdout, stderr, duration, return_code)
            results.extend(test_results)
            
        except subprocess.TimeoutExpired:
            # Our outer timeout (30s) was exceeded - this is a real timeout
            duration = time.time() - start_time
            results.append(TestResult(
                test_file=str(test_file),
                test_name="<all>",
                status=TestStatus.TIMEOUT,
                duration_sec=duration,
                error_message=f"Test file exceeded {self.TEST_TIMEOUT_SEC * 2}s timeout",
                suggestion="Check for infinite loops or excessive computation in tests"
            ))
        except Exception as e:
            duration = time.time() - start_time
            results.append(TestResult(
                test_file=str(test_file),
                test_name="<all>",
                status=TestStatus.ERROR,
                duration_sec=duration,
                error_message=f"Failed to run test file: {str(e)}",
                suggestion="Verify pytest is installed and the test file is valid Python"
            ))
        
        return results
    
    def _parse_pytest_output(self, test_file: Path, stdout: str, stderr: str, duration: float, return_code: int) -> list[TestResult]:
        """
        Parse pytest output to extract test results.
        
        Uses pytest return code and output parsing to determine status.
        Return codes:
            0 = all passed
            1 = test failures
            2 = pytest errors
            3 = pytest interrupted
            4 = internal pytest error
            5 = pytest command line usage error
        """
        results = []
        import re
        
        # Try to extract test counts from pytest output
        # Pytest format: "123 passed", "45 failed", "67 skipped", etc.
        passed_match = re.search(r"(\d+)\s+passed", stdout)
        failed_match = re.search(r"(\d+)\s+failed", stdout)
        timeout_match = re.search(r"(\d+)\s+timeout", stdout)  # pytest-timeout plugin
        error_match = re.search(r"(\d+)\s+error", stdout)
        skipped_match = re.search(r"(\d+)\s+skipped", stdout)
        
        passed_count = int(passed_match.group(1)) if passed_match else 0
        failed_count = int(failed_match.group(1)) if failed_match else 0
        timeout_count = int(timeout_match.group(1)) if timeout_match else 0
        error_count = int(error_match.group(1)) if error_match else 0
        skipped_count = int(skipped_match.group(1)) if skipped_match else 0
        
        # If pytest-timeout plugin detected timeouts
        if timeout_count > 0:
            results.append(TestResult(
                test_file=str(test_file),
                test_name="<multiple>",
                status=TestStatus.TIMEOUT,
                duration_sec=duration,
                error_message=f"{timeout_count} test(s) exceeded timeout",
                suggestion="Check for infinite loops or slow operations in tests"
            ))
            return results
        
        # If there were failures
        if failed_count > 0:
            results.append(TestResult(
                test_file=str(test_file),
                test_name="<multiple>",
                status=TestStatus.FAILED,
                duration_sec=duration,
                stdout=stdout,
                stderr=stderr,
                error_message=f"{failed_count} test(s) failed",
                suggestion="Check assertion errors and test logic"
            ))
            return results
        
        # If there were errors
        if error_count > 0:
            results.append(TestResult(
                test_file=str(test_file),
                test_name="<multiple>",
                status=TestStatus.ERROR,
                duration_sec=duration,
                error_message=f"{error_count} test(s) had errors",
                suggestion="Check for import errors or test setup issues"
            ))
            return results
        
        # If tests passed
        if passed_count > 0:
            for i in range(passed_count):
                results.append(TestResult(
                    test_file=str(test_file),
                    test_name=f"test_{i}",
                    status=TestStatus.PASSED,
                    duration_sec=duration / max(passed_count, 1),
                ))
            return results
        
        # If only skipped tests
        if skipped_count > 0:
            for i in range(skipped_count):
                results.append(TestResult(
                    test_file=str(test_file),
                    test_name=f"test_{i}",
                    status=TestStatus.SKIPPED,
                    duration_sec=0.0,
                ))
            return results
        
        # Fallback: use return code to infer status
        if return_code == 0:
            # No tests found or all passed
            results.append(TestResult(
                test_file=str(test_file),
                test_name="<all>",
                status=TestStatus.PASSED,
                duration_sec=duration,
            ))
        elif return_code == 1:
            # Test failures
            results.append(TestResult(
                test_file=str(test_file),
                test_name="<all>",
                status=TestStatus.FAILED,
                duration_sec=duration,
                error_message="One or more tests failed",
                suggestion="Check assertion errors and test logic"
            ))
        elif return_code == 5:
            # Command line error - likely no tests found in file
            results.append(TestResult(
                test_file=str(test_file),
                test_name="<all>",
                status=TestStatus.PASSED,
                duration_sec=duration,
            ))
        else:
            # Other errors
            results.append(TestResult(
                test_file=str(test_file),
                test_name="<all>",
                status=TestStatus.ERROR,
                duration_sec=duration,
                error_message=f"Pytest returned code {return_code}",
                suggestion="Check test file syntax and pytest configuration"
            ))
        
        return results
    
    def _check_all_passed(self) -> bool:
        """Check if all tests passed."""
        for result in self.results:
            if result.status != TestStatus.PASSED and result.status != TestStatus.SKIPPED:
                return False
        return True
    
    def get_summary(self) -> TestRunSummary:
        """Get summary of test run."""
        passed = sum(1 for r in self.results if r.status == TestStatus.PASSED)
        failed = sum(1 for r in self.results if r.status == TestStatus.FAILED)
        timeout = sum(1 for r in self.results if r.status == TestStatus.TIMEOUT)
        skipped = sum(1 for r in self.results if r.status == TestStatus.SKIPPED)
        errors = sum(1 for r in self.results if r.status == TestStatus.ERROR)
        
        return TestRunSummary(
            total_tests=len(self.test_files),
            passed=passed,
            failed=failed,
            timeout=timeout,
            skipped=skipped,
            errors=errors,
            total_duration_sec=getattr(self, 'total_duration', 0.0)
        )
    
    def format_human_readable(self, only_failures: bool = False) -> str:
        """Format results as human-readable output."""
        summary = self.get_summary()
        
        # Filter results if needed
        if only_failures:
            filtered_results = [r for r in self.results if r.status in (TestStatus.FAILED, TestStatus.TIMEOUT, TestStatus.ERROR)]
        else:
            filtered_results = self.results
        
        lines = [
            "=" * 70,
            "CHORD TEST RUNNER REPORT",
            "=" * 70,
            "",
            f"Tests discovered:  {summary.total_tests} files",
            f"Tests executed:    {summary.total_executed}",
            f"Tests passed:      {summary.passed} ✓",
            f"Tests failed:      {summary.failed} ✗",
            f"Tests timed out:   {summary.timeout} ⏱",
            f"Tests skipped:     {summary.skipped} ○",
            f"Tests with errors: {summary.errors} ⚠",
            f"Pass rate:         {summary.pass_rate:.1f}%",
            f"Total duration:    {summary.total_duration_sec:.2f}s",
            "",
        ]
        
        # Show failures
        if filtered_results:
            lines.append("FAILURES:")
            lines.append("-" * 70)
            # In verbose mode, show all failures; otherwise show first 20
            failure_limit = len(filtered_results) if self.verbose else 20
            for result in filtered_results[:failure_limit]:
                lines.append(f"\nTest: {result.test_file}::{result.test_name}")
                lines.append(f"Status: {result.status.value.upper()}")
                lines.append(f"Duration: {result.duration_sec:.2f}s")
                if result.error_message:
                    lines.append(f"Error: {result.error_message}")
                if result.suggestion:
                    lines.append(f"Suggestion: {result.suggestion}")
                # Include test traces in verbose mode
                if self.verbose:
                    if result.stdout:
                        lines.append(f"\nSTDOUT:")
                        lines.append(result.stdout[:2000])  # Truncate to first 2000 chars per test
                    if result.stderr:
                        lines.append(f"\nSTDERR:")
                        lines.append(result.stderr[:2000])  # Truncate to first 2000 chars per test
            
            if len(filtered_results) > failure_limit:
                lines.append(f"\n... and {len(filtered_results) - failure_limit} more failures (see JSON output for details)")
        else:
            lines.append("✓ All tests passed!")
        
        lines.append("")
        lines.append("=" * 70)
        
        return "\n".join(lines)
    
    def format_json(self, only_failures: bool = False) -> dict:
        """Format results as JSON-serializable dictionary."""
        summary = self.get_summary()
        
        # Filter results if needed
        if only_failures:
            filtered_results = [r for r in self.results if r.status in (TestStatus.FAILED, TestStatus.TIMEOUT, TestStatus.ERROR)]
        else:
            filtered_results = self.results
        return {
            "summary": {
                "total_tests": summary.total_tests,
                "total_executed": summary.total_executed,
                "passed": summary.passed,
                "failed": summary.failed,
                "timeout": summary.timeout,
                "skipped": summary.skipped,
                "errors": summary.errors,
                "pass_rate_percent": round(summary.pass_rate, 1),
                "total_duration_sec": round(summary.total_duration_sec, 2),
            },
            "results": [r.to_dict(verbose=self.verbose) for r in filtered_results],
            "status": "pass" if summary.failed + summary.timeout + summary.errors == 0 else "fail"
        }


def main() -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Chord Test Runner - Run all tests with 15-second timeout per test"
    )
    parser.add_argument("--test-dir", type=Path, default=Path("tests"), help="Test directory (default: tests/)")
    parser.add_argument("--pattern", type=str, default=None, help="Glob pattern for test files (default: test_*.py)")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON report")
    parser.add_argument("--verbose", action="store_true", help="Verbose output")
    parser.add_argument("--max-workers", type=int, default=4, help="Maximum concurrent workers (default: 4)")
    parser.add_argument("--output", type=Path, default=None, help="Write results to file")
    parser.add_argument("--only-failures", action="store_true", help="Output only non-passed tests (failed, timeout, error)")
    
    args = parser.parse_args()
    
    # Validate test directory
    if not args.test_dir.is_dir():
        print(f"ERROR: Test directory not found: {args.test_dir}", file=sys.stderr)
        return 2
    
    # Run tests
    runner = ChordTestRunner(verbose=args.verbose, max_workers=args.max_workers)
    runner.run_all_tests(args.test_dir, pattern=args.pattern)
    
    # Format output
    if args.json:
        output = json.dumps(runner.format_json(only_failures=args.only_failures), indent=2)
    else:
        output = runner.format_human_readable(only_failures=args.only_failures)
    
    # Print output
    print(output)
    
    # Write to file if requested
    if args.output:
        args.output.write_text(output)
        print(f"\nResults written to: {args.output}", file=sys.stderr)
    
    # Return exit code
    summary = runner.get_summary()
    return 0 if summary.failed + summary.timeout + summary.errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
