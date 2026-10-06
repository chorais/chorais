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
    ChorusDeterministicReplayCanonical,
    ChorusDeterministicReplaySemantics,
    ChorusDeterministicReplayValidationResult,
    build_chorus_canonical,
    build_chorus_canonical_hash_canonical,
    build_chorus_deterministic_replay_canonical,
    build_chorus_deterministic_replay_semantics,
    build_chorus_execution_trace_canonical,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_deterministic_replay_semantics,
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
    metadata_annotations: MapIR | None = None,
    metadata_context: MapIR | None = None,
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
            "schedule": MapIR(entries={}),
            "context": metadata_context if metadata_context is not None else MapIR(entries={"topic": StringIR("analysis")}),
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
            "mode": "closed_world",
            "priority": {
                "scope": "scheduling",
                "effects": {"scheduling": {"priority": "normal"}},
            },
            "__version__": "1.0",
        }
    }


class TestX55C13ReplayDeterminism(unittest.TestCase):
    def test_replay_is_deterministic_across_runs(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_deterministic_replay_canonical(canonical)
        second = build_chorus_deterministic_replay_canonical(canonical)

        self.assertEqual(first.replay_id, second.replay_id)
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_replay_header_contains_required_fields(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        replay = build_chorus_deterministic_replay_canonical(canonical)

        self.assertIn("chorus_id", replay.replay_header)
        self.assertIn("replay_id", replay.replay_header)
        self.assertIn("canonical_hash", replay.replay_header)
        self.assertIn("trace_hash", replay.replay_header)
        self.assertIn("registry_versions", replay.replay_header)
        self.assertTrue(replay.replay_header.get("deterministic"))


class TestX55C13ReplayReconstruction(unittest.TestCase):
    def test_replay_uses_provided_hash_and_trace(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        hash_canonical = build_chorus_canonical_hash_canonical(canonical)
        trace_canonical = build_chorus_execution_trace_canonical(canonical)

        replay = build_chorus_deterministic_replay_canonical(
            canonical,
            hash_canonical=hash_canonical,
            trace_canonical=trace_canonical,
        )

        self.assertEqual(replay.replay_header.get("canonical_hash"), hash_canonical.canonical_hash)
        self.assertEqual(replay.replay_header.get("trace_hash"), trace_canonical.trace_hash)
        self.assertGreater(len(replay.replay_stages), 0)
        self.assertGreaterEqual(len(replay.replay_transitions), 0)

    def test_semantics_enforcement_marks_no_provider_invocation(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_deterministic_replay_semantics(canonical)

        self.assertTrue(semantics.enforcement.get("no_provider_invocation"))
        self.assertTrue(semantics.enforcement.get("trace_outputs_reused"))
        self.assertTrue(semantics.enforcement.get("deterministic"))


class TestX55C13ReplayValidation(unittest.TestCase):
    def test_validation_fails_on_mismatched_provided_hash(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        different = _build_canonical(
            _chorus_effective(
                metadata_context=MapIR(entries={"topic": StringIR("different")}),
            )
        )
        mismatched_hash = build_chorus_canonical_hash_canonical(different)

        validation = validate_chorus_deterministic_replay_semantics(
            canonical,
            hash_canonical=mismatched_hash,
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("provided canonical hash does not match" in err for err in validation.errors))

    def test_validation_fails_on_unresolved_annotation_in_closed_world(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@unknown": StringIR("true")}),
            )
        )
        validation = validate_chorus_deterministic_replay_semantics(
            canonical,
            registries=_closed_world_registries(),
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("not declared in annotation registry" in err for err in validation.errors))

    def test_builder_raises_when_validation_fails(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        different = _build_canonical(
            _chorus_effective(
                metadata_context=MapIR(entries={"topic": StringIR("different")}),
            )
        )
        mismatched_hash = build_chorus_canonical_hash_canonical(different)

        with self.assertRaises(ChordIRError):
            build_chorus_deterministic_replay_canonical(
                canonical,
                hash_canonical=mismatched_hash,
            )


class TestX55C13ReplayTypes(unittest.TestCase):
    def test_result_types_are_correct(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_deterministic_replay_semantics(canonical)
        replay = build_chorus_deterministic_replay_canonical(canonical)
        semantics = build_chorus_deterministic_replay_semantics(canonical)

        self.assertIsInstance(validation, ChorusDeterministicReplayValidationResult)
        self.assertIsInstance(replay, ChorusDeterministicReplayCanonical)
        self.assertIsInstance(semantics, ChorusDeterministicReplaySemantics)


if __name__ == "__main__":
    unittest.main()
