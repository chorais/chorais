from __future__ import annotations

from chord.cli_helpers.linting import lint_chord_source

from .positions import make_range

_SEVERITY_MAP = {"error": 1, "warning": 2, "info": 3}


def diagnostics_from_source(source: str, *, filename: str | None = None) -> list[dict[str, object]]:
    """Adapt frozen lint diagnostics to LSP-style diagnostics."""

    payload = lint_chord_source(source, filename=filename)
    diagnostics = []

    for item in payload["diagnostics"]:
        line = item.get("line")
        column = item.get("column")
        if isinstance(line, int) and line > 0:
            start_line = line - 1
        else:
            start_line = 0
        start_col = column if isinstance(column, int) and column >= 0 else 0

        diagnostics.append(
            {
                "range": make_range(start_line, start_col, start_col + 1),
                "severity": _SEVERITY_MAP.get(str(item.get("severity", "error")), 1),
                "code": str(item.get("code", "chord.lint.unknown")),
                "message": str(item.get("message", "diagnostic")),
                "source": "chord-lint",
            }
        )

    diagnostics.sort(
        key=lambda item: (
            int(item["severity"]),
            int(item["range"]["start"]["line"]),
            int(item["range"]["start"]["character"]),
            str(item["code"]),
            str(item["message"]),
        )
    )
    return diagnostics
