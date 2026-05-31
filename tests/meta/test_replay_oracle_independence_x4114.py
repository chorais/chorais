"""Meta guardrails for X.4.11.4 replay oracle independence."""

from __future__ import annotations

import ast
from pathlib import Path
import unittest


FORBIDDEN_IMPORT_PATTERNS: tuple[str, ...] = (
    "from canonical_expected_outputs import",
    "import canonical_expected_outputs",
    "from canonical_replay_snapshots import",
    "import canonical_replay_snapshots",
)


def _fixture_file(name: str) -> Path:
    return Path(__file__).resolve().parents[1] / "fixtures" / name


def _import_edges(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    edges: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                edges.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            edges.add(node.module)
    return edges


class TestReplayOracleIndependenceX4114(unittest.TestCase):
    def test_forbidden_import_patterns_absent(self) -> None:
        replay = _fixture_file("canonical_replay_snapshots.py")
        independent = _fixture_file("canonical_replay_independent.py")
        expected = _fixture_file("canonical_expected_outputs.py")

        replay_text = replay.read_text(encoding="utf-8")
        independent_text = independent.read_text(encoding="utf-8")
        expected_text = expected.read_text(encoding="utf-8")

        for pattern in FORBIDDEN_IMPORT_PATTERNS:
            with self.subTest(pattern=pattern):
                self.assertNotIn(pattern, replay_text)
                self.assertNotIn(pattern, independent_text)

        self.assertNotIn("from canonical_replay_snapshots import", expected_text)
        self.assertNotIn("import canonical_replay_snapshots", expected_text)

    def test_no_circular_oracle_dependency_edges(self) -> None:
        replay = _fixture_file("canonical_replay_snapshots.py")
        independent = _fixture_file("canonical_replay_independent.py")
        expected = _fixture_file("canonical_expected_outputs.py")

        replay_edges = _import_edges(replay)
        independent_edges = _import_edges(independent)
        expected_edges = _import_edges(expected)

        self.assertNotIn("tests.fixtures.canonical_expected_outputs", replay_edges)
        self.assertNotIn("tests.fixtures.canonical_expected_outputs", independent_edges)
        self.assertNotIn("tests.fixtures.canonical_replay_snapshots", expected_edges)
        self.assertNotIn("tests.fixtures.canonical_replay_independent", expected_edges)


if __name__ == "__main__":
    unittest.main()