from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import (
    ChorusEffectiveIR,
    ClusterEffectiveIR,
    EffectiveAssemblyIR,
    ListIR,
    MapIR,
    NameVersionRef,
    NormalizedGraph,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.runtime.orchestration import (
    build_chorus_canonical,
    build_chorus_runtime,
    build_cluster_canonical,
    build_cluster_runtime,
    build_persona_canonical,
    build_persona_runtime,
    lower_chorus_to_scena_graph,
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


def _chorus_effective() -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={
            "beta": _assembly("BetaPipeline", "1.0"),
            "alpha": _assembly("AlphaPipeline", "1.0"),
        },
        routing={
            "edges": ListIR(
                items=[
                    MapIR(entries={"from": StringIR("alpha"), "to": StringIR("beta")}),
                ]
            ),
        },
        metadata={
            "governance": MapIR(entries={"profile": StringIR("strict")}),
            "schedule": MapIR(entries={"max_parallel": NumberIR(1)}),
            "context": MapIR(entries={"topic": StringIR("analysis")}),
            "expand": MapIR(entries={"uses": ListIR(items=[StringIR("chorus.base@1.0")])}),
        },
        uses=[
            NameVersionRef(name="Analyst", version="1.0"),
        ],
    )


def _persona(name: str) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version="1.0",
        fields={"provider": StringIR("openai")},
    )


def _cluster_effective() -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name="ReviewCluster",
        version="1.0",
        fields={
            "personas": ListIR(
                items=[StringIR("Writer@1.0"), StringIR("Analyst@1.0")]
            ),
            "governance": MapIR(entries={"profile": StringIR("strict")}),
        },
    )


class TestX5504ChorusCanonical(unittest.TestCase):
    def test_chorus_canonical_is_deterministic(self) -> None:
        chorus = _chorus_effective()
        first = build_chorus_canonical(
            chorus,
            persona_members=["Analyst@1.0", "Writer@1.0"],
            cluster_members=["ReviewCluster@1.0"],
        )
        second = build_chorus_canonical(
            chorus,
            persona_members=["Writer@1.0", "Analyst@1.0"],
            cluster_members=["ReviewCluster@1.0"],
        )
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.persona_members, ("Analyst@1.0", "Writer@1.0"))
        self.assertEqual(first.cluster_members, ("ReviewCluster@1.0",))
        self.assertEqual(first.assembly_keys, ("alpha", "beta"))

    def test_chorus_canonical_assembly_keys_are_sorted(self) -> None:
        chorus = _chorus_effective()
        canonical = build_chorus_canonical(chorus)
        self.assertEqual(canonical.assembly_keys, ("alpha", "beta"))
        self.assertEqual(canonical.orchestration_graph.nodes, ("alpha", "beta"))

    def test_chorus_registry_validation_raises_on_missing_governance(self) -> None:
        chorus = _chorus_effective()
        with self.assertRaises(ChordIRError):
            build_chorus_canonical(
                chorus,
                registries={"governance": {"lenient": {}}},
                filename="chorus.chord",
            )

    def test_chorus_registry_validation_raises_on_missing_expansion(self) -> None:
        chorus = _chorus_effective()
        with self.assertRaises(ChordIRError):
            build_chorus_canonical(
                chorus,
                registries={
                    "governance": {"strict": {}},
                    "expansion": {"other.base@1.0": {}},
                },
                filename="chorus.chord",
            )

    def test_chorus_registry_validation_raises_on_missing_persona_member(self) -> None:
        chorus = _chorus_effective()
        with self.assertRaises(ChordIRError):
            build_chorus_canonical(
                chorus,
                persona_members=["Analyst@1.0", "Ghost@1.0"],
                registries={
                    "persona": {"Analyst@1.0": {}},
                    "governance": {"strict": {}},
                    "expansion": {"chorus.base@1.0": {}},
                },
                filename="chorus.chord",
            )


class TestX5504ChorusRuntime(unittest.TestCase):
    def _make_persona_runtime(self, name: str):
        canonical = build_persona_canonical(
            _persona(name),
            registries={"provider": {"openai": {"adapter": "p"}}},
        )
        return build_persona_runtime(
            canonical,
            registries={"provider": {"openai": {"adapter": "p"}}},
        )

    def _make_cluster_runtime(self):
        p_analyst = self._make_persona_runtime("Analyst")
        p_writer = self._make_persona_runtime("Writer")
        cluster_canonical = build_cluster_canonical(
            _cluster_effective(),
            registries={"persona": {"Writer@1.0": {}, "Analyst@1.0": {}}},
        )
        return build_cluster_runtime(
            cluster_canonical,
            persona_runtimes={
                "Analyst@1.0": p_analyst,
                "Writer@1.0": p_writer,
            },
        )

    def test_chorus_runtime_is_deterministic(self) -> None:
        chorus = _chorus_effective()
        canonical = build_chorus_canonical(
            chorus,
            persona_members=["Analyst@1.0"],
            cluster_members=["ReviewCluster@1.0"],
            registries={
                "persona": {"Analyst@1.0": {}},
                "cluster": {"ReviewCluster@1.0": {}},
                "governance": {"strict": {}},
                "expansion": {"chorus.base@1.0": {}},
            },
        )

        p_analyst = self._make_persona_runtime("Analyst")
        cluster_rt = self._make_cluster_runtime()

        first = build_chorus_runtime(
            canonical,
            persona_runtimes={"Analyst@1.0": p_analyst},
            cluster_runtimes={"ReviewCluster@1.0": cluster_rt},
        )
        second = build_chorus_runtime(
            canonical,
            persona_runtimes={"Analyst@1.0": p_analyst},
            cluster_runtimes={"ReviewCluster@1.0": cluster_rt},
        )
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.deterministic_seed, second.deterministic_seed)

    def test_chorus_runtime_missing_persona_raises(self) -> None:
        chorus = _chorus_effective()
        canonical = build_chorus_canonical(
            chorus,
            persona_members=["Analyst@1.0"],
        )
        with self.assertRaises(ChordIRError):
            build_chorus_runtime(canonical, persona_runtimes={})

    def test_chorus_runtime_missing_cluster_raises(self) -> None:
        chorus = _chorus_effective()
        canonical = build_chorus_canonical(
            chorus,
            cluster_members=["ReviewCluster@1.0"],
        )
        with self.assertRaises(ChordIRError):
            build_chorus_runtime(canonical, cluster_runtimes={})


class TestX5504ChorusScenaLowering(unittest.TestCase):
    def test_chorus_lowering_is_deterministic(self) -> None:
        chorus = _chorus_effective()
        canonical = build_chorus_canonical(chorus)
        first = lower_chorus_to_scena_graph(canonical)
        second = lower_chorus_to_scena_graph(canonical)
        self.assertEqual(first, second)

    def test_chorus_lowering_respects_graph_order(self) -> None:
        chorus = _chorus_effective()
        canonical = build_chorus_canonical(chorus)
        result = lower_chorus_to_scena_graph(canonical)
        # alpha -> beta edge means alpha should appear before beta in topological order
        stage_names = [s["name"] for s in result["stages"]]
        self.assertLess(stage_names.index("alpha"), stage_names.index("beta"))
        # transition should exist from alpha to beta
        alpha_stage_id = next(s["id"] for s in result["stages"] if s["name"] == "alpha")
        beta_stage_id = next(s["id"] for s in result["stages"] if s["name"] == "beta")
        self.assertIn({"from": alpha_stage_id, "to": beta_stage_id}, result["transitions"])


if __name__ == "__main__":
    unittest.main()
