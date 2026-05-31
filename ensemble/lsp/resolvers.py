from __future__ import annotations

import re
from typing import Any

from .positions import make_range, word_at_position

_DECLARATION_PATTERN = re.compile(
    r"^\s*(profile|posture|assembly|chorus\s*>|scena\s*>)\s+([A-Za-z_][A-Za-z0-9_]*)@([0-9A-Za-z_.-]+)"
)
_STAGE_PATTERN = re.compile(r"^\s*stage\s+([A-Za-z_][A-Za-z0-9_]*)")


def find_definitions(source: str, *, line: int, character: int, uri: str) -> list[dict[str, Any]]:
    """Find deterministic go-to-definition locations for declarations/stages."""

    word = word_at_position(source, line, character)
    if not word:
        return []

    lines = source.splitlines()
    matches: list[dict[str, Any]] = []

    for idx, row in enumerate(lines):
        decl = _DECLARATION_PATTERN.search(row)
        if decl and decl.group(2) == word:
            start = decl.start(2)
            end = start + len(word)
            matches.append(
                {
                    "uri": uri,
                    "range": make_range(idx, start, end),
                }
            )

        stage = _STAGE_PATTERN.search(row)
        if stage and stage.group(1) == word:
            start = stage.start(1)
            end = start + len(word)
            matches.append(
                {
                    "uri": uri,
                    "range": make_range(idx, start, end),
                }
            )

    matches.sort(
        key=lambda item: (
            int(item["range"]["start"]["line"]),
            int(item["range"]["start"]["character"]),
            str(item["uri"]),
        )
    )
    return matches


def code_actions_for_document(diagnostics: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Deterministic code action suggestions for lint/fmt workflows."""

    actions: list[dict[str, Any]] = [
        {
            "title": "Apply deterministic format",
            "kind": "source.format",
            "command": {"title": "Format", "command": "chord.format"},
        }
    ]

    for item in diagnostics:
        actions.append(
            {
                "title": f"Review diagnostic {item.get('code', 'unknown')}",
                "kind": "quickfix",
                "command": {
                    "title": "Run Lint",
                    "command": "chord.lint",
                },
            }
        )

    actions.sort(key=lambda action: (str(action.get("kind", "")), str(action.get("title", ""))))
    return actions
