from __future__ import annotations

import pytest
import unittest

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
from chorais.runtime import (
    ChorusGlobalContextCanonical,
    ChorusGlobalContextSemantics,
    ChorusGlobalContextValidationResult,
    build_chorus_canonical_hash_semantics,
    build_chorus_canonical,
    build_chorus_deterministic_replay_semantics,
    build_chorus_execution_trace_semantics,
    build_chorus_governance_enforcement_semantics,
    build_chorus_global_context_canonical,
    build_chorus_memory_isolation_propagation_semantics,
    build_chorus_provider_invocation_semantics,
    build_chorus_safety_posture_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    interpret_chorus_global_context,
    validate_chorus_global_context_semantics,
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


def _chorus(
    name: str,
    version: str,
    context_profile: MapIR | None = None,
) -> ChorusEffectiveIR:
    if context_profile is None:
        context_profile = MapIR(
            entries={
                "context_stage": StringIR("chorus"),
                "base_context": MapIR(
                    entries={
                        "stage": StringIR("production"),
                        "region": StringIR("us-west"),
                    }
                ),
                "isolation_model": MapIR(entries={}),
                "propagation_model": MapIR(
                    entries={
                        "mode": StringIR("explicit"),
                        "allowed_keys": ListIR(items=[StringIR("stage"), StringIR("region")]),
                    }
                ),
                "merge_strategies": MapIR(entries={"strategy": StringIR("lexicographic")}),
            }
        )

    return ChorusEffectiveIR(
        name=name,
        version=version,
        assemblies={"alpha": _assembly("AlphaPipeline", "1.0")},
        routing={"edges": ListIR(items=[MapIR(entries={"from": StringIR("researcher@1.0"), "to": StringIR("analysis_team@1.0")})])},
        providers={"default": StringIR("openai")},
        memory={"scope": StringIR("shared")},
        safety={"posture": StringIR("strict")},
        execution={},
        metadata={
            "governance": MapIR(entries={}),
            "schedule": MapIR(entries={}),
            "context": context_profile,
            "expansions": MapIR(entries={}),
            "annotations": MapIR(entries={}),
            "meta": MapIR(entries={}),
        },
        uses=[],
    )


def _build_dependency_semantics(chorus_canonical):
    trace_semantics = build_chorus_execution_trace_semantics(chorus_canonical)
    hash_semantics = build_chorus_canonical_hash_semantics(chorus_canonical)
    replay_semantics = build_chorus_deterministic_replay_semantics(chorus_canonical)
    return {
        "provider": build_chorus_provider_invocation_semantics(chorus_canonical),
        "memory": build_chorus_memory_isolation_propagation_semantics(chorus_canonical),
        "governance": build_chorus_governance_enforcement_semantics(chorus_canonical),
        "safety": build_chorus_safety_posture_semantics(chorus_canonical),
        "trace": trace_semantics,
        "hash": hash_semantics,
        "replay": replay_semantics,
    }


def _build_canonical():
    persona_canonical = build_persona_canonical(
        _persona("researcher", "1.0"),
        registries={"provider": {"openai": {}}},
    )
    cluster_canonical = build_cluster_canonical(
        _cluster("analysis_team", "1.0"),
        registries={"persona": {}},
    )
    chorus = _chorus("data_processor", "1.0")
    return build_chorus_canonical(
        chorus,
        persona_members=["researcher@1.0"],
        cluster_members=["analysis_team@1.0"],
        registries={
            "persona": {"researcher@1.0": persona_canonical},
            "cluster": {"analysis_team@1.0": cluster_canonical},
        },
    )


class TestChorusGlobalContextCanonical(unittest.TestCase):
    def test_canonical_builds_with_deterministic_hash(self) -> None:
        chorus_canonical = _build_canonical()
        context_canonical = build_chorus_global_context_canonical(chorus_canonical)

        self.assertIsInstance(context_canonical, ChorusGlobalContextCanonical)
        self.assertEqual(context_canonical.chorus_id, "data_processor@1.0")
        self.assertEqual(context_canonical.context_hash, build_chorus_global_context_canonical(chorus_canonical).context_hash)

    def test_canonical_preserves_propagation_mode(self) -> None:
        context_canonical = build_chorus_global_context_canonical(_build_canonical())
        self.assertEqual(context_canonical.propagation_model.get("mode"), "explicit")


class TestChorusGlobalContextValidation(unittest.TestCase):
    def test_validation_success_on_valid_context(self) -> None:
        result = validate_chorus_global_context_semantics(_build_canonical())
        self.assertIsInstance(result, ChorusGlobalContextValidationResult)
        self.assertTrue(result.is_valid)
        self.assertEqual(result.errors, ())

    def test_validation_detects_invalid_stage(self) -> None:
        context_profile = MapIR(
            entries={
                "context_stage": StringIR("invalid_stage"),
                "base_context": MapIR(entries={}),
                "isolation_model": MapIR(entries={}),
                "propagation_model": MapIR(entries={}),
                "merge_strategies": MapIR(entries={}),
            }
        )
        chorus = _chorus("data_processor", "1.0", context_profile=context_profile)
        chorus_canonical = build_chorus_canonical(chorus, persona_members=["researcher@1.0"], cluster_members=["analysis_team@1.0"])
        result = validate_chorus_global_context_semantics(chorus_canonical)

        self.assertFalse(result.is_valid)
        self.assertTrue(any("context_stage" in item for item in result.errors))


class TestChorusGlobalContextSemantics(unittest.TestCase):
    def test_interpret_builds_semantics(self) -> None:
        chorus_canonical = _build_canonical()
        deps = _build_dependency_semantics(chorus_canonical)

        semantics = interpret_chorus_global_context(
            chorus_canonical,
            deps["provider"],
            deps["memory"],
            deps["governance"],
            deps["safety"],
            deps["trace"],
            deps["hash"],
            deps["replay"],
        )

        self.assertIsInstance(semantics, ChorusGlobalContextSemantics)
        self.assertTrue(bool(semantics.semantics_hash))
        self.assertTrue(semantics.isolation_enforcement.get("enforced"))
        self.assertIn("member_contexts", semantics.scena_context_model)

    def test_semantics_hash_is_deterministic(self) -> None:
        chorus_canonical = _build_canonical()
        deps = _build_dependency_semantics(chorus_canonical)

        semantics_a = interpret_chorus_global_context(
            chorus_canonical,
            deps["provider"],
            deps["memory"],
            deps["governance"],
            deps["safety"],
            deps["trace"],
            deps["hash"],
            deps["replay"],
        )
        semantics_b = interpret_chorus_global_context(
            chorus_canonical,
            deps["provider"],
            deps["memory"],
            deps["governance"],
            deps["safety"],
            deps["trace"],
            deps["hash"],
            deps["replay"],
        )

        self.assertEqual(semantics_a.semantics_hash, semantics_b.semantics_hash)


if __name__ == "__main__":
    unittest.main()
