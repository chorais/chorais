from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import (
    ClusterEffectiveIR,
    ChorusEffectiveIR,
    AssemblyEffectiveIR,
    ListIR,
    MapIR,
    NormalizedGraph,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.runtime.orchestration import (
    ChorusMetadataCanonical,
    build_chorus_canonical,
    build_cluster_canonical,
    build_chorus_metadata_canonical,
    build_chorus_metadata_semantics,
    build_persona_canonical,
    detect_chorus_metadata_concerns,
    draft_chorus_metadata_dc_ticket,
    validate_chorus_metadata_semantics,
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


def _base_chorus_effective(
    *,
    providers: dict[str, object] | None = None,
    memory: dict[str, object] | None = None,
    execution: dict[str, object] | None = None,
    routing: dict[str, object] | None = None,
    expansions: MapIR | None = None,
    annotations: MapIR | None = None,
    governance: MapIR | None = None,
) -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={
            "alpha": _assembly("AlphaPipeline", "1.0"),
        },
        routing=routing
        if routing is not None
        else {
            "edges": ListIR(
                items=[
                    MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")}),
                ]
            ),
        },
        providers=providers if providers is not None else {"default": StringIR("explicit-provider")},
        memory=memory if memory is not None else {"scope": StringIR("shared")},
        safety={"posture": StringIR("strict")},
        execution=execution
        if execution is not None
        else {
            "temperature": NumberIR(0.8),
            "max_tokens": NumberIR(256),
        },
        metadata={
            "governance": governance
            or MapIR(entries={"safety_posture": StringIR("strict")}),
            "schedule": MapIR(entries={}),
            "context": MapIR(entries={}),
            "expansions": expansions
            or MapIR(
                entries={
                    "execution": MapIR(entries={"temperature": NumberIR(0.2)}),
                    "providers": MapIR(entries={"default": StringIR("expansion-provider")}),
                }
            ),
            "annotations": annotations
            or MapIR(
                entries={
                    "@execution": MapIR(entries={"temperature": NumberIR(0.4)}),
                    "@providers": MapIR(entries={"default": StringIR("annotation-provider")}),
                }
            ),
            "meta": MapIR(entries={"owner": StringIR("ops")}),
        },
        uses=[],
    )


def _build_canonical(chorus: ChorusEffectiveIR):
    return build_chorus_canonical(
        chorus,
        persona_members=["ask"],
        cluster_members=["review"],
        registries={
            "persona": {"ask": {}},
            "cluster": {"review": {}},
            "provider": {"explicit-provider": {}, "annotation-provider": {}, "expansion-provider": {}},
        },
    )


def _persona_effective(name: str) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version="1.0",
        fields={"provider": StringIR("openai")},
    )


def _cluster_effective() -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name="ReviewCluster",
        version="1.0",
        fields={
            "personas": ListIR(items=[StringIR("Analyst@1.0")]),
        },
    )


class TestX55C4ChorusMetadataSemantics(unittest.TestCase):
    def test_surface_precedence_explicit_over_annotation_over_expansion(self) -> None:
        canonical = _build_canonical(_base_chorus_effective())

        validation = validate_chorus_metadata_semantics(canonical)

        self.assertTrue(validation.is_valid)
        self.assertEqual(validation.resolved_surfaces["execution"]["temperature"], 0.8)
        self.assertEqual(validation.resolved_surfaces["execution"]["max_tokens"], 256)
        self.assertEqual(validation.resolved_surfaces["providers"]["default"], "explicit-provider")

    def test_surface_precedence_annotation_over_expansion_without_explicit(self) -> None:
        chorus = _base_chorus_effective(
            providers={},
            execution={},
            expansions=MapIR(entries={}),
        )
        canonical = _build_canonical(chorus)

        validation = validate_chorus_metadata_semantics(canonical)

        self.assertTrue(validation.is_valid)
        self.assertEqual(validation.resolved_surfaces["execution"]["temperature"], 0.4)
        self.assertEqual(validation.resolved_surfaces["providers"]["default"], "annotation-provider")

    def test_validation_detects_conflicting_annotation_and_expansion(self) -> None:
        chorus = _base_chorus_effective(
            providers={},
            expansions=MapIR(entries={"providers": MapIR(entries={"x": StringIR("a")})}),
            annotations=MapIR(entries={"@providers": MapIR(entries={"x": StringIR("b")})}),
        )
        canonical = _build_canonical(chorus)

        validation = validate_chorus_metadata_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(
            any("conflicting providers metadata" in error for error in validation.errors)
        )

    def test_validation_detects_unknown_provider_registry_reference(self) -> None:
        chorus = _base_chorus_effective(
            providers={"default": StringIR("missing-provider")},
        )
        canonical = _build_canonical(chorus)

        validation = validate_chorus_metadata_semantics(
            canonical,
            registries={"provider": {"known-provider": {}}},
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(
            any("is not declared in provider registry" in error for error in validation.errors)
        )

    def test_build_metadata_canonical_raises_on_invalid_execution(self) -> None:
        chorus = _base_chorus_effective(
            execution={
                "max_tokens": NumberIR(0),
            }
        )
        canonical = _build_canonical(chorus)

        with self.assertRaises(ChordIRError):
            build_chorus_metadata_canonical(canonical)

    def test_semantics_are_deterministic(self) -> None:
        canonical = _build_canonical(_base_chorus_effective())

        first = build_chorus_metadata_semantics(canonical)
        second = build_chorus_metadata_semantics(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.semantics_hash, second.semantics_hash)

    def test_uniform_targets_include_persona_and_cluster_members(self) -> None:
        canonical = _build_canonical(_base_chorus_effective())

        semantics = build_chorus_metadata_semantics(canonical)

        self.assertEqual(semantics.runtime_enforcement["uniform_targets"], ("ask", "review"))
        self.assertIn("providers", semantics.scena_surface_map)
        self.assertIn("routing", semantics.scena_surface_map)
        self.assertIn("assemblies", semantics.scena_surface_map)

    def test_member_surfaces_are_resolved_for_mixed_membership(self) -> None:
        persona_canonical = build_persona_canonical(
            _persona_effective("Analyst"),
            registries={"provider": {"openai": {}}},
        )
        cluster_canonical = build_cluster_canonical(
            _cluster_effective(),
            registries={"persona": {"Analyst@1.0": {}}},
        )
        canonical = build_chorus_canonical(
            _base_chorus_effective(providers={}),
            persona_members=["ask"],
            cluster_members=["review"],
            registries={
                "persona": {"ask": persona_canonical},
                "cluster": {"review": cluster_canonical},
            },
        )

        validation = validate_chorus_metadata_semantics(canonical)

        providers = validation.resolved_surfaces["providers"]
        self.assertIn("personas", providers)
        self.assertIn("clusters", providers)
        self.assertEqual(providers["personas"]["ask"]["provider_ref"], "openai")

    def test_concerns_and_dc_ticket_are_generated_deterministically(self) -> None:
        canonical = ChorusMetadataCanonical(
            chorus_id="MainChorus@1.0",
            providers_surface={f"p{i}": "provider" for i in range(9)},
            memory_surface={"propagation": "global"},
            execution_surface={"temperature": 1.2},
            routing_surface={
                "edges": [{"from": f"n{i}", "to": f"n{i+1}"} for i in range(21)]
            },
            assemblies_surface={},
            metadata_surface={},
        )

        concerns = detect_chorus_metadata_concerns(canonical)
        ticket = draft_chorus_metadata_dc_ticket(canonical, concerns)

        self.assertIn("providers_surface_large:9", concerns)
        self.assertIn("routing_edges_high:21", concerns)
        self.assertIn("memory_propagation_too_permissive", concerns)
        self.assertIn("execution_temperature_high", concerns)
        self.assertIn("# X.5.5.C.4.DC - Chorus Metadata Design Change", ticket)


if __name__ == "__main__":
    unittest.main()
