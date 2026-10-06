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
    PersonaEffectiveIR,
    StringIR,
)
from chorais.runtime.orchestration import (
    build_chorus_canonical,
    build_chorus_context_canonical,
    build_chorus_context_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    detect_chorus_context_metadata_concerns,
    draft_chorus_context_dc_ticket,
    propagate_chorus_context,
    validate_chorus_context_semantics,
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
    metadata_context: MapIR | None = None,
    metadata_annotations: MapIR | None = None,
    metadata_expansions: MapIR | None = None,
    memory: dict[str, object] | None = None,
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
        memory=memory if memory is not None else {"scope": StringIR("shared")},
        safety={"posture": StringIR("strict")},
        execution={
            "ordering": ListIR(
                items=[MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")})]
            ),
        },
        metadata={
            "governance": MapIR(entries={}),
            "schedule": MapIR(entries={}),
            "context": metadata_context
            if metadata_context is not None
            else MapIR(
                entries={
                    "profile": StringIR("chorus-default"),
                    "region": StringIR("eu"),
                    "propagation": MapIR(entries={"merge_strategy": StringIR("shallow-merge")}),
                }
            ),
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


class TestX55C7ChorusContextSemantics(unittest.TestCase):
    def test_context_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_context_canonical(canonical)
        second = build_chorus_context_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.context_hash, second.context_hash)

    def test_explicit_context_profile_overrides_annotation_and_expansion(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_context=MapIR(entries={"profile": StringIR("strict-context")}),
                metadata_annotations=MapIR(
                    entries={
                        "@context": MapIR(entries={"profile": StringIR("annotation-context")}),
                    }
                ),
                metadata_expansions=MapIR(
                    entries={
                        "context": MapIR(entries={"profile": StringIR("expansion-context")}),
                    }
                ),
            )
        )

        context = build_chorus_context_canonical(canonical)

        self.assertEqual(context.context_profile, "strict-context")

    def test_mixed_membership_requires_uniformity(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_context=MapIR(entries={"uniformity": StringIR("member-scoped")}),
            )
        )

        validation = validate_chorus_context_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("mixed persona+cluster" in error for error in validation.errors))

    def test_unknown_isolation_member_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_context=MapIR(
                    entries={
                        "isolation": MapIR(
                            entries={
                                "members": ListIR(items=[StringIR("ghost")]),
                            }
                        )
                    }
                )
            )
        )

        validation = validate_chorus_context_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("isolation members" in error for error in validation.errors))

    def test_context_profile_registry_check_is_exact(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_context=MapIR(entries={"profile": StringIR("strict-context")}),
            )
        )

        validation = validate_chorus_context_semantics(
            canonical,
            registries={"context": {"default": {}}},
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("is not declared in context registry" in error for error in validation.errors))

    def test_propagation_respects_isolation(self) -> None:
        propagated = propagate_chorus_context(
            {"shared": "base", "region": "eu"},
            member_contexts={"ask": {"shared": "ask", "persona": "analyst"}},
            chorus_overrides={"region": "us", "global": "on"},
            isolated_members=("ask",),
        )

        self.assertEqual(propagated["shared"]["region"], "us")
        self.assertEqual(propagated["members"]["ask"]["region"], "eu")
        self.assertEqual(propagated["members"]["ask"]["shared"], "ask")

    def test_semantics_enforcement_contains_uniform_targets(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        semantics = build_chorus_context_semantics(canonical)

        self.assertEqual(semantics.enforcement["uniform_targets"], ("ask", "review"))
        self.assertIn("effective_context", semantics.enforcement)

    def test_scena_context_contains_required_sections(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_context=MapIR(
                    entries={
                        "isolation": MapIR(entries={"members": ListIR(items=[StringIR("ask")])}),
                    }
                )
            )
        )

        semantics = build_chorus_context_semantics(canonical)

        self.assertIn("profile", semantics.scena_context)
        self.assertIn("context", semantics.scena_context)
        self.assertIn("members", semantics.scena_context)
        self.assertIn("isolation", semantics.scena_context)
        self.assertIn("transitions", semantics.scena_context)

    def test_concerns_and_dc_ticket_generation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_context=MapIR(
                    entries={
                        "raw_prompt": StringIR("template"),
                        "propagation": MapIR(entries={"share_with_all": StringIR("true")}),
                    }
                ),
                memory={"shared_mutable": StringIR("true")},
            )
        )

        context = build_chorus_context_canonical(canonical)
        concerns = detect_chorus_context_metadata_concerns(canonical, context.to_dict())
        ticket = draft_chorus_context_dc_ticket(canonical, concerns)

        self.assertTrue(len(concerns) > 0)
        self.assertIn("# X.5.5.C.7.DC - Chorus Context Design Change", ticket)

    def test_builder_raises_on_invalid_context(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_context=MapIR(entries={"uniformity": StringIR("member-scoped")}),
            )
        )

        with self.assertRaises(ChordIRError):
            build_chorus_context_canonical(canonical)


if __name__ == "__main__":
    unittest.main()
