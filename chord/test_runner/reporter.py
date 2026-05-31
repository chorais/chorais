"""Console reporting utilities for the Chord test-runner scaffold."""

from __future__ import annotations

from typing import TextIO

from chord.cli_helpers import CliOutputFormatter

class Reporter:
    """Small terminal reporter with optional ANSI coloring."""

    def __init__(self, *, no_color: bool = False, stream: TextIO | None = None) -> None:
        self._formatter = CliOutputFormatter(no_color=no_color, stream=stream)

    def stage(self, name: str) -> None:
        self._formatter.stage(name)

    def info(self, message: str) -> None:
        self._formatter.info(message)

    def success(self, message: str) -> None:
        self._formatter.success(message)

    def warn(self, message: str) -> None:
        self._formatter.warn(message)

    def error(self, message: str) -> None:
        self._formatter.error(message)

    def report_run_result(self, payload: dict[str, object]) -> None:
        """Render minimal run-mode output payload.

        TODO: Add optional compact-mode rendering once CLI output contracts are finalized.
        """
        self._formatter.json(payload)
