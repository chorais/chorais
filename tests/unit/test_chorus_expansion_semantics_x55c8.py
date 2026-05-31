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
from chorais.runtime.orchestration import (
    build_chorus_canonical,
    build_chorus_expansion_canonical,
    build_chorus_expansion_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    detect_chorus_expansion_metadata_concerns,
    draft_chorus_expansion_dc_ticket,
    validate_chorus_expansion_semantics,
)


def _assembly(name: str, version: str, *, expansions: MapIR | None = None) -> EffectiveAssemblyIR:
    metadata: dict[str, object] = {}
    if expansions is not None:
        metadata["expansions"] = expansions
    return EffectiveAssemblyIR(
        name=name,
        version=version,
        description=None,
        metadata=metadata,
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
    metadata_expansions: MapIR | None = None,
    metadata_annotations: MapIR | None = None,
    assemblies: dict[str, EffectiveAssemblyIR] | None = None,
) -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies=assemblies if assemblies is not None else {"alpha": _assembly("AlphaPipeline", "1.0")},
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
            "governance": MapIR(entries={}),
            "schedule": MapIR(entries={}),
            "context": MapIR(entries={}),
            "expansions": metadata_expansions if metadata_expansions is not None else MapIR(entries={}),
            "annotations": metadata_annotations if metadata_annotations is not None else MapIR(entries={}),
            "meta": MapIR(entries={}),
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


class TestX55C8ChorusExpansionSemantics(unittest.TestCase):
    def test_expansion_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(entries={"uses": ListIR(items=[StringIR("alpha@1.0")])}),
            )
        )

        first = build_chorus_expansion_canonical(canonical)
        second = build_chorus_expansion_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.expansion_hash, second.expansion_hash)

    def test_expansion_uses_resolve_in_authoritative_source_order(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(
                    entries={
                        "uses": ListIR(items=[StringIR("explicit@1.0")]),
                        "assemblies": MapIR(entries={"uses": ListIR(items=[StringIR("assembly@1.0")])}),
                    }
                ),
                metadata_annotations=MapIR(entries={"@expansion": ListIR(items=[StringIR("anno@1.0")])}),
                assemblies={
                    "alpha": _assembly(
                        "AlphaPipeline",
                        "1.0",
                    ),
                },
            )
        )

        expansion = build_chorus_expansion_canonical(canonical)

        self.assertEqual(
            expansion.expansion_profile["uses"],
            ("explicit@1.0", "anno@1.0", "assembly@1.0"),
        )

    def test_unknown_instance_override_alias_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(
                    entries={
                        "instance_overrides": MapIR(
                            entries={
                                "ghost": MapIR(entries={"execution": MapIR(entries={"temperature": StringIR("0.1")})}),
                            }
                        )
                    }
                )
            )
        )

        validation = validate_chorus_expansion_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("unknown alias" in error for error in validation.errors))

    def test_weakened_safety_posture_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(
                    entries={
                        "replace": ListIR(
                            items=[
                                MapIR(
                                    entries={
                                        "target": StringIR("safety"),
                                        "key": StringIR("posture"),
                                        "value": StringIR("balanced"),
                                    }
                                )
                            ]
                        )
                    }
                )
            )
        )

        validation = validate_chorus_expansion_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("must not weaken safety posture" in error for error in validation.errors))

    def test_conflicting_replacements_are_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(
                    entries={
                        "replace": ListIR(
                            items=[
                                MapIR(
                                    entries={
                                        "target": StringIR("metadata"),
                                        "key": StringIR("policy"),
                                        "value": StringIR("strict"),
                                    }
                                ),
                                MapIR(
                                    entries={
                                        "target": StringIR("metadata"),
                                        "key": StringIR("policy"),
                                        "value": StringIR("relaxed"),
                                    }
                                ),
                            ]
                        )
                    }
                )
            )
        )

        validation = validate_chorus_expansion_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("conflicting replacement" in error for error in validation.errors))

    def test_expansion_introduced_cycle_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(
                    entries={
                        "replace": ListIR(
                            items=[
                                MapIR(
                                    entries={
                                        "target": StringIR("routing"),
                                        "key": StringIR("edges"),
                                        "value": ListIR(
                                            items=[
                                                MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")}),
                                                MapIR(entries={"from": StringIR("review"), "to": StringIR("ask")}),
                                            ]
                                        ),
                                    }
                                )
                            ]
                        )
                    }
                )
            )
        )

        validation = validate_chorus_expansion_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("introduce cycle" in error for error in validation.errors))

    def test_registry_exact_resolution_for_expansion_refs(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(entries={"uses": ListIR(items=[StringIR("strict@1.0")])}),
            )
        )

        validation = validate_chorus_expansion_semantics(
            canonical,
            registries={"expansion": {"default@1.0": {}}},
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("not declared in expansion registry" in error for error in validation.errors))

    def test_semantics_enforcement_and_uniform_targets(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(entries={"uses": ListIR(items=[StringIR("strict@1.0")])}),
            )
        )

        semantics = build_chorus_expansion_semantics(canonical)

        self.assertEqual(semantics.enforcement["uniform_targets"], ("ask", "review"))
        self.assertTrue(semantics.enforcement["no_member_canonical_mutation"])
        self.assertIn("ir_resolution", semantics.enforcement)

    def test_scena_expansion_contains_required_sections(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(entries={"uses": ListIR(items=[StringIR("strict@1.0")])}),
            )
        )

        semantics = build_chorus_expansion_semantics(canonical)

        self.assertIn("providers", semantics.scena_expansions)
        self.assertIn("memory", semantics.scena_expansions)
        self.assertIn("safety", semantics.scena_expansions)
        self.assertIn("execution", semantics.scena_expansions)
        self.assertIn("metadata", semantics.scena_expansions)
        self.assertIn("allow", semantics.scena_expansions)
        self.assertIn("deny", semantics.scena_expansions)
        self.assertIn("transitions", semantics.scena_expansions)

    def test_concerns_and_dc_ticket_generation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(
                    entries={
                        "uses": ListIR(
                            items=[
                                StringIR("a@1.0"),
                                StringIR("b@1.0"),
                                StringIR("c@1.0"),
                                StringIR("d@1.0"),
                                StringIR("e@1.0"),
                                StringIR("f@1.0"),
                                StringIR("g@1.0"),
                                StringIR("h@1.0"),
                                StringIR("i@1.0"),
                                StringIR("j@1.0"),
                                StringIR("k@1.0"),
                            ]
                        )
                    }
                )
            )
        )

        expansion = build_chorus_expansion_canonical(canonical)
        concerns = detect_chorus_expansion_metadata_concerns(
            canonical,
            {
                "uses": expansion.expansion_profile.get("uses", ()),
                "regex": expansion.regex_expansions,
                "transform": expansion.transformation_expansions,
                "instance_overrides": expansion.instance_overrides,
            },
        )
        ticket = draft_chorus_expansion_dc_ticket(canonical, concerns)

        self.assertTrue(len(concerns) > 0)
        self.assertIn("# X.5.5.C.8.DC - Chorus Expansion Design Change", ticket)

    def test_builder_raises_on_invalid_expansion(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_expansions=MapIR(
                    entries={
                        "instance_overrides": MapIR(
                            entries={
                                "ghost": MapIR(entries={"execution": MapIR(entries={"temperature": StringIR("0.1")})}),
                            }
                        )
                    }
                )
            )
        )

        with self.assertRaises(ChordIRError):
            build_chorus_expansion_canonical(canonical)


if __name__ == "__main__":
    unittest.main()
