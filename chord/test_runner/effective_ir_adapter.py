"""Effective IR adapter for the Chord test-runner scaffold."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ChordFileIR, ScalarIR


@dataclass(frozen=True, slots=True)
class EffectiveIRArtifacts:
    """Intermediate effective-IR stage artifacts."""

    scena_key: str
    effective_ir: Any


@dataclass
class _BootstrapRegistry:
    """Minimal registry view required by EffectiveIRBuilder."""

    choruses: dict[str, object]

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, ScalarIR]:
        return {}


def build_effective_ir(file_ir: ChordFileIR) -> EffectiveIRArtifacts:
    """Build effective IR for the first declared scena in a file.

    TODO: Support explicit scena selection once runner multi-target mode exists.
    """
    if not file_ir.scenas:
        raise ValueError("source contains no scena declaration")

    scena_key, scena_ir = next(iter(file_ir.scenas.items()))
    registry = _BootstrapRegistry(choruses=dict(file_ir.choruses))
    effective_ir = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena_ir, registry)

    return EffectiveIRArtifacts(scena_key=scena_key, effective_ir=effective_ir)
