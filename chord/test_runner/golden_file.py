"""Golden-file comparison stubs for the Chord test-runner scaffold."""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any


@dataclass(frozen=True, slots=True)
class GoldenComparison:
    """Golden-file comparison outcome."""

    matched: bool
    path: Path
    exists: bool
    message: str


def golden_path_for_source(source_path: Path) -> Path:
    """Return deterministic golden-file path for a source file.

    TODO: Support configurable golden location via runner config.
    """
    return source_path.with_suffix(source_path.suffix + ".golden.json")


def compare_golden(
    *,
    source_path: Path,
    actual_payload: dict[str, Any],
    update: bool = False,
) -> GoldenComparison:
    """Compare runtime payload against a golden file.

    TODO: Add semantic diff reporting for mismatch diagnostics.
    """
    path = golden_path_for_source(source_path)
    encoded = json.dumps(actual_payload, sort_keys=True, indent=2) + "\n"

    if update:
        path.write_text(encoded, encoding="utf-8")
        return GoldenComparison(
            matched=True,
            path=path,
            exists=True,
            message="golden file updated",
        )

    if not path.exists():
        return GoldenComparison(
            matched=True,
            path=path,
            exists=False,
            message="golden file not found; comparison skipped",
        )

    expected = path.read_text(encoding="utf-8")
    if expected == encoded:
        return GoldenComparison(
            matched=True,
            path=path,
            exists=True,
            message="golden file matched",
        )

    return GoldenComparison(
        matched=False,
        path=path,
        exists=True,
        message="golden file mismatch",
    )
