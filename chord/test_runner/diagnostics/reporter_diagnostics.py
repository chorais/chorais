"""Diagnostics reporter for structured explain/inspect output."""

from __future__ import annotations

from typing import TextIO

from chord.cli_helpers import CliOutputFormatter


class DiagnosticsReporter:
    """Reporter for diagnostics commands with shared color/no-color support."""

    def __init__(self, *, no_color: bool = False, stream: TextIO | None = None) -> None:
        self._formatter = CliOutputFormatter(no_color=no_color, stream=stream)

    def heading(self, title: str) -> None:
        self._formatter.line("diag", title, "bold", "cyan")

    def dump(self, payload: dict[str, object]) -> None:
        self._formatter.json(payload)

    def report_explain(self, payload: dict[str, object]) -> None:
        self.heading("explain")
        self.dump(payload)

    def report_inspect(self, target: str, payload: dict[str, object]) -> None:
        self.heading(f"inspect {target}")
        self.dump(payload)

    def error(self, message: str) -> None:
        self._formatter.error(message)
