from __future__ import annotations

from chord.emitter import emit_file_canonical
from chord.ir.builder import IRBuilder
from chord.parser.ast import parse_chord_text


def format_chord_source(source: str, *, filename: str | None = None) -> str:
    """Deterministically format Chord source without semantic changes."""

    ast = parse_chord_text(source, filename=filename)
    file_ir = IRBuilder().build_file_ir(ast)
    return emit_file_canonical(file_ir)
