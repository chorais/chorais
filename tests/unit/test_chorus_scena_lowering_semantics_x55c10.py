from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import (
    ChorusEffectiveIR,
    ClusterEffectiveIR,
    AssemblyEffectiveIR,
    ListIR,
    MapIR,
    NormalizedGraph,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.runtime import (
    ChorusScenaLoweringCanonical,
    ChorusScenaLoweringSemantics,
    ChorusScenaLoweringValidationResult,
    build_chorus_canonical,
    build_chorus_scena_lowering_canonical,
    build_chorus_scena_lowering_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    detect_chorus_scena_metadata_concerns,
    draft_chorus_scena_dc_ticket,
    lower_chorus_to_scena_graph,
    validate_chorus_scena_lowering_semantics,
)


def _assembly(name: str, version: str) -> AssemblyEffectiveIR:
    return AssemblyEffectiveIR(
        name=name,
        version=version,
        description=None,
        metadata={},
        inputs={},
        outputs={},
        uses={},
        nodes={},
        graph=NormalizedGraph(
            nodes=[],
            edges=[],
            event_routes=[],
            error_routes=[],
            adjacency={},
            reverse_adjacency={},
        ),
        memory={},
        hooks={},
        signals={},
    )


def _persona_effective(name: str) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "context": MapIR(entries={"persona_tag": StringIR("analyst")}),
        },
    )


def _cluster_effective() -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name="ReviewCluster",
        version="1.0",
        fields={
            "personas": ListIR(items=[StringIR("Analyst@1.0")]),
            "context": MapIR(entries={"cluster_tag": StringIR("review")}),
        },
    )


def _chorus_effective(
    *,
    metadata_governance: MapIR | None = None,
    metadata_schedule: MapIR | None = None,
    metadata_context: MapIR | None = None,
    metadata_annotations: MapIR | None = None,
    metadata_expansions: MapIR | None = None,
    metadata_meta: MapIR | None = None,
) -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={"alpha": _assembly("AlphaPipeline", "1.0")},
        routing={
            "edges": ListIR(
                items=[MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")})]
            ),
        },
        providers={"default": StringIR("openai")},
        memory={"scope": StringIR("shared")},
        safety={"posture": StringIR("strict")},
        execution={"temperature": NumberIR(0.1), "max_tokens": NumberIR(256)},
        metadata={
            "governance": metadata_governance if metadata_governance is not None else MapIR(entries={"profile": StringIR("strict")}),
            "schedule": metadata_schedule if metadata_schedule is not None else MapIR(entries={}),
            "context": metadata_context if metadata_context is not None else MapIR(entries={"topic": StringIR("analysis")}),
            "expansions": metadata_expansions if metadata_expansions is not None else MapIR(entries={}),
            "annotations": metadata_annotations if metadata_annotations is not None else MapIR(entries={}),
            "meta": metadata_meta if metadata_meta is not None else MapIR(entries={"owner": StringIR("ops")}),
        },
        uses=[],
    )


def _build_canonical(chorus: ChorusEffectiveIR):
    persona_canonical = build_persona_canonical(
        _persona_effective("Analyst"),
        registries={"provider": {"openai": {}}},
    )
    cluster_canonical = build_cluster_canonical(
        _cluster_effective(),
        registries={"persona": {"Analyst@1.0": {}}},
    )
    return build_chorus_canonical(
        chorus,
        persona_members=["ask"],
        cluster_members=["review"],
        registries={
            "persona": {"ask": persona_canonical},
            "cluster": {"review": cluster_canonical},
            "governance": {"strict": {}},
        },
    )


def _registries() -> dict[str, dict]:
    return {
        "annotation": {
            "priority": {"scope": "scheduling", "effects": {"scheduling": {"priority": "normal"}}},
            "when": {"scope": "execution", "effects": {"execution": {"when": {}}}},
            "goto": {"scope": "routing", "effects": {"routing": {"goto": {}}}},
            "fallback": {"scope": "routing", "effects": {"routing": {"fallback": ""}}},
            "execution": {"scope": "execution", "effects": {"execution": {"settings": {}}}},
            "strict": {"scope": "safety", "effects": {"safety": {"posture": "strict"}}},
        },
        "metadata": {
            "annotation_allowed_targets": [
                "governance",
                "scheduling",
                "context",
                "expansions",
                "metadata",
                "routing",
                "execution",
                "safety",
                "providers",
                "memory",
            ]
        },
    }


class TestX55C10LoweringDeterminism(unittest.TestCase):
    def test_scena_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_scena_lowering_canonical(canonical)
        second = build_chorus_scena_lowering_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.scena_hash, second.scena_hash)

    def test_scena_hash_changes_with_annotation_change(self) -> None:
        first = build_chorus_scena_lowering_canonical(_build_canonical(_chorus_effective()))
        second = build_chorus_scena_lowering_canonical(
            _build_canonical(
                _chorus_effective(
                    metadata_annotations=MapIR(entries={"@priority": StringIR("7")}),
                )
            )
        )

        self.assertNotEqual(first.scena_hash, second.scena_hash)


class TestX55C10StageConstruction(unittest.TestCase):
    def test_one_stage_per_instance_alias(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_scena_lowering_semantics(canonical)
        stages = {stage["name"]: stage for stage in semantics.scena_graph["stages"]}

        self.assertIn("ask", stages)
        self.assertIn("review", stages)
        self.assertEqual(stages["ask"]["type"], "persona")
        self.assertEqual(stages["review"]["type"], "cluster")

    def test_stage_configs_include_lowered_surfaces(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"instances": MapIR(entries={"ask": ListIR(items=[StringIR("@execution(temperature=0.1)")])})}),
            )
        )
        semantics = build_chorus_scena_lowering_semantics(canonical)
        ask_stage = next(stage for stage in semantics.scena_graph["stages"] if stage["name"] == "ask")
        config = ask_stage["config"]

        self.assertIn("providers", config)
        self.assertIn("memory", config)
        self.assertIn("safety", config)
        self.assertIn("execution", config)
        self.assertIn("governance", config)
        self.assertIn("context", config)
        self.assertIn("metadata", config)


class TestX55C10TransitionConstruction(unittest.TestCase):
    def test_hard_edges_lower_to_goto_transitions(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_scena_lowering_semantics(canonical)
        transitions = semantics.scena_graph["transitions"]

        self.assertTrue(any(item["kind"] == "goto" for item in transitions))

    def test_annotation_edge_rules_lower_to_when_and_on_error(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "edges": MapIR(
                            entries={
                                "ask->review": ListIR(
                                    items=[
                                        StringIR("@when(output.ok)"),
                                        StringIR("@fallback(review)"),
                                    ]
                                )
                            }
                        )
                    }
                )
            )
        )
        semantics = build_chorus_scena_lowering_semantics(canonical)
        transitions = semantics.scena_graph["transitions"]

        self.assertTrue(any(item["kind"] == "when" for item in transitions))
        self.assertTrue(any(item["kind"] == "on_error" for item in transitions))


class TestX55C10SurfaceLowering(unittest.TestCase):
    def test_top_level_scena_graph_contains_required_sections(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_scena_lowering_semantics(canonical)
        scena_graph = semantics.scena_graph

        self.assertIn("providers", scena_graph)
        self.assertIn("memory", scena_graph)
        self.assertIn("safety", scena_graph)
        self.assertIn("execution", scena_graph)
        self.assertIn("allow", scena_graph)
        self.assertIn("deny", scena_graph)
        self.assertIn("metadata", scena_graph)
        self.assertIn("ingress_egress", scena_graph)

    def test_ingress_egress_are_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_scena_lowering_semantics(canonical)
        ingress_egress = semantics.scena_graph["ingress_egress"]

        self.assertIn("ingress", ingress_egress)
        self.assertIn("egress", ingress_egress)
        self.assertIn("ask", ingress_egress["ingress"])
        self.assertIn("review", ingress_egress["egress"])


class TestX55C10ErrorModelAndTypes(unittest.TestCase):
    def test_invalid_annotation_propagates_to_lowering_validation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@custom": StringIR("true")}),
            )
        )
        validation = validate_chorus_scena_lowering_semantics(canonical, registries=_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("not declared in annotation registry" in err for err in validation.errors))

    def test_invalid_edge_target_propagates_to_lowering_validation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "edges": MapIR(entries={"ask->review": ListIR(items=[StringIR("@goto(ghost)")])}),
                    }
                )
            )
        )
        validation = validate_chorus_scena_lowering_semantics(canonical, registries=_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("unknown alias 'ghost'" in err for err in validation.errors))

    def test_result_types_are_correct(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_scena_lowering_semantics(canonical)
        lowering = build_chorus_scena_lowering_canonical(canonical)
        semantics = build_chorus_scena_lowering_semantics(canonical)

        self.assertIsInstance(validation, ChorusScenaLoweringValidationResult)
        self.assertIsInstance(lowering, ChorusScenaLoweringCanonical)
        self.assertIsInstance(semantics, ChorusScenaLoweringSemantics)

    def test_builder_raises_on_invalid_lowering(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@custom": StringIR("true")}),
            )
        )

        with self.assertRaises(ChordIRError):
            build_chorus_scena_lowering_canonical(canonical, registries=_registries())


class TestX55C10BackwardCompatibility(unittest.TestCase):
    def test_existing_chorus_lowering_helper_still_works(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        scena = lower_chorus_to_scena_graph(canonical)
        self.assertEqual(scena["chorus_id"], canonical.chorus_id)

    def test_scena_lowering_does_not_mutate_canonical(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        before = canonical.to_dict()
        _ = build_chorus_scena_lowering_semantics(canonical)
        self.assertEqual(before, canonical.to_dict())


class TestX55C10MetadataAbuseDetection(unittest.TestCase):
    def test_detect_permissive_concerns_and_dc_ticket(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_schedule=MapIR(entries={"concurrency": MapIR(entries={"max_parallel": NumberIR(8)})}),
                metadata_annotations=MapIR(
                    entries={
                        "instances": MapIR(
                            entries={
                                "ask": ListIR(items=[StringIR("@priority(10)")]),
                                "review": ListIR(items=[StringIR("@priority(9)")]),
                            }
                        ),
                        "edges": MapIR(entries={"ask->review": ListIR(items=[StringIR("@when(output.ok)")])}),
                    }
                ),
            )
        )
        profile = validate_chorus_scena_lowering_semantics(canonical).lowering_profile
        concerns = detect_chorus_scena_metadata_concerns(canonical, profile)
        draft = draft_chorus_scena_dc_ticket(canonical, concerns)

        self.assertGreater(len(concerns), 0)
        self.assertIn("X.5.5.C.10.DC", draft)


class TestX55C101UnifiedRegistryLoweringPipeline(unittest.TestCase):
    def test_enforcement_includes_unified_registry_pipeline(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_scena_lowering_semantics(canonical, registries=_registries())

        pipeline = semantics.enforcement.get("registry_lowering_pipeline", {})
        self.assertEqual(pipeline.get("target_kind"), "chorus")
        self.assertTrue(pipeline.get("phase_1_pre_lowering_registry_validation"))
        self.assertTrue(pipeline.get("phase_2_lowering_time_effect_application"))
        self.assertTrue(pipeline.get("phase_2_precedence_reapplied"))
        self.assertTrue(pipeline.get("phase_3_post_lowering_determinism_validation"))

    def test_closed_world_unknown_annotation_blocks_scena_lowering(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@custom": StringIR("true")}),
            )
        )
        with self.assertRaises(ChordIRError):
            build_chorus_scena_lowering_canonical(canonical, registries=_registries())


if __name__ == "__main__":
    unittest.main()