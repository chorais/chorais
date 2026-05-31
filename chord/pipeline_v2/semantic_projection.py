from __future__ import annotations

from chord.pipeline_v2.errors import CompilerPipelineV2Error, make_canonical_error_envelope
from chord.pipeline_v2.ordering import canonical_digest, canonicalize_map
from chord.pipeline_v2.types import (
    EffectiveScenaIRv2,
    SemanticInvocationV2,
    SemanticScenaV2,
    SemanticStageV2,
    SemanticTransitionV2,
)


def _enforce_persona_and_capability(effective_ir_v2: EffectiveScenaIRv2) -> None:
    determinism_profile_id = effective_ir_v2.determinism.profile_id or "determinism.unknown"
    if not effective_ir_v2.persona.persona_id.strip() or not effective_ir_v2.persona.policy_version.strip() or not effective_ir_v2.persona.scope.strip():
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-SCENA-SEMANTIC-MISSING-PERSONA",
                message="Semantic projection requires complete persona markers",
                semantic_boundary="effective_ir_v2_to_semantic_scena",
                determinism_profile_id=determinism_profile_id,
                metadata={
                    "persona_id": effective_ir_v2.persona.persona_id,
                    "policy_version": effective_ir_v2.persona.policy_version,
                    "scope": effective_ir_v2.persona.scope,
                },
            )
        )

    has_invocations = any(stage.invocations for stage in effective_ir_v2.stages)
    if has_invocations and not effective_ir_v2.capability.capability_id.strip():
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-SCENA-SEMANTIC-MISSING-CAPABILITY",
                message="Semantic projection requires capability_id when invocations exist",
                semantic_boundary="effective_ir_v2_to_semantic_scena",
                determinism_profile_id=determinism_profile_id,
                metadata={"invocation_count": sum(len(stage.invocations) for stage in effective_ir_v2.stages)},
            )
        )

    provider_required_kinds = {"tool", "memory", "provider"}
    has_provider_bound_invocations = any(
        invocation.kind in provider_required_kinds
        for stage in effective_ir_v2.stages
        for invocation in stage.invocations
    )
    if has_provider_bound_invocations and not effective_ir_v2.capability.provider_candidates:
        raise CompilerPipelineV2Error(
            make_canonical_error_envelope(
                code="E-SCENA-SEMANTIC-CAPABILITY-PROVIDERS-REQUIRED",
                message="Semantic projection requires provider_candidates for capability-bound invocations",
                semantic_boundary="effective_ir_v2_to_semantic_scena",
                determinism_profile_id=determinism_profile_id,
                metadata={"capability_id": effective_ir_v2.capability.capability_id},
            )
        )


def project_effective_ir_v2_to_semantic_scena(effective_ir_v2: EffectiveScenaIRv2) -> SemanticScenaV2:
    _enforce_persona_and_capability(effective_ir_v2)

    stages = tuple(
        SemanticStageV2(
            name=stage.name,
            invocations=tuple(
                SemanticInvocationV2(
                    kind=inv.kind,
                    target=inv.target,
                    arguments=canonicalize_map(inv.arguments),
                )
                for inv in sorted(stage.invocations, key=lambda item: (item.source_order, item.kind, item.target))
            ),
            transitions=tuple(
                SemanticTransitionV2(
                    kind=transition.kind,
                    target_stage=transition.target_stage_id,
                    predicate=transition.predicate,
                )
                for transition in sorted(stage.transitions, key=lambda item: (item.source_order, item.target_stage_id))
            ),
            metadata=canonicalize_map(stage.governance),
        )
        for stage in sorted(effective_ir_v2.stages, key=lambda item: (item.source_order, item.name, item.id))
    )

    digest_payload = {
        "name": effective_ir_v2.name,
        "version": effective_ir_v2.version,
        "entry_stage_id": effective_ir_v2.entry_stage_id,
        "run_target": effective_ir_v2.run_target,
        "stages": stages,
        "metadata": effective_ir_v2.metadata,
        "determinism": effective_ir_v2.determinism,
        "distributed": effective_ir_v2.distributed,
    }

    digests = {
        "semantic": canonical_digest(digest_payload),
        "ordering": canonical_digest([stage.name for stage in stages]),
        "metadata": canonical_digest(effective_ir_v2.metadata),
    }

    stage_name_by_id = {stage.id: stage.name for stage in effective_ir_v2.stages}
    entry_stage = stage_name_by_id.get(effective_ir_v2.entry_stage_id or "")

    replay = {
        "mode": effective_ir_v2.determinism.replay_mode,
        "semantic_digest": digests["semantic"],
        "ordering_digest": digests["ordering"],
    }

    return SemanticScenaV2(
        name=effective_ir_v2.name,
        version=effective_ir_v2.version,
        entry_stage=entry_stage,
        stages=stages,
        metadata=canonicalize_map(effective_ir_v2.metadata.extra),
        replay=canonicalize_map(replay),
        digests=digests,
    )
