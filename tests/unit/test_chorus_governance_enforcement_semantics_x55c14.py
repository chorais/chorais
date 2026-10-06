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
    ChorusGovernanceEnforcementCanonical,
    ChorusGovernanceEnforcementSemantics,
    ChorusGovernanceEnforcementValidationResult,
    build_chorus_canonical,
    build_chorus_governance_enforcement_canonical,
    build_chorus_governance_enforcement_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_governance_enforcement_semantics,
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
    metadata_governance: MapIR | None = None,
    metadata_annotations: MapIR | None = None,
    execution_authority: MapIR | None = None,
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
        execution={
            "temperature": NumberIR(0.1),
            "max_tokens": NumberIR(256),
            "authority": execution_authority if execution_authority is not None else MapIR(entries={"granted": ListIR(items=[StringIR("provider:invoke")])}),
        },
        metadata={
            "governance": metadata_governance
            if metadata_governance is not None
            else MapIR(
                entries={
                    "safety_posture": StringIR("strict"),
                    "capability_restrictions": MapIR(
                        entries={
                            "allow": ListIR(items=[StringIR("provider:openai")]),
                            "deny": ListIR(items=[StringIR("tool:danger")]),
                        }
                    ),
                }
            ),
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


def _registry_overrides_annotation() -> dict[str, dict]:
    return {
        "annotation": {
            "mode": "closed_world",
            "priority": {
                "scope": "scheduling",
                "effects": {"scheduling": {"priority": "5"}},
            },
            "governance": {
                "scope": "governance",
                "effects": {"governance": {"safety_posture": "permissive"}},
            },
            "__version__": "1.0",
        },
        "governance": {
            "chorus-default": {},
            "default": {
                "required_capabilities": ["provider:openai"],
                "required_authority": ["provider:invoke"],
                "safety_posture": "strict",
            }
        },
    }


class TestX55C14GovernanceDeterminism(unittest.TestCase):
    def test_enforcement_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_governance_enforcement_canonical(canonical)
        second = build_chorus_governance_enforcement_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.governance_hash, second.governance_hash)

    def test_lowering_phase_contains_scena_governance_sections(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        governance = build_chorus_governance_enforcement_canonical(canonical)

        self.assertIn("safety", governance.lowering_enforcement)
        self.assertIn("allow", governance.lowering_enforcement)
        self.assertIn("deny", governance.lowering_enforcement)
        self.assertIn("metadata", governance.lowering_enforcement)
        self.assertIn("on_error", governance.lowering_enforcement)


class TestX55C14CapabilityAuthoritySafety(unittest.TestCase):
    def test_missing_capability_fails_pre_lowering(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_governance=MapIR(
                    entries={
                        "required_capabilities": ListIR(items=[StringIR("tool:code")]),
                        "capability_restrictions": MapIR(
                            entries={"allow": ListIR(items=[StringIR("provider:openai")])}
                        ),
                    }
                )
            )
        )

        validation = validate_chorus_governance_enforcement_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("missing required capability" in err for err in validation.errors))

    def test_missing_authority_fails_pre_lowering(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_governance=MapIR(entries={"required_authority": ListIR(items=[StringIR("memory:write")])}),
                execution_authority=MapIR(entries={"granted": ListIR(items=[StringIR("provider:invoke")])}),
            )
        )

        validation = validate_chorus_governance_enforcement_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("insufficient authority" in err for err in validation.errors))


class TestX55C14RegistryAnnotationPrecedence(unittest.TestCase):
    def test_registry_governance_constraints_are_applied(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(entries={"@priority": StringIR("5")}),
            )
        )

        governance = build_chorus_governance_enforcement_canonical(
            canonical,
            registries=_registry_overrides_annotation(),
        )

        safety = governance.runtime_enforcement.get("safety_posture", {})
        self.assertEqual(safety.get("effective"), "strict")
        self.assertTrue(safety.get("registry_precedence"))


class TestX55C14TraceReplayAndTypes(unittest.TestCase):
    def test_trace_and_replay_record_same_governance(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        semantics = build_chorus_governance_enforcement_semantics(canonical)

        self.assertTrue(semantics.enforcement.get("trace_records_governance"))
        self.assertTrue(semantics.enforcement.get("replay_reproduces_governance"))

    def test_result_types_are_correct(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_governance_enforcement_semantics(canonical)
        governance = build_chorus_governance_enforcement_canonical(canonical)
        semantics = build_chorus_governance_enforcement_semantics(canonical)

        self.assertIsInstance(validation, ChorusGovernanceEnforcementValidationResult)
        self.assertIsInstance(governance, ChorusGovernanceEnforcementCanonical)
        self.assertIsInstance(semantics, ChorusGovernanceEnforcementSemantics)

    def test_builder_raises_on_invalid_governance_enforcement(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_governance=MapIR(
                    entries={
                        "required_capabilities": ListIR(items=[StringIR("tool:code")]),
                        "capability_restrictions": MapIR(
                            entries={"allow": ListIR(items=[StringIR("provider:openai")])}
                        ),
                    }
                )
            )
        )

        with self.assertRaises(ChordIRError):
            build_chorus_governance_enforcement_canonical(canonical)


if __name__ == "__main__":
    unittest.main()
