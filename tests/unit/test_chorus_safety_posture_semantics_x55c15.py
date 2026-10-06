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
    ChorusSafetyPostureCanonical,
    ChorusSafetyPostureSemantics,
    ChorusSafetyPostureValidationResult,
    build_chorus_canonical,
    build_chorus_safety_posture_canonical,
    build_chorus_safety_posture_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_safety_posture_semantics,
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
            "governance": MapIR(entries={"safety_posture": StringIR("balanced")}),
        },
    )


def _cluster_effective() -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name="ReviewCluster",
        version="1.0",
        fields={
            "personas": ListIR(items=[StringIR("Analyst@1.0")]),
            "governance": MapIR(entries={"safety_posture": StringIR("cluster-conservative")}),
        },
    )


def _chorus_effective(
    *,
    safety: dict[str, object] | None = None,
    metadata_governance: MapIR | None = None,
    metadata_annotations: MapIR | None = None,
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
        safety=safety if safety is not None else {"posture": StringIR("strict")},
        execution={"temperature": NumberIR(0.1), "max_tokens": NumberIR(256)},
        metadata={
            "governance": metadata_governance
            if metadata_governance is not None
            else MapIR(entries={"safety_posture": StringIR("strict")}),
            "schedule": MapIR(entries={}),
            "context": MapIR(entries={"topic": StringIR("analysis")}),
            "expansions": MapIR(entries={}),
            "annotations": metadata_annotations if metadata_annotations is not None else MapIR(entries={}),
            "meta": MapIR(entries={"owner": StringIR("ops")}),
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


def _safety_registries() -> dict[str, dict]:
    return {
        "annotation": {
            "mode": "closed_world",
            "safety_note": {
                "scope": "safety",
                "effects": {"safety": {"safety_posture": "maximum"}},
            },
            "fallback": {
                "scope": "routing",
                "effects": {"routing": {"fallback": "review"}},
            },
            "__version__": "1.0",
        },
        "safety": {
            "default": {
                "mode": "override",
                "safety_posture": "strict",
                "forbidden_operations": ["metadata:override"],
                "fallback": {"target": "review"},
            }
        },
    }


class TestX55C15SafetyDeterminism(unittest.TestCase):
    def test_safety_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_safety_posture_canonical(canonical)
        second = build_chorus_safety_posture_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.safety_hash, second.safety_hash)

    def test_scena_safety_contains_required_sections(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        safety = build_chorus_safety_posture_canonical(canonical)

        self.assertIn("safety", safety.scena_safety)
        self.assertIn("deny", safety.scena_safety)
        self.assertIn("fallback", safety.scena_safety)
        self.assertIn("on_error", safety.scena_safety)


class TestX55C15SafetyPrecedence(unittest.TestCase):
    def test_registry_override_takes_precedence_over_annotation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@safety_note": StringIR("true")}),
            )
        )

        safety = build_chorus_safety_posture_canonical(canonical, registries=_safety_registries())

        self.assertEqual(safety.effective_posture, "strict")

    def test_annotation_fallback_is_lowered_when_declared(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@fallback": StringIR("review")}),
            )
        )

        safety = build_chorus_safety_posture_canonical(canonical, registries=_safety_registries())

        self.assertEqual(safety.fallback_behaviour.get("target"), "review")


class TestX55C15SafetyViolations(unittest.TestCase):
    def test_forbidden_provider_operation_fails_validation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_governance=MapIR(
                    entries={"forbidden_operations": ListIR(items=[StringIR("provider:openai")])}
                )
            )
        )

        validation = validate_chorus_safety_posture_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("provider call safety" in err for err in validation.errors))

    def test_invalid_fallback_target_fails_validation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_governance=MapIR(entries={"fallback": MapIR(entries={"target": StringIR("missing")})}),
            )
        )

        validation = validate_chorus_safety_posture_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("fallback target 'missing'" in err for err in validation.errors))


class TestX55C15TraceReplayAndTypes(unittest.TestCase):
    def test_trace_and_replay_record_same_safety(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_safety_posture_semantics(canonical)

        self.assertTrue(semantics.enforcement.get("trace_records_safety"))
        self.assertTrue(semantics.enforcement.get("replay_reproduces_safety"))

    def test_result_types_are_correct(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_safety_posture_semantics(canonical)
        safety = build_chorus_safety_posture_canonical(canonical)
        semantics = build_chorus_safety_posture_semantics(canonical)

        self.assertIsInstance(validation, ChorusSafetyPostureValidationResult)
        self.assertIsInstance(safety, ChorusSafetyPostureCanonical)
        self.assertIsInstance(semantics, ChorusSafetyPostureSemantics)

    def test_builder_raises_on_invalid_safety_posture(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_governance=MapIR(
                    entries={"forbidden_operations": ListIR(items=[StringIR("provider:openai")])}
                )
            )
        )

        with self.assertRaises(ChordIRError):
            build_chorus_safety_posture_canonical(canonical)


if __name__ == "__main__":
    unittest.main()