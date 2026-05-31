from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import ClusterIR, ListIR, MapIR, NumberIR, StringIR, ValueIR
from chorais.runtime import (
    ClusterScenaLoweringCanonical,
    ClusterScenaLoweringSemantics,
    ClusterScenaLoweringValidationResult,
    build_cluster_canonical,
    build_cluster_scena_lowering_canonical,
    build_cluster_scena_lowering_semantics,
    detect_cluster_scena_metadata_concerns,
    draft_cluster_scena_dc_ticket,
    lower_cluster_to_scena_structure,
    validate_cluster_scena_lowering_semantics,
)


def _make_string(value: str) -> StringIR:
    return StringIR(value)


def _make_map(entries: dict[str, ValueIR]) -> MapIR:
    return MapIR({key: val for key, val in entries.items()})


def _make_list(items: list[ValueIR]) -> ListIR:
    return ListIR(items)


def _make_cluster_ir(
    *,
    name: str = "test_cluster",
    version: str = "1.0",
    persona_members: list[str] | None = None,
    governance: dict[str, ValueIR] | None = None,
    schedule: dict[str, ValueIR] | None = None,
    context: dict[str, ValueIR] | None = None,
    meta: dict[str, ValueIR] | None = None,
    expand: dict[str, ValueIR] | None = None,
    annotations: dict[str, ValueIR] | None = None,
) -> ClusterIR:
    if persona_members is None:
        persona_members = ["alice", "bob", "carol"]

    config: dict[str, ValueIR] = {
        "cluster_id": _make_string("cluster_test"),
        "personas": _make_list([_make_string(p) for p in persona_members]),
    }
    if governance:
        config["governance"] = _make_map(governance)
    if schedule:
        config["schedule"] = _make_map(schedule)
    if context:
        config["context"] = _make_map(context)
    if meta:
        config["meta"] = _make_map(meta)
    if expand:
        config["expand"] = _make_map(expand)
    if annotations:
        config.update(annotations)

    return ClusterIR(name=name, version=version, cognition=None, config=config)


def _rich_cluster() -> ClusterIR:
    return _make_cluster_ir(
        governance={"profile": _make_string("cluster-default"), "safety_posture": _make_string("cluster-strict")},
        schedule={
            "edges": _make_list([_make_string("alice->bob"), _make_string("bob->carol")]),
            "concurrency": _make_map({"max_parallel": NumberIR(2)}),
        },
        context={"shared": _make_map({"domain": _make_string("finance")})},
        meta={
            "behavioral": _make_map(
                {
                    "reasoning_mode": _make_string("deliberate"),
                    "communication_style": _make_string("concise"),
                }
            )
        },
        expand={"uses": _make_list([_make_string("normalize@1.0")])},
        annotations={"@planner": _make_string("true"), "@priority": _make_string("high")},
    )


class TestX55B11LoweringDeterminism(unittest.TestCase):
    def test_scena_canonical_stable_across_runs(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        a = build_cluster_scena_lowering_canonical(canonical)
        b = build_cluster_scena_lowering_canonical(canonical)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_scena_hash_stable_across_runs(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        a = build_cluster_scena_lowering_canonical(canonical)
        b = build_cluster_scena_lowering_canonical(canonical)
        self.assertEqual(a.cluster_hash, b.cluster_hash)

    def test_scena_hash_changes_with_schedule_change(self) -> None:
        a = build_cluster_scena_lowering_canonical(build_cluster_canonical(_rich_cluster()))

        changed = _rich_cluster()
        changed.config["schedule"] = _make_map({"edges": _make_list([_make_string("carol->bob")])})
        b = build_cluster_scena_lowering_canonical(build_cluster_canonical(changed))

        self.assertNotEqual(a.cluster_hash, b.cluster_hash)

    def test_metadata_lowering_is_deterministic(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        a = build_cluster_scena_lowering_semantics(canonical)
        b = build_cluster_scena_lowering_semantics(canonical)
        self.assertEqual(a.scena_cluster["cluster_metadata"], b.scena_cluster["cluster_metadata"])


class TestX55B11CoordinationGraph(unittest.TestCase):
    def test_ordering_edges_lower_deterministically(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        sem = build_cluster_scena_lowering_semantics(canonical)
        graph = sem.scena_lowering_canonical.coordination_graph
        self.assertIn(("alice", "bob"), graph["edges"])
        self.assertIn(("bob", "carol"), graph["edges"])

    def test_gating_concurrency_lower_deterministically(self) -> None:
        cluster = _rich_cluster()
        cluster.config["schedule"] = _make_map(
            {
                "edges": _make_list([_make_string("alice->bob")]),
                "gating": _make_list(
                    [
                        _make_map(
                            {
                                "source": _make_string("alice"),
                                "target": _make_string("bob"),
                                "condition": _make_string("on_success"),
                            }
                        )
                    ]
                ),
                "concurrency": _make_map({"groups": _make_list([_make_list([_make_string("alice"), _make_string("carol")])])}),
            }
        )
        canonical = build_cluster_canonical(cluster)
        sem = build_cluster_scena_lowering_semantics(canonical)
        graph = sem.scena_lowering_canonical.coordination_graph
        self.assertIn("gating", graph)
        self.assertIn("concurrency_hints", graph)

    def test_graph_conflicts_produce_errors(self) -> None:
        cluster = _rich_cluster()
        cluster.config["schedule"] = _make_map(
            {
                "edges": _make_list([_make_string("alice->bob"), _make_string("bob->alice")]),
                "allow_cycles": _make_string("false"),
            }
        )
        canonical = build_cluster_canonical(cluster)
        validation = validate_cluster_scena_lowering_semantics(canonical)
        self.assertFalse(validation.is_valid)
        self.assertTrue(any("conflicting ordering constraints" in err or "cycle" in err for err in validation.errors))


class TestX55B11SurfaceLowering(unittest.TestCase):
    def test_behaviour_surface_lowers_deterministically(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        sem = build_cluster_scena_lowering_semantics(canonical)
        behaviour = sem.scena_lowering_canonical.behaviour_surface
        self.assertEqual(behaviour["communication_style"], "concise")

    def test_governance_surface_lowers_deterministically(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        sem = build_cluster_scena_lowering_semantics(canonical)
        self.assertEqual(sem.scena_lowering_canonical.governance_surface.get("safety_posture"), "cluster-strict")

    def test_context_surface_lowers_deterministically(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        sem = build_cluster_scena_lowering_semantics(canonical)
        self.assertIn("shared", sem.scena_lowering_canonical.context_surface)

    def test_expansion_surface_lowers_deterministically(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        sem = build_cluster_scena_lowering_semantics(canonical)
        self.assertIn("uses", sem.scena_lowering_canonical.expansion_surface)

    def test_annotation_surface_lowers_deterministically(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        sem = build_cluster_scena_lowering_semantics(canonical)
        self.assertIn("@planner", sem.scena_lowering_canonical.annotation_surface)


class TestX55B11ExpansionAndAnnotationValidation(unittest.TestCase):
    def test_invalid_expansion_yields_lowering_error(self) -> None:
        cluster = _rich_cluster()
        cluster.config["expand"] = _make_map(
            {
                "transform": _make_list(
                    [
                        _make_map(
                            {
                                "target": _make_string("governance"),
                                "op": _make_string("random"),
                            }
                        )
                    ]
                )
            }
        )
        canonical = build_cluster_canonical(cluster)
        validation = validate_cluster_scena_lowering_semantics(canonical)
        self.assertFalse(validation.is_valid)
        self.assertTrue(any("forbidden" in err for err in validation.errors))

    def test_invalid_annotation_yields_lowering_error(self) -> None:
        cluster = _rich_cluster()
        cluster.config["@inject"] = _make_string("domain=${ENV}")
        canonical = build_cluster_canonical(cluster)
        validation = validate_cluster_scena_lowering_semantics(canonical)
        self.assertFalse(validation.is_valid)
        self.assertTrue(any("environment interpolation" in err for err in validation.errors))


class TestX55B11ErrorModelAndTypes(unittest.TestCase):
    def test_validation_errors_are_deterministic(self) -> None:
        cluster = _rich_cluster()
        cluster.config["schedule"] = _make_map({"edges": _make_list([_make_string("alice->alice")])})
        canonical = build_cluster_canonical(cluster)
        a = validate_cluster_scena_lowering_semantics(canonical)
        b = validate_cluster_scena_lowering_semantics(canonical)
        self.assertEqual(a.errors, b.errors)

    def test_validation_result_type(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        result = validate_cluster_scena_lowering_semantics(canonical)
        self.assertIsInstance(result, ClusterScenaLoweringValidationResult)

    def test_canonical_result_type(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        result = build_cluster_scena_lowering_canonical(canonical)
        self.assertIsInstance(result, ClusterScenaLoweringCanonical)

    def test_semantics_result_type(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        result = build_cluster_scena_lowering_semantics(canonical)
        self.assertIsInstance(result, ClusterScenaLoweringSemantics)

    def test_build_canonical_raises_on_invalid(self) -> None:
        cluster = _rich_cluster()
        cluster.config["@inject"] = _make_string("domain=${ENV}")
        canonical = build_cluster_canonical(cluster)
        with self.assertRaises(ChordIRError):
            build_cluster_scena_lowering_canonical(canonical)


class TestX55B11BackwardCompatibility(unittest.TestCase):
    def test_existing_cluster_lowering_helper_unchanged(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        structure = lower_cluster_to_scena_structure(canonical)
        self.assertEqual(structure["cluster_id"], canonical.cluster_id)

    def test_cluster_without_extra_metadata_is_valid(self) -> None:
        canonical = build_cluster_canonical(_make_cluster_ir())
        result = validate_cluster_scena_lowering_semantics(canonical)
        self.assertTrue(result.is_valid, result.errors)

    def test_scena_semantics_does_not_mutate_canonical(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        before = canonical.to_dict()
        _ = build_cluster_scena_lowering_semantics(canonical)
        self.assertEqual(before, canonical.to_dict())


class TestX55B11MetadataAbuseDetection(unittest.TestCase):
    def test_detect_permissive_concerns(self) -> None:
        cluster = _rich_cluster()
        cluster.config["schedule"] = _make_map(
            {
                "concurrency": _make_map({"max_parallel": NumberIR(12)}),
            }
        )
        for i in range(8):
            cluster.config[f"@ann{i}"] = _make_string("true")
        canonical = build_cluster_canonical(cluster)
        profile = validate_cluster_scena_lowering_semantics(canonical).lowering_profile
        concerns = detect_cluster_scena_metadata_concerns(canonical, profile)
        self.assertGreater(len(concerns), 0)

    def test_dc_draft_generated_when_concerns_exist(self) -> None:
        cluster = _rich_cluster()
        for i in range(8):
            cluster.config[f"@ann{i}"] = _make_string("true")
        canonical = build_cluster_canonical(cluster)
        profile = validate_cluster_scena_lowering_semantics(canonical).lowering_profile
        concerns = detect_cluster_scena_metadata_concerns(canonical, profile)
        draft = draft_cluster_scena_dc_ticket(canonical, concerns)
        self.assertIn("X.5.5.B.11.DC", draft)

    def test_no_dc_draft_when_no_concerns(self) -> None:
        canonical = build_cluster_canonical(_make_cluster_ir())
        profile = validate_cluster_scena_lowering_semantics(canonical).lowering_profile
        concerns = detect_cluster_scena_metadata_concerns(canonical, profile)
        draft = draft_cluster_scena_dc_ticket(canonical, concerns)
        self.assertEqual(concerns, ())
        self.assertEqual(draft, "")


class TestX55B11UnifiedRegistryLoweringPipeline(unittest.TestCase):
    def test_enforcement_includes_unified_registry_pipeline(self) -> None:
        canonical = build_cluster_canonical(_rich_cluster())
        semantics = build_cluster_scena_lowering_semantics(canonical)

        pipeline = semantics.enforcement.get("registry_lowering_pipeline", {})
        self.assertEqual(pipeline.get("target_kind"), "cluster")
        self.assertTrue(pipeline.get("phase_1_pre_lowering_registry_validation"))
        self.assertTrue(pipeline.get("phase_2_lowering_time_effect_application"))
        self.assertTrue(pipeline.get("phase_2_precedence_reapplied"))
        self.assertTrue(pipeline.get("phase_3_post_lowering_determinism_validation"))

    def test_closed_world_unknown_annotation_blocks_scena_lowering(self) -> None:
        cluster = _rich_cluster()
        cluster.config["@custom"] = _make_string("true")
        canonical = build_cluster_canonical(cluster)

        registries = {
            "annotation": {
                "priority": {"scope": "scheduling", "effects": {"scheduling": {"priority": "normal"}}}
            }
        }

        with self.assertRaises(ChordIRError):
            build_cluster_scena_lowering_canonical(canonical, registries=registries)


if __name__ == "__main__":
    unittest.main()
