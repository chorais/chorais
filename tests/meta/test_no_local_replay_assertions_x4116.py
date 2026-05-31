"""Guard test to enforce canonical replay assertion usage across full-pipeline suite."""

from __future__ import annotations

import re
import unittest
from pathlib import Path


FORBIDDEN_REPLAY_PATTERNS = [
    r"def\s+_serialize",
    r"def\s+_compare.*snapshot",
    r"snapshot\d+\s*=\s*\{",
    r"json\.dumps\(snapshot",
    r"assert\s+snapshot\s*==",
    r"assert\s+.*snapshot\s*==",
]

ALLOWED_FILES = {
    # Canonical assertion module is allowed to have internal helpers
    "assertions.py",
    # Guard test itself
    "test_no_local_replay_assertions_x4116.py",
    # Guard test for x4111 (legacy, already checked)
    "test_no_local_replay_assertions_x4111_guard.py",
}


def find_forbidden_replay_patterns() -> list[str]:
    """Scan tests/full_pipeline/ for forbidden local replay logic patterns.
    
    Returns list of violations (file:line format).
    """
    violations = []
    full_pipeline_dir = Path(__file__).parent.parent / "full_pipeline"
    
    if not full_pipeline_dir.exists():
        return violations
    
    for test_file in sorted(full_pipeline_dir.glob("*.py")):
        if test_file.name in ALLOWED_FILES:
            continue
        if test_file.name.startswith("__"):
            continue
        
        try:
            content = test_file.read_text(encoding="utf-8")
        except Exception as e:
            violations.append(f"{test_file.name}: read error: {e}")
            continue
        
        for line_num, line in enumerate(content.splitlines(), start=1):
            # Skip comments and docstrings
            stripped = line.strip()
            if stripped.startswith("#") or stripped.startswith('"""') or stripped.startswith("'''"):
                continue
            
            for pattern in FORBIDDEN_REPLAY_PATTERNS:
                if re.search(pattern, line, re.IGNORECASE):
                    violations.append(
                        f"{test_file.name}:{line_num}: {pattern!r} (line: {stripped[:60]})"
                    )
                    break
    
    return violations


class TestNoLocalReplayAssertionsX4116(unittest.TestCase):
    """Enforce canonical replay assertion usage in X.4.11.6."""
    
    def test_no_local_replay_assertions_present(self) -> None:
        """Guard against re-introduction of local replay serializers or comparisons."""
        violations = find_forbidden_replay_patterns()
        
        if violations:
            msg = "Forbidden local replay patterns detected in full-pipeline suite:\n"
            msg += "\n".join(f"  {v}" for v in violations)
            msg += "\n\nUse canonical assertion helpers from tests/full_pipeline/assertions.py:"
            msg += "\n  - assert_replay_snapshot_equal(actual, expected_key)"
            msg += "\n  - assert_replay_snapshot_schema_valid(snapshot)"
            msg += "\n  - assert_replay_snapshot_matches_expected_output(snapshot, expected_key)"
            msg += "\n  - normalize_replay_snapshot(snapshot)"
            msg += "\n  - normalize_error_shape(error)"
            msg += "\n  - iter_stages(snapshot)"
            self.fail(msg)


if __name__ == "__main__":
    unittest.main()
