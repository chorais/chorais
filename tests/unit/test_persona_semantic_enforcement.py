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
    CapabilityBindings,
    PersonaCapabilityResolutionEngine,
    PersonaRouteEdge,
    PersonaRouteNode,
    PersonaRoutingGraph,
    enforce_persona_semantic_safety,
)


def _graph() -> PersonaRoutingGraph:
    return PersonaRoutingGraph(
        nodes=(
            PersonaRouteNode(
                persona_id="persona.root@1.0",
                capabilities=("memory.session", "tool.search"),
                metadata={"persona": {"scope": "analysis"}},
            ),
            PersonaRouteNode(
                persona_id="persona.finance@1.0",
                capabilities=("tool.risk",),
                metadata={"persona": {"scope": "finance"}},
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
        ),
    )


def _ir_v2() -> ScenaIRv2:
    return ScenaIRv2(
        name="SafetyFlow",
        version="1.0",
        entry_stage_id=None,
        run_target="Flow@1.0",
        stages=(),
        metadata=MetadataV2(schema_version="effective-ir-v2/1.0"),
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


def _effective_ir_v2() -> EffectiveScenaIRv2:
    return EffectiveScenaIRv2(
        name="SafetyFlow",
        version="1.0",
        entry_stage_id=None,
        run_target="Flow@1.0",
        stages=(),
        metadata=MetadataV2(schema_version="effective-ir-v2/1.0"),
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


class TestPersonaSemanticEnforcement(unittest.TestCase):
    def test_valid_inputs_produce_no_diagnostics(self) -> None:
        engine = PersonaCapabilityResolutionEngine()
        graph = _graph()
        scena_invocations = (
            {"id": "a", "kind": "memory", "target": "session", "capability_id": "memory.session"},
            {"id": "b", "kind": "tool", "target": "search", "capability_id": "tool.search"},
        )
        inferred = engine.infer_capabilities(
            persona_metadata={"capability": {"capabilities": ["tool.search"]}},
            scena_invocations=scena_invocations,
            ir_v2=_ir_v2(),
            effective_ir_v2=_effective_ir_v2(),
            distributed_metadata={"required_capabilities": ["tool.risk"]},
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
            ir_v2=_ir_v2(),
            effective_ir_v2=_effective_ir_v2(),
        )

        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            inferred=inferred,
            resolution=resolution,
            bindings=bindings,
            scena_invocations=scena_invocations,
            ir_v2=_ir_v2(),
            effective_ir_v2=_effective_ir_v2(),
            distributed_metadata={
                "partition_key": "p",
                "lease_key": "l",
                "commit_key": "c",
                "reconcile_key": "r",
                "replay_collector": "rc",
            },
        )

        self.assertEqual(report.summary["total"], 0)
        self.assertEqual(report.diagnostics, ())

    def test_routing_and_lineage_violations_are_reported(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(
                PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.search",), metadata={"persona": {"scope": "a"}}),
                PersonaRouteNode(persona_id="persona.dead@1.0", capabilities=("tool.dead",), metadata={"persona": {"scope": "b"}}),
            ),
            edges=(
                PersonaRouteEdge(
                    edge_id="edge.bad",
                    from_persona_id="persona.root@1.0",
                    to_persona_id="persona.ghost@1.0",
                    precedence=1,
                ),
            ),
        )

        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            distributed_metadata={},
        )

        codes = {item.code for item in report.diagnostics}
        self.assertIn("E-PSAF-ROUTING-INVALID-TARGET", codes)
        self.assertIn("E-PSAF-ROUTING-UNREACHABLE-NODE", codes)
        self.assertIn("E-PSAF-DIST-MISSING-KEY", codes)

    def test_binding_and_compatibility_violations_are_reported(self) -> None:
        engine = PersonaCapabilityResolutionEngine()
        graph = _graph()
        scena_invocations = ({"id": "a", "kind": "tool", "target": "search", "capability_id": "tool.search"},)
        inferred = engine.infer_capabilities(
            persona_metadata={"capability": {"capability_id": ["tool.search"]}},
            scena_invocations=scena_invocations,
            ir_v2=None,
            effective_ir_v2=None,
            distributed_metadata=None,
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
            ir_v2=_ir_v2(),
            effective_ir_v2=_effective_ir_v2(),
        )

        broken_bindings = CapabilityBindings(
            persona_binding={
                "persona_id": "persona.other@1.0",
                "lineage_digest": "broken",
                "capability_ids": ["tool.unknown"],
            },
            scena_binding={
                "invocation_bindings": [{"invocation_id": "a", "capability_id": "tool.unknown"}],
            },
            ir_v2_binding={
                "capability": {"capability_id": "tool.unknown", "provider_candidates": []},
                "extra": {"lineage": {"lineage_digest": "broken"}},
            },
        )

        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            inferred=inferred,
            resolution=resolution,
            bindings=broken_bindings,
            scena_invocations=scena_invocations,
            forbidden_persona_capabilities=(("persona.finance@1.0", "tool.risk"),),
            distributed_metadata={
                "partition_key": "p",
                "lease_key": "l",
                "commit_key": "c",
                "reconcile_key": "r",
                "replay_collector": "rc",
            },
        )

        codes = {item.code for item in report.diagnostics}
        self.assertIn("E-PSAF-BIND-PERSONA-ID", codes)
        self.assertIn("E-PSAF-BIND-SCENA-CAPABILITY", codes)
        self.assertIn("E-PSAF-BIND-IR-CAPABILITY-ID", codes)
        self.assertIn("E-PSAF-COMPAT-FORBIDDEN-COMBINATION", codes)

    def test_diagnostics_are_deterministic(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=(), metadata={}),),
            edges=(),
        )
        first = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            distributed_metadata={},
        )
        second = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            distributed_metadata={},
        )
        self.assertEqual(first.diagnostics, second.diagnostics)
        self.assertEqual(first.summary["digest"], second.summary["digest"])


if __name__ == "__main__":
    unittest.main()
