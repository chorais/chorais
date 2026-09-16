from __future__ import annotations

import os
from typing import Iterable, Mapping, Sequence


_COLOR = {
    "reset": "\033[0m",
    "cyan": "\033[36m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "bold": "\033[1m",
}


def color_enabled(force: bool | None = None) -> bool:
    if force is not None:
        return force
    if os.getenv("NO_COLOR"):
        return False
    return True


def colorize(text: str, color: str, enabled: bool) -> str:
    if not enabled:
        return text
    prefix = _COLOR.get(color, "")
    if not prefix:
        return text
    return f"{prefix}{text}{_COLOR['reset']}"


def heading(text: str, enabled: bool = True) -> str:
    return colorize(text, "cyan", enabled)


def render_table(headers: Sequence[str], rows: Iterable[Sequence[object]]) -> str:
    header = [str(value) for value in headers]
    body = [[str(value) for value in row] for row in rows]
    matrix = [header, *body]
    widths = [max(len(row[idx]) for row in matrix) for idx in range(len(header))]

    def _line(values: Sequence[str]) -> str:
        return " | ".join(values[idx].ljust(widths[idx]) for idx in range(len(values)))

    separator = "-+-".join("-" * width for width in widths)
    lines = [_line(header), separator]
    lines.extend(_line(row) for row in body)
    return "\n".join(lines)


def render_tree(value: object, indent: str = "") -> str:
    if isinstance(value, Mapping):
        lines: list[str] = []
        for key in sorted(value.keys(), key=str):
            child = value[key]
            if isinstance(child, (Mapping, list, tuple)):
                lines.append(f"{indent}{key}:")
                lines.append(render_tree(child, indent=indent + "  "))
            else:
                lines.append(f"{indent}{key}: {child}")
        return "\n".join(lines)

    if isinstance(value, (list, tuple)):
        lines = []
        for item in value:
            if isinstance(item, (Mapping, list, tuple)):
                lines.append(f"{indent}-")
                lines.append(render_tree(item, indent=indent + "  "))
            else:
                lines.append(f"{indent}- {item}")
        return "\n".join(lines)

    return f"{indent}{value}"


def format_timestamp(milliseconds: int) -> str:
    total_ms = max(0, int(milliseconds))
    minutes = total_ms // 60000
    seconds = (total_ms % 60000) // 1000
    millis = total_ms % 1000
    return f"{minutes:02d}:{seconds:02d}.{millis:03d}"
