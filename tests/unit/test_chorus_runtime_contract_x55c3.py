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
    ChorusCanonical,
    OrchestrationGraph,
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
                    MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")}),
                    MapIR(entries={"from": StringIR("alpha"), "to": StringIR("beta")}),
                ]
            ),
        },
        providers={"llm": StringIR("openai")},
        memory={"scope": StringIR("shared")},
        safety={"posture": StringIR("strict")},
        execution={"temperature": NumberIR(0.1), "max_tokens": NumberIR(256)},
        metadata={
            "governance": MapIR(entries={"profile": StringIR("strict")}),
            "schedule": MapIR(
                entries={
                    "max_parallel": NumberIR(1),
                    "gating": MapIR(entries={"mode": StringIR("always")}),
                }
            ),
            "context": MapIR(entries={"topic": StringIR("analysis")}),
            "meta": MapIR(entries={"owner": StringIR("ops")}),
        },
        uses=[],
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
            "personas": ListIR(items=[StringIR("Analyst@1.0"), StringIR("Writer@1.0")]),
        },
    )


class TestX55C3ChorusRuntimeContract(unittest.TestCase):
    def _make_persona_runtime(self, name: str):
        canonical = build_persona_canonical(
            _persona(name),
            registries={"provider": {"openai": {"adapter": "provider"}}},
        )
        return build_persona_runtime(
            canonical,
            registries={"provider": {"openai": {"adapter": "provider"}}},
        )

    def _make_cluster_runtime(self):
        analyst = self._make_persona_runtime("Analyst")
        writer = self._make_persona_runtime("Writer")
        cluster_canonical = build_cluster_canonical(
            _cluster_effective(),
            registries={"persona": {"Analyst@1.0": {}, "Writer@1.0": {}}},
        )
        return build_cluster_runtime(
            cluster_canonical,
            persona_runtimes={
                "Analyst@1.0": analyst,
                "Writer@1.0": writer,
            },
        )

    def _make_canonical(self) -> ChorusCanonical:
        return build_chorus_canonical(
            _chorus_effective(),
            persona_members=["ask"],
            cluster_members=["review"],
            registries={
                "persona": {"ask": {}},
                "cluster": {"review": {}},
                "governance": {"strict": {}},
            },
        )

    def test_runtime_is_deterministic(self) -> None:
        canonical = self._make_canonical()
        p_runtime = self._make_persona_runtime("Analyst")
        c_runtime = self._make_cluster_runtime()

        first = build_chorus_runtime(
            canonical,
            persona_runtimes={"ask": p_runtime},
            cluster_runtimes={"review": c_runtime},
        )
        second = build_chorus_runtime(
            canonical,
            persona_runtimes={"ask": p_runtime},
            cluster_runtimes={"review": c_runtime},
        )

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.runtime_hash, second.runtime_hash)

    def test_runtime_surfaces_are_exposed(self) -> None:
        canonical = self._make_canonical()
        runtime = build_chorus_runtime(
            canonical,
            persona_runtimes={"ask": self._make_persona_runtime("Analyst")},
            cluster_runtimes={"review": self._make_cluster_runtime()},
        )

        self.assertEqual(runtime.providers["llm"], "openai")
        self.assertEqual(runtime.memory["scope"], "shared")
        self.assertEqual(runtime.execution["max_tokens"], 256)
        self.assertIn("governance", runtime.metadata_surface)

    def test_execution_plan_is_topological(self) -> None:
        canonical = self._make_canonical()
        runtime = build_chorus_runtime(
            canonical,
            persona_runtimes={"ask": self._make_persona_runtime("Analyst")},
            cluster_runtimes={"review": self._make_cluster_runtime()},
        )

        plan = runtime.execution_plan
        self.assertLess(plan.index("ask"), plan.index("review"))

    def test_execution_trace_is_deterministic(self) -> None:
        canonical = self._make_canonical()
        runtime = build_chorus_runtime(
            canonical,
            persona_runtimes={"ask": self._make_persona_runtime("Analyst")},
            cluster_runtimes={"review": self._make_cluster_runtime()},
        )

        self.assertGreaterEqual(len(runtime.execution_trace), 2)
        first_event = runtime.execution_trace[0]
        self.assertIn("node", first_event)
        self.assertIn("status", first_event)
        self.assertIn("output_ref", first_event)

    def test_gating_never_marks_target_skipped(self) -> None:
        chorus = _chorus_effective()
        chorus.metadata["schedule"] = MapIR(
            entries={
                "gating": MapIR(
                    entries={
                        "mode": StringIR("never"),
                        "target": StringIR("ask"),
                    }
                )
            }
        )
        canonical = build_chorus_canonical(
            chorus,
            persona_members=["ask"],
            cluster_members=["review"],
        )

        runtime = build_chorus_runtime(
            canonical,
            persona_runtimes={"ask": self._make_persona_runtime("Analyst")},
            cluster_runtimes={"review": self._make_cluster_runtime()},
        )
        status_by_node = {event["node"]: event["status"] for event in runtime.execution_trace}
        self.assertEqual(status_by_node["ask"], "skipped")

    def test_missing_runtime_members_raise(self) -> None:
        canonical = self._make_canonical()
        with self.assertRaises(ChordIRError):
            build_chorus_runtime(
                canonical,
                persona_runtimes={},
                cluster_runtimes={},
            )

    def test_invalid_graph_node_reference_raises(self) -> None:
        canonical = ChorusCanonical(
            chorus_id="Bad@1.0",
            name="Bad",
            version="1.0",
            orchestration_graph=OrchestrationGraph(
                nodes=("unknown",),
                edges=(),
                metadata={},
                allow_cycles=False,
            ),
            persona_members=("ask",),
            cluster_members=(),
        )
        with self.assertRaises(ChordIRError):
            build_chorus_runtime(
                canonical,
                persona_runtimes={"ask": self._make_persona_runtime("Analyst")},
            )

    def test_scena_lowering_has_persona_and_cluster_stages(self) -> None:
        canonical = self._make_canonical()
        scena = lower_chorus_to_scena_graph(canonical)
        stage_types = {stage["name"]: stage["type"] for stage in scena["stages"]}
        self.assertEqual(stage_types["ask"], "persona")
        self.assertEqual(stage_types["review"], "cluster")

    def test_runtime_state_contains_lifecycle(self) -> None:
        canonical = self._make_canonical()
        runtime = build_chorus_runtime(
            canonical,
            persona_runtimes={"ask": self._make_persona_runtime("Analyst")},
            cluster_runtimes={"review": self._make_cluster_runtime()},
        )
        lifecycle = runtime.state["lifecycle"]
        self.assertTrue(lifecycle["initialised"])
        self.assertTrue(lifecycle["graph_prepared"])
        self.assertTrue(lifecycle["executed"])
        self.assertTrue(lifecycle["finalised"])


if __name__ == "__main__":
    unittest.main()
