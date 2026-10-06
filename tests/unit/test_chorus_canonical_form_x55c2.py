from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import (
    ChorusEffectiveIR,
    ClusterEffectiveIR,
    DependencyIR,
    AssemblyEffectiveIR,
    ListIR,
    MapIR,
    NameVersionRef,
    NormalizedGraph,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.runtime.orchestration import (
    build_chorus_canonical,
    build_cluster_canonical,
    build_persona_canonical,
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


def _chorus() -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="Suite",
        version="1.0",
        assemblies={
            "alpha": _assembly("Alpha", "1.0"),
            "beta": _assembly("Beta", "1.0"),
        },
        routing={
            "edges": ListIR(
                items=[MapIR(entries={"from": StringIR("alpha"), "to": StringIR("beta")})]
            )
        },
        providers={"llm": StringIR("openai")},
        memory={"scope": StringIR("shared")},
        safety={"profile": StringIR("strict")},
        execution={"mode": StringIR("local")},
        metadata={
            "governance": MapIR(entries={"profile": StringIR("strict")}),
            "schedule": MapIR(entries={"profile": StringIR("serial")}),
            "meta": MapIR(entries={"owner": StringIR("ops")}),
        },
        uses=[
            DependencyIR(dependency_type="persona", name="Analyst", version="1.0", alias="ask"),
            DependencyIR(dependency_type="cluster", name="Review", version="1.0", alias="review"),
        ],
    )


def _persona(name: str) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(name=name, version="1.0", fields={"provider": StringIR("openai")})


def _cluster(*, members: list[str]) -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name="Review",
        version="1.0",
        fields={"personas": ListIR(items=[StringIR(member) for member in members])},
    )


class TestX55C2ChorusCanonicalForm(unittest.TestCase):
    def test_mixed_membership_and_hash_are_deterministic(self) -> None:
        first = build_chorus_canonical(
            _chorus(),
            persona_members=["ask"],
            cluster_members=["review"],
        )
        second = build_chorus_canonical(
            _chorus(),
            persona_members=["ask"],
            cluster_members=["review"],
        )

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.canonical_hash, second.canonical_hash)
        self.assertEqual(first.persona_members, ("ask",))
        self.assertEqual(first.cluster_members, ("review",))

    def test_canonical_surfaces_are_exposed(self) -> None:
        canonical = build_chorus_canonical(
            _chorus(),
            persona_members=["ask"],
            cluster_members=["review"],
        )

        self.assertEqual(canonical.providers_surface["llm"], "openai")
        self.assertEqual(canonical.memory_surface["scope"], "shared")
        self.assertEqual(canonical.safety_surface["profile"], "strict")
        self.assertEqual(canonical.execution_surface["mode"], "local")
        self.assertIn("edges", canonical.routing_surface)
        self.assertIn("governance", canonical.metadata_surface)
        self.assertEqual(tuple(sorted(canonical.assemblies_surface.keys())), ("alpha", "beta"))

    def test_graph_nodes_include_members_and_assemblies(self) -> None:
        canonical = build_chorus_canonical(
            _chorus(),
            persona_members=["ask"],
            cluster_members=["review"],
        )
        self.assertEqual(canonical.orchestration_graph.nodes, ("alpha", "ask", "beta", "review"))

    def test_duplicate_persona_alias_is_rejected(self) -> None:
        with self.assertRaises(ChordIRError):
            build_chorus_canonical(
                _chorus(),
                persona_members=["ask", "ask"],
            )

    def test_alias_overlap_between_persona_and_cluster_is_rejected(self) -> None:
        with self.assertRaises(ChordIRError):
            build_chorus_canonical(
                _chorus(),
                persona_members=["shared"],
                cluster_members=["shared"],
            )

    def test_unknown_routing_node_is_rejected(self) -> None:
        bad = ChorusEffectiveIR(
            name="Suite",
            version="1.0",
            assemblies={"alpha": _assembly("Alpha", "1.0")},
            routing={
                "edges": ListIR(
                    items=[MapIR(entries={"from": StringIR("alpha"), "to": StringIR("missing")})]
                )
            },
            metadata={},
            uses=[],
        )
        with self.assertRaises(ChordIRError):
            build_chorus_canonical(bad)

    def test_resolved_member_canonicals_are_recorded(self) -> None:
        persona_canonical = build_persona_canonical(_persona("Analyst"))
        cluster_canonical = build_cluster_canonical(_cluster(members=["writer"]))

        canonical = build_chorus_canonical(
            _chorus(),
            persona_members=["ask"],
            cluster_members=["review"],
            registries={
                "persona": {"ask": persona_canonical},
                "cluster": {"review": cluster_canonical},
                "governance": {"strict": {}},
                "scheduling": {"serial": {}},
            },
        )

        self.assertIn("ask", canonical.resolved_personas)
        self.assertIn("review", canonical.resolved_clusters)

    def test_direct_and_indirect_same_persona_instance_is_rejected(self) -> None:
        persona_canonical = build_persona_canonical(_persona("Analyst"))
        cluster_canonical = build_cluster_canonical(_cluster(members=["ask"]))

        with self.assertRaises(ChordIRError):
            build_chorus_canonical(
                _chorus(),
                persona_members=["ask"],
                cluster_members=["review"],
                registries={
                    "persona": {"ask": persona_canonical},
                    "cluster": {"review": cluster_canonical},
                    "governance": {"strict": {}},
                    "scheduling": {"serial": {}},
                },
            )

    def test_canonical_hash_changes_when_surface_changes(self) -> None:
        base = _chorus()
        variant = _chorus()
        variant.providers = {"llm": StringIR("anthropic")}

        base_canonical = build_chorus_canonical(base, persona_members=["ask"], cluster_members=["review"])
        variant_canonical = build_chorus_canonical(
            variant,
            persona_members=["ask"],
            cluster_members=["review"],
        )

        self.assertNotEqual(base_canonical.canonical_hash, variant_canonical.canonical_hash)


if __name__ == "__main__":
    unittest.main()
