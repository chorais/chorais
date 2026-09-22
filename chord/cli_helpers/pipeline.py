from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ScalarIR
from chord.parser.ast import parse_chord_text
from chord.bootstrap.chord_to_scena import _generate_default_scena
from chorais.scena.ast import ScenaAST
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.expansion.api import expand_scena
from chorais.scena.validated import ValidatedScena
from chorais.scena.validation.api import validate_scena


@dataclass
class _BootstrapRegistry:
    """Minimal deterministic registry for effective IR assembly."""

    choruses: dict[str, object]

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, ScalarIR]:
        return {}


from chord.lowering.scena_merge import ScenaMerger

@dataclass(frozen=True)
class PipelineArtifacts:
    ast: dict[str, Any]
    file_ir: Any
    effective_ir: Any
    scena_ast: ScenaAST
    validated: ValidatedScena
    expanded: Any
    canonical_scena: Any


def build_pipeline_artifacts(source: str, *, filename: str | None = None) -> PipelineArtifacts:
    """Build deterministic read-only pipeline artifacts from source text."""

    ast = parse_chord_text(source, filename=filename)
    file_ir = IRBuilder().build_file_ir(ast)

    if not file_ir.scenas:
        # Backward compatibility: generate a default scena if none declared
        scena_ir = _generate_default_scena(file_ir)
    else:
        scena_ir = next(iter(file_ir.scenas.values()))

    registry = _BootstrapRegistry(choruses=dict(file_ir.choruses))
    effective_ir = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena_ir, registry)
    scena_ast = ScenaAST.from_effective_ir(effective_ir)
    validated = validate_scena(scena_ast, registry=None)
    expanded = expand_scena(validated, registry=None)
    canonical = canonicalise(expanded)

    return PipelineArtifacts(
        ast=ast,
        file_ir=file_ir,
        effective_ir=effective_ir,
        scena_ast=scena_ast,
        validated=validated,
        expanded=expanded,
        canonical_scena=canonical,
    )
