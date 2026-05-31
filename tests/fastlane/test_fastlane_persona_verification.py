from __future__ import annotations

from chord.pipeline_v2.types import (
    CapabilityMetadataV2,
    DeterminismMetadataV2,
    DistributedLineageV2,
    EffectiveScenaIRv2,
    MetadataV2,
    PersonaMetadataV2,
    ScenaIRv2,
)
from chorais.persona import (
    PersonaCapabilityResolutionEngine,
    PersonaRouteEdge,
    PersonaRouteNode,
    PersonaRoutingGraph,
    enforce_persona_semantic_safety,
)


def _fastlane_graph() -> PersonaRoutingGraph:
    return PersonaRoutingGraph(
        nodes=(
            PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.search",), metadata={"persona": {"scope": "analysis"}}),
            PersonaRouteNode(persona_id="persona.finance@1.0", capabilities=("tool.risk",), metadata={"persona": {"scope": "finance"}}),
        ),
        edges=(
            PersonaRouteEdge(
                edge_id="edge.finance",
                from_persona_id="persona.root@1.0",
                to_persona_id="persona.finance@1.0",
                precedence=1,
                match_all={"domain": "finance"},
                capability_add=("tool.forecast",),
                metadata_delta={"route": "finance"},
            ),
        ),
    )


def _fastlane_ir() -> ScenaIRv2:
    return ScenaIRv2(
        name="PersonaFastlane",
        version="1.0",
        entry_stage_id=None,
        run_target="Fastlane@1.0",
        stages=(),
        metadata=MetadataV2(schema_version="effective-ir-v2/1.0"),
        persona=PersonaMetadataV2(persona_id="persona.root@1.0", policy_version="v1", scope="analysis"),
        capability=CapabilityMetadataV2(capability_id="persona.fastlane.capability", provider_candidates=("builtin",)),
        distributed=DistributedLineageV2(
            partition_key="partition.fast",
            lease_key="lease.fast",
            commit_key="commit.fast",
            reconcile_key="reconcile.fast",
            replay_collector="collector.fast",
        ),
        determinism=DeterminismMetadataV2(
            profile_id="persona.fastlane.det",
            ordering_profile="source-order+lexical",
            canonicalization_version="1.0",
            replay_mode="strict",
        ),
    )


def _fastlane_effective_ir() -> EffectiveScenaIRv2:
    return EffectiveScenaIRv2(
        name="PersonaFastlane",
        version="1.0",
        entry_stage_id=None,
        run_target="Fastlane@1.0",
        stages=(),
        metadata=MetadataV2(schema_version="effective-ir-v2/1.0"),
        persona=PersonaMetadataV2(persona_id="persona.root@1.0", policy_version="v1", scope="analysis"),
        capability=CapabilityMetadataV2(capability_id="persona.fastlane.capability", provider_candidates=("builtin",)),
        distributed=DistributedLineageV2(
            partition_key="partition.fast",
            lease_key="lease.fast",
            commit_key="commit.fast",
            reconcile_key="reconcile.fast",
            replay_collector="collector.fast",
        ),
        determinism=DeterminismMetadataV2(
            profile_id="persona.fastlane.det",
            ordering_profile="source-order+lexical",
            canonicalization_version="1.0",
            replay_mode="strict",
        ),
    )


def test_fastlane_contract_critical_persona_case() -> None:
    engine = PersonaCapabilityResolutionEngine()
    graph = _fastlane_graph()
    scena_invocations = (
        {"id": "invoke_search", "kind": "tool", "target": "search", "capability_id": "tool.search"},
    )
    distributed = {
        "partition_key": "partition.fast",
        "lease_key": "lease.fast",
        "commit_key": "commit.fast",
        "reconcile_key": "reconcile.fast",
        "replay_collector": "collector.fast",
    }

    inferred = engine.infer_capabilities(
        persona_metadata={"capability": {"capabilities": ["tool.search"]}},
        scena_invocations=scena_invocations,
        ir_v2=_fastlane_ir(),
        effective_ir_v2=_fastlane_effective_ir(),
        distributed_metadata=distributed,
    )
    resolution = engine.resolve_capabilities(
        graph=graph,
        source_persona_id="persona.root@1.0",
        context_metadata={"domain": "finance"},
        inferred=inferred,
    )
    bindings = engine.build_bindings(
        resolution=resolution,
        scena_invocations=scena_invocations,
        ir_v2=_fastlane_ir(),
        effective_ir_v2=_fastlane_effective_ir(),
    )

    report = enforce_persona_semantic_safety(
        graph=graph,
        source_persona_id="persona.root@1.0",
        inferred=inferred,
        resolution=resolution,
        bindings=bindings,
        scena_invocations=scena_invocations,
        ir_v2=_fastlane_ir(),
        effective_ir_v2=_fastlane_effective_ir(),
        distributed_metadata=distributed,
    )

    assert report.summary["total"] == 0
    assert resolution.resolved_persona_id == "persona.finance@1.0"
    assert bindings.ir_v2_binding["capability"]["capability_id"] == "persona.fastlane.capability"
    assert bindings.ir_v2_binding["capability"]["provider_candidates"] == ["builtin"]


def test_fastlane_repeat_digest_stability() -> None:
    graph = _fastlane_graph()
    report_a = enforce_persona_semantic_safety(graph=graph, source_persona_id="persona.root@1.0", distributed_metadata={})
    report_b = enforce_persona_semantic_safety(graph=graph, source_persona_id="persona.root@1.0", distributed_metadata={})
    assert report_a.summary["digest"] == report_b.summary["digest"]
    assert report_a.diagnostics == report_b.diagnostics
