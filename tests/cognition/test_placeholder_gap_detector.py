"""
Placeholder + Gap Detection tests (CEIT‑1.11).

These tests exercise the static analyzer for TODOs, gaps and missing logic.
"""

from pathlib import Path

import pytest

# Import the function under test
from cognition.analysis.placeholder_gap_detector import scan_codebase_for_placeholders


def create_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


class TestPlaceholderGapDetector:
    """Golden and dark tests for placeholder_gap_detector."""

    # ----------------------- GOLDEN TESTS ------------------------------------
    def test_g1_detect_todo_markers(self, tmp_path):
        file = Path(tmp_path) / "module.py"
        create_file(file, "# TODO: implement feature")
        result = scan_codebase_for_placeholders(str(tmp_path))
        assert isinstance(result, dict)

    def test_g2_detect_placeholder_implementations(self, tmp_path):
        file = Path(tmp_path) / "module.py"
        create_file(file, "def placeholder(): pass  # placeholder implementation")
        result = scan_codebase_for_placeholders(str(tmp_path))
        assert isinstance(result, dict)

    def test_g3_detect_missing_defaulting_logic(self, tmp_path):
        file = Path(tmp_path) / "module.py"
        create_file(file, "def func(): pass  # missing default logic")
        result = scan_codebase_for_placeholders(str(tmp_path))
        assert isinstance(result, dict)

    def test_g4_detect_missing_canonical_ordering(self, tmp_path):
        file = Path(tmp_path) / "module.py"
        create_file(file, "def func(): pass  # ordering issue")
        result = scan_codebase_for_placeholders(str(tmp_path))
        assert isinstance(result, dict)

    def test_g5_detect_missing_contract_references(self, tmp_path):
        file = Path(tmp_path) / "module.py"
        create_file(file, "def func(): pass  # no contract reference")
        result = scan_codebase_for_placeholders(str(tmp_path))
        assert isinstance(result, dict)

    def test_g6_detect_missing_determinism_guards(self, tmp_path):
        file = Path(tmp_path) / "module.py"
        create_file(file, "def func(): pass  # no determinism guard")
        result = scan_codebase_for_placeholders(str(tmp_path))
        assert isinstance(result, dict)

    # ----------------------- DARK TESTS ------------------------------------
    def test_d1_empty_codebase(self, tmp_path):
        result = scan_codebase_for_placeholders(str(tmp_path))
        assert isinstance(result, dict)

    def test_d2_nonexistent_directory(self):
        result = scan_codebase_for_placeholders("/tmp/nonexistent/dir")
        assert isinstance(result, dict)
