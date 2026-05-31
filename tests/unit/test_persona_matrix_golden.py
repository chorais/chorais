from __future__ import annotations

import unittest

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


CASE_TO_DESIGN_DOCS = {
    "G1": ["routing:2.1", "safety:2"],
    "G2": ["routing:2.3", "routing:6"],
    "G3": ["capability:3", "capability:5"],
    "G4": ["capability:3", "capability:8"],
    "G5": ["routing:3.3", "capability:2.4"],
    "G6": ["safety:7", "capability:6"],
    "G7": ["routing:8", "capability:9", "safety:3"],
}


def _ir(name: str, cap_id: str, providers: tuple[str, ...], distributed_suffix: str) -> ScenaIRv2:
    return ScenaIRv2(
        name=name,
        version="1.0",
        entry_stage_id=None,
        run_target=f"{name}@1.0",
        stages=(),
        metadata=MetadataV2(schema_version="effective-ir-v2/1.0"),
        persona=PersonaMetadataV2(persona_id="persona.root@1.0", policy_version="v1", scope="analysis"),
        capability=CapabilityMetadataV2(capability_id=cap_id, provider_candidates=providers),
        distributed=DistributedLineageV2(
            partition_key=f"partition.{distributed_suffix}",
            lease_key=f"lease.{distributed_suffix}",
            commit_key=f"commit.{distributed_suffix}",
            reconcile_key=f"reconcile.{distributed_suffix}",
            replay_collector=f"collector.{distributed_suffix}",
        ),
        determinism=DeterminismMetadataV2(
            profile_id="persona.matrix.det.v1",
            ordering_profile="source-order+lexical",
            canonicalization_version="1.0",
            replay_mode="strict",
        ),
    )


def _effective_ir(name: str, cap_id: str, providers: tuple[str, ...], distributed_suffix: str) -> EffectiveScenaIRv2:
    return EffectiveScenaIRv2(
        name=name,
        version="1.0",
        entry_stage_id=None,
        run_target=f"{name}@1.0",
        stages=(),
        metadata=MetadataV2(schema_version="effective-ir-v2/1.0"),
        persona=PersonaMetadataV2(persona_id="persona.root@1.0", policy_version="v1", scope="analysis"),
        capability=CapabilityMetadataV2(capability_id=cap_id, provider_candidates=providers),
        distributed=DistributedLineageV2(
            partition_key=f"partition.{distributed_suffix}",
            lease_key=f"lease.{distributed_suffix}",
            commit_key=f"commit.{distributed_suffix}",
            reconcile_key=f"reconcile.{distributed_suffix}",
            replay_collector=f"collector.{distributed_suffix}",
        ),
        determinism=DeterminismMetadataV2(
            profile_id="persona.matrix.det.v1",
            ordering_profile="source-order+lexical",
            canonicalization_version="1.0",
            replay_mode="strict",
        ),
    )


def _distributed(suffix: str, required: tuple[str, ...] = ()) -> dict[str, object]:
    return {
        "partition_key": f"partition.{suffix}",
        "lease_key": f"lease.{suffix}",
        "commit_key": f"commit.{suffix}",
        "reconcile_key": f"reconcile.{suffix}",
        "replay_collector": f"collector.{suffix}",
        "required_capabilities": list(required),
    }


def _run_golden_case(
    *,
    graph: PersonaRoutingGraph,
    source_persona_id: str,
    context_metadata: dict[str, object],
    persona_metadata: dict[str, object],
    scena_invocations: tuple[dict[str, object], ...],
    ir_v2: ScenaIRv2,
    effective_ir_v2: EffectiveScenaIRv2,
    distributed_metadata: dict[str, object],
) -> tuple[tuple[str, ...], str, object]:
    engine = PersonaCapabilityResolutionEngine()
    inferred = engine.infer_capabilities(
        persona_metadata=persona_metadata,
        scena_invocations=scena_invocations,
        ir_v2=ir_v2,
        effective_ir_v2=effective_ir_v2,
        distributed_metadata=distributed_metadata,
    )
    resolution = engine.resolve_capabilities(
        graph=graph,
        source_persona_id=source_persona_id,
        context_metadata=context_metadata,
        inferred=inferred,
    )
    bindings = engine.build_bindings(
        resolution=resolution,
        scena_invocations=scena_invocations,
        ir_v2=ir_v2,
        effective_ir_v2=effective_ir_v2,
    )
    report = enforce_persona_semantic_safety(
        graph=graph,
        source_persona_id=source_persona_id,
        inferred=inferred,
        resolution=resolution,
        bindings=bindings,
        scena_invocations=scena_invocations,
        ir_v2=ir_v2,
        effective_ir_v2=effective_ir_v2,
        distributed_metadata=distributed_metadata,
    )
    return (
        tuple(item.identity.capability_id for item in resolution.ordered_capabilities),
        resolution.lineage.lineage_digest,
        report,
    )


class TestPersonaMatrixGolden(unittest.TestCase):
    def test_g1_minimal_valid_persona_graph(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.search",), metadata={"persona": {"scope": "analysis"}}),),
            edges=(),
        )
        caps, digest, report = _run_golden_case(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={},
            persona_metadata={"capability": {"capabilities": ["tool.search"]}},
            scena_invocations=({"id": "invoke", "kind": "tool", "target": "search", "capability_id": "tool.search"},),
            ir_v2=_ir("G1", "persona.matrix.g1", ("builtin",), "g1"),
            effective_ir_v2=_effective_ir("G1", "persona.matrix.g1", ("builtin",), "g1"),
            distributed_metadata=_distributed("g1"),
        )
        self.assertEqual(caps, ("persona.matrix.g1", "tool.search"))
        self.assertTrue(digest)
        self.assertEqual(report.summary["total"], 0)

    def test_g2_multi_node_routing_deterministic_ordering(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(
                PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.root",), metadata={"persona": {"scope": "root"}}),
                PersonaRouteNode(persona_id="persona.a@1.0", capabilities=("tool.a",), metadata={"persona": {"scope": "a"}}),
                PersonaRouteNode(persona_id="persona.b@1.0", capabilities=("tool.b",), metadata={"persona": {"scope": "b"}}),
            ),
            edges=(
                PersonaRouteEdge(edge_id="edge.b", from_persona_id="persona.root@1.0", to_persona_id="persona.b@1.0", precedence=10, match_all={"domain": "x"}),
                PersonaRouteEdge(edge_id="edge.a", from_persona_id="persona.root@1.0", to_persona_id="persona.a@1.0", precedence=10, match_all={"domain": "x"}),
            ),
        )
        first = _run_golden_case(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={"domain": "x"},
            persona_metadata={"capability": {"capabilities": ["tool.root"]}},
            scena_invocations=({"id": "invoke", "kind": "tool", "target": "root", "capability_id": "tool.root"},),
            ir_v2=_ir("G2", "persona.matrix.g2", ("builtin",), "g2"),
            effective_ir_v2=_effective_ir("G2", "persona.matrix.g2", ("builtin",), "g2"),
            distributed_metadata=_distributed("g2"),
        )
        second = _run_golden_case(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={"domain": "x"},
            persona_metadata={"capability": {"capabilities": ["tool.root"]}},
            scena_invocations=({"id": "invoke", "kind": "tool", "target": "root", "capability_id": "tool.root"},),
            ir_v2=_ir("G2", "persona.matrix.g2", ("builtin",), "g2"),
            effective_ir_v2=_effective_ir("G2", "persona.matrix.g2", ("builtin",), "g2"),
            distributed_metadata=_distributed("g2"),
        )
        self.assertEqual(first, second)
        self.assertEqual(first[2].summary["total"], 0)

    def test_g3_capability_inference_from_metadata(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=(), metadata={"persona": {"scope": "analysis"}}),),
            edges=(),
        )
        caps, _, report = _run_golden_case(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={},
            persona_metadata={"capability": {"capabilities": ["tool.search", "memory.session"]}},
            scena_invocations=(),
            ir_v2=_ir("G3", "persona.matrix.g3", ("builtin",), "g3"),
            effective_ir_v2=_effective_ir("G3", "persona.matrix.g3", ("builtin",), "g3"),
            distributed_metadata=_distributed("g3"),
        )
        self.assertIn("tool.search", caps)
        self.assertIn("memory.session", caps)
        self.assertEqual(report.summary["total"], 0)

    def test_g4_capability_resolution_from_scena_invocation(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=(), metadata={"persona": {"scope": "analysis"}}),),
            edges=(),
        )
        caps, _, report = _run_golden_case(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={},
            persona_metadata={"capability": {"capabilities": []}},
            scena_invocations=(
                {"id": "i1", "kind": "tool", "target": "search"},
                {"id": "i2", "kind": "memory", "target": "session"},
            ),
            ir_v2=_ir("G4", "persona.matrix.g4", ("builtin",), "g4"),
            effective_ir_v2=_effective_ir("G4", "persona.matrix.g4", ("builtin",), "g4"),
            distributed_metadata=_distributed("g4"),
        )
        self.assertIn("tool.search", caps)
        self.assertIn("memory.session", caps)
        self.assertEqual(report.summary["total"], 0)

    def test_g5_inheritance_and_capability_inheritance(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(
                PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.base",), metadata={"persona": {"scope": "base"}}),
                PersonaRouteNode(persona_id="persona.child@1.0", capabilities=("tool.child",), metadata={"persona": {"scope": "child"}}),
            ),
            edges=(
                PersonaRouteEdge(
                    edge_id="edge.child",
                    from_persona_id="persona.root@1.0",
                    to_persona_id="persona.child@1.0",
                    precedence=1,
                    match_all={"domain": "child"},
                    capability_add=("tool.edge",),
                ),
            ),
        )
        caps, _, report = _run_golden_case(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={"domain": "child"},
            persona_metadata={"capability": {"capabilities": ["tool.meta"]}},
            scena_invocations=(),
            ir_v2=_ir("G5", "persona.matrix.g5", ("builtin",), "g5"),
            effective_ir_v2=_effective_ir("G5", "persona.matrix.g5", ("builtin",), "g5"),
            distributed_metadata=_distributed("g5"),
        )
        self.assertTrue({"tool.base", "tool.child", "tool.edge", "tool.meta"}.issubset(set(caps)))
        self.assertEqual(report.summary["total"], 0)

    def test_g6_distributed_persona_metadata_propagation(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.search",), metadata={"persona": {"scope": "analysis"}}),),
            edges=(),
        )
        distributed = _distributed("g6", ("tool.search",))
        caps, _, report = _run_golden_case(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={},
            persona_metadata={"capability": {"capabilities": ["tool.search"]}},
            scena_invocations=({"id": "invoke", "kind": "tool", "target": "search", "capability_id": "tool.search"},),
            ir_v2=_ir("G6", "persona.matrix.g6", ("builtin", "openai"), "g6"),
            effective_ir_v2=_effective_ir("G6", "persona.matrix.g6", ("builtin", "openai"), "g6"),
            distributed_metadata=distributed,
        )
        self.assertIn("tool.search", caps)
        self.assertEqual(report.summary["total"], 0)

    def test_g7_full_integration_persona_to_scena_to_ir_to_effective(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(
                PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.search",), metadata={"persona": {"scope": "analysis"}}),
                PersonaRouteNode(persona_id="persona.integration@1.0", capabilities=("tool.integrate",), metadata={"persona": {"scope": "integration"}}),
            ),
            edges=(
                PersonaRouteEdge(edge_id="edge.integration", from_persona_id="persona.root@1.0", to_persona_id="persona.integration@1.0", precedence=1, match_all={"mode": "integration"}),
            ),
        )
        caps, lineage_digest, report = _run_golden_case(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={"mode": "integration"},
            persona_metadata={"capability": {"capabilities": ["tool.search"]}},
            scena_invocations=(
                {"id": "invoke_search", "kind": "tool", "target": "search", "capability_id": "tool.search"},
                {"id": "invoke_integrate", "kind": "tool", "target": "integrate", "capability_id": "tool.integrate"},
            ),
            ir_v2=_ir("G7", "persona.matrix.g7", ("builtin", "openai"), "g7"),
            effective_ir_v2=_effective_ir("G7", "persona.matrix.g7", ("builtin", "openai"), "g7"),
            distributed_metadata=_distributed("g7", ("tool.integrate",)),
        )
        self.assertIn("tool.search", caps)
        self.assertIn("tool.integrate", caps)
        self.assertTrue(lineage_digest)
        self.assertEqual(report.summary["total"], 0)

    def test_design_doc_traceability_map_complete(self) -> None:
        self.assertEqual(sorted(CASE_TO_DESIGN_DOCS.keys()), ["G1", "G2", "G3", "G4", "G5", "G6", "G7"])


if __name__ == "__main__":
    unittest.main()
