from __future__ import annotations

from chord.emitter.common import BaseIR, emit_developer_common
from chord.ir.types import ChordFileIR
from chord.ir.types import ChorusIR
from chord.ir.types import ScenaIR


def emit_developer(ir: BaseIR) -> str:
    return emit_developer_common(ir)


def emit_file_developer(file_ir: ChordFileIR) -> str:
    return emit_developer_common(file_ir)


def emit_chorus_developer(ir: ChorusIR) -> str:
    return emit_developer_common(ir)


def emit_scena_developer(ir: ScenaIR) -> str:
    return emit_developer_common(ir)


__all__ = [
    "emit_developer",
    "emit_file_developer",
    "emit_chorus_developer",
    "emit_scena_developer",
]