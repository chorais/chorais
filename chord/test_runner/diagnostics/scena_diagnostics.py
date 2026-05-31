"""Scena diagnostics wrappers for the unified test-runner pipeline."""

from __future__ import annotations

from chorais.runtime.runtime_classes import to_canonical_dict

from chord.test_runner import loader
from chord.test_runner import scena_adapter


def collect_scena_dump(path: str, *, encoding: str = "utf-8") -> dict[str, object]:
    """Collect a deterministic scena diagnostics payload.

    TODO: Add optional schema-version envelope for diagnostics payloads.
    """
    loaded = loader.load_chord_file(path, encoding=encoding)
    canonical_scena = scena_adapter.build_scena(loaded.source, filename=loaded.filename)

    return {
        "command": "inspect",
        "target": "scena",
        "file": loaded.filename,
        "artifact": to_canonical_dict(canonical_scena),
    }
