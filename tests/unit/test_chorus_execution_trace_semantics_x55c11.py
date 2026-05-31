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
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.runtime import (
    ChorusExecutionTraceCanonical,
    ChorusExecutionTraceSemantics,
    ChorusExecutionTraceValidationResult,
    build_chorus_canonical,
    build_chorus_execution_trace_canonical,
    build_chorus_execution_trace_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_execution_trace_semantics,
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
    metadata_schedule: MapIR | None = None,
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
            "governance": MapIR(entries={"profile": StringIR("strict")}),
            "schedule": metadata_schedule if metadata_schedule is not None else MapIR(entries={}),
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


def _closed_world_registries() -> dict[str, dict]:
    return {
        "annotation": {
            "priority": {"scope": "scheduling", "effects": {"scheduling": {"priority": "normal"}}},
            "strict": {"scope": "safety", "effects": {"safety": {"posture": "strict"}}},
        }
    }


def _open_world_registries() -> dict[str, dict]:
    return {
        "annotation": {
            "mode": "open_world",
            "priority": {"scope": "scheduling", "effects": {"scheduling": {"priority": "normal"}}},
        }
    }


class TestX55C11TraceDeterminism(unittest.TestCase):
    def test_trace_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        first = build_chorus_execution_trace_canonical(canonical)
        second = build_chorus_execution_trace_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.trace_hash, second.trace_hash)

    def test_trace_header_contains_required_fields(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        trace = build_chorus_execution_trace_canonical(canonical)
        header = trace.trace_header

        self.assertIn("chorus_id", header)
        self.assertIn("version", header)
        self.assertIn("execution_id", header)
        self.assertIn("timestamp", header)
        self.assertIn("scena_version", header)
        self.assertIn("registry_versions", header)
        self.assertIsInstance(header.get("timestamp"), int)


class TestX55C11TraceOrdering(unittest.TestCase):
    def test_stage_order_follows_execution_plan(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_execution_trace_semantics(canonical)

        plan = list(semantics.chorus_runtime.execution_plan)
        stage_order = [item.get("stage") for item in semantics.trace_canonical.trace_stages]
        self.assertEqual(plan, stage_order)

    def test_transitions_are_deterministic_and_structured(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        trace = build_chorus_execution_trace_canonical(canonical)

        for transition in trace.trace_transitions:
            self.assertIn("from", transition)
            self.assertIn("to", transition)
            self.assertIn("kind", transition)
            self.assertIn("result", transition)


class TestX55C11TraceSurfaces(unittest.TestCase):
    def test_context_propagation_is_explicit(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        trace = build_chorus_execution_trace_canonical(canonical)

        self.assertGreater(len(trace.trace_context), 0)
        self.assertTrue(all(item.get("merge_strategy") == "lexicographic" for item in trace.trace_context))

    def test_metadata_surface_entries_are_sorted(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        trace = build_chorus_execution_trace_canonical(canonical)

        surfaces = [str(item.get("surface")) for item in trace.trace_metadata[:5]]
        self.assertEqual(surfaces, sorted(surfaces))

    def test_governance_and_safety_checks_are_recorded(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        trace = build_chorus_execution_trace_canonical(canonical)

        self.assertGreater(len(trace.trace_governance), 0)
        first = trace.trace_governance[0]
        self.assertIn("capability_checks", first)
        self.assertIn("authority_checks", first)
        self.assertIn("safety_posture", first)


class TestX55C11RegistryAndAnnotationTracing(unittest.TestCase):
    def test_registry_effects_are_recorded_in_stage_entries(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@priority": StringIR("5")}),
            )
        )
        trace = build_chorus_execution_trace_canonical(canonical)
        first_stage = trace.trace_stages[0]

        self.assertIn("registry_effects_applied", first_stage)
        self.assertIsInstance(first_stage.get("registry_effects_applied"), tuple)

    def test_unknown_annotation_rejected_in_closed_world(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@custom": StringIR("true")}),
            )
        )
        validation = validate_chorus_execution_trace_semantics(canonical, registries=_closed_world_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("not declared in annotation registry" in err for err in validation.errors))

    def test_unknown_annotation_acceptance_recorded_in_open_world(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@custom": StringIR("true")}),
            )
        )
        trace = build_chorus_execution_trace_canonical(canonical, registries=_open_world_registries())

        self.assertEqual(trace.trace_header.get("unknown_annotation_policy"), "open_world")


class TestX55C11IntegrationAndTypes(unittest.TestCase):
    def test_persona_and_cluster_traces_are_embedded(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        trace = build_chorus_execution_trace_canonical(canonical)

        self.assertGreaterEqual(len(trace.persona_traces), 1)
        self.assertGreaterEqual(len(trace.cluster_traces), 1)

    def test_result_types_are_correct(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_execution_trace_semantics(canonical)
        trace = build_chorus_execution_trace_canonical(canonical)
        semantics = build_chorus_execution_trace_semantics(canonical)

        self.assertIsInstance(validation, ChorusExecutionTraceValidationResult)
        self.assertIsInstance(trace, ChorusExecutionTraceCanonical)
        self.assertIsInstance(semantics, ChorusExecutionTraceSemantics)

    def test_builder_raises_on_invalid_trace(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@custom": StringIR("true")}),
            )
        )
        with self.assertRaises(ChordIRError):
            build_chorus_execution_trace_canonical(canonical, registries=_closed_world_registries())


if __name__ == "__main__":
    unittest.main()
