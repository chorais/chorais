from __future__ import annotations

import unittest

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
    ChorusTransitionCanonical,
    ChorusTransitionSemantics,
    ChorusTransitionValidationResult,
    build_chorus_canonical,
    build_chorus_transition_canonical,
    build_chorus_transition_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_transition_semantics,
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


def _persona(name: str, version: str) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version=version,
        fields={
            "provider": StringIR("openai"),
            "memory_scopes": ListIR(items=[StringIR("persona:session")]),
            "context": MapIR(entries={"persona_tag": StringIR("analyst")}),
        },
    )


def _cluster(name: str, version: str) -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name=name,
        version=version,
        fields={
            "personas": ListIR(items=[]),
            "context": MapIR(entries={"scope": StringIR("cluster")}),
        },
    )


def _chorus(*, annotations: MapIR | None = None) -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={"alpha": _assembly("AlphaPipeline", "1.0")},
        routing={
            "edges": ListIR(
                items=[
                    MapIR(entries={"from": StringIR("researcher@1.0"), "to": StringIR("analysis_team@1.0")}),
                    MapIR(entries={"from": StringIR("analysis_team@1.0"), "to": StringIR("alpha")}),
                ]
            )
        },
        providers={"default": StringIR("openai")},
        memory={"scope": StringIR("shared")},
        safety={"posture": StringIR("strict")},
        execution={},
        metadata={
            "governance": MapIR(entries={}),
            "schedule": MapIR(entries={}),
            "context": MapIR(entries={}),
            "expansions": MapIR(entries={}),
            "annotations": annotations if annotations is not None else MapIR(entries={}),
            "meta": MapIR(entries={}),
        },
        uses=[],
    )


def _build_canonical(*, annotations: MapIR | None = None):
    persona_canonical = build_persona_canonical(
        _persona("researcher", "1.0"),
        registries={"provider": {"openai": {}}},
    )
    cluster_canonical = build_cluster_canonical(
        _cluster("analysis_team", "1.0"),
        registries={"persona": {}},
    )
    return build_chorus_canonical(
        _chorus(annotations=annotations),
        persona_members=["researcher@1.0"],
        cluster_members=["analysis_team@1.0"],
        registries={
            "persona": {"researcher@1.0": persona_canonical},
            "cluster": {"analysis_team@1.0": cluster_canonical},
        },
    )


class TestChorusTransitionValidation(unittest.TestCase):
    def test_validation_success_on_scena_edges(self) -> None:
        canonical = _build_canonical()
        result = validate_chorus_transition_semantics(canonical)

        self.assertIsInstance(result, ChorusTransitionValidationResult)
        self.assertTrue(result.is_valid)
        self.assertEqual(result.errors, ())

    def test_validation_rejects_invalid_transition_type(self) -> None:
        canonical = _build_canonical()
        registries = {
            "transition": {
                "researcher@1.0": [
                    {
                        "type": "jump",
                        "target": "analysis_team@1.0",
                    }
                ]
            }
        }
        result = validate_chorus_transition_semantics(canonical, registries=registries)

        self.assertFalse(result.is_valid)
        self.assertTrue(any("not allowed" in err for err in result.errors))

    def test_validation_rejects_impure_when_expression(self) -> None:
        canonical = _build_canonical()
        registries = {
            "transition": {
                "researcher@1.0": [
                    {
                        "type": "when",
                        "target": "analysis_team@1.0",
                        "expr": "provider.call() == 'ok'",
                    }
                ]
            }
        }
        result = validate_chorus_transition_semantics(canonical, registries=registries)

        self.assertFalse(result.is_valid)
        self.assertTrue(any("impure" in err for err in result.errors))


class TestChorusTransitionCanonical(unittest.TestCase):
    def test_canonical_enforces_precedence_order(self) -> None:
        annotations = MapIR(
            entries={
                "@transition": ListIR(
                    items=[
                        MapIR(
                            entries={
                                "from": StringIR("researcher@1.0"),
                                "type": StringIR("when"),
                                "target": StringIR("alpha"),
                                "expr": StringIR("status == 'ok'"),
                                "annotation_precedence": StringIR("5"),
                            }
                        )
                    ]
                )
            }
        )
        canonical = _build_canonical(annotations=annotations)
        registries = {
            "transition": {
                "researcher@1.0": [
                    {
                        "type": "goto",
                        "target": "analysis_team@1.0",
                        "registry_precedence": 1,
                    }
                ]
            }
        }

        transition_canonical = build_chorus_transition_canonical(canonical, registries=registries)
        self.assertIsInstance(transition_canonical, ChorusTransitionCanonical)
        self.assertGreater(len(transition_canonical.transition_candidates), 0)
        self.assertEqual(transition_canonical.transition_candidates[0].get("source"), "registry")


class TestChorusTransitionSemantics(unittest.TestCase):
    def test_semantics_build_and_hash_determinism(self) -> None:
        canonical = _build_canonical()
        semantics_a = build_chorus_transition_semantics(canonical)
        semantics_b = build_chorus_transition_semantics(canonical)

        self.assertIsInstance(semantics_a, ChorusTransitionSemantics)
        self.assertTrue(bool(semantics_a.semantics_hash))
        self.assertEqual(semantics_a.semantics_hash, semantics_b.semantics_hash)

    def test_semantics_exposes_trace_and_replay_transition_surfaces(self) -> None:
        canonical = _build_canonical()
        semantics = build_chorus_transition_semantics(canonical)

        self.assertIn("deterministic_selection", semantics.enforcement)
        self.assertIn("trace_records_transitions", semantics.enforcement)
        self.assertIn("replay_records_transitions", semantics.enforcement)


if __name__ == "__main__":
    unittest.main()
