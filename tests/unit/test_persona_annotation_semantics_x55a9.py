from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from chorais.runtime.orchestration import (
    PersonaAnnotationCanonical,
    PersonaAnnotationSemantics,
    PersonaAnnotationValidationResult,
    build_persona_annotation_canonical,
    build_persona_annotation_semantics,
    build_persona_canonical,
    build_persona_expansion_semantics,
    detect_persona_annotation_metadata_concerns,
    draft_persona_annotation_dc_ticket,
    interpret_persona_declaration,
    lower_persona_to_scena_stage,
    validate_persona_annotation_semantics,
)


def _annotated_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Annotated",
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "tools": ListIR(items=[StringIR("search")]),
            "memory": ListIR(items=[StringIR("short_term")]),
            "governance": MapIR(entries={"profile": StringIR("strict"), "safety_posture": StringIR("strict")}),
            "schedule": MapIR(entries={"profile": StringIR("deterministic")}),
            "context": MapIR(entries={"topic": StringIR("risk"), "uses": ListIR(items=[StringIR("persona.defaults@1.0")])}),
            "meta": MapIR(
                entries={
                    "context_profile": StringIR("analyst"),
                    "context": MapIR(entries={"execution": MapIR(entries={"timeout_hint": NumberIR(30)})}),
                    "annotations": ListIR(items=[StringIR("@priority(high)")]),
                }
            ),
            "expand": MapIR(entries={"uses": ListIR(items=[StringIR("alpha@1.0")])}),
            "@analyst": StringIR("true"),
            "@strict": StringIR("true"),
            "@before": StringIR("Reviewer@1.0"),
            "@inject": StringIR("domain=finance"),
            "@normalize": StringIR("true"),
        },
    )


def _minimal_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(name="Simple", version="1.0", fields={"provider": StringIR("openai")})


def _registries() -> dict:
    return {
        "provider": {"openai": {}},
        "tool": {"search": {}},
        "memory": {"short_term": {}},
        "governance": {"strict": {}, "default": {}},
        "scheduling": {"deterministic": {}, "default": {}},
        "context": {
            "analyst": {},
            "default": {},
            "persona.defaults@1.0": {},
        },
        "expansion": {"alpha@1.0": {}},
        "annotation": {
            "analyst": {"scope": "behavioral", "effects": {"behavioral": {"profile": "analyst"}}},
            "strict": {"scope": "governance", "effects": {"governance": {"safety_posture": "strict"}}},
            "before": {"scope": "scheduling", "effects": {"scheduling": {"before": []}}},
            "inject": {"scope": "context", "effects": {"context": {}}},
            "normalize": {"scope": "expansions", "effects": {"expansions": {"pipe": ["normalize"]}}},
            "priority": {"scope": "scheduling", "effects": {"scheduling": {"priority": "normal"}}},
        },
    }


class TestX55A9AnnotationCanonicalisation(unittest.TestCase):
    def test_annotation_canonical_stable_across_runs(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        a = build_persona_annotation_canonical(canonical)
        b = build_persona_annotation_canonical(canonical)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_annotation_canonical_type(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        result = build_persona_annotation_canonical(canonical)
        self.assertIsInstance(result, PersonaAnnotationCanonical)

    def test_annotation_hash_stable(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        a = build_persona_annotation_canonical(canonical)
        b = build_persona_annotation_canonical(canonical)
        self.assertEqual(a.annotation_hash, b.annotation_hash)

    def test_annotation_hash_changes_with_annotation_change(self) -> None:
        a = build_persona_annotation_canonical(build_persona_canonical(_annotated_persona()))
        persona = _annotated_persona()
        persona.fields["@audit"] = StringIR("true")
        b = build_persona_annotation_canonical(build_persona_canonical(persona))
        self.assertNotEqual(a.annotation_hash, b.annotation_hash)


class TestX55A9AnnotationResolution(unittest.TestCase):
    def test_unknown_annotation_errors_when_registry_is_declared(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        regs = _registries()
        del regs["annotation"]["normalize"]
        result = validate_persona_annotation_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("annotation 'normalize'" in e for e in result.errors))

    def test_invalid_annotation_parameter_errors(self) -> None:
        persona = _annotated_persona()
        persona.fields["@priority"] = MapIR(entries={"$bad": StringIR("x")})
        canonical = build_persona_canonical(persona)
        result = validate_persona_annotation_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("parameter" in e for e in result.errors))

    def test_env_interpolation_parameter_errors(self) -> None:
        persona = _annotated_persona()
        persona.fields["@inject"] = StringIR("domain=${ENV}")
        canonical = build_persona_canonical(persona)
        result = validate_persona_annotation_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("environment interpolation" in e for e in result.errors))

    def test_open_world_registry_allows_unknown_annotation(self) -> None:
        persona = _annotated_persona()
        persona.fields["@custom"] = StringIR("true")
        canonical = build_persona_canonical(persona)
        result = validate_persona_annotation_semantics(
            canonical,
            registries={"annotation": {"mode": "open_world"}},
        )
        self.assertTrue(result.is_valid, result.errors)

    def test_strict_mode_rejects_unknown_even_in_open_world(self) -> None:
        persona = _annotated_persona()
        persona.fields["@custom"] = StringIR("true")
        canonical = build_persona_canonical(persona)
        result = validate_persona_annotation_semantics(
            canonical,
            registries={"annotation": {"mode": "open_world", "strict_mode": True}},
        )
        self.assertFalse(result.is_valid)
        self.assertTrue(any("not declared in annotation registry" in e for e in result.errors))


class TestX55A9AnnotationTransformations(unittest.TestCase):
    def test_behavioral_governance_scheduling_context_effects_deterministic(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        a = build_persona_annotation_semantics(canonical)
        b = build_persona_annotation_semantics(canonical)
        self.assertEqual(a.enforcement["effects"], b.enforcement["effects"])

    def test_conflicting_behavioral_annotations_error(self) -> None:
        persona = _annotated_persona()
        persona.fields["@critic"] = StringIR("true")
        canonical = build_persona_canonical(persona)
        result = validate_persona_annotation_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("behavioral profile" in e for e in result.errors))

    def test_annotation_expansion_effect_present(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        result = build_persona_annotation_semantics(canonical)
        self.assertIn("expansions", result.enforcement["effects"])

    def test_effect_conflict_resolution_uses_precedence_not_lexical_id(self) -> None:
        persona = _minimal_persona()
        persona.fields["@alpha"] = StringIR("true")
        persona.fields["meta"] = MapIR(entries={"annotations": ListIR(items=[StringIR("@zeta(true)")])})
        canonical = build_persona_canonical(persona)
        result = build_persona_annotation_canonical(
            canonical,
            registries={
                "annotation": {
                    "alpha": {"scope": "scheduling", "effects": {"scheduling": {"priority": "alpha"}}},
                    "zeta": {"scope": "scheduling", "effects": {"scheduling": {"priority": "zeta"}}},
                }
            },
        )
        self.assertEqual(result.effects["scheduling"]["priority"], "alpha")

    def test_applicability_violation_is_rejected(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        result = validate_persona_annotation_semantics(
            canonical,
            registries={
                "annotation": {
                    "analyst": {
                        "scope": "behavioral",
                        "effects": {"behavioral": {"profile": "analyst"}},
                        "applicability": ["chorus"],
                    },
                    "strict": {"scope": "governance", "effects": {"governance": {"safety_posture": "strict"}}},
                    "before": {"scope": "scheduling", "effects": {"scheduling": {"before": []}}},
                    "inject": {"scope": "context", "effects": {"context": {}}},
                    "normalize": {"scope": "expansions", "effects": {"expansions": {"pipe": ["normalize"]}}},
                    "priority": {"scope": "scheduling", "effects": {"scheduling": {"priority": "normal"}}},
                }
            },
        )
        self.assertFalse(result.is_valid)
        self.assertTrue(any("not applicable to target kind 'persona'" in e for e in result.errors))

    def test_registry_precedence_overrides_source_precedence(self) -> None:
        persona = _minimal_persona()
        persona.fields["@zeta"] = StringIR("true")
        persona.fields["meta"] = MapIR(entries={"annotations": ListIR(items=[StringIR("@alpha(true)")])})
        canonical = build_persona_canonical(persona)
        result = build_persona_annotation_canonical(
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

    def test_registry_effect_mode_additive_accumulates_lists(self) -> None:
        persona = _minimal_persona()
        persona.fields["@alpha"] = StringIR("true")
        persona.fields["meta"] = MapIR(entries={"annotations": ListIR(items=[StringIR("@beta(true)")])})
        canonical = build_persona_canonical(persona)
        result = build_persona_annotation_canonical(
            canonical,
            registries={
                "annotation": {
                    "alpha": {
                        "scope": "expansions",
                        "effect_mode": "additive",
                        "effects": {"expansions": {"pipe": ["alpha"]}},
                    },
                    "beta": {
                        "scope": "expansions",
                        "effect_mode": "additive",
                        "effects": {"expansions": {"pipe": ["beta"]}},
                    },
                }
            },
        )
        pipe = result.effects["expansions"].get("pipe", [])
        self.assertIn("alpha", pipe)
        self.assertIn("beta", pipe)


class TestX55A9RuntimeEnforcement(unittest.TestCase):
    def test_annotation_effects_apply_deterministically(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        a = build_persona_annotation_semantics(canonical)
        b = build_persona_annotation_semantics(canonical)
        self.assertEqual(a.enforcement, b.enforcement)

    def test_annotation_semantics_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        before = canonical.to_dict()
        _ = build_persona_annotation_semantics(canonical)
        self.assertEqual(before, canonical.to_dict())

    def test_annotation_semantics_composes_expansion_semantics(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        a9 = build_persona_annotation_semantics(canonical)
        a8 = build_persona_expansion_semantics(canonical)
        self.assertEqual(a9.expansion_semantics.semantics_hash, a8.semantics_hash)


class TestX55A9ScenaLoweringAndTypes(unittest.TestCase):
    def test_scena_lowering_unchanged(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        _ = build_persona_annotation_semantics(canonical)
        stage = lower_persona_to_scena_stage(canonical)
        self.assertEqual(stage["config"]["provider"], "openai")

    def test_validation_result_type(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        result = validate_persona_annotation_semantics(canonical)
        self.assertIsInstance(result, PersonaAnnotationValidationResult)

    def test_semantics_result_type(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        result = build_persona_annotation_semantics(canonical)
        self.assertIsInstance(result, PersonaAnnotationSemantics)

    def test_build_annotation_canonical_raises_on_invalid(self) -> None:
        persona = _annotated_persona()
        persona.fields["@inject"] = StringIR("domain=${ENV}")
        canonical = build_persona_canonical(persona)
        with self.assertRaises(ChordIRError):
            build_persona_annotation_canonical(canonical)


class TestX55A9MetadataAbuseDetection(unittest.TestCase):
    def test_detect_permissive_annotation_concerns(self) -> None:
        persona = _annotated_persona()
        for i in range(10):
            persona.fields[f"@ann{i}"] = StringIR("true")
        canonical = build_persona_canonical(persona)
        profile = validate_persona_annotation_semantics(canonical).annotation_profile
        concerns = detect_persona_annotation_metadata_concerns(canonical, profile)
        self.assertGreater(len(concerns), 0)

    def test_dc_draft_generated_when_concerns_exist(self) -> None:
        persona = _annotated_persona()
        for i in range(10):
            persona.fields[f"@ann{i}"] = StringIR("true")
        canonical = build_persona_canonical(persona)
        profile = validate_persona_annotation_semantics(canonical).annotation_profile
        concerns = detect_persona_annotation_metadata_concerns(canonical, profile)
        draft = draft_persona_annotation_dc_ticket(canonical, concerns)
        self.assertIn("DC-DRAFT Persona Annotation Metadata Permissiveness", draft)

    def test_no_dc_draft_when_no_concerns(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        profile = validate_persona_annotation_semantics(canonical).annotation_profile
        concerns = detect_persona_annotation_metadata_concerns(canonical, profile)
        draft = draft_persona_annotation_dc_ticket(canonical, concerns)
        self.assertEqual(concerns, ())
        self.assertEqual(draft, "")


class TestX55A9BackwardCompatibility(unittest.TestCase):
    def test_existing_a8_expansion_semantics_still_work(self) -> None:
        canonical = build_persona_canonical(_annotated_persona())
        semantics = build_persona_expansion_semantics(canonical)
        self.assertEqual(semantics.expansion_canonical.persona_id, canonical.persona_id)

    def test_existing_a1_interpretation_still_works(self) -> None:
        semantics = interpret_persona_declaration(_annotated_persona())
        self.assertEqual(semantics.runtime.id, semantics.canonical_form.canonical.persona_id)

    def test_minimal_persona_defaults_valid(self) -> None:
        canonical = build_persona_canonical(_minimal_persona())
        result = validate_persona_annotation_semantics(canonical)
        self.assertTrue(result.is_valid, result.errors)


if __name__ == "__main__":
    unittest.main()
