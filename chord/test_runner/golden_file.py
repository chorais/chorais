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
    generate: bool = False,
    suppress_warning: bool = False,
) -> GoldenComparison:
    """Compare runtime payload against a golden file.
    
    Args:
        source_path: Path to the source file.
        actual_payload: The actual runtime payload to compare/store.
        update: If True, update the golden file with the actual payload.
        generate: If True, auto-create golden files when missing.
        suppress_warning: If True, suppress warnings when golden files are missing.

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

    if generate:
        # Auto-create golden files when missing
        if not path.exists():
            path.write_text(encoded, encoding="utf-8")
            return GoldenComparison(
                matched=True,
                path=path,
                exists=True,
                message="golden file generated (missing file auto-created)",
            )
        # If file exists, proceed to normal comparison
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

    if not path.exists():
        message = (
            "golden file not found; comparison skipped"
            if suppress_warning
            else "golden file not found; comparison skipped (use --generate-golden to auto-create)"
        )
        return GoldenComparison(
            matched=True,
            path=path,
            exists=False,
            message=message,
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
