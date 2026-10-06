from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import (
    ChorusEffectiveIR,
    AssemblyEffectiveIR,
    ListIR,
    MapIR,
    NormalizedGraph,
    NumberIR,
    StringIR,
)
from chorais.runtime.orchestration import (
    build_chorus_canonical,
    build_chorus_scheduling_canonical,
    build_chorus_scheduling_semantics,
    validate_chorus_scheduling_semantics,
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


def _chorus_effective(
    *,
    routing: dict[str, object] | None = None,
    execution: dict[str, object] | None = None,
    metadata_schedule: MapIR | None = None,
    metadata_annotations: MapIR | None = None,
    metadata_expansions: MapIR | None = None,
    memory: dict[str, object] | None = None,
) -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={
            "alpha": _assembly("AlphaPipeline", "1.0"),
        },
        routing=routing
        if routing is not None
        else {
            "edges": ListIR(
                items=[
                    MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")}),
                ]
            ),
        },
        providers={"default": StringIR("openai")},
        memory=memory if memory is not None else {"scope": StringIR("shared")},
        safety={"posture": StringIR("strict")},
        execution=execution
        if execution is not None
        else {
            "ordering": ListIR(
                items=[MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")})]
            ),
            "concurrency": MapIR(entries={"max_parallel": NumberIR(1)}),
        },
        metadata={
            "governance": MapIR(entries={}),
            "schedule": metadata_schedule if metadata_schedule is not None else MapIR(entries={}),
            "context": MapIR(entries={}),
            "expansions": metadata_expansions if metadata_expansions is not None else MapIR(entries={}),
            "annotations": metadata_annotations if metadata_annotations is not None else MapIR(entries={}),
            "meta": MapIR(entries={}),
        },
        uses=[],
    )


def _build_canonical(chorus: ChorusEffectiveIR):
    return build_chorus_canonical(
        chorus,
        persona_members=["ask"],
        cluster_members=["review"],
        registries={
            "persona": {"ask": {}},
            "cluster": {"review": {}},
        },
    )


class TestX55C5ChorusSchedulingSemantics(unittest.TestCase):
    def test_scheduling_plan_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_scheduling_canonical(canonical)
        second = build_chorus_scheduling_canonical(canonical)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.schedule_hash, second.schedule_hash)

    def test_hard_edges_dominate_soft_edges_conflict(self) -> None:
        chorus = _chorus_effective(
            execution={
                "ordering": ListIR(
                    items=[MapIR(entries={"from": StringIR("review"), "to": StringIR("ask")})]
                )
            }
        )
        canonical = _build_canonical(chorus)

        validation = validate_chorus_scheduling_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(
            any("contradicts explicit edge" in error for error in validation.errors)
        )

    def test_lexicographic_tiebreaking_without_constraints(self) -> None:
        chorus = _chorus_effective(
            routing={"edges": ListIR(items=[])},
            execution={"ordering": ListIR(items=[])},
        )
        canonical = _build_canonical(chorus)

        scheduling = build_chorus_scheduling_canonical(canonical)

        self.assertEqual(scheduling.execution_plan, ("alpha", "ask", "review"))

    def test_ambiguous_gating_is_rejected(self) -> None:
        chorus = _chorus_effective(
            execution={
                "gating": ListIR(
                    items=[
                        MapIR(
                            entries={
                                "from": StringIR("ask"),
                                "to": StringIR("review"),
                                "condition": StringIR("on_success"),
                            }
                        ),
                        MapIR(
                            entries={
                                "from": StringIR("ask"),
                                "to": StringIR("review"),
                                "condition": StringIR("on_failure"),
                            }
                        ),
                    ]
                )
            }
        )
        canonical = _build_canonical(chorus)

        validation = validate_chorus_scheduling_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("ambiguous gating rules" in error for error in validation.errors))

    def test_concurrency_conflict_with_ordering_is_rejected(self) -> None:
        chorus = _chorus_effective(
            execution={
                "concurrency": MapIR(
                    entries={
                        "groups": ListIR(items=[ListIR(items=[StringIR("ask"), StringIR("review")])]),
                        "max_parallel": NumberIR(2),
                    }
                )
            }
        )
        canonical = _build_canonical(chorus)

        validation = validate_chorus_scheduling_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(
            any("concurrency group conflicts with ordering constraint" in error for error in validation.errors)
        )

    def test_shared_mutable_memory_requires_explicit_concurrency_opt_in(self) -> None:
        chorus = _chorus_effective(
            memory={"shared_mutable": StringIR("true")},
            execution={
                "concurrency": MapIR(entries={"max_parallel": NumberIR(2)}),
            },
        )
        canonical = _build_canonical(chorus)

        validation = validate_chorus_scheduling_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(
            any("shared mutable memory" in error for error in validation.errors)
        )

    def test_cycles_require_explicit_allow_cycles(self) -> None:
        chorus = _chorus_effective(
            routing={"edges": ListIR(items=[])},
            execution={
                "ordering": ListIR(
                    items=[
                        MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")}),
                        MapIR(entries={"from": StringIR("review"), "to": StringIR("ask")}),
                    ]
                )
            }
        )
        canonical = _build_canonical(chorus)

        validation = validate_chorus_scheduling_semantics(canonical)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("introduce cycle" in error for error in validation.errors))

    def test_registry_exact_profile_validation(self) -> None:
        canonical = _build_canonical(_chorus_effective(execution={"profile": StringIR("strict") }))

        validation = validate_chorus_scheduling_semantics(
            canonical,
            registries={"scheduling": {"default": {}}},
        )

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("is not declared in scheduling registry" in error for error in validation.errors))

    def test_build_semantics_contains_deterministic_scena_schedule(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                execution={
                    "ordering": ListIR(
                        items=[MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")})]
                    ),
                    "gating": ListIR(
                        items=[
                            MapIR(
                                entries={
                                    "from": StringIR("ask"),
                                    "to": StringIR("review"),
                                    "condition": StringIR("on_success"),
                                }
                            )
                        ]
                    ),
                }
            )
        )

        semantics = build_chorus_scheduling_semantics(canonical)

        self.assertIn("execution_plan", semantics.enforcement)
        self.assertIn("transitions", semantics.scena_schedule)
        transition_kinds = {item["kind"] for item in semantics.scena_schedule["transitions"]}
        self.assertIn("goto", transition_kinds)
        self.assertIn("when", transition_kinds)

    def test_builder_raises_for_invalid_scheduling(self) -> None:
        chorus = _chorus_effective(
            execution={
                "ordering": ListIR(
                    items=[MapIR(entries={"from": StringIR("review"), "to": StringIR("ask")})]
                )
            }
        )
        canonical = _build_canonical(chorus)

        with self.assertRaises(ChordIRError):
            build_chorus_scheduling_canonical(canonical)


if __name__ == "__main__":
    unittest.main()
