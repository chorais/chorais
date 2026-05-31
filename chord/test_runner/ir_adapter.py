"""IR adapter for the Chord test-runner scaffold."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chord.ir.builder import IRBuilder
from chord.ir.types import ChordFileIR
from chord.parser.ast import parse_chord_text
from chord.validation import validate_minor


@dataclass(frozen=True, slots=True)
class IRArtifacts:
    """Intermediate IR-stage artifacts."""

    ast: dict[str, Any]
    file_ir: ChordFileIR


def build_ir_artifacts(source: str, *, filename: str | None = None) -> IRArtifacts:
    """Parse source and build Chord file IR using existing compiler modules.

    TODO: Add optional adapter hooks for AST/IR snapshot persistence.
    """
    ast = parse_chord_text(source, filename=filename)
    file_ir = IRBuilder().build_file_ir(ast)

    # TODO: Expose validation issue details in a structured adapter result.
    validate_minor(file_ir)

    return IRArtifacts(ast=ast, file_ir=file_ir)


def build_ir(source: str, *, filename: str | None = None) -> IRArtifacts:
    """Backward-compatible alias matching the unified CLI contract.

    TODO: Remove alias when all call sites consistently use ``build_ir``.
    """
    return build_ir_artifacts(source, filename=filename)
