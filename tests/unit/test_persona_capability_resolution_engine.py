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
)


def _sample_graph() -> PersonaRoutingGraph:
    return PersonaRoutingGraph(
        nodes=(
            PersonaRouteNode(
                persona_id="persona.root@1.0",
                capabilities=("tool.search", "memory.session"),
                metadata={"persona": {"scope": "analysis"}},
            ),
            PersonaRouteNode(
                persona_id="persona.finance@1.0",
                capabilities=("tool.risk",),
                metadata={"domain": "finance"},
            ),
            PersonaRouteNode(
                persona_id="persona.general@1.0",
                capabilities=("tool.summary",),
                metadata={"domain": "general"},
            ),
        ),
        edges=(
            PersonaRouteEdge(
                edge_id="edge.finance",
                from_persona_id="persona.root@1.0",
                to_persona_id="persona.finance@1.0",
                precedence=10,
                match_all={"domain": "finance"},
                capability_add=("tool.forecast",),
                metadata_delta={"route": "finance"},
            ),
            PersonaRouteEdge(
                edge_id="edge.general",
                from_persona_id="persona.root@1.0",
                to_persona_id="persona.general@1.0",
                precedence=20,
                match_all={"domain": "general"},
                capability_add=("tool.explain",),
                metadata_delta={"route": "general"},
            ),
        ),
    )


def _sample_ir_v2() -> ScenaIRv2:
    return ScenaIRv2(
        name="CapabilityFlow",
        version="1.0",
        entry_stage_id=None,
        run_target="Flow@1.0",
        stages=(),
        metadata=MetadataV2(schema_version="effective-ir-v2/1.0", extra={"distributed": {"capability_hints": ["tool.search"]}}),
        persona=PersonaMetadataV2(persona_id="persona.root@1.0", policy_version="v1", scope="analysis"),
        capability=CapabilityMetadataV2(capability_id="compile.capability.flow", provider_candidates=("builtin", "openai")),
        distributed=DistributedLineageV2(
            partition_key="p",
            lease_key="l",
            commit_key="c",
            reconcile_key="r",
            replay_collector="rc",
        ),
        determinism=DeterminismMetadataV2(
            profile_id="det.v1",
            ordering_profile="source-order+lexical",
            canonicalization_version="1.0",
            replay_mode="strict",
        ),
    )


def _sample_effective_ir_v2() -> EffectiveScenaIRv2:
    return EffectiveScenaIRv2(
        name="CapabilityFlow",
        version="1.0",
        entry_stage_id=None,
        run_target="Flow@1.0",
        stages=(),
        metadata=MetadataV2(schema_version="effective-ir-v2/1.0", extra={"distributed": {"capability_hints": ["memory.session"]}}),
        persona=PersonaMetadataV2(persona_id="persona.root@1.0", policy_version="v1", scope="analysis"),
        capability=CapabilityMetadataV2(capability_id="compile.capability.flow.effective", provider_candidates=("openai", "builtin")),
        distributed=DistributedLineageV2(
            partition_key="p",
            lease_key="l",
            commit_key="c",
            reconcile_key="r",
            replay_collector="rc",
        ),
        determinism=DeterminismMetadataV2(
            profile_id="det.v1",
            ordering_profile="source-order+lexical",
            canonicalization_version="1.0",
            replay_mode="strict",
        ),
    )


class TestPersonaCapabilityResolutionEngine(unittest.TestCase):
    def test_inference_is_deterministic_and_multi_surface(self) -> None:
        engine = PersonaCapabilityResolutionEngine()

        inferred_first = engine.infer_capabilities(
            persona_metadata={"capability": {"capabilities": ["tool.search", "memory.session"]}},
            scena_invocations=(
                {"id": "2", "kind": "tool", "target": "search"},
                {"id": "1", "kind": "memory", "target": "session", "capability_id": "memory.session"},
            ),
            ir_v2=_sample_ir_v2(),
            effective_ir_v2=_sample_effective_ir_v2(),
            distributed_metadata={"required_capabilities": ["tool.risk"]},
        )
        inferred_second = engine.infer_capabilities(
            persona_metadata={"capability": {"capabilities": ["memory.session", "tool.search"]}},
            scena_invocations=(
                {"id": "1", "kind": "memory", "target": "session", "capability_id": "memory.session"},
                {"id": "2", "kind": "tool", "target": "search"},
            ),
            ir_v2=_sample_ir_v2(),
            effective_ir_v2=_sample_effective_ir_v2(),
            distributed_metadata={"required_capabilities": ["tool.risk"]},
        )

        self.assertEqual(inferred_first, inferred_second)
        self.assertTrue(any(item.source == "persona.metadata" for item in inferred_first))
        self.assertTrue(any(item.source == "scena.invocation" for item in inferred_first))
        self.assertTrue(any(item.source == "ir_v2.capability" for item in inferred_first))
        self.assertTrue(any(item.source == "effective_ir_v2.capability" for item in inferred_first))
        self.assertTrue(any(item.source == "distributed.metadata" for item in inferred_first))

    def test_resolution_preserves_lineage_and_metadata(self) -> None:
        engine = PersonaCapabilityResolutionEngine()
        inferred = engine.infer_capabilities(
            persona_metadata={"capability": {"capability_id": ["tool.risk"]}},
            scena_invocations=(),
            ir_v2=None,
            effective_ir_v2=None,
            distributed_metadata=None,
        )

        resolution = engine.resolve_capabilities(
            graph=_sample_graph(),
            source_persona_id="persona.root@1.0",
            context_metadata={"domain": "finance"},
            inferred=inferred,
        )

        self.assertEqual(resolution.resolved_persona_id, "persona.finance@1.0")
        self.assertEqual(resolution.lineage.persona_path, ("persona.root@1.0", "persona.finance@1.0"))
        self.assertEqual(resolution.lineage.edge_path, ("edge.finance",))
        self.assertIn("tool.forecast", tuple(item.identity.capability_id for item in resolution.ordered_capabilities))
        self.assertEqual(resolution.metadata["route"], "finance")

    def test_binding_outputs_are_deterministic(self) -> None:
        engine = PersonaCapabilityResolutionEngine()
        graph = _sample_graph()
        scena_invocations = (
            {"id": "invoke_b", "kind": "tool", "target": "risk"},
            {"id": "invoke_a", "kind": "memory", "target": "session", "capability_id": "memory.session"},
        )

        first_resolution, first_bindings = engine.resolve(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={"domain": "finance"},
            persona_metadata={"capability": {"capabilities": ["tool.search"]}},
            scena_invocations=scena_invocations,
            ir_v2=_sample_ir_v2(),
            effective_ir_v2=_sample_effective_ir_v2(),
            distributed_metadata={"required_capabilities": ["tool.risk"]},
        )
        second_resolution, second_bindings = engine.resolve(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={"domain": "finance"},
            persona_metadata={"capability": {"capabilities": ["tool.search"]}},
            scena_invocations=tuple(reversed(scena_invocations)),
            ir_v2=_sample_ir_v2(),
            effective_ir_v2=_sample_effective_ir_v2(),
            distributed_metadata={"required_capabilities": ["tool.risk"]},
        )

        self.assertEqual(first_resolution, second_resolution)
        self.assertEqual(first_bindings, second_bindings)

        persona_binding = first_bindings.persona_binding
        scena_binding = first_bindings.scena_binding
        ir_binding = first_bindings.ir_v2_binding

        self.assertEqual(persona_binding["persona_id"], "persona.finance@1.0")
        self.assertEqual(
            [item["invocation_id"] for item in scena_binding["invocation_bindings"]],
            ["invoke_a", "invoke_b"],
        )
        self.assertEqual(ir_binding["capability"]["capability_id"], "compile.capability.flow.effective")
        self.assertEqual(ir_binding["capability"]["provider_candidates"], ["builtin", "openai"])


if __name__ == "__main__":
    unittest.main()
