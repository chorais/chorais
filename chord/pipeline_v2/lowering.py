from __future__ import annotations

import re
from typing import Any

from chord.ir.builder import IRBuilder
from chord.ir.types import (
    BooleanIR,
    ListIR,
    MapIR,
    NullIR,
    NumberIR,
    ReferenceIR,
    ScenaIR,
    StringIR,
    ValueIR,
)
from chord.pipeline_v2.errors import CompilerPipelineV2Error, make_canonical_error_envelope
from chord.pipeline_v2.ordering import canonicalize_map
from chord.pipeline_v2.types import (
    CapabilityMetadataV2,
    DeterminismMetadataV2,
    DistributedLineageV2,
    InvocationIRv2,
    MetadataV2,
    PersonaMetadataV2,
    ScenaIRv2,
    StageIRv2,
    TransitionIRv2,
)


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9_]+", "_", value.strip())
    slug = re.sub(r"_+", "_", slug).strip("_")
    return slug.lower() or "stage"


def _value_ir_to_primitive(value: ValueIR) -> object:
    if isinstance(value, StringIR):
        return value.value
    if isinstance(value, NumberIR):
        return value.value
    if isinstance(value, BooleanIR):
        return value.value
    if isinstance(value, NullIR):
        return None
    if isinstance(value, ListIR):
        return [_value_ir_to_primitive(item) for item in value.items]
    if isinstance(value, MapIR):
        return {k: _value_ir_to_primitive(value.entries[k]) for k in sorted(value.entries)}
    if isinstance(value, ReferenceIR):
        return ".".join(value.path)
    return repr(value)


def _extract_metadata_sections(metadata_values: dict[str, ValueIR]) -> dict[str, Any]:
    primitive = {key: _value_ir_to_primitive(metadata_values[key]) for key in sorted(metadata_values)}
    return {
        "persona": primitive.get("persona", {}),
        "capability": primitive.get("capability", {}),
        "distributed": primitive.get("distributed", {}),
        "determinism": primitive.get("determinism", {}),
        "replay": primitive.get("replay", {}),
        "governance": primitive.get("governance", {}),
        "diagnostics": primitive.get("diagnostics", {}),
        "schema_version": str(primitive.get("schema_version", "")),
        "extra": {
            key: primitive[key]
            for key in sorted(primitive)
            if key not in {"persona", "capability", "distributed", "determinism", "replay", "governance", "diagnostics", "schema_version"}
        },
    }


def _string_tuple(value: object) -> tuple[str, ...]:
    if isinstance(value, str):
        return (value,)
    if isinstance(value, list):
        return tuple(sorted(str(item) for item in value))
    if isinstance(value, tuple):
        return tuple(sorted(str(item) for item in value))
    return ()


def lower_scena_ast_to_ir_v2(ast_scena: dict[str, Any]) -> ScenaIRv2:
    scena_ir = IRBuilder().build_scena_ir(ast_scena)
    return lower_scena_ir_to_ir_v2(scena_ir)


def lower_scena_ir_to_ir_v2(scena_ir: ScenaIR) -> ScenaIRv2:
    metadata_sections = _extract_metadata_sections(scena_ir.metadata.values)

    persona_raw = metadata_sections["persona"] if isinstance(metadata_sections["persona"], dict) else {}
    capability_raw = metadata_sections["capability"] if isinstance(metadata_sections["capability"], dict) else {}
    distributed_raw = metadata_sections["distributed"] if isinstance(metadata_sections["distributed"], dict) else {}
    determinism_raw = metadata_sections["determinism"] if isinstance(metadata_sections["determinism"], dict) else {}

    persona = PersonaMetadataV2(
        persona_id=str(persona_raw.get("persona_id", "compiler.default")),
        policy_version=str(persona_raw.get("policy_version", "v2")),
        scope=str(persona_raw.get("scope", "scena")),
    )
    capability = CapabilityMetadataV2(
        capability_id=str(capability_raw.get("capability_id", "compiler.pipeline_v2")),
        provider_candidates=_string_tuple(capability_raw.get("provider_candidates", [])),
    )
    distributed = DistributedLineageV2(
        partition_key=str(distributed_raw.get("partition_key", f"{scena_ir.name}@{scena_ir.version}")),
        lease_key=str(distributed_raw.get("lease_key", "lease:default")),
        commit_key=str(distributed_raw.get("commit_key", "commit:default")),
        reconcile_key=str(distributed_raw.get("reconcile_key", "reconcile:default")),
        replay_collector=str(distributed_raw.get("replay_collector", "collector:default")),
        vector=_string_tuple(distributed_raw.get("vector", [])),
    )
    determinism = DeterminismMetadataV2(
        profile_id=str(determinism_raw.get("profile_id", "determinism.v2")),
        ordering_profile=str(determinism_raw.get("ordering_profile", "source-order+lexical")),
        canonicalization_version=str(determinism_raw.get("canonicalization_version", "1.0")),
        replay_mode=str(determinism_raw.get("replay_mode", "strict")),
    )

    if not metadata_sections["schema_version"].strip():
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-IR-METADATA-MISSING-SCHEMA-VERSION",
                message="IR v2 lowering requires metadata schema_version",
                semantic_boundary="scena_to_ir_v2",
                determinism_profile_id=determinism.profile_id,
                metadata={"scena": f"{scena_ir.name}@{scena_ir.version}"},
            )
        )

    if not determinism.profile_id.strip():
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-IR-METADATA-MISSING-DETERMINISM-PROFILE",
                message="IR v2 lowering requires determinism profile_id",
                semantic_boundary="scena_to_ir_v2",
                determinism_profile_id="determinism.unknown",
                metadata={"scena": f"{scena_ir.name}@{scena_ir.version}"},
            )
        )

    stage_id_by_name = {stage.name: stage_id for stage_id, stage in scena_ir.stages.items()}

    sorted_stage_items = sorted(
        scena_ir.stages.items(),
        key=lambda item: (item[1].source_order, item[1].name, item[0]),
    )
    stages: list[StageIRv2] = []
    for stage_id, stage in sorted_stage_items:
        canonical_stage_id = stage_id or f"{_slugify(stage.name)}__{stage.source_order}"
        invocations = tuple(
            InvocationIRv2(
                kind=inv.kind,
                target=inv.target,
                arguments={k: _value_ir_to_primitive(inv.arguments[k]) for k in sorted(inv.arguments)},
                source_order=inv.source_order,
            )
            for inv in sorted(stage.invocations, key=lambda item: (item.source_order, item.kind, item.target))
        )
        transitions_v2: list[TransitionIRv2] = []
        for transition in sorted(stage.transitions, key=lambda item: (item.source_order, item.target_stage)):
            target_stage_id = transition.target_stage
            if target_stage_id not in scena_ir.stages and target_stage_id in stage_id_by_name:
                target_stage_id = stage_id_by_name[target_stage_id]
            if target_stage_id not in scena_ir.stages:
                raise CompilerPipelineV2Error(
                    make_canonical_error_envelope(
                        code="E-IR-IDENTITY-UNKNOWN-TRANSITION-TARGET",
                        message=f"Unknown transition target '{transition.target_stage}' for stage '{stage.name}'",
                        semantic_boundary="scena_to_ir_v2",
                        determinism_profile_id=determinism.profile_id,
                        metadata={
                            "stage_id": canonical_stage_id,
                            "transition_target": transition.target_stage,
                        },
                    )
                )
            transitions_v2.append(
                TransitionIRv2(
                    kind=transition.kind,
                    target_stage_id=target_stage_id,
                    predicate=transition.predicate,
                    source_order=transition.source_order,
                )
            )

        governance = {}
        if stage.governance is not None:
            governance = {k: _value_ir_to_primitive(stage.governance.metadata[k]) for k in sorted(stage.governance.metadata)}

        stages.append(
            StageIRv2(
                id=canonical_stage_id,
                name=stage.name,
                source_order=stage.source_order,
                invocations=invocations,
                transitions=tuple(transitions_v2),
                governance=canonicalize_map(governance),
            )
        )

    entry_stage_id = scena_ir.entry_stage
    if entry_stage_id and entry_stage_id not in scena_ir.stages and entry_stage_id in stage_id_by_name:
        entry_stage_id = stage_id_by_name[entry_stage_id]
    if entry_stage_id and entry_stage_id not in scena_ir.stages:
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-IR-IDENTITY-UNKNOWN-ENTRY-STAGE",
                message=f"Unknown entry stage '{entry_stage_id}'",
                semantic_boundary="scena_to_ir_v2",
                determinism_profile_id=determinism.profile_id,
                metadata={"entry_stage": entry_stage_id},
            )
        )

    metadata = MetadataV2(
        schema_version=metadata_sections["schema_version"],
        governance=canonicalize_map(metadata_sections["governance"] if isinstance(metadata_sections["governance"], dict) else {}),
        replay=canonicalize_map(metadata_sections["replay"] if isinstance(metadata_sections["replay"], dict) else {}),
        diagnostics=canonicalize_map(metadata_sections["diagnostics"] if isinstance(metadata_sections["diagnostics"], dict) else {}),
        extra=canonicalize_map(metadata_sections["extra"] if isinstance(metadata_sections["extra"], dict) else {}),
    )

    return ScenaIRv2(
        name=scena_ir.name,
        version=scena_ir.version,
        entry_stage_id=entry_stage_id,
        run_target=f"{scena_ir.run.name}@{scena_ir.run.version}",
        stages=tuple(stages),
        metadata=metadata,
        persona=persona,
        capability=capability,
        distributed=distributed,
        determinism=determinism,
        errors=(),
    )
