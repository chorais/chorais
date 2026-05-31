from __future__ import annotations

from chorais.persona import (
    CapabilityBindings,
    CapabilityIdentity,
    CapabilityLineage,
    CapabilityRecord,
    CapabilityResolution,
    PersonaCapabilityResolutionEngine,
    PersonaRouteEdge,
    PersonaRouteNode,
    PersonaRoutingGraph,
    enforce_persona_semantic_safety,
)


CASE_TO_DESIGN_DOCS = {
    "F1": ["routing:2.1", "safety:2"],
    "F2": ["capability:4", "safety:3"],
    "F3": ["capability:7", "safety:4"],
    "F4": ["safety:7"],
    "F5": ["safety:8", "routing:6"],
}


def test_f1_minimal_valid_persona_node() -> None:
    graph = PersonaRoutingGraph(
        nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.search",), metadata={"persona": {"scope": "analysis"}}),),
        edges=(),
    )
    report = enforce_persona_semantic_safety(
        graph=graph,
        source_persona_id="persona.root@1.0",
        distributed_metadata={
            "partition_key": "p",
            "lease_key": "l",
            "commit_key": "c",
            "reconcile_key": "r",
            "replay_collector": "rc",
        },
    )
    assert report.summary["total"] == 0


def test_f2_minimal_capability_resolution() -> None:
    engine = PersonaCapabilityResolutionEngine()
    graph = PersonaRoutingGraph(
        nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.search",), metadata={"persona": {"scope": "analysis"}}),),
        edges=(),
    )
    inferred = engine.infer_capabilities(
        persona_metadata={"capability": {"capabilities": ["tool.search"]}},
        scena_invocations=(),
        ir_v2=None,
        effective_ir_v2=None,
        distributed_metadata=None,
    )
    resolution = engine.resolve_capabilities(
        graph=graph,
        source_persona_id="persona.root@1.0",
        context_metadata={},
        inferred=inferred,
    )
    assert tuple(item.identity.capability_id for item in resolution.ordered_capabilities) == ("tool.search",)


def test_f3_minimal_forbidden_capability() -> None:
    graph = PersonaRoutingGraph(
        nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.search",), metadata={"persona": {"scope": "analysis"}}),),
        edges=(),
    )
    lineage = CapabilityLineage(
        root_persona_id="persona.root@1.0",
        resolved_persona_id="persona.root@1.0",
        persona_path=("persona.root@1.0",),
        edge_path=(),
        capability_path=("tool.search",),
    )
    resolution = CapabilityResolution(
        root_persona_id="persona.root@1.0",
        resolved_persona_id="persona.root@1.0",
        ordered_capabilities=(CapabilityRecord(identity=CapabilityIdentity(capability_id="tool.search"), lineage=lineage, precedence=0),),
        lineage=lineage,
        metadata={"capability": {"resolved_count": 1, "resolved_ids": ["tool.search"]}, "lineage": {"lineage_digest": lineage.lineage_digest}},
    )
    report = enforce_persona_semantic_safety(
        graph=graph,
        source_persona_id="persona.root@1.0",
        resolution=resolution,
        forbidden_persona_capabilities=(("persona.root@1.0", "tool.search"),),
        distributed_metadata={
            "partition_key": "p",
            "lease_key": "l",
            "commit_key": "c",
            "reconcile_key": "r",
            "replay_collector": "rc",
        },
    )
    assert "E-PSAF-COMPAT-FORBIDDEN-COMBINATION" in {d.code for d in report.diagnostics}


def test_f4_minimal_distributed_metadata_check() -> None:
    graph = PersonaRoutingGraph(
        nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=(), metadata={"persona": {"scope": "analysis"}}),),
        edges=(),
    )
    report = enforce_persona_semantic_safety(
        graph=graph,
        source_persona_id="persona.root@1.0",
        distributed_metadata={"partition_key": "p"},
    )
    assert "E-PSAF-DIST-MISSING-KEY" in {d.code for d in report.diagnostics}


def test_f5_minimal_determinism_check() -> None:
    graph = PersonaRoutingGraph(
        nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=(), metadata={}),),
        edges=(),
    )
    first = enforce_persona_semantic_safety(graph=graph, source_persona_id="persona.root@1.0", distributed_metadata={})
    second = enforce_persona_semantic_safety(graph=graph, source_persona_id="persona.root@1.0", distributed_metadata={})
    assert first.summary["digest"] == second.summary["digest"]
    assert first.diagnostics == second.diagnostics


def test_fastlane_traceability_map_complete() -> None:
    assert sorted(CASE_TO_DESIGN_DOCS.keys()) == ["F1", "F2", "F3", "F4", "F5"]
