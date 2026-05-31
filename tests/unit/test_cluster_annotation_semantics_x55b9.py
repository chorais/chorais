"""
X.5.5.B.9 - Cluster Annotation Semantics

Tests for deterministic cluster annotation extraction, canonicalisation, validation,
runtime enforcement, registry resolution, scena-lowerable surfaces, and DC concern
escalation for permissive metadata patterns.
"""

from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import ClusterIR, ListIR, MapIR, StringIR, ValueIR
from chorais.runtime import (
    ClusterAnnotationCanonical,
    ClusterAnnotationSemantics,
    ClusterAnnotationValidationResult,
    build_cluster_annotation_canonical,
    build_cluster_annotation_semantics,
    build_cluster_canonical,
    build_cluster_expansion_semantics,
    detect_cluster_annotation_metadata_concerns,
    draft_cluster_annotation_dc_ticket,
    lower_cluster_to_scena_structure,
    validate_cluster_annotation_semantics,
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


def _registries() -> dict[str, dict]:
    return {
        "annotation": {
            "planner": {"scope": "behavioral", "effects": {"behavioral": {"profile": "planner"}}},
            "strict": {"scope": "governance", "effects": {"governance": {"safety_posture": "cluster-strict"}}},
            "audit": {"scope": "governance", "effects": {"governance": {"observability": "audit"}}},
            "before": {"scope": "scheduling", "effects": {"scheduling": {"before": []}}},
            "priority": {"scope": "scheduling", "effects": {"scheduling": {"priority": "medium"}}},
            "inject": {"scope": "context", "effects": {"context": {}}},
            "normalize": {"scope": "expansions", "effects": {"expansions": {"pipe": ["normalize"]}}},
        },
        "metadata": {
            "annotation_allowed_targets": ["behavioral", "governance", "scheduling", "context", "expansions"]
        },
        "expansion": {"alpha@1.0": {}},
    }


def _annotated_cluster() -> ClusterIR:
    return _make_cluster_ir(
        governance={"profile": _make_string("cluster-default"), "safety_posture": _make_string("cluster-strict")},
        schedule={"profile": _make_string("cluster-default")},
        context={"annotations": _make_list([_make_string("@inject(domain=finance)")])},
        meta={"annotations": _make_list([_make_string("@priority(high)")])},
        expand={"uses": _make_list([_make_string("alpha@1.0")])},
        annotations={"@planner": _make_string("true"), "@strict": _make_string("true"), "@before": _make_string("alice@1.0")},
    )


class TestX55B9AnnotationCanonicalisation(unittest.TestCase):
    def test_annotation_canonical_stable_across_runs(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        a = build_cluster_annotation_canonical(canonical)
        b = build_cluster_annotation_canonical(canonical)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_annotation_hash_stable(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        a = build_cluster_annotation_canonical(canonical)
        b = build_cluster_annotation_canonical(canonical)
        self.assertEqual(a.annotation_hash, b.annotation_hash)

    def test_annotation_hash_changes_with_annotation_change(self) -> None:
        a = build_cluster_annotation_canonical(build_cluster_canonical(_annotated_cluster()))
        cluster = _annotated_cluster()
        cluster.config["@audit"] = _make_string("true")
        b = build_cluster_annotation_canonical(build_cluster_canonical(cluster))
        self.assertNotEqual(a.annotation_hash, b.annotation_hash)

    def test_annotation_type(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        result = build_cluster_annotation_canonical(canonical)
        self.assertIsInstance(result, ClusterAnnotationCanonical)


class TestX55B9AnnotationEnforcement(unittest.TestCase):
    def test_effects_apply_deterministically(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        a = build_cluster_annotation_semantics(canonical)
        b = build_cluster_annotation_semantics(canonical)
        self.assertEqual(a.enforcement["effects"], b.enforcement["effects"])

    def test_behavioral_modifier_present(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        semantics = build_cluster_annotation_semantics(canonical)
        self.assertIn("behavioral", semantics.enforcement["effects"])

    def test_governance_modifier_present(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        semantics = build_cluster_annotation_semantics(canonical)
        self.assertIn("governance", semantics.enforcement["effects"])

    def test_scheduling_modifier_present(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        semantics = build_cluster_annotation_semantics(canonical)
        self.assertIn("scheduling", semantics.enforcement["effects"])

    def test_context_modifier_present(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        semantics = build_cluster_annotation_semantics(canonical)
        self.assertIn("context", semantics.enforcement["effects"])

    def test_semantics_composes_expansion_semantics(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        b9 = build_cluster_annotation_semantics(canonical)
        b8 = build_cluster_expansion_semantics(canonical)
        self.assertEqual(b9.expansion_semantics.semantics_hash, b8.semantics_hash)

    def test_semantics_does_not_mutate_canonical(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        before = canonical.to_dict()
        _ = build_cluster_annotation_semantics(canonical)
        self.assertEqual(before, canonical.to_dict())


class TestX55B9RegistryResolution(unittest.TestCase):
    def test_unknown_annotation_errors_when_registry_declared(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        regs = _registries()
        del regs["annotation"]["planner"]
        result = validate_cluster_annotation_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("annotation 'planner'" in e for e in result.errors))

    def test_annotation_registry_resolution_deterministic(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        a = validate_cluster_annotation_semantics(canonical, registries=_registries())
        b = validate_cluster_annotation_semantics(canonical, registries=_registries())
        self.assertEqual(a.errors, b.errors)
        self.assertEqual(a.annotation_profile["annotation_ids"], b.annotation_profile["annotation_ids"])

    def test_open_world_registry_allows_unknown_annotation(self) -> None:
        cluster = _annotated_cluster()
        cluster.config["@custom"] = _make_string("true")
        canonical = build_cluster_canonical(cluster)
        result = validate_cluster_annotation_semantics(
            canonical,
            registries={"annotation": {"mode": "open_world"}},
        )
        self.assertTrue(result.is_valid, result.errors)

    def test_strict_mode_rejects_unknown_even_in_open_world(self) -> None:
        cluster = _annotated_cluster()
        cluster.config["@custom"] = _make_string("true")
        canonical = build_cluster_canonical(cluster)
        result = validate_cluster_annotation_semantics(
            canonical,
            registries={"annotation": {"mode": "open_world", "strict_mode": True}},
        )
        self.assertFalse(result.is_valid)
        self.assertTrue(any("not declared in annotation registry" in e for e in result.errors))

    def test_applicability_violation_is_rejected(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        regs = _registries()
        regs["annotation"]["planner"] = {
            "scope": "behavioral",
            "effects": {"behavioral": {"profile": "planner"}},
            "applicability": ["persona"],
        }
        result = validate_cluster_annotation_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("not applicable to target kind 'cluster'" in e for e in result.errors))

    def test_effect_conflict_resolution_uses_precedence_not_lexical_id(self) -> None:
        cluster = _make_cluster_ir(
            annotations={"@alpha": _make_string("true")},
            meta={"annotations": _make_list([_make_string("@zeta(true)")])},
        )
        canonical = build_cluster_canonical(cluster)
        result = build_cluster_annotation_canonical(
            canonical,
            registries={
                "annotation": {
                    "alpha": {"scope": "scheduling", "effects": {"scheduling": {"priority": "alpha"}}},
                    "zeta": {"scope": "scheduling", "effects": {"scheduling": {"priority": "zeta"}}},
                }
            },
        )
        self.assertEqual(result.effects["scheduling"]["priority"], "alpha")

    def test_registry_precedence_overrides_source_precedence(self) -> None:
        cluster = _make_cluster_ir(
            annotations={"@zeta": _make_string("true")},
            meta={"annotations": _make_list([_make_string("@alpha(true)")])},
        )
        canonical = build_cluster_canonical(cluster)
        result = build_cluster_annotation_canonical(
            canonical,
            registries={
                "annotation": {
                    "alpha": {
                        "scope": "scheduling",
                        "precedence": 100,
                        "effects": {"scheduling": {"priority": "alpha"}},
                    },
                    "zeta": {
                        "scope": "scheduling",
                        "precedence": 1,
                        "effects": {"scheduling": {"priority": "zeta"}},
                    },
                }
            },
        )
        self.assertEqual(result.effects["scheduling"]["priority"], "alpha")

    def test_registry_effect_schema_rejects_invalid_target(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        result = validate_cluster_annotation_semantics(
            canonical,
            registries={
                "annotation": {
                    "planner": {
                        "scope": "behavioral",
                        "effects": {"behavioral": {"profile": "planner"}},
                        "effect_schema": {"targets": ["governance"]},
                    },
                    "strict": {"scope": "governance", "effects": {"governance": {"safety_posture": "cluster-strict"}}},
                    "before": {"scope": "scheduling", "effects": {"scheduling": {"before": []}}},
                    "priority": {"scope": "scheduling", "effects": {"scheduling": {"priority": "medium"}}},
                    "inject": {"scope": "context", "effects": {"context": {}}},
                }
            },
        )
        self.assertFalse(result.is_valid)
        self.assertTrue(any("effect target" in e for e in result.errors))


class TestX55B9ScenaLowering(unittest.TestCase):
    def test_scena_annotations_deterministic(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        a = build_cluster_annotation_semantics(canonical)
        b = build_cluster_annotation_semantics(canonical)
        self.assertEqual(a.scena_annotations, b.scena_annotations)

    def test_scena_lowering_unchanged(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        _ = build_cluster_annotation_semantics(canonical)
        structure = lower_cluster_to_scena_structure(canonical)
        self.assertEqual(structure["cluster_id"], canonical.cluster_id)


class TestX55B9ErrorModel(unittest.TestCase):
    def test_invalid_annotation_parameter_errors(self) -> None:
        cluster = _annotated_cluster()
        cluster.config["@priority"] = _make_map({"$bad": _make_string("x")})
        canonical = build_cluster_canonical(cluster)
        result = validate_cluster_annotation_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("parameter" in e for e in result.errors))

    def test_env_interpolation_parameter_errors(self) -> None:
        cluster = _annotated_cluster()
        cluster.config["@inject"] = _make_string("domain=${ENV}")
        canonical = build_cluster_canonical(cluster)
        result = validate_cluster_annotation_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("environment interpolation" in e for e in result.errors))

    def test_conflicting_behavioral_annotations_error(self) -> None:
        cluster = _annotated_cluster()
        cluster.config["@summarizer"] = _make_string("true")
        canonical = build_cluster_canonical(cluster)
        result = validate_cluster_annotation_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("conflicting annotation behavioral profiles" in e for e in result.errors))

    def test_invalid_scheduling_before_ref_error(self) -> None:
        cluster = _annotated_cluster()
        cluster.config["@before"] = _make_string("alice")
        canonical = build_cluster_canonical(cluster)
        result = validate_cluster_annotation_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("version-exact persona refs" in e for e in result.errors))

    def test_no_weaken_governance_safety(self) -> None:
        cluster = _annotated_cluster()
        del cluster.config["@strict"]
        cluster.config["@relaxed"] = _make_string("true")
        canonical = build_cluster_canonical(cluster)
        regs = _registries()
        regs["annotation"]["relaxed"] = {
            "scope": "governance",
            "effects": {"governance": {"safety_posture": "cluster-balanced"}},
        }
        result = validate_cluster_annotation_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("must not weaken governance safety posture" in e for e in result.errors))

    def test_build_annotation_canonical_raises_on_invalid(self) -> None:
        cluster = _annotated_cluster()
        cluster.config["@inject"] = _make_string("domain=${ENV}")
        canonical = build_cluster_canonical(cluster)
        with self.assertRaises(ChordIRError):
            build_cluster_annotation_canonical(canonical)

    def test_validation_result_type(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        result = validate_cluster_annotation_semantics(canonical)
        self.assertIsInstance(result, ClusterAnnotationValidationResult)

    def test_semantics_result_type(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        result = build_cluster_annotation_semantics(canonical)
        self.assertIsInstance(result, ClusterAnnotationSemantics)


class TestX55B9MetadataAbuseDetection(unittest.TestCase):
    def test_detect_permissive_annotation_concerns(self) -> None:
        cluster = _annotated_cluster()
        for i in range(10):
            cluster.config[f"@ann{i}"] = _make_string("true")
        canonical = build_cluster_canonical(cluster)
        profile = validate_cluster_annotation_semantics(canonical).annotation_profile
        concerns = detect_cluster_annotation_metadata_concerns(canonical, profile)
        self.assertGreater(len(concerns), 0)

    def test_dc_draft_generated_when_concerns_exist(self) -> None:
        cluster = _annotated_cluster()
        for i in range(10):
            cluster.config[f"@ann{i}"] = _make_string("true")
        canonical = build_cluster_canonical(cluster)
        profile = validate_cluster_annotation_semantics(canonical).annotation_profile
        concerns = detect_cluster_annotation_metadata_concerns(canonical, profile)
        draft = draft_cluster_annotation_dc_ticket(canonical, concerns)
        self.assertIn("DC-DRAFT Cluster Annotation Metadata Permissiveness", draft)

    def test_no_dc_draft_when_no_concerns(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        profile = validate_cluster_annotation_semantics(canonical).annotation_profile
        concerns = detect_cluster_annotation_metadata_concerns(canonical, profile)
        draft = draft_cluster_annotation_dc_ticket(canonical, concerns)
        self.assertEqual(concerns, ())
        self.assertEqual(draft, "")


class TestX55B9BackwardCompatibility(unittest.TestCase):
    def test_cluster_without_annotations_is_valid(self) -> None:
        canonical = build_cluster_canonical(_make_cluster_ir())
        result = validate_cluster_annotation_semantics(canonical)
        self.assertTrue(result.is_valid, result.errors)

    def test_existing_b8_expansion_semantics_still_work(self) -> None:
        canonical = build_cluster_canonical(_annotated_cluster())
        semantics = build_cluster_expansion_semantics(canonical)
        self.assertEqual(semantics.expansion_canonical.cluster_id, canonical.cluster_id)


if __name__ == "__main__":
    unittest.main()
