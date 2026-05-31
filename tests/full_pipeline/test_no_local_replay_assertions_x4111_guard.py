"""Guardrails for X.4.11.1 replay canon enforcement."""

from __future__ import annotations

from pathlib import Path
import unittest


FORBIDDEN_REPLAY_PATTERNS: tuple[str, ...] = (
    "_serialize",
    "snapshot1 = {",
    "json.dumps(snapshot",
    "assert snapshot ==",
)


def find_forbidden_replay_patterns() -> list[str]:
    root = Path(__file__).resolve().parent
    offenders: list[str] = []
    for path in sorted(root.glob("test_*.py")):
        if path.name == "test_no_local_replay_assertions_x4111_guard.py":
            continue
        text = path.read_text(encoding="utf-8")
        for pattern in FORBIDDEN_REPLAY_PATTERNS:
            if pattern in text:
                offenders.append(f"{path.name}: {pattern}")
    return offenders


class TestNoLocalReplayAssertionsX4111Guard(unittest.TestCase):
    def test_no_local_replay_assertions_present(self) -> None:
        self.assertEqual(find_forbidden_replay_patterns(), [])


if __name__ == "__main__":
    unittest.main()