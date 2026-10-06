from __future__ import annotations

import pytest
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
    ChorusMemoryIsolationPropagationCanonical,
    ChorusMemoryIsolationPropagationSemantics,
    ChorusMemoryIsolationPropagationValidationResult,
    build_chorus_canonical,
    build_chorus_memory_isolation_propagation_canonical,
    build_chorus_memory_isolation_propagation_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_memory_isolation_propagation_semantics,
)


pytestmark = pytest.mark.slow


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
            "memory_scopes": ListIR(items=[StringIR("persona:session")]),
            "context": MapIR(entries={"persona_tag": StringIR("analyst")}),
        },
    )


def _cluster_effective() -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name="ReviewCluster",
        version="1.0",
        fields={
            "personas": ListIR(items=[StringIR("Analyst@1.0")]),
            "context": MapIR(entries={"memory": MapIR(entries={"scopes": ListIR(items=[StringIR("cluster:session")])})}),
        },
    )


def _chorus_effective(
    *,
    memory: dict[str, object] | None = None,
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
        memory=memory
        if memory is not None
        else {
            "scope": StringIR("shared"),
            "allow": ListIR(items=[StringIR("chorus:shared")]),
            "deny": ListIR(items=[StringIR("persona:private")]),
        },
        safety={"posture": StringIR("strict")},
        execution={"temperature": NumberIR(0.1), "max_tokens": NumberIR(256)},
        metadata={
            "governance": MapIR(entries={"safety_posture": StringIR("strict")}),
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


def _memory_registries() -> dict[str, dict]:
    return {
        "annotation": {
            "mode": "closed_world",
            "mem_policy": {
                "scope": "memory",
                "effects": {
                    "memory": {
                        "propagate": {"merge_strategy": "override", "target": "review"},
                        "redact": ["secret_key"],
                    }
                },
            },
            "__version__": "1.0",
        },
        "memory": {
            "default": {
                "mode": "override",
                "allowed_scopes": ["chorus:shared", "cluster:session"],
                "forbidden_scopes": ["persona:private"],
                "propagation_rules": {"merge_strategy": "lexicographic", "target": "review"},
                "redaction_rules": ["token"],
            }
        },
    }


def _invalid_memory_registries() -> dict[str, dict]:
    return {
        "annotation": {
            "mode": "closed_world",
            "__version__": "1.0",
        },
        "memory": {
            "default": {
                "mode": "override",
                "forbidden_scopes": ["scope:global"],
            }
        },
    }


class TestX55C16MemoryDeterminism(unittest.TestCase):
    def test_memory_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_memory_isolation_propagation_canonical(canonical)
        second = build_chorus_memory_isolation_propagation_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.memory_hash, second.memory_hash)

    def test_scena_memory_contains_required_sections(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        memory = build_chorus_memory_isolation_propagation_canonical(canonical)

        self.assertIn("memory", memory.scena_memory)
        self.assertIn("transition_memory_rules", memory.scena_memory)
        self.assertIn("scena_memory_surface", memory.scena_memory)


class TestX55C16MemoryPrecedence(unittest.TestCase):
    def test_registry_memory_overrides_annotation_memory(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@mem_policy": StringIR("true")}),
            )
        )

        memory = build_chorus_memory_isolation_propagation_canonical(canonical, registries=_memory_registries())

        self.assertEqual(memory.propagation_model.get("merge_strategy"), "lexicographic")


class TestX55C16MemoryValidation(unittest.TestCase):
    def test_forbidden_global_scope_fails_validation(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_memory_isolation_propagation_semantics(
            canonical,
            registries=_invalid_memory_registries(),
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("scope:global" in err for err in validation.errors))

    def test_invalid_propagation_target_fails_validation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                memory={
                    "scope": StringIR("shared"),
                    "allow": ListIR(items=[StringIR("chorus:shared")]),
                    "propagate": MapIR(entries={"target": StringIR("missing"), "merge_strategy": StringIR("lexicographic")}),
                }
            )
        )

        validation = validate_chorus_memory_isolation_propagation_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("propagation target 'missing'" in err for err in validation.errors))


class TestX55C16TraceReplayAndTypes(unittest.TestCase):
    def test_trace_and_replay_record_same_memory(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_memory_isolation_propagation_semantics(canonical)

        self.assertTrue(semantics.enforcement.get("trace_records_memory"))
        self.assertTrue(semantics.enforcement.get("replay_reproduces_memory"))

    def test_result_types_are_correct(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_memory_isolation_propagation_semantics(canonical)
        memory = build_chorus_memory_isolation_propagation_canonical(canonical)
        semantics = build_chorus_memory_isolation_propagation_semantics(canonical)

        self.assertIsInstance(validation, ChorusMemoryIsolationPropagationValidationResult)
        self.assertIsInstance(memory, ChorusMemoryIsolationPropagationCanonical)
        self.assertIsInstance(semantics, ChorusMemoryIsolationPropagationSemantics)

    def test_builder_raises_on_invalid_memory_semantics(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        with self.assertRaises(ChordIRError):
            build_chorus_memory_isolation_propagation_canonical(
                canonical,
                registries=_invalid_memory_registries(),
            )


if __name__ == "__main__":
    unittest.main()
