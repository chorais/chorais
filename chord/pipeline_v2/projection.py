from __future__ import annotations

from chord.pipeline_v2.errors import CompilerPipelineV2Error, make_canonical_error_envelope
from chord.pipeline_v2.ordering import canonicalize_map
from chord.pipeline_v2.types import (
    EffectiveInvocationIRv2,
    EffectiveScenaIRv2,
    EffectiveStageIRv2,
    EffectiveTransitionIRv2,
    ScenaIRv2,
)


def project_ir_v2_to_effective_ir_v2(ir_v2: ScenaIRv2) -> EffectiveScenaIRv2:
    if not ir_v2.metadata.schema_version:
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-EIR-METADATA-MISSING-SCHEMA-VERSION",
                message="EffectiveIR projection requires metadata schema_version",
                semantic_boundary="ir_v2_to_effective_ir_v2",
                determinism_profile_id=ir_v2.determinism.profile_id,
                metadata={"scena": f"{ir_v2.name}@{ir_v2.version}"},
            )
        )

    if not ir_v2.metadata.schema_version.startswith("effective-ir-v2/"):
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-EIR-METADATA-INVALID-SCHEMA-VERSION",
                message=f"Invalid EffectiveIR schema_version '{ir_v2.metadata.schema_version}'",
                semantic_boundary="ir_v2_to_effective_ir_v2",
                determinism_profile_id=ir_v2.determinism.profile_id,
                metadata={"schema_version": ir_v2.metadata.schema_version},
            )
        )

    if not ir_v2.persona.persona_id.strip():
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-EIR-PERSONA-MISSING-PERSONA-ID",
                message="EffectiveIR projection requires non-empty persona_id",
                semantic_boundary="ir_v2_to_effective_ir_v2",
                determinism_profile_id=ir_v2.determinism.profile_id or "determinism.unknown",
                metadata={"scena": f"{ir_v2.name}@{ir_v2.version}"},
            )
        )

    has_invocations = any(stage.invocations for stage in ir_v2.stages)
    if has_invocations and not ir_v2.capability.capability_id.strip():
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-EIR-CAPABILITY-MISSING-CAPABILITY-ID",
                message="EffectiveIR projection requires non-empty capability_id when invocations exist",
                semantic_boundary="ir_v2_to_effective_ir_v2",
                determinism_profile_id=ir_v2.determinism.profile_id or "determinism.unknown",
                metadata={"scena": f"{ir_v2.name}@{ir_v2.version}"},
            )
        )

    if has_invocations and not ir_v2.capability.provider_candidates:
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-EIR-CAPABILITY-PROVIDERS-REQUIRED",
                message="EffectiveIR projection requires provider_candidates when invocations exist",
                semantic_boundary="ir_v2_to_effective_ir_v2",
                determinism_profile_id=ir_v2.determinism.profile_id or "determinism.unknown",
                metadata={"capability_id": ir_v2.capability.capability_id},
            )
        )

    if not ir_v2.determinism.profile_id.strip():
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-EIR-DETERMINISM-MISSING-PROFILE",
                message="EffectiveIR projection requires non-empty determinism profile_id",
                semantic_boundary="ir_v2_to_effective_ir_v2",
                determinism_profile_id="determinism.unknown",
                metadata={"scena": f"{ir_v2.name}@{ir_v2.version}"},
            )
        )

    if not ir_v2.determinism.ordering_profile.strip():
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-EIR-DETERMINISM-MISSING-ORDERING-PROFILE",
                message="EffectiveIR projection requires non-empty ordering_profile",
                semantic_boundary="ir_v2_to_effective_ir_v2",
                determinism_profile_id=ir_v2.determinism.profile_id,
                metadata={"scena": f"{ir_v2.name}@{ir_v2.version}"},
            )
        )

    required_distributed = {
        "partition_key": ir_v2.distributed.partition_key,
        "lease_key": ir_v2.distributed.lease_key,
        "commit_key": ir_v2.distributed.commit_key,
        "reconcile_key": ir_v2.distributed.reconcile_key,
        "replay_collector": ir_v2.distributed.replay_collector,
    }
    missing_distributed = [key for key, value in required_distributed.items() if not str(value).strip()]
    if missing_distributed:
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-EIR-DISTRIBUTED-MISSING-KEYS",
                message="EffectiveIR projection requires complete distributed lineage keys",
                semantic_boundary="ir_v2_to_effective_ir_v2",
                determinism_profile_id=ir_v2.determinism.profile_id,
                metadata={"missing": missing_distributed},
            )
        )

    stage_ids = [stage.id for stage in ir_v2.stages]
    if len(stage_ids) != len(set(stage_ids)):
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-EIR-PROJECTION-DUPLICATE-STAGE-ID",
                message="EffectiveIR projection requires unique stage ids",
                semantic_boundary="ir_v2_to_effective_ir_v2",
                determinism_profile_id=ir_v2.determinism.profile_id,
                metadata={"stage_ids": stage_ids},
            )
        )

    known_stage_ids = {stage.id for stage in ir_v2.stages}
    if ir_v2.entry_stage_id and ir_v2.entry_stage_id not in known_stage_ids:
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-EIR-PROJECTION-UNKNOWN-ENTRY-STAGE",
                message=f"Unknown projected entry stage '{ir_v2.entry_stage_id}'",
                semantic_boundary="ir_v2_to_effective_ir_v2",
                determinism_profile_id=ir_v2.determinism.profile_id,
                metadata={"entry_stage_id": ir_v2.entry_stage_id},
            )
        )

    for stage in ir_v2.stages:
        for transition in stage.transitions:
            if transition.target_stage_id not in known_stage_ids:
                raise CompilerPipelineV2Error(
                    make_canonical_error_envelope(
                        code="E-EIR-PROJECTION-UNKNOWN-TARGET-STAGE",
                        message=f"Unknown projected target stage '{transition.target_stage_id}'",
                        semantic_boundary="ir_v2_to_effective_ir_v2",
                        determinism_profile_id=ir_v2.determinism.profile_id,
                        metadata={
                            "from_stage_id": stage.id,
                            "target_stage_id": transition.target_stage_id,
                        },
                    )
                )

    stages = tuple(
        EffectiveStageIRv2(
            id=stage.id,
            name=stage.name,
            source_order=stage.source_order,
            invocations=tuple(
                EffectiveInvocationIRv2(
                    kind=inv.kind,
                    target=inv.target,
                    arguments=canonicalize_map(inv.arguments),
                    source_order=inv.source_order,
                )
                for inv in sorted(stage.invocations, key=lambda item: (item.source_order, item.kind, item.target))
            ),
            transitions=tuple(
                EffectiveTransitionIRv2(
                    kind=transition.kind,
                    target_stage_id=transition.target_stage_id,
                    predicate=transition.predicate,
                    source_order=transition.source_order,
                )
                for transition in sorted(stage.transitions, key=lambda item: (item.source_order, item.target_stage_id))
            ),
            governance=canonicalize_map(stage.governance),
        )
        for stage in sorted(ir_v2.stages, key=lambda item: (item.source_order, item.name, item.id))
    )

    return EffectiveScenaIRv2(
        name=ir_v2.name,
        version=ir_v2.version,
        entry_stage_id=ir_v2.entry_stage_id,
        run_target=ir_v2.run_target,
        stages=stages,
        metadata=ir_v2.metadata,
        persona=ir_v2.persona,
        capability=ir_v2.capability,
        distributed=ir_v2.distributed,
        determinism=ir_v2.determinism,
        errors=ir_v2.errors,
    )
