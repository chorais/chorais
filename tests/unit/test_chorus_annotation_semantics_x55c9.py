from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import (
    ChorusEffectiveIR,
    ClusterEffectiveIR,
    EffectiveAssemblyIR,
    ListIR,
    MapIR,
    NormalizedGraph,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.runtime import (
    ChorusAnnotationCanonical,
    ChorusAnnotationSemantics,
    ChorusAnnotationValidationResult,
    build_chorus_annotation_canonical,
    build_chorus_annotation_semantics,
    build_chorus_canonical,
    build_cluster_canonical,
    build_persona_canonical,
    detect_chorus_annotation_metadata_concerns,
    draft_chorus_annotation_dc_ticket,
    validate_chorus_annotation_semantics,
)


def _assembly(name: str, version: str) -> EffectiveAssemblyIR:
    return EffectiveAssemblyIR(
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
    metadata_annotations: MapIR | None = None,
    metadata_governance: MapIR | None = None,
    metadata_schedule: MapIR | None = None,
    metadata_context: MapIR | None = None,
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
            )
        },
        providers={"default": StringIR("openai")},
        memory={"scope": StringIR("shared")},
        safety={"posture": StringIR("strict")},
        execution={
            "ordering": ListIR(
                items=[MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")})]
            ),
        },
        metadata={
            "governance": metadata_governance if metadata_governance is not None else MapIR(entries={}),
            "schedule": metadata_schedule if metadata_schedule is not None else MapIR(entries={}),
            "context": metadata_context if metadata_context is not None else MapIR(entries={}),
            "expansions": metadata_expansions if metadata_expansions is not None else MapIR(entries={}),
            "annotations": metadata_annotations if metadata_annotations is not None else MapIR(entries={}),
            "meta": metadata_meta if metadata_meta is not None else MapIR(entries={}),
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
        },
    )


def _registries() -> dict[str, dict]:
    return {
        "annotation": {
            "priority": {"scope": "scheduling", "effects": {"scheduling": {"priority": "normal"}}},
            "when": {"scope": "execution", "effects": {"execution": {"when": {}}}},
            "goto": {"scope": "routing", "effects": {"routing": {"goto": {}}}},
            "fallback": {"scope": "routing", "effects": {"routing": {"fallback": ""}}},
            "parallel": {"scope": "scheduling", "effects": {"scheduling": {"parallel": True}}},
            "sequential": {"scope": "scheduling", "effects": {"scheduling": {"sequential": True}}},
            "strict": {"scope": "safety", "effects": {"safety": {"posture": "strict"}}},
            "relaxed": {"scope": "safety", "effects": {"safety": {"posture": "balanced"}}},
            "allow": {"scope": "governance", "effects": {"governance": {"allow": []}}},
            "deny": {"scope": "governance", "effects": {"governance": {"deny": []}}},
            "apply": {"scope": "expansions", "effects": {"expansions": {"uses": []}}},
            "replace": {"scope": "metadata", "effects": {"metadata": {"mode": "replace"}}},
            "execution": {"scope": "execution", "effects": {"execution": {"settings": {}}}},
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


class TestX55C9ChorusAnnotationSemantics(unittest.TestCase):
    def test_annotation_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@priority": StringIR("5")}),
            )
        )

        first = build_chorus_annotation_canonical(canonical)
        second = build_chorus_annotation_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.annotation_hash, second.annotation_hash)

    def test_annotation_resolution_honours_authoritative_precedence(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "instances": MapIR(entries={"ask": ListIR(items=[StringIR("@priority(10)")])}),
                        "edges": MapIR(entries={"ask->review": ListIR(items=[StringIR("@priority(8)")])}),
                        "@priority": StringIR("2"),
                    }
                ),
                metadata_meta=MapIR(entries={"annotations": ListIR(items=[StringIR("@priority(6)")])}),
                metadata_expansions=MapIR(entries={"annotations": ListIR(items=[StringIR("@priority(1)")])}),
            )
        )

        annotation = build_chorus_annotation_canonical(canonical)

        self.assertEqual(annotation.annotation_params["priority"]["value"], "10")

    def test_effect_conflict_resolution_uses_precedence_not_lexical_id(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@zeta": StringIR("true")}),
                metadata_meta=MapIR(entries={"annotations": ListIR(items=[StringIR("@alpha(true)")])}),
            )
        )
        registries = {
            "annotation": {
                "alpha": {"scope": "metadata", "effects": {"metadata": {"mode": "alpha"}}},
                "zeta": {"scope": "metadata", "effects": {"metadata": {"mode": "zeta"}}},
            }
        }

        annotation = build_chorus_annotation_canonical(canonical, registries=registries)

        self.assertEqual(annotation.effects["metadata"]["mode"], "alpha")

    def test_unknown_instance_alias_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "instances": MapIR(entries={"ghost": ListIR(items=[StringIR("@priority(10)")])}),
                    }
                )
            )
        )

        validation = validate_chorus_annotation_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("unknown alias" in error for error in validation.errors))

    def test_unknown_graph_edge_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "edges": MapIR(entries={"review->ask": ListIR(items=[StringIR("@when(output.ok)")])}),
                    }
                )
            )
        )

        validation = validate_chorus_annotation_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("unknown graph edge" in error for error in validation.errors))

    def test_parallel_and_sequential_conflict_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "@parallel": StringIR("true"),
                        "@sequential": StringIR("true"),
                    }
                )
            )
        )

        validation = validate_chorus_annotation_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("parallel and sequential" in error for error in validation.errors))

    def test_weakened_safety_posture_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@relaxed": StringIR("true")}),
            )
        )

        validation = validate_chorus_annotation_semantics(canonical, registries=_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("must not weaken safety posture" in error for error in validation.errors))

    def test_registry_exact_validation_rejects_unknown_annotation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@custom": StringIR("true")}),
            )
        )

        validation = validate_chorus_annotation_semantics(canonical, registries=_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("not declared in annotation registry" in error for error in validation.errors))

    def test_open_world_registry_allows_unknown_annotation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@custom": StringIR("true")}),
            )
        )

        validation = validate_chorus_annotation_semantics(
            canonical,
            registries={"annotation": {"mode": "open_world"}},
        )

        self.assertTrue(validation.is_valid, validation.errors)

    def test_strict_mode_rejects_unknown_even_in_open_world(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@custom": StringIR("true")}),
            )
        )

        validation = validate_chorus_annotation_semantics(
            canonical,
            registries={"annotation": {"mode": "open_world", "strict_mode": True}},
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("not declared in annotation registry" in error for error in validation.errors))

    def test_applicability_violation_for_instance_target_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "instances": MapIR(entries={"ask": ListIR(items=[StringIR("@priority(10)")])}),
                    }
                ),
            )
        )

        validation = validate_chorus_annotation_semantics(
            canonical,
            registries={
                "annotation": {
                    "priority": {
                        "scope": "scheduling",
                        "effects": {"scheduling": {"priority": "normal"}},
                        "applicability": ["chorus"],
                    }
                }
            },
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("not applicable to target kind 'instance'" in error for error in validation.errors))

    def test_registry_precedence_overrides_source_precedence(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@zeta": StringIR("true")}),
                metadata_meta=MapIR(entries={"annotations": ListIR(items=[StringIR("@alpha(true)")])}),
            )
        )

        annotation = build_chorus_annotation_canonical(
            canonical,
            registries={
                "annotation": {
                    "alpha": {
                        "scope": "metadata",
                        "precedence": 100,
                        "effects": {"metadata": {"mode": "alpha"}},
                    },
                    "zeta": {
                        "scope": "metadata",
                        "precedence": 1,
                        "effects": {"metadata": {"mode": "zeta"}},
                    },
                }
            },
        )

        self.assertEqual(annotation.effects["metadata"]["mode"], "alpha")

    def test_registry_parameter_schema_is_enforced(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@priority": StringIR("5")}),
            )
        )

        validation = validate_chorus_annotation_semantics(
            canonical,
            registries={
                "annotation": {
                    "priority": {
                        "scope": "scheduling",
                        "effects": {"scheduling": {"priority": "normal"}},
                        "parameter_schema": {
                            "required": ["level"],
                            "types": {"level": "string"},
                        },
                    }
                }
            },
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("missing required parameter 'level'" in error for error in validation.errors))

    def test_semantics_enforcement_contains_uniform_targets(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "instances": MapIR(entries={"ask": ListIR(items=[StringIR("@execution(temperature=0.1)")])}),
                        "edges": MapIR(entries={"ask->review": ListIR(items=[StringIR("@when(output.ok)")])}),
                        "@priority": StringIR("5"),
                    }
                )
            )
        )

        semantics = build_chorus_annotation_semantics(canonical)

        self.assertEqual(semantics.enforcement["uniform_targets"], ("ask", "review"))
        self.assertTrue(semantics.enforcement["no_member_canonical_mutation"])
        self.assertIn("edge_effects", semantics.enforcement)

    def test_scena_annotations_contain_required_sections(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "instances": MapIR(entries={"ask": ListIR(items=[StringIR("@execution(temperature=0.1)")])}),
                        "edges": MapIR(entries={"ask->review": ListIR(items=[StringIR("@goto(review)")])}),
                        "@strict": StringIR("true"),
                    }
                )
            )
        )

        semantics = build_chorus_annotation_semantics(canonical)

        self.assertIn("execution", semantics.scena_annotations)
        self.assertIn("safety", semantics.scena_annotations)
        self.assertIn("memory", semantics.scena_annotations)
        self.assertIn("providers", semantics.scena_annotations)
        self.assertIn("metadata", semantics.scena_annotations)
        self.assertIn("transitions", semantics.scena_annotations)
        self.assertIn("instance_annotations", semantics.scena_annotations)
        self.assertIn("edge_annotations", semantics.scena_annotations)

    def test_concerns_and_dc_ticket_generation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "instances": MapIR(
                            entries={
                                "ask": ListIR(items=[StringIR("@priority(10)")]),
                                "review": ListIR(items=[StringIR("@priority(9)")]),
                            }
                        ),
                        "edges": MapIR(entries={"ask->review": ListIR(items=[StringIR("@goto(review)")])}),
                        "@fallback": StringIR("review"),
                    }
                )
            )
        )

        annotation = build_chorus_annotation_canonical(canonical)
        concerns = detect_chorus_annotation_metadata_concerns(
            canonical,
            {
                "annotation_ids": annotation.annotation_refs,
                "aggregate_effects": annotation.effects,
                "instance_effects": annotation.instance_effects,
                "edge_effects": annotation.edge_effects,
            },
        )
        ticket = draft_chorus_annotation_dc_ticket(canonical, concerns)

        self.assertTrue(len(concerns) > 0)
        self.assertIn("# X.5.5.C.9.DC - Chorus Annotation Design Change", ticket)

    def test_builder_raises_on_invalid_annotation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@custom": StringIR("true")}),
            )
        )

        with self.assertRaises(ChordIRError):
            build_chorus_annotation_canonical(canonical, registries=_registries())

    def test_validation_and_semantics_result_types(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@priority": StringIR("5")}),
            )
        )

        validation = validate_chorus_annotation_semantics(canonical)
        semantics = build_chorus_annotation_semantics(canonical)

        self.assertIsInstance(validation, ChorusAnnotationValidationResult)
        self.assertIsInstance(semantics, ChorusAnnotationSemantics)
        self.assertIsInstance(semantics.annotation_canonical, ChorusAnnotationCanonical)


if __name__ == "__main__":
    unittest.main()