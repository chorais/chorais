from __future__ import annotations

import re


_WORD_PATTERN = re.compile(r"[A-Za-z_][A-Za-z0-9_\-@.]*")


def split_lines(text: str) -> list[str]:
    return text.splitlines()


def clamp_position(text: str, line: int, character: int) -> tuple[int, int]:
    lines = split_lines(text)
    if not lines:
        return 0, 0
    safe_line = max(0, min(line, len(lines) - 1))
    safe_char = max(0, min(character, len(lines[safe_line])))
    return safe_line, safe_char


def word_at_position(text: str, line: int, character: int) -> str | None:
    lines = split_lines(text)
    if not lines:
        return None
    line, character = clamp_position(text, line, character)
    row = lines[line]
    if not row:
        return None

    for match in _WORD_PATTERN.finditer(row):
        if match.start() <= character <= match.end():
            return match.group(0)
    return None


def prefix_at_position(text: str, line: int, character: int) -> str:
    lines = split_lines(text)
    if not lines:
        return ""
    line, character = clamp_position(text, line, character)
    row = lines[line][:character]
    match = re.search(r"[A-Za-z_][A-Za-z0-9_\-@.]*$", row)
    return match.group(0) if match else ""


def make_range(line: int, start_char: int, end_char: int) -> dict[str, dict[str, int]]:
    return {
        "start": {"line": max(0, line), "character": max(0, start_char)},
        "end": {"line": max(0, line), "character": max(0, end_char)},
    }
