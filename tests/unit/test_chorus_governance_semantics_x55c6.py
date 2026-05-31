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
from chorais.runtime.orchestration import (
    build_chorus_canonical,
    build_chorus_governance_canonical,
    build_chorus_governance_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    detect_chorus_governance_metadata_concerns,
    draft_chorus_governance_dc_ticket,
    validate_chorus_governance_semantics,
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
            "governance": MapIR(entries={"safety_posture": StringIR("strict")}),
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
    execution: dict[str, object] | None = None,
    metadata_governance: MapIR | None = None,
    metadata_schedule: MapIR | None = None,
    metadata_annotations: MapIR | None = None,
    metadata_expansions: MapIR | None = None,
) -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={"alpha": _assembly("AlphaPipeline", "1.0")},
        routing={
            "edges": ListIR(
                items=[MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")})]
            )
        },
        providers={"default": StringIR("openai")},
        memory={"scope": StringIR("shared")},
        safety=safety if safety is not None else {"posture": StringIR("strict")},
        execution=execution
        if execution is not None
        else {
            "governance": MapIR(
                entries={
                    "profile": StringIR("chorus-default"),
                    "error_handling": MapIR(entries={"policy": StringIR("fail-fast")}),
                }
            ),
            "authority": MapIR(entries={"mode": StringIR("deterministic")}),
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
                            "deny": ListIR(items=[StringIR("dangerous_tool")]),
                        }
                    ),
                    "observability": MapIR(entries={"verbosity": StringIR("audit")}),
                }
            ),
            "schedule": metadata_schedule if metadata_schedule is not None else MapIR(entries={}),
            "context": MapIR(entries={}),
            "expansions": metadata_expansions if metadata_expansions is not None else MapIR(entries={}),
            "annotations": metadata_annotations if metadata_annotations is not None else MapIR(entries={}),
            "meta": MapIR(entries={}),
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
        },
    )


class TestX55C6ChorusGovernanceSemantics(unittest.TestCase):
    def test_governance_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_governance_canonical(canonical)
        second = build_chorus_governance_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.governance_hash, second.governance_hash)

    def test_explicit_governance_overrides_annotation_and_expansion(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_annotations=MapIR(
                    entries={
                        "@governance": MapIR(entries={"safety_posture": StringIR("balanced")}),
                    }
                ),
                metadata_expansions=MapIR(
                    entries={
                        "governance": MapIR(entries={"safety_posture": StringIR("cluster-balanced")}),
                    }
                ),
            )
        )

        governance = build_chorus_governance_canonical(canonical)

        self.assertEqual(governance.safety_posture, "strict")

    def test_conflicting_allow_and_deny_capabilities_are_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_governance=MapIR(
                    entries={
                        "capability_restrictions": MapIR(
                            entries={
                                "allow": ListIR(items=[StringIR("tool:x")]),
                                "deny": ListIR(items=[StringIR("tool:x")]),
                            }
                        )
                    }
                )
            )
        )

        validation = validate_chorus_governance_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("allow/deny overlap" in error for error in validation.errors))

    def test_governance_conflict_with_schedule_error_policy_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                execution={
                    "governance": MapIR(
                        entries={
                            "error_handling": MapIR(entries={"policy": StringIR("fail-fast")}),
                        }
                    )
                },
                metadata_schedule=MapIR(entries={"error_policy": StringIR("fail-soft")}),
            )
        )

        validation = validate_chorus_governance_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("conflicts with schedule error_policy" in error for error in validation.errors))

    def test_governance_profile_registry_check_is_exact(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                execution={
                    "governance": MapIR(entries={"profile": StringIR("strict-governance")}),
                }
            )
        )

        validation = validate_chorus_governance_semantics(
            canonical,
            registries={"governance": {"default": {}}},
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("is not declared in governance registry" in error for error in validation.errors))

    def test_runtime_enforcement_targets_persona_and_cluster_uniformly(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        semantics = build_chorus_governance_semantics(canonical)

        self.assertEqual(semantics.enforcement["uniform_targets"], ("ask", "review"))

    def test_scena_governance_surface_contains_required_sections(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        semantics = build_chorus_governance_semantics(canonical)

        self.assertIn("safety", semantics.scena_governance)
        self.assertIn("allow", semantics.scena_governance)
        self.assertIn("deny", semantics.scena_governance)
        self.assertIn("metadata", semantics.scena_governance)
        self.assertIn("transitions", semantics.scena_governance)

    def test_unauthorised_override_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                execution={
                    "governance": MapIR(
                        entries={
                            "override_rules": MapIR(entries={"member_override_allowed": StringIR("false")}),
                        }
                    )
                },
                metadata_annotations=MapIR(entries={"@authority_override": StringIR("true")}),
            )
        )

        validation = validate_chorus_governance_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("unauthorised authority override" in error for error in validation.errors))

    def test_concerns_and_dc_ticket_generation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                safety={"posture": StringIR("balanced")},
                metadata_governance=MapIR(entries={}),
                execution={
                    "authority": MapIR(entries={"mode": StringIR("majority")}),
                    "governance": MapIR(
                        entries={
                            "error_handling": MapIR(entries={"policy": StringIR("fail-soft"), "retry_count": NumberIR(4)}),
                        }
                    ),
                },
            )
        )

        governance = build_chorus_governance_canonical(canonical)
        concerns = detect_chorus_governance_metadata_concerns(canonical, governance.to_dict())
        ticket = draft_chorus_governance_dc_ticket(canonical, concerns)

        self.assertTrue(len(concerns) > 0)
        self.assertIn("# X.5.5.C.6.DC - Chorus Governance Design Change", ticket)

    def test_builder_raises_on_invalid_governance(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_governance=MapIR(
                    entries={
                        "capability_restrictions": MapIR(
                            entries={
                                "allow": ListIR(items=[StringIR("tool:x")]),
                                "deny": ListIR(items=[StringIR("tool:x")]),
                            }
                        )
                    }
                )
            )
        )

        with self.assertRaises(ChordIRError):
            build_chorus_governance_canonical(canonical)


if __name__ == "__main__":
    unittest.main()
