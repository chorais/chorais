from __future__ import annotations

from chord.pipeline_v2.ordering import canonical_digest, canonicalize_map
from chord.pipeline_v2.types import EffectiveScenaIRv2, SemanticScenaV2


def build_scena_evaluator_envelope(
    effective_ir_v2: EffectiveScenaIRv2,
    semantic_scena: SemanticScenaV2,
) -> dict[str, object]:
    metadata = {
        "schema_version": effective_ir_v2.metadata.schema_version,
        "profile_id": effective_ir_v2.determinism.profile_id,
        "routing_markers": {
            "entry_stage": effective_ir_v2.entry_stage_id,
            "run_target": effective_ir_v2.run_target,
        },
        "determinism_markers": {
            "ordering_profile": effective_ir_v2.determinism.ordering_profile,
            "canonicalization_version": effective_ir_v2.determinism.canonicalization_version,
            "semantic_digest": semantic_scena.digests["semantic"],
        },
        "persona": {
            "persona_id": effective_ir_v2.persona.persona_id,
            "policy_version": effective_ir_v2.persona.policy_version,
            "scope": effective_ir_v2.persona.scope,
        },
        "capability": {
            "capability_id": effective_ir_v2.capability.capability_id,
            "provider_candidates": list(effective_ir_v2.capability.provider_candidates),
        },
        "distributed": {
            "partition_key": effective_ir_v2.distributed.partition_key,
            "reconcile_key": effective_ir_v2.distributed.reconcile_key,
            "commit_key": effective_ir_v2.distributed.commit_key,
            "replay_collector": effective_ir_v2.distributed.replay_collector,
            "vector": list(effective_ir_v2.distributed.vector),
        },
        "replay": canonicalize_map(effective_ir_v2.metadata.replay),
    }
    return {
        "name": semantic_scena.name,
        "version": semantic_scena.version,
        "stages": [stage.name for stage in semantic_scena.stages],
        "metadata": canonicalize_map(metadata),
    }


def build_evaluator_runtime_envelope(
    effective_ir_v2: EffectiveScenaIRv2,
    semantic_scena: SemanticScenaV2,
    scena_evaluator_envelope: dict[str, object],
) -> dict[str, object]:
    stage_vector = [stage.name for stage in semantic_scena.stages]
    transition_vector = [
        {
            "from": stage.name,
            "to": transition.target_stage,
            "kind": transition.kind,
        }
        for stage in semantic_scena.stages
        for transition in stage.transitions
    ]

    runtime_metadata = {
        "determinism_profile": {
            "profile_id": effective_ir_v2.determinism.profile_id,
            "ordering_profile": effective_ir_v2.determinism.ordering_profile,
            "canonicalization_version": effective_ir_v2.determinism.canonicalization_version,
            "semantic_digest": semantic_scena.digests["semantic"],
            "metadata_digest": semantic_scena.digests["metadata"],
        },
        "persona": canonicalize_map(
            {
                "persona_id": effective_ir_v2.persona.persona_id,
                "policy_version": effective_ir_v2.persona.policy_version,
                "scope": effective_ir_v2.persona.scope,
            }
        ),
        "capability": canonicalize_map(
            {
                "capability_id": effective_ir_v2.capability.capability_id,
                "provider_candidates": list(effective_ir_v2.capability.provider_candidates),
            }
        ),
        "distributed": canonicalize_map(
            {
                "partition_key": effective_ir_v2.distributed.partition_key,
                "lease_key": effective_ir_v2.distributed.lease_key,
                "commit_key": effective_ir_v2.distributed.commit_key,
                "reconcile_key": effective_ir_v2.distributed.reconcile_key,
                "replay_collector": effective_ir_v2.distributed.replay_collector,
                "vector": list(effective_ir_v2.distributed.vector),
            }
        ),
        "replay": canonicalize_map(
            {
                "mode": effective_ir_v2.determinism.replay_mode,
                "semantic_digest": semantic_scena.digests["semantic"],
                "ordering_digest": semantic_scena.digests["ordering"],
                "transition_vector_digest": canonical_digest(transition_vector),
            }
        ),
    }

    return {
        "execution_intent": {
            "run_target": effective_ir_v2.run_target,
            "entry_stage": semantic_scena.entry_stage,
            "stage_vector": stage_vector,
            "transition_vector": transition_vector,
        },
        "metadata": runtime_metadata,
        "source_envelope_digest": canonical_digest(scena_evaluator_envelope),
    }
