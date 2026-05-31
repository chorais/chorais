"""Source and stdlib loading helpers for the Chord test-runner scaffold."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from chord.stdlib import discover_standard_library


@dataclass(frozen=True, slots=True)
class LoadedChordSource:
    """Loaded source payload and basic loading metadata."""

    path: Path
    source: str
    filename: str
    stdlib_records: tuple[object, ...]


def load_chord_file(path: str, *, encoding: str = "utf-8") -> LoadedChordSource:
    """Load Chord source text and snapshot stdlib discovery state.

    TODO: Attach richer source-map metadata and workspace root resolution.
    """
    source_path = Path(path).resolve()
    source = source_path.read_text(encoding=encoding)

    # TODO: Resolve stdlib root from explicit project config when available.
    stdlib_root = Path.cwd() / "standard_library"
    stdlib_records = tuple(discover_standard_library(stdlib_root))

    return LoadedChordSource(
        path=source_path,
        source=source,
        filename=str(source_path),
        stdlib_records=stdlib_records,
    )


def load_chord_source(path: str, *, encoding: str = "utf-8") -> LoadedChordSource:
    """Backward-compatible alias for file loading.

    TODO: Remove alias once all callers migrate to ``load_chord_file``.
    """
    return load_chord_file(path, encoding=encoding)
