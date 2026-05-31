from __future__ import annotations

import pytest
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
    ChorusProviderInvocationCanonical,
    ChorusProviderInvocationSemantics,
    ChorusProviderInvocationValidationResult,
    build_chorus_canonical,
    build_chorus_provider_invocation_canonical,
    build_chorus_provider_invocation_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_provider_invocation_semantics,
)


pytestmark = pytest.mark.slow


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


def _chorus_effective(*, metadata_annotations: MapIR | None = None) -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={"alpha": _assembly("AlphaPipeline", "1.0")},
        routing={
            "edges": ListIR(
                items=[MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")})]
            ),
        },
        providers={
            "default": StringIR("openai"),
            "fallback": StringIR("anthropic"),
        },
        memory={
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
        registries={"provider": {"openai": {}, "anthropic": {}}},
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


def _provider_registries() -> dict[str, dict]:
    return {
        "annotation": {
            "mode": "closed_world",
            "prov_policy": {
                "scope": "provider",
                "effects": {
                    "providers": {
                        "override": "openai",
                        "allow": ["openai", "anthropic"],
                        "required_capabilities": ["text"],
                        "required_authority": ["runtime:invoke"],
                    }
                },
            },
            "__version__": "1.0",
        },
        "provider": {
            "openai": {"id": "openai", "version": "1"},
            "anthropic": {"id": "anthropic", "version": "1"},
            "default": {
                "forced_provider": "anthropic",
                "allowed_providers": ["openai", "anthropic"],
                "required_capabilities": ["text"],
                "required_authority": ["runtime:invoke"],
            }
        },
    }


def _invalid_provider_registries() -> dict[str, dict]:
    return {
        "annotation": {
            "mode": "closed_world",
            "__version__": "1.0",
        },
        "provider": {
            "openai": {"id": "openai", "version": "1"},
            "anthropic": {"id": "anthropic", "version": "1"},
            "default": {
                "forced_provider": "openai",
                "forbidden_providers": ["openai"],
                "required_capabilities": ["text"],
                "required_authority": ["runtime:invoke"],
            }
        },
    }


class TestX55C17ProviderDeterminism(unittest.TestCase):
    def test_provider_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_provider_invocation_canonical(canonical)
        second = build_chorus_provider_invocation_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.invocation_hash, second.invocation_hash)

    def test_pipeline_contains_five_required_phases(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        provider = build_chorus_provider_invocation_canonical(canonical)

        self.assertIn("phase_1_pre_invocation_validation", provider.invocation_pipeline)
        self.assertIn("phase_2_input_construction", provider.invocation_pipeline)
        self.assertIn("phase_3_provider_execution", provider.invocation_pipeline)
        self.assertIn("phase_4_output_validation", provider.invocation_pipeline)
        self.assertIn("phase_5_output_integration", provider.invocation_pipeline)


class TestX55C17ProviderPrecedence(unittest.TestCase):
    def test_registry_forced_provider_overrides_annotation_override(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(metadata_annotations=MapIR(entries={"@prov_policy": StringIR("true")}))
        )

        provider = build_chorus_provider_invocation_canonical(canonical, registries=_provider_registries())

        self.assertEqual(provider.provider_selection.get("selected_provider"), "anthropic")
        self.assertEqual(provider.provider_selection.get("selection_phase"), "registry")


class TestX55C17ProviderValidation(unittest.TestCase):
    def test_forbidden_forced_provider_fails_validation(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_provider_invocation_semantics(
            canonical,
            registries=_invalid_provider_registries(),
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(
            any("provider output validation failed: registry_validation" in err for err in validation.errors)
            or any("cannot proceed" in err for err in validation.errors)
        )


class TestX55C17TraceReplayAndTypes(unittest.TestCase):
    def test_trace_and_replay_record_same_provider(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_provider_invocation_semantics(canonical)

        self.assertTrue(semantics.enforcement.get("trace_records_provider"))
        self.assertTrue(semantics.enforcement.get("replay_reproduces_provider"))

    def test_result_types_are_correct(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_provider_invocation_semantics(canonical)
        provider = build_chorus_provider_invocation_canonical(canonical)
        semantics = build_chorus_provider_invocation_semantics(canonical)

        self.assertIsInstance(validation, ChorusProviderInvocationValidationResult)
        self.assertIsInstance(provider, ChorusProviderInvocationCanonical)
        self.assertIsInstance(semantics, ChorusProviderInvocationSemantics)

    def test_builder_raises_on_invalid_provider_semantics(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        with self.assertRaises(ChordIRError):
            build_chorus_provider_invocation_canonical(
                canonical,
                registries=_invalid_provider_registries(),
            )


if __name__ == "__main__":
    unittest.main()
