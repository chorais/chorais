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


def _golden_graph() -> PersonaRoutingGraph:
    return PersonaRoutingGraph(
        nodes=(
            PersonaRouteNode(
                persona_id="persona.root@1.0",
                capabilities=("memory.session", "tool.search"),
                metadata={"persona": {"scope": "analysis"}, "tier": "root"},
            ),
            PersonaRouteNode(
                persona_id="persona.finance@1.0",
                capabilities=("tool.risk",),
                metadata={"persona": {"scope": "finance"}, "tier": "domain"},
            ),
            PersonaRouteNode(
                persona_id="persona.finance.advanced@1.0",
                capabilities=("tool.portfolio",),
                metadata={"persona": {"scope": "finance"}, "tier": "advanced"},
            ),
            PersonaRouteNode(
                persona_id="persona.general@1.0",
                capabilities=("tool.summary",),
                metadata={"persona": {"scope": "general"}, "tier": "domain"},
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
                edge_id="edge.finance.advanced",
                from_persona_id="persona.finance@1.0",
                to_persona_id="persona.finance.advanced@1.0",
                precedence=5,
                match_all={"risk_profile": "advanced"},
                capability_add=("tool.hedge",),
                metadata_delta={"risk_route": "advanced"},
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


def _golden_ir() -> ScenaIRv2:
    return ScenaIRv2(
        name="PersonaGoldenFlow",
        version="1.0",
        entry_stage_id=None,
        run_target="PersonaGolden@1.0",
        stages=(),
        metadata=MetadataV2(schema_version="effective-ir-v2/1.0"),
        persona=PersonaMetadataV2(persona_id="persona.root@1.0", policy_version="v1", scope="analysis"),
        capability=CapabilityMetadataV2(capability_id="persona.golden.capability", provider_candidates=("builtin", "openai")),
        distributed=DistributedLineageV2(
            partition_key="partition.alpha",
            lease_key="lease.alpha",
            commit_key="commit.alpha",
            reconcile_key="reconcile.alpha",
            replay_collector="collector.alpha",
        ),
        determinism=DeterminismMetadataV2(
            profile_id="persona.det.v1",
            ordering_profile="source-order+lexical",
            canonicalization_version="1.0",
            replay_mode="strict",
        ),
    )


def _golden_effective_ir() -> EffectiveScenaIRv2:
    return EffectiveScenaIRv2(
        name="PersonaGoldenFlow",
        version="1.0",
        entry_stage_id=None,
        run_target="PersonaGolden@1.0",
        stages=(),
        metadata=MetadataV2(schema_version="effective-ir-v2/1.0"),
        persona=PersonaMetadataV2(persona_id="persona.root@1.0", policy_version="v1", scope="analysis"),
        capability=CapabilityMetadataV2(capability_id="persona.golden.capability", provider_candidates=("builtin", "openai")),
        distributed=DistributedLineageV2(
            partition_key="partition.alpha",
            lease_key="lease.alpha",
            commit_key="commit.alpha",
            reconcile_key="reconcile.alpha",
            replay_collector="collector.alpha",
        ),
        determinism=DeterminismMetadataV2(
            profile_id="persona.det.v1",
            ordering_profile="source-order+lexical",
            canonicalization_version="1.0",
            replay_mode="strict",
        ),
    )


class TestPersonaVerificationGolden(unittest.TestCase):
    def test_golden_multi_node_routing_capability_and_safety(self) -> None:
        engine = PersonaCapabilityResolutionEngine()
        graph = _golden_graph()
        scena_invocations = (
            {"id": "invoke_memory", "kind": "memory", "target": "session", "capability_id": "memory.session"},
            {"id": "invoke_risk", "kind": "tool", "target": "risk", "capability_id": "tool.risk"},
            {"id": "invoke_portfolio", "kind": "tool", "target": "portfolio", "capability_id": "tool.portfolio"},
        )
        distributed = {
            "partition_key": "partition.alpha",
            "lease_key": "lease.alpha",
            "commit_key": "commit.alpha",
            "reconcile_key": "reconcile.alpha",
            "replay_collector": "collector.alpha",
            "required_capabilities": ["tool.risk"],
        }

        inferred = engine.infer_capabilities(
            persona_metadata={"capability": {"capabilities": ["tool.risk", "tool.portfolio"]}},
            scena_invocations=scena_invocations,
            ir_v2=_golden_ir(),
            effective_ir_v2=_golden_effective_ir(),
            distributed_metadata=distributed,
        )
        resolution = engine.resolve_capabilities(
            graph=graph,
            source_persona_id="persona.root@1.0",
            context_metadata={"domain": "finance", "risk_profile": "advanced"},
            inferred=inferred,
        )
        bindings = engine.build_bindings(
            resolution=resolution,
            scena_invocations=scena_invocations,
            ir_v2=_golden_ir(),
            effective_ir_v2=_golden_effective_ir(),
        )

        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            inferred=inferred,
            resolution=resolution,
            bindings=bindings,
            scena_invocations=scena_invocations,
            ir_v2=_golden_ir(),
            effective_ir_v2=_golden_effective_ir(),
            distributed_metadata=distributed,
        )

        self.assertEqual(resolution.resolved_persona_id, "persona.finance.advanced@1.0")
        self.assertEqual(
            resolution.lineage.persona_path,
            ("persona.root@1.0", "persona.finance@1.0", "persona.finance.advanced@1.0"),
        )
        self.assertEqual(report.summary["total"], 0)
        self.assertEqual(report.diagnostics, ())

        invocation_bindings = bindings.scena_binding["invocation_bindings"]
        self.assertEqual([entry["invocation_id"] for entry in invocation_bindings], ["invoke_memory", "invoke_portfolio", "invoke_risk"])
        self.assertEqual(bindings.ir_v2_binding["capability"]["capability_id"], "persona.golden.capability")
        self.assertEqual(bindings.ir_v2_binding["capability"]["provider_candidates"], ["builtin", "openai"])

    def test_golden_deterministic_repeat_equivalence(self) -> None:
        engine = PersonaCapabilityResolutionEngine()
        graph = _golden_graph()
        scena_invocations = (
            {"id": "invoke_memory", "kind": "memory", "target": "session", "capability_id": "memory.session"},
            {"id": "invoke_risk", "kind": "tool", "target": "risk", "capability_id": "tool.risk"},
        )
        distributed = {
            "partition_key": "partition.alpha",
            "lease_key": "lease.alpha",
            "commit_key": "commit.alpha",
            "reconcile_key": "reconcile.alpha",
            "replay_collector": "collector.alpha",
            "required_capabilities": ["tool.risk"],
        }

        def _run_once() -> tuple[str, str, str]:
            inferred = engine.infer_capabilities(
                persona_metadata={"capability": {"capabilities": ["tool.risk"]}},
                scena_invocations=scena_invocations,
                ir_v2=_golden_ir(),
                effective_ir_v2=_golden_effective_ir(),
                distributed_metadata=distributed,
            )
            resolution = engine.resolve_capabilities(
                graph=graph,
                source_persona_id="persona.root@1.0",
                context_metadata={"domain": "finance", "risk_profile": "advanced"},
                inferred=inferred,
            )
            bindings = engine.build_bindings(
                resolution=resolution,
                scena_invocations=scena_invocations,
                ir_v2=_golden_ir(),
                effective_ir_v2=_golden_effective_ir(),
            )
            report = enforce_persona_semantic_safety(
                graph=graph,
                source_persona_id="persona.root@1.0",
                inferred=inferred,
                resolution=resolution,
                bindings=bindings,
                scena_invocations=scena_invocations,
                ir_v2=_golden_ir(),
                effective_ir_v2=_golden_effective_ir(),
                distributed_metadata=distributed,
            )
            return (
                resolution.lineage.lineage_digest,
                str(bindings.ir_v2_binding),
                str(report.summary["digest"]),
            )

        first = _run_once()
        second = _run_once()
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
