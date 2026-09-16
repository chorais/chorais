"""Effective IR adapter for the Chord test-runner scaffold."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ChordFileIR, ScalarIR
from chord.bootstrap.chord_to_scena import _generate_default_scena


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

    If no scena is explicitly declared, a default scena is auto-generated
    that runs the first declared chorus.

    TODO: Support explicit scena selection once runner multi-target mode exists.
    """
    if not file_ir.scenas:
        # Backward compatibility: generate a default scena if none declared
        scena_ir = _generate_default_scena(file_ir)
        scena_key = "DefaultScena"
    else:
        scena_key, scena_ir = next(iter(file_ir.scenas.items()))

    registry = _BootstrapRegistry(choruses=dict(file_ir.choruses))
    effective_ir = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena_ir, registry)

    return EffectiveIRArtifacts(scena_key=scena_key, effective_ir=effective_ir)
