from __future__ import annotations

from typing import Any

from chord.errors import ChordIngestionError
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ScalarIR
from chord.parser.ast import parse_chord_text
from chord.bootstrap.chord_to_scena import _generate_default_scena
from chorais.runtime.runtime_classes import to_canonical_dict
from chorais.scena.ast import ScenaAST
from chorais.scena.validation.api import validate_scena


class _BootstrapRegistry:
    def __init__(self, choruses: dict[str, object]) -> None:
        self.choruses = choruses

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, ScalarIR]:
        return {}


def lint_chord_source(source: str, *, filename: str | None = None) -> dict[str, Any]:
    """Run deterministic lint diagnostics using frozen parse/validation contracts."""

    diagnostics: list[dict[str, Any]] = []

    try:
        ast = parse_chord_text(source, filename=filename)
        file_ir = IRBuilder().build_file_ir(ast)

        if not file_ir.scenas:
            # Backward compatibility: generate a default scena if none declared
            try:
                scena_ir = _generate_default_scena(file_ir)
            except ValueError as exc:
                diagnostics.append(
                    {
                        "code": "chord.ir_error",
                        "message": str(exc),
                        "severity": "error",
                        "stage": "ir",
                        "filename": filename,
                    }
                )
                return {"diagnostics": diagnostics}
        else:
            scena_ir = next(iter(file_ir.scenas.values()))
        
        # Process the scena (whether explicit or default)
        registry = _BootstrapRegistry(dict(file_ir.choruses))
        effective_ir = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena_ir, registry)
        scena_ast = ScenaAST.from_effective_ir(effective_ir)
        validated = validate_scena(scena_ast, registry=None)

        for item in validated.errors:
            payload = to_canonical_dict(item)
            diagnostics.append(
                {
                    "code": payload.get("code", "scena.validation.unknown"),
                    "message": payload.get("message", "validation error"),
                    "severity": payload.get("severity", "error"),
                    "stage": "validation",
                    "semantic_path": payload.get("semantic_path"),
                    "ast_path": payload.get("ast_path", []),
                }
            )

    except ChordIngestionError as exc:
        diagnostics.append(
            {
                "code": getattr(exc, "code", "chord.ingestion_error"),
                "message": str(exc),
                "severity": "error",
                "stage": "ingestion",
                "filename": getattr(exc, "filename", filename),
                "line": getattr(exc, "line", None),
                "column": getattr(exc, "column", None),
            }
        )
    except Exception as exc:  # pragma: no cover - defensive fallback
        diagnostics.append(
            {
                "code": "chord.lint.internal_error",
                "message": str(exc),
                "severity": "error",
                "stage": "internal",
                "filename": filename,
            }
        )

    diagnostics.sort(
        key=lambda item: (
            str(item.get("severity", "error")),
            str(item.get("stage", "")),
            str(item.get("code", "")),
            str(item.get("semantic_path", "")),
            str(item.get("message", "")),
        )
    )

    has_errors = any(item.get("severity") == "error" for item in diagnostics)
    return {
        "status": "fail" if has_errors else "ok",
        "diagnostics": diagnostics,
    }
