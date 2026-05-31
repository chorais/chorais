"""IR diagnostics wrappers for the unified test-runner pipeline."""

from __future__ import annotations

from chorais.runtime.runtime_classes import to_canonical_dict

from chord.test_runner import ir_adapter
from chord.test_runner import loader


def collect_ir_dump(path: str, *, encoding: str = "utf-8") -> dict[str, object]:
    """Collect a deterministic IR diagnostics payload.

    TODO: Add optional AST inclusion flag when diagnostics detail levels are introduced.
    """
    loaded = loader.load_chord_file(path, encoding=encoding)
    ir_artifacts = ir_adapter.build_ir(loaded.source, filename=loaded.filename)

    return {
        "command": "inspect",
        "target": "ir",
        "file": loaded.filename,
        "artifact": to_canonical_dict(ir_artifacts.file_ir),
    }
