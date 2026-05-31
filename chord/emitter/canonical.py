from __future__ import annotations

from chord.emitter.common import BaseIR, emit_canonical_common
from chord.ir.types import ChordFileIR
from chord.ir.types import ChorusIR
from chord.ir.types import ScenaIR


def emit_canonical(ir: BaseIR) -> str:
    return emit_canonical_common(ir)


def emit_file_canonical(file_ir: ChordFileIR) -> str:
    return emit_canonical_common(file_ir)


def emit_chorus(ir: ChorusIR) -> str:
    return emit_canonical_common(ir)


def emit_scena(ir: ScenaIR) -> str:
    return emit_canonical_common(ir)


__all__ = ["emit_canonical", "emit_file_canonical", "emit_chorus", "emit_scena"]