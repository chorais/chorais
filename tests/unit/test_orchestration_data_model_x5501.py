from __future__ import annotations

import unittest

from chord.ir.types import (
    ChorusEffectiveIR,
    EffectiveAssemblyIR,
    ListIR,
    MapIR,
    NameVersionRef,
    NormalizedGraph,
    NumberIR,
    StringIR,
)
from chorais.runtime.orchestration import (
    OrchestrationGraph,
    OrchestrationMetadata,
    build_chorus_canonical,
    build_orchestration_context,
    build_persona_canonical,
)
from chord.ir.types import PersonaEffectiveIR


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
        },
        uses=[
            NameVersionRef(name="Analyst", version="1.0"),
        ],
    )


class TestX5501OrchestrationGraph(unittest.TestCase):
    def test_graph_hash_is_deterministic(self) -> None:
        graph_a = OrchestrationGraph(
            nodes=("b", "a"),
            edges=(("a", "b"),),
            metadata={"x": {"y": 1}},
        )
        graph_b = OrchestrationGraph(
            nodes=("a", "b"),
            edges=(("a", "b"),),
            metadata={"x": {"y": 1}},
        )
        self.assertEqual(graph_a.to_dict(), graph_b.to_dict())

    def test_graph_is_acyclic_by_default(self) -> None:
        with self.assertRaises(ValueError):
            OrchestrationGraph(
                nodes=("a", "b"),
                edges=(("a", "b"), ("b", "a")),
            )


class TestX5501ChorusCanonical(unittest.TestCase):
    def test_chorus_canonical_is_deterministic(self) -> None:
        chorus = _chorus_effective()
        first = build_chorus_canonical(chorus)
        second = build_chorus_canonical(chorus)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.orchestration_graph.nodes, ("alpha", "beta"))
        self.assertEqual(first.orchestration_graph.edges, (("alpha", "beta"),))


class TestX5501OrchestrationContext(unittest.TestCase):
    def test_context_orders_personas_deterministically(self) -> None:
        p2 = build_persona_canonical(
            PersonaEffectiveIR(
                name="Writer",
                version="1.0",
                fields={"provider": StringIR("openai")},
            )
        )
        p1 = build_persona_canonical(
            PersonaEffectiveIR(
                name="Analyst",
                version="1.0",
                fields={"provider": StringIR("openai")},
            )
        )

        context = build_orchestration_context(
            personas=[p2, p1],
            metadata=OrchestrationMetadata(governance={"profile": "strict"}),
        )

        self.assertEqual(list(context.personas.keys()), ["Analyst@1.0", "Writer@1.0"])
        self.assertEqual(context.metadata.governance["profile"], "strict")


if __name__ == "__main__":
    unittest.main()
