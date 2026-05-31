from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from chord.emitter import emit_file_canonical
from chord.ir.builder import IRBuilder
from chord.parser.ast import parse_chord_text


_GLOBAL_NO_COLOR = False


_ANSI = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "blue": "\033[34m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "red": "\033[31m",
    "cyan": "\033[36m",
}


def set_global_no_color(no_color: bool) -> None:
    """Set process-global color policy for CLI output formatting."""

    global _GLOBAL_NO_COLOR
    _GLOBAL_NO_COLOR = bool(no_color)


def is_global_no_color() -> bool:
    """Return current process-global color policy."""

    return _GLOBAL_NO_COLOR


def style_text(text: str, *styles: str, no_color: bool | None = None) -> str:
    """Apply ANSI styles unless no-color mode is enabled."""

    if no_color is None:
        no_color = _GLOBAL_NO_COLOR
    if no_color or not styles:
        return text

    prefix = "".join(_ANSI[name] for name in styles if name in _ANSI)
    return f"{prefix}{text}{_ANSI['reset']}"


class CliOutputFormatter:
    """Reusable output formatter for CLI/reporter console messages."""

    def __init__(self, *, no_color: bool | None = None, stream: TextIO | None = None) -> None:
        self.no_color = _GLOBAL_NO_COLOR if no_color is None else bool(no_color)
        self.stream = stream or sys.stdout

    def line(self, prefix: str, message: str, *styles: str) -> None:
        print(style_text(f"[{prefix}] {message}", *styles, no_color=self.no_color), file=self.stream)

    def stage(self, message: str) -> None:
        self.line("stage", message, "bold", "cyan")

    def info(self, message: str) -> None:
        self.line("info", message, "blue")

    def success(self, message: str) -> None:
        self.line("ok", message, "green")

    def warn(self, message: str) -> None:
        self.line("warn", message, "yellow")

    def error(self, message: str) -> None:
        self.line("error", message, "red", "bold")

    def json(self, payload: dict[str, Any]) -> None:
        print(json.dumps(payload, sort_keys=True, indent=2), file=self.stream)


def format_chord_source(source: str, *, filename: str | None = None) -> str:
    """Deterministically format Chord source without semantic changes."""

    ast = parse_chord_text(source, filename=filename)
    file_ir = IRBuilder().build_file_ir(ast)
    return emit_file_canonical(file_ir)
