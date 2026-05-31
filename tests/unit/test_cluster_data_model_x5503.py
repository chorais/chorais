from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import (
    ClusterEffectiveIR,
    ListIR,
    MapIR,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.runtime.orchestration import (
    build_cluster_canonical,
    build_cluster_runtime,
    build_persona_canonical,
    build_persona_runtime,
    lower_cluster_to_scena_structure,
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
                items=[
                    StringIR("Writer@1.0"),
                    StringIR("Analyst@1.0"),
                    StringIR("Writer@1.0"),
                ]
            ),
            "governance": MapIR(entries={"profile": StringIR("strict")}),
            "schedule": MapIR(
                entries={
                    "order": ListIR(items=[StringIR("Writer@1.0"), StringIR("Analyst@1.0")]),
                    "fan": StringIR("serial"),
                }
            ),
            "context": MapIR(entries={"topic": StringIR("risk")}),
            "expand": MapIR(entries={"uses": ListIR(items=[StringIR("cluster.base@1.0")])}),
        },
    )


class TestX5503ClusterCanonical(unittest.TestCase):
    def test_cluster_canonical_is_deterministic(self) -> None:
        cluster = _cluster_effective()
        first = build_cluster_canonical(cluster)
        second = build_cluster_canonical(cluster)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.persona_members, ("Analyst@1.0", "Writer@1.0"))

    def test_cluster_registry_resolution_is_exact(self) -> None:
        cluster = _cluster_effective()
        with self.assertRaises(ChordIRError):
            build_cluster_canonical(
                cluster,
                registries={"persona": {"Analyst@1.0": {}}},
                filename="cluster.chord",
            )


class TestX5503ClusterRuntime(unittest.TestCase):
    def test_cluster_runtime_creation_is_deterministic(self) -> None:
        p_analyst = build_persona_runtime(
            build_persona_canonical(_persona("Analyst"), registries={"provider": {"openai": {"adapter": "p"}}}),
            registries={"provider": {"openai": {"adapter": "p"}}},
        )
        p_writer = build_persona_runtime(
            build_persona_canonical(_persona("Writer"), registries={"provider": {"openai": {"adapter": "p"}}}),
            registries={"provider": {"openai": {"adapter": "p"}}},
        )

        canonical = build_cluster_canonical(
            _cluster_effective(),
            registries={
                "persona": {"Analyst@1.0": {}, "Writer@1.0": {}},
                "expansion": {"cluster.base@1.0": {}},
            },
        )

        runtimes = {
            "Analyst@1.0": p_analyst,
            "Writer@1.0": p_writer,
        }
        first = build_cluster_runtime(canonical, persona_runtimes=runtimes)
        second = build_cluster_runtime(canonical, persona_runtimes=runtimes)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.persona_order, ("Writer@1.0", "Analyst@1.0"))
        self.assertEqual(first.personas[0].id, "Writer@1.0")

    def test_missing_persona_runtime_raises(self) -> None:
        canonical = build_cluster_canonical(_cluster_effective())
        with self.assertRaises(ChordIRError):
            build_cluster_runtime(canonical, persona_runtimes={})

    def test_cluster_lowering_is_deterministic(self) -> None:
        canonical = build_cluster_canonical(_cluster_effective())
        first = lower_cluster_to_scena_structure(canonical)
        second = lower_cluster_to_scena_structure(canonical)
        self.assertEqual(first, second)
        self.assertEqual(len(first["stages"]), 2)
        self.assertEqual(len(first["transitions"]), 1)


if __name__ == "__main__":
    unittest.main()
