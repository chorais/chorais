"""Explain diagnostics wrappers for the unified test-runner pipeline."""

from __future__ import annotations

from chorais.runtime.runtime_classes import to_canonical_dict

from chord.test_runner import effective_ir_adapter
from chord.test_runner import ir_adapter
from chord.test_runner import loader
from chord.test_runner import scena_adapter


def collect_explain_summary(path: str, *, encoding: str = "utf-8") -> dict[str, object]:
    """Collect a deterministic stage-by-stage diagnostics summary.

    TODO: Add stage-duration fields behind an explicit non-deterministic debug flag.
    """
    loaded = loader.load_chord_file(path, encoding=encoding)
    canonical_scena = scena_adapter.build_scena(loaded.source, filename=loaded.filename)
    ir_artifacts = ir_adapter.build_ir(loaded.source, filename=loaded.filename)
    effective_artifacts = effective_ir_adapter.build_effective_ir(ir_artifacts.file_ir)

    return {
        "command": "explain",
        "file": loaded.filename,
        "stages": {
            "load": {
                "status": "ok",
                "stdlib_records": len(loaded.stdlib_records),
            },
            "scena_adapter": {
                "status": "ok",
                "scena_name": str(getattr(canonical_scena, "name", "")),
                "stage_count": len(getattr(canonical_scena, "stages", ())),
            },
            "ir_adapter": {
                "status": "ok",
                "scena_count": len(ir_artifacts.file_ir.scenas),
                "chorus_count": len(ir_artifacts.file_ir.choruses),
            },
            "effective_ir_adapter": {
                "status": "ok",
                "scena_key": effective_artifacts.scena_key,
            },
        },
        "artifacts": {
            "scena": to_canonical_dict(canonical_scena),
            "ir": to_canonical_dict(ir_artifacts.file_ir),
            "effective_ir": to_canonical_dict(effective_artifacts.effective_ir),
        },
    }
