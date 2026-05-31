"""Effective IR diagnostics wrappers for the unified test-runner pipeline."""

from __future__ import annotations

from chorais.runtime.runtime_classes import to_canonical_dict

from chord.test_runner import effective_ir_adapter
from chord.test_runner import ir_adapter
from chord.test_runner import loader


def collect_effective_ir_dump(path: str, *, encoding: str = "utf-8") -> dict[str, object]:
    """Collect a deterministic EffectiveIR diagnostics payload.

    TODO: Add selected-scena filtering once diagnostics targeting supports explicit scena keys.
    """
    loaded = loader.load_chord_file(path, encoding=encoding)
    ir_artifacts = ir_adapter.build_ir(loaded.source, filename=loaded.filename)
    effective_artifacts = effective_ir_adapter.build_effective_ir(ir_artifacts.file_ir)

    return {
        "command": "inspect",
        "target": "effective-ir",
        "file": loaded.filename,
        "scena_key": effective_artifacts.scena_key,
        "artifact": to_canonical_dict(effective_artifacts.effective_ir),
    }
