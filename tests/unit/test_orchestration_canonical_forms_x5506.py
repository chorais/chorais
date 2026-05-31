from __future__ import annotations

import unittest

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
    OrchestrationMetadata,
    build_chorus_canonical,
    build_chorus_canonical_form,
    build_cluster_canonical,
    build_cluster_canonical_form,
    build_persona_canonical,
    build_persona_canonical_form,
    lower_chorus_to_scena_graph,
    lower_cluster_to_scena_structure,
    lower_persona_to_scena_stage,
)


# ---------------------------------------------------------------------------
# Shared test helpers
# ---------------------------------------------------------------------------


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


def _persona(name: str = "Writer", version: str = "1.0") -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version=version,
        fields={
            "provider": StringIR("openai"),
            "governance": MapIR(entries={"profile": StringIR("strict")}),
            "schedule": MapIR(entries={"profile": StringIR("serial")}),
            "expand": MapIR(
                entries={
                    "uses": ListIR(
                        items=[
                            StringIR("zebra.ext@1.0"),
                            StringIR("alpha.ext@1.0"),
                        ]
                    )
                }
            ),
        },
    )


def _cluster() -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name="ReviewCluster",
        version="1.0",
        fields={
            "personas": ListIR(items=[StringIR("Writer@1.0")]),
            "governance": MapIR(entries={"profile": StringIR("strict")}),
            "expand": MapIR(
                entries={
                    "uses": ListIR(
                        items=[
                            StringIR("omega.ext@1.0"),
                            StringIR("beta.ext@1.0"),
                        ]
                    )
                }
            ),
        },
    )


def _chorus() -> ChorusEffectiveIR:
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
            "expand": MapIR(
                entries={
                    "uses": ListIR(
                        items=[
                            StringIR("zz.ext@1.0"),
                            StringIR("aa.ext@1.0"),
                        ]
                    )
                }
            ),
        },
        uses=[NameVersionRef(name="Writer", version="1.0")],
    )


# ---------------------------------------------------------------------------
# TestX5506PersonaCanonicalForm
# ---------------------------------------------------------------------------


class TestX5506PersonaCanonicalForm(unittest.TestCase):
    def test_persona_canonical_form_is_deterministic(self) -> None:
        canonical = build_persona_canonical(_persona())
        first = build_persona_canonical_form(canonical)
        second = build_persona_canonical_form(canonical)
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.form_hash, second.form_hash)

    def test_persona_canonical_form_captures_metadata_canonical(self) -> None:
        canonical = build_persona_canonical(_persona())
        form = build_persona_canonical_form(canonical)
        self.assertEqual(form.metadata_canonical.owner_id, canonical.persona_id)
        self.assertEqual(form.metadata_canonical.owner_kind, "persona")
        self.assertNotEqual(form.metadata_canonical.metadata_hash, "")

    def test_persona_canonical_form_expansion_refs_are_sorted(self) -> None:
        # persona IR declares "zebra.ext@1.0" then "alpha.ext@1.0" —
        # canonical form must sort them lexicographically.
        canonical = build_persona_canonical(_persona())
        form = build_persona_canonical_form(canonical)
        uses = form.metadata_canonical.expansions.get("uses")
        self.assertIsNotNone(uses)
        if isinstance(uses, (list, tuple)):
            self.assertEqual(list(uses), sorted(uses))

    def test_persona_canonical_form_hash_changes_when_canonical_changes(self) -> None:
        form_a = build_persona_canonical_form(build_persona_canonical(_persona("Writer")))
        form_b = build_persona_canonical_form(build_persona_canonical(_persona("Analyst")))
        self.assertNotEqual(form_a.form_hash, form_b.form_hash)

    def test_persona_canonical_form_to_dict_has_expected_keys(self) -> None:
        form = build_persona_canonical_form(build_persona_canonical(_persona()))
        d = form.to_dict()
        self.assertIn("canonical", d)
        self.assertIn("metadata_canonical", d)
        self.assertIn("form_hash", d)


# ---------------------------------------------------------------------------
# TestX5506ClusterCanonicalForm
# ---------------------------------------------------------------------------


class TestX5506ClusterCanonicalForm(unittest.TestCase):
    def test_cluster_canonical_form_is_deterministic(self) -> None:
        canonical = build_cluster_canonical(_cluster())
        first = build_cluster_canonical_form(canonical)
        second = build_cluster_canonical_form(canonical)
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.form_hash, second.form_hash)

    def test_cluster_canonical_form_captures_metadata_canonical(self) -> None:
        canonical = build_cluster_canonical(_cluster())
        form = build_cluster_canonical_form(canonical)
        self.assertEqual(form.metadata_canonical.owner_id, canonical.cluster_id)
        self.assertEqual(form.metadata_canonical.owner_kind, "cluster")
        self.assertNotEqual(form.metadata_canonical.metadata_hash, "")

    def test_cluster_canonical_form_expansion_refs_are_sorted(self) -> None:
        # cluster IR declares "omega.ext@1.0" then "beta.ext@1.0" —
        # canonical form must sort them.
        canonical = build_cluster_canonical(_cluster())
        form = build_cluster_canonical_form(canonical)
        uses = form.metadata_canonical.expansions.get("uses")
        self.assertIsNotNone(uses)
        if isinstance(uses, (list, tuple)):
            self.assertEqual(list(uses), sorted(uses))

    def test_cluster_canonical_form_hash_changes_when_canonical_changes(self) -> None:
        ir_a = ClusterEffectiveIR(
            name="ClusterA",
            version="1.0",
            fields={"personas": ListIR(items=[StringIR("Writer@1.0")])},
        )
        ir_b = ClusterEffectiveIR(
            name="ClusterB",
            version="1.0",
            fields={"personas": ListIR(items=[StringIR("Analyst@1.0")])},
        )
        form_a = build_cluster_canonical_form(build_cluster_canonical(ir_a))
        form_b = build_cluster_canonical_form(build_cluster_canonical(ir_b))
        self.assertNotEqual(form_a.form_hash, form_b.form_hash)

    def test_cluster_canonical_form_to_dict_has_expected_keys(self) -> None:
        form = build_cluster_canonical_form(build_cluster_canonical(_cluster()))
        d = form.to_dict()
        self.assertIn("canonical", d)
        self.assertIn("metadata_canonical", d)
        self.assertIn("form_hash", d)
        self.assertIn("cluster_id", d)


# ---------------------------------------------------------------------------
# TestX5506ChorusCanonicalForm
# ---------------------------------------------------------------------------


class TestX5506ChorusCanonicalForm(unittest.TestCase):
    def test_chorus_canonical_form_is_deterministic(self) -> None:
        canonical = build_chorus_canonical(_chorus())
        first = build_chorus_canonical_form(canonical)
        second = build_chorus_canonical_form(canonical)
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.form_hash, second.form_hash)

    def test_chorus_canonical_form_captures_metadata_canonical(self) -> None:
        canonical = build_chorus_canonical(_chorus())
        form = build_chorus_canonical_form(canonical)
        self.assertEqual(form.metadata_canonical.owner_id, canonical.chorus_id)
        self.assertEqual(form.metadata_canonical.owner_kind, "chorus")
        self.assertNotEqual(form.metadata_canonical.metadata_hash, "")

    def test_chorus_canonical_form_expansion_refs_are_sorted(self) -> None:
        # chorus IR declares "zz.ext@1.0" then "aa.ext@1.0" —
        # canonical form must sort them.
        canonical = build_chorus_canonical(_chorus())
        form = build_chorus_canonical_form(canonical)
        uses = form.metadata_canonical.expansions.get("uses")
        self.assertIsNotNone(uses)
        if isinstance(uses, (list, tuple)):
            self.assertEqual(list(uses), sorted(uses))

    def test_chorus_canonical_form_hash_changes_when_canonical_changes(self) -> None:
        chorus_a = ChorusEffectiveIR(
            name="ChorusA",
            version="1.0",
            assemblies={"x": _assembly("X", "1.0")},
            routing={},
            metadata={},
            uses=[],
        )
        chorus_b = ChorusEffectiveIR(
            name="ChorusB",
            version="1.0",
            assemblies={"y": _assembly("Y", "1.0")},
            routing={},
            metadata={},
            uses=[],
        )
        form_a = build_chorus_canonical_form(build_chorus_canonical(chorus_a))
        form_b = build_chorus_canonical_form(build_chorus_canonical(chorus_b))
        self.assertNotEqual(form_a.form_hash, form_b.form_hash)

    def test_chorus_canonical_form_wiring_is_deterministic(self) -> None:
        # Canonical form preserves the wiring graph in sorted edge order.
        canonical = build_chorus_canonical(_chorus())
        form = build_chorus_canonical_form(canonical)
        graph = form.canonical.orchestration_graph
        # Edges and nodes must be sorted (since OrchestrationGraph enforces it).
        self.assertEqual(list(graph.nodes), sorted(graph.nodes))

    def test_chorus_canonical_form_to_dict_has_expected_keys(self) -> None:
        form = build_chorus_canonical_form(build_chorus_canonical(_chorus()))
        d = form.to_dict()
        self.assertIn("canonical", d)
        self.assertIn("metadata_canonical", d)
        self.assertIn("form_hash", d)
        self.assertIn("chorus_id", d)


# ---------------------------------------------------------------------------
# TestX5506HashingInvariants
# ---------------------------------------------------------------------------


class TestX5506HashingInvariants(unittest.TestCase):
    def test_persona_form_hash_stable_across_runs(self) -> None:
        canonical = build_persona_canonical(_persona())
        form = build_persona_canonical_form(canonical)
        # Re-build from same inputs — hash must match.
        canonical2 = build_persona_canonical(_persona())
        form2 = build_persona_canonical_form(canonical2)
        self.assertEqual(form.form_hash, form2.form_hash)

    def test_cluster_form_hash_stable_across_runs(self) -> None:
        form = build_cluster_canonical_form(build_cluster_canonical(_cluster()))
        form2 = build_cluster_canonical_form(build_cluster_canonical(_cluster()))
        self.assertEqual(form.form_hash, form2.form_hash)

    def test_chorus_form_hash_stable_across_runs(self) -> None:
        form = build_chorus_canonical_form(build_chorus_canonical(_chorus()))
        form2 = build_chorus_canonical_form(build_chorus_canonical(_chorus()))
        self.assertEqual(form.form_hash, form2.form_hash)

    def test_all_three_form_hashes_are_distinct(self) -> None:
        persona_form = build_persona_canonical_form(build_persona_canonical(_persona()))
        cluster_form = build_cluster_canonical_form(build_cluster_canonical(_cluster()))
        chorus_form = build_chorus_canonical_form(build_chorus_canonical(_chorus()))
        hashes = {
            persona_form.form_hash,
            cluster_form.form_hash,
            chorus_form.form_hash,
        }
        self.assertEqual(len(hashes), 3)


# ---------------------------------------------------------------------------
# TestX5506ScenaLowering
# ---------------------------------------------------------------------------


class TestX5506ScenaLowering(unittest.TestCase):
    def test_persona_form_scena_stage_is_deterministic(self) -> None:
        canonical = build_persona_canonical(_persona())
        form = build_persona_canonical_form(canonical)
        stage_a = lower_persona_to_scena_stage(form.canonical)
        stage_b = lower_persona_to_scena_stage(form.canonical)
        self.assertEqual(stage_a, stage_b)

    def test_cluster_form_scena_structure_is_deterministic(self) -> None:
        canonical = build_cluster_canonical(_cluster())
        form = build_cluster_canonical_form(canonical)
        struct_a = lower_cluster_to_scena_structure(form.canonical)
        struct_b = lower_cluster_to_scena_structure(form.canonical)
        self.assertEqual(struct_a, struct_b)

    def test_chorus_form_scena_graph_is_deterministic(self) -> None:
        canonical = build_chorus_canonical(_chorus())
        form = build_chorus_canonical_form(canonical)
        graph_a = lower_chorus_to_scena_graph(form.canonical)
        graph_b = lower_chorus_to_scena_graph(form.canonical)
        self.assertEqual(graph_a, graph_b)


# ---------------------------------------------------------------------------
# TestX5506BackwardCompatibility
# ---------------------------------------------------------------------------


class TestX5506BackwardCompatibility(unittest.TestCase):
    def test_existing_persona_canonical_unchanged(self) -> None:
        # build_persona_canonical must still return the same result regardless
        # of whether canonical forms are used.
        canonical_a = build_persona_canonical(_persona())
        canonical_b = build_persona_canonical(_persona())
        self.assertEqual(canonical_a.to_dict(), canonical_b.to_dict())
        self.assertEqual(canonical_a.canonical_hash, canonical_b.canonical_hash)

    def test_existing_cluster_canonical_unchanged(self) -> None:
        canonical_a = build_cluster_canonical(_cluster())
        canonical_b = build_cluster_canonical(_cluster())
        self.assertEqual(canonical_a.to_dict(), canonical_b.to_dict())
        self.assertEqual(canonical_a.canonical_hash, canonical_b.canonical_hash)

    def test_existing_chorus_canonical_unchanged(self) -> None:
        canonical_a = build_chorus_canonical(_chorus())
        canonical_b = build_chorus_canonical(_chorus())
        self.assertEqual(canonical_a.to_dict(), canonical_b.to_dict())
        self.assertEqual(canonical_a.canonical_hash, canonical_b.canonical_hash)

    def test_canonical_form_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_persona())
        original_hash = canonical.canonical_hash
        _ = build_persona_canonical_form(canonical)
        # canonical must be unchanged after form building
        self.assertEqual(canonical.canonical_hash, original_hash)

    def test_metadata_without_uses_normalises_gracefully(self) -> None:
        # A persona with no expansion uses must not raise during form building.
        persona_ir = PersonaEffectiveIR(
            name="Simple",
            version="1.0",
            fields={"provider": StringIR("openai")},
        )
        canonical = build_persona_canonical(persona_ir)
        form = build_persona_canonical_form(canonical)
        self.assertEqual(form.metadata_canonical.owner_id, "Simple@1.0")
