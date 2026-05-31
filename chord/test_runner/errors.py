"""Error surface for the Chord test-runner scaffold."""

from __future__ import annotations


class TestRunnerError(Exception):
    """Base error for test-runner failures."""


class StageExecutionError(TestRunnerError):
    """Raised when a specific scaffold stage fails."""

    def __init__(self, stage: str, message: str) -> None:
        super().__init__(f"[{stage}] {message}")
        self.stage = stage


class GoldenComparisonError(TestRunnerError):
    """Raised when a golden-file assertion fails."""


class ReplayValidationError(TestRunnerError):
    """Raised when replay validation fails."""
