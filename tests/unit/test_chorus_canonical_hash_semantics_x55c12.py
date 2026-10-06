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
    ChorusCanonicalHashCanonical,
    ChorusCanonicalHashSemantics,
    ChorusCanonicalHashValidationResult,
    build_chorus_canonical,
    build_chorus_canonical_hash_canonical,
    build_chorus_canonical_hash_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_canonical_hash_semantics,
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
    metadata_schedule: MapIR | None = None,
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
            "schedule": metadata_schedule if metadata_schedule is not None else MapIR(entries={}),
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


def _registries_priority_5() -> dict[str, dict]:
    return {
        "annotation": {
            "policy_a": {
                "scope": "scheduling",
                "precedence": 10,
                "effects": {"scheduling": {"priority": "5"}},
            },
            "mode": "closed_world",
            "__version__": "1.0",
        }
    }


def _registries_priority_7() -> dict[str, dict]:
    return {
        "annotation": {
            "policy_a": {
                "scope": "scheduling",
                "precedence": 10,
                "effects": {"scheduling": {"priority": "7"}},
            },
            "mode": "closed_world",
            "__version__": "1.0",
        }
    }


def _registries_alias_same_effects() -> dict[str, dict]:
    return {
        "annotation": {
            "policy_a": {
                "scope": "scheduling",
                "precedence": 10,
                "effects": {"scheduling": {"priority": "5"}},
            },
            "policy_b": {
                "scope": "scheduling",
                "precedence": 10,
                "effects": {"scheduling": {"priority": "5"}},
            },
            "mode": "closed_world",
            "__version__": "1.0",
        }
    }


class TestX55C12HashDeterminism(unittest.TestCase):
    def test_hash_is_stable_across_runs(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        first = build_chorus_canonical_hash_canonical(canonical)
        second = build_chorus_canonical_hash_canonical(canonical)

        self.assertEqual(first.canonical_hash, second.canonical_hash)
        self.assertEqual(first.canonical_payload, second.canonical_payload)

    def test_hash_changes_when_metadata_changes(self) -> None:
        base = _build_canonical(_chorus_effective())
        changed = _build_canonical(
            _chorus_effective(
                metadata_context=MapIR(entries={"topic": StringIR("different")}),
            )
        )

        a = build_chorus_canonical_hash_canonical(base)
        b = build_chorus_canonical_hash_canonical(changed)
        self.assertNotEqual(a.canonical_hash, b.canonical_hash)


class TestX55C12CrossSeriesInvariants(unittest.TestCase):
    def test_payload_includes_persona_and_cluster_hashes(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        hashed = build_chorus_canonical_hash_canonical(canonical)

        membership = hashed.canonical_payload.get("instance_membership", {})
        self.assertIn("persona_hashes", membership)
        self.assertIn("cluster_hashes", membership)
        self.assertEqual(len(membership.get("persona_hashes", ())), len(canonical.resolved_personas))
        self.assertEqual(len(membership.get("cluster_hashes", ())), len(canonical.resolved_clusters))

    def test_registry_effect_changes_modify_hash(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@policy_a": StringIR("")}),
            )
        )
        a = build_chorus_canonical_hash_canonical(canonical, registries=_registries_priority_5())
        b = build_chorus_canonical_hash_canonical(canonical, registries=_registries_priority_7())
        self.assertNotEqual(a.canonical_hash, b.canonical_hash)

    def test_annotation_ids_do_not_influence_hash_when_effects_equal(self) -> None:
        first = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@policy_a": StringIR("")}),
            )
        )
        second = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@policy_b": StringIR("")}),
            )
        )

        a = build_chorus_canonical_hash_canonical(first, registries=_registries_alias_same_effects())
        b = build_chorus_canonical_hash_canonical(second, registries=_registries_alias_same_effects())
        self.assertEqual(a.canonical_hash, b.canonical_hash)


class TestX55C12ScenaPreparationAndFormat(unittest.TestCase):
    def test_payload_includes_scena_lowering_preparation(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        hashed = build_chorus_canonical_hash_canonical(canonical)
        scena = hashed.canonical_payload.get("scena_lowering_preparation", {})

        self.assertIn("stages", scena)
        self.assertIn("transitions", scena)
        self.assertIn("lowerable_signature", scena)

    def test_hash_is_sha256_hex(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_canonical_hash_semantics(canonical)

        self.assertEqual(semantics.hash_canonical.hash_algorithm, "sha256")
        self.assertEqual(len(semantics.hash_canonical.canonical_hash), 64)
        self.assertEqual(len(bytes.fromhex(semantics.hash_canonical.canonical_hash)), 32)

    def test_payload_excludes_execution_time_outputs(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        hashed = build_chorus_canonical_hash_canonical(canonical)
        payload = hashed.canonical_payload

        self.assertNotIn("execution_trace", payload)
        self.assertNotIn("runtime_output", payload)


class TestX55C12ValidationAndTypes(unittest.TestCase):
    def test_validation_fails_on_unresolved_registry_annotation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@unknown": StringIR("true")}),
            )
        )
        validation = validate_chorus_canonical_hash_semantics(canonical, registries=_registries_priority_5())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("not declared in annotation registry" in err for err in validation.errors))

    def test_result_types_are_correct(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_canonical_hash_semantics(canonical)
        hash_canonical = build_chorus_canonical_hash_canonical(canonical)
        semantics = build_chorus_canonical_hash_semantics(canonical)

        self.assertIsInstance(validation, ChorusCanonicalHashValidationResult)
        self.assertIsInstance(hash_canonical, ChorusCanonicalHashCanonical)
        self.assertIsInstance(semantics, ChorusCanonicalHashSemantics)

    def test_builder_raises_on_invalid_hash_semantics(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@unknown": StringIR("true")}),
            )
        )
        with self.assertRaises(ChordIRError):
            build_chorus_canonical_hash_canonical(canonical, registries=_registries_priority_5())


if __name__ == "__main__":
    unittest.main()
