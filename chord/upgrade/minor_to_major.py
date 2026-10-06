from __future__ import annotations

import copy
from pathlib import Path
from typing import Protocol, TypeAlias

from chord.emitter import EmitterError, emit_canonical
from chord.expansion.engine import ExpansionMergeError, apply_expansions
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import (
    AssemblyIR,
    ChordFileIR,
    ClusterEffectiveIR,
    ClusterIR,
    AssemblyEffectiveIR,
    ExpansionIR,
    PersonaEffectiveIR,
    PersonaIR,
)
from chord.ir.validator import IRValidator


class Registry(Protocol):
    expansions: dict[str, ExpansionIR]
    _expansion_sources: dict[str, Path]


SourceIR: TypeAlias = PersonaIR | ClusterIR | AssemblyIR | ChordFileIR
BaseIR: TypeAlias = (
    PersonaIR
    | ClusterIR
    | AssemblyIR
    | ChordFileIR
    | PersonaEffectiveIR
    | ClusterEffectiveIR
    | AssemblyEffectiveIR
)
UpgradedIR: TypeAlias = PersonaEffectiveIR | ClusterEffectiveIR | AssemblyEffectiveIR


class MinorChordUpgradeError(Exception):
    pass


class MinorChordUpgradeProfileError(MinorChordUpgradeError):
    pass


class MinorChordUpgradeExpansionError(MinorChordUpgradeError):
    pass


class MinorChordUpgradeEmitterError(MinorChordUpgradeError):
    pass


def _artifact_key(name: str, version: str) -> str:
    return f"{name}@{version}"


def _as_file_ir(ir: SourceIR) -> ChordFileIR:
    if isinstance(ir, ChordFileIR):
        return copy.deepcopy(ir)

    if isinstance(ir, PersonaIR):
        return ChordFileIR(
            personas={_artifact_key(ir.name, ir.version): copy.deepcopy(ir)},
            clusters={},
            assemblies={},
            expansions={},
        )

    if isinstance(ir, ClusterIR):
        return ChordFileIR(
            personas={},
            clusters={_artifact_key(ir.name, ir.version): copy.deepcopy(ir)},
            assemblies={},
            expansions={},
        )

    if isinstance(ir, AssemblyIR):
        return ChordFileIR(
            personas={},
            clusters={},
            assemblies={_artifact_key(ir.name, ir.version): copy.deepcopy(ir)},
            expansions={},
        )

    raise MinorChordUpgradeProfileError(
        f"upgrade_minor_to_major expects PersonaIR/ClusterIR/AssemblyIR/ChordFileIR, got {type(ir).__name__}"
    )


def _collect_minor_targets(file_ir: ChordFileIR) -> list[SourceIR]:
    targets: list[SourceIR] = []
    targets.extend([p for p in file_ir.personas.values() if p.profile == "minor"])
    targets.extend([c for c in file_ir.clusters.values() if c.profile == "minor"])
    targets.extend([a for a in file_ir.assemblies.values() if a.profile == "minor"])
    return targets


def _select_target(source_ir: SourceIR, file_ir: ChordFileIR) -> SourceIR:
    if not isinstance(source_ir, ChordFileIR):
        return source_ir

    minors = _collect_minor_targets(file_ir)
    if len(minors) != 1:
        raise MinorChordUpgradeProfileError(
            "ChordFileIR upgrade requires exactly one minor target artifact (persona/cluster/assembly)."
        )
    return minors[0]


def _ensure_minor_profile(ir: SourceIR) -> None:
    profile = getattr(ir, "profile", None)
    if profile != "minor":
        raise MinorChordUpgradeProfileError(
            f"Minor upgrade requires profile 'minor', got {profile!r}."
        )


def _has_applicable_expansions(target: SourceIR, registry: Registry) -> bool:
    if isinstance(target, PersonaIR):
        categories = {"general", "persona", "cognition", "memory", "safety", "providers"}
    elif isinstance(target, ClusterIR):
        categories = {"general", "cluster", "cognition", "memory", "safety", "providers"}
    else:
        categories = {"general", "assembly", "composition", "providers", "memory", "safety", "cognition"}

    return any(exp.category in categories for exp in registry.expansions.values())


def _build_effective_ir(target: SourceIR, file_ir: ChordFileIR) -> UpgradedIR:
    builder = EffectiveIRBuilder(file_ir)
    if isinstance(target, PersonaIR):
        return builder.build_effective_persona(target)
    if isinstance(target, ClusterIR):
        return builder.build_effective_cluster(target)
    return builder.build_effective_assembly(target)


def _ensure_expanded_ir_shape(expanded: UpgradedIR) -> None:
    if isinstance(expanded, (PersonaEffectiveIR, ClusterEffectiveIR)):
        if not isinstance(expanded.fields, dict):
            raise MinorChordUpgradeExpansionError("Expanded persona/cluster fields must be a dict")
        return

    if not isinstance(expanded.metadata, dict):
        raise MinorChordUpgradeExpansionError("Expanded assembly metadata must be a dict")
    if not isinstance(expanded.memory, dict):
        raise MinorChordUpgradeExpansionError("Expanded assembly memory must be a dict")
    if not isinstance(expanded.nodes, dict):
        raise MinorChordUpgradeExpansionError("Expanded assembly nodes must be a dict")


def _mark_major_profile(expanded: UpgradedIR) -> UpgradedIR:
    upgraded = copy.deepcopy(expanded)
    upgraded.profile = "major"
    return upgraded


def emit_major_chord_canonical(ir: UpgradedIR) -> str:
    try:
        return emit_canonical(ir)
    except EmitterError as exc:
        raise MinorChordUpgradeEmitterError(str(exc)) from exc


def upgrade_minor_to_major(ir: BaseIR, registry: Registry) -> BaseIR:
    if isinstance(ir, (PersonaEffectiveIR, ClusterEffectiveIR, AssemblyEffectiveIR)):
        raise MinorChordUpgradeProfileError(
            "upgrade_minor_to_major expects source IR (minor PersonaIR/ClusterIR/AssemblyIR or ChordFileIR), not Effective IR"
        )

    if not isinstance(registry, object) or not hasattr(registry, "expansions"):
        raise MinorChordUpgradeExpansionError("registry must expose expansions")

    source_ir = ir
    file_ir = _as_file_ir(source_ir)
    target = _select_target(source_ir, file_ir)
    _ensure_minor_profile(target)

    try:
        IRValidator().validate_file(file_ir)
    except Exception as exc:
        raise MinorChordUpgradeProfileError(f"Minor artifact validation failed: {exc}") from exc

    effective = _build_effective_ir(target, file_ir)

    if not _has_applicable_expansions(target, registry):
        raise MinorChordUpgradeExpansionError(
            "No applicable expansions discovered for minor artifact upgrade"
        )

    try:
        expanded = apply_expansions(effective, registry)
    except ExpansionMergeError as exc:
        raise MinorChordUpgradeExpansionError(f"Expansion apply failed: {exc}") from exc
    except Exception as exc:
        raise MinorChordUpgradeExpansionError(f"Unexpected expansion error: {exc}") from exc

    if expanded == effective:
        raise MinorChordUpgradeExpansionError(
            "Applicable expansions were discovered but produced no effective upgrade delta"
        )

    upgraded = _mark_major_profile(expanded)
    _ensure_expanded_ir_shape(upgraded)

    try:
        emit_major_chord_canonical(upgraded)
    except MinorChordUpgradeEmitterError:
        raise
    except Exception as exc:
        raise MinorChordUpgradeEmitterError(f"Canonical emitter failed: {exc}") from exc

    return upgraded


__all__ = [
    "BaseIR",
    "MinorChordUpgradeEmitterError",
    "MinorChordUpgradeError",
    "MinorChordUpgradeExpansionError",
    "MinorChordUpgradeProfileError",
    "Registry",
    "emit_major_chord_canonical",
    "upgrade_minor_to_major",
]
