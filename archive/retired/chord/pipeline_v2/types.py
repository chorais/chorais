from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class ErrorEnvelopeV2:
    code: str
    family: str
    message: str
    semantic_boundary: str
    determinism_profile_id: str
    metadata: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class DistributedLineageV2:
    partition_key: str
    lease_key: str
    commit_key: str
    reconcile_key: str
    replay_collector: str
    vector: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class DeterminismMetadataV2:
    profile_id: str
    ordering_profile: str
    canonicalization_version: str
    replay_mode: str


@dataclass(frozen=True, slots=True)
class PersonaMetadataV2:
    persona_id: str
    policy_version: str
    scope: str


@dataclass(frozen=True, slots=True)
class CapabilityMetadataV2:
    capability_id: str
    provider_candidates: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class MetadataV2:
    schema_version: str
    governance: dict[str, object] = field(default_factory=dict)
    replay: dict[str, object] = field(default_factory=dict)
    diagnostics: dict[str, object] = field(default_factory=dict)
    extra: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class InvocationIRv2:
    kind: str
    target: str
    arguments: dict[str, object]
    source_order: int


@dataclass(frozen=True, slots=True)
class TransitionIRv2:
    kind: str
    target_stage_id: str
    predicate: str | None
    source_order: int


@dataclass(frozen=True, slots=True)
class StageIRv2:
    id: str
    name: str
    source_order: int
    invocations: tuple[InvocationIRv2, ...] = ()
    transitions: tuple[TransitionIRv2, ...] = ()
    governance: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class ScenaIRv2:
    name: str
    version: str
    entry_stage_id: str | None
    run_target: str
    stages: tuple[StageIRv2, ...]
    metadata: MetadataV2
    persona: PersonaMetadataV2
    capability: CapabilityMetadataV2
    distributed: DistributedLineageV2
    determinism: DeterminismMetadataV2
    errors: tuple[ErrorEnvelopeV2, ...] = ()


@dataclass(frozen=True, slots=True)
class EffectiveInvocationIRv2:
    kind: str
    target: str
    arguments: dict[str, object]
    source_order: int


@dataclass(frozen=True, slots=True)
class EffectiveTransitionIRv2:
    kind: str
    target_stage_id: str
    predicate: str | None
    source_order: int


@dataclass(frozen=True, slots=True)
class EffectiveStageIRv2:
    id: str
    name: str
    source_order: int
    invocations: tuple[EffectiveInvocationIRv2, ...] = ()
    transitions: tuple[EffectiveTransitionIRv2, ...] = ()
    governance: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class EffectiveScenaIRv2:
    name: str
    version: str
    entry_stage_id: str | None
    run_target: str
    stages: tuple[EffectiveStageIRv2, ...]
    metadata: MetadataV2
    persona: PersonaMetadataV2
    capability: CapabilityMetadataV2
    distributed: DistributedLineageV2
    determinism: DeterminismMetadataV2
    errors: tuple[ErrorEnvelopeV2, ...] = ()


@dataclass(frozen=True, slots=True)
class SemanticInvocationV2:
    kind: str
    target: str
    arguments: dict[str, object]


@dataclass(frozen=True, slots=True)
class SemanticTransitionV2:
    kind: str
    target_stage: str
    predicate: str | None


@dataclass(frozen=True, slots=True)
class SemanticStageV2:
    name: str
    invocations: tuple[SemanticInvocationV2, ...]
    transitions: tuple[SemanticTransitionV2, ...]
    metadata: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class SemanticScenaV2:
    name: str
    version: str
    entry_stage: str | None
    stages: tuple[SemanticStageV2, ...]
    metadata: dict[str, object]
    replay: dict[str, object]
    digests: dict[str, str]


@dataclass(frozen=True, slots=True)
class CompilerPipelineV2Result:
    ir_v2: ScenaIRv2
    effective_ir_v2: EffectiveScenaIRv2
    semantic_scena_v2: SemanticScenaV2
    scena_evaluator_envelope: dict[str, object]
    evaluator_runtime_envelope: dict[str, object]
