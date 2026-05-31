from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from chorais.runtime.orchestration import (
    PersonaExpansionCanonical,
    PersonaExpansionSemantics,
    PersonaExpansionValidationResult,
    build_persona_canonical,
    build_persona_context_semantics,
    build_persona_expansion_canonical,
    build_persona_expansion_semantics,
    detect_persona_expansion_metadata_concerns,
    draft_persona_expansion_dc_ticket,
    interpret_persona_declaration,
    lower_persona_to_scena_stage,
    validate_persona_expansion_semantics,
)


def _expanded_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Specialist",
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "tools": ListIR(items=[StringIR("search")]),
            "memory": ListIR(items=[StringIR("short_term")]),
            "governance": MapIR(entries={"profile": StringIR("strict"), "safety_posture": StringIR("strict")}),
            "schedule": MapIR(entries={"profile": StringIR("deterministic")}),
            "context": MapIR(
                entries={
                    "topic": StringIR("  RISK REPORT  "),
                    "locale": StringIR("EN-GB"),
                    "uses": ListIR(items=[StringIR("persona.defaults@1.0")]),
                }
            ),
            "meta": MapIR(
                entries={
                    "context_profile": StringIR("analyst"),
                    "context": MapIR(entries={"execution": MapIR(entries={"timeout_hint": NumberIR(30)})}),
                }
            ),
            "expand": MapIR(
                entries={
                    "uses": ListIR(items=[StringIR("alpha@1.0"), StringIR("beta@1.0")]),
                    "pipe": ListIR(items=[StringIR("strip_whitespace"), StringIR("lowercase")]),
                    "replace": MapIR(entries={"role": StringIR("analyst")}),
                    "regex": ListIR(
                        items=[
                            MapIR(
                                entries={
                                    "match": StringIR("risk\\s+report"),
                                    "replace": StringIR("risk-report"),
                                    "flags": StringIR("i"),
                                }
                            )
                        ]
                    ),
                    "transform": ListIR(
                        items=[
                            MapIR(
                                entries={
                                    "op": StringIR("set"),
                                    "target": StringIR("context"),
                                    "phase": StringIR("runtime"),
                                    "key": StringIR("mode"),
                                    "value": StringIR("strict"),
                                }
                            )
                        ]
                    ),
                }
            ),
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
        "expansion": {
            "alpha@1.0": {
                "phase": "ir_resolution",
                "pipe": [{"stage": "normalize", "target": "context"}],
            },
            "beta@1.0": {
                "phase": "runtime",
                "transform": [{"op": "set", "target": "metadata", "key": "profile", "value": "specialist"}],
            },
        },
    }


class TestX55A8ExpansionCanonicalisation(unittest.TestCase):
    def test_expansion_canonical_stable_across_runs(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        a = build_persona_expansion_canonical(canonical)
        b = build_persona_expansion_canonical(canonical)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_expansion_canonical_type(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        result = build_persona_expansion_canonical(canonical)
        self.assertIsInstance(result, PersonaExpansionCanonical)

    def test_expansion_hash_stable(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        a = build_persona_expansion_canonical(canonical)
        b = build_persona_expansion_canonical(canonical)
        self.assertEqual(a.expansion_hash, b.expansion_hash)

    def test_expansion_hash_changes_when_rules_change(self) -> None:
        a = build_persona_expansion_canonical(build_persona_canonical(_expanded_persona()))
        persona = _expanded_persona()
        persona.fields["expand"] = MapIR(entries={"pipe": ListIR(items=[StringIR("upper")])})
        b = build_persona_expansion_canonical(build_persona_canonical(persona))
        self.assertNotEqual(a.expansion_hash, b.expansion_hash)


class TestX55A8PipeExpansionSemantics(unittest.TestCase):
    def test_pipe_transformations_are_deterministic(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        a = build_persona_expansion_semantics(canonical)
        b = build_persona_expansion_semantics(canonical)
        self.assertEqual(a.enforcement["ir_resolution"], b.enforcement["ir_resolution"])

    def test_pipe_ordering_is_deterministic(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        result = build_persona_expansion_semantics(canonical)
        context_projection = result.enforcement["ir_resolution"]["context"]
        self.assertEqual(context_projection["topic"], "risk-report")


class TestX55A8ReplacementExpansionSemantics(unittest.TestCase):
    def test_replacement_rules_apply_deterministically(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        result = build_persona_expansion_semantics(canonical)
        self.assertEqual(result.enforcement["ir_resolution"]["metadata"]["role"], "analyst")

    def test_conflicting_replacements_error(self) -> None:
        persona = _expanded_persona()
        persona.fields["expand"] = MapIR(
            entries={
                "replace": ListIR(
                    items=[
                        MapIR(entries={"target": StringIR("context"), "key": StringIR("topic"), "value": StringIR("a")}),
                        MapIR(entries={"target": StringIR("context"), "key": StringIR("topic"), "value": StringIR("b")}),
                    ]
                )
            }
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_expansion_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("conflicting replacement" in e for e in result.errors))


class TestX55A8RegexExpansionSemantics(unittest.TestCase):
    def test_regex_transformations_are_deterministic(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        a = build_persona_expansion_semantics(canonical)
        b = build_persona_expansion_semantics(canonical)
        self.assertEqual(a.enforcement["ir_resolution"]["context"], b.enforcement["ir_resolution"]["context"])

    def test_regex_backreference_replace_errors(self) -> None:
        persona = _expanded_persona()
        persona.fields["expand"] = MapIR(
            entries={
                "regex": ListIR(
                    items=[
                        MapIR(
                            entries={
                                "match": StringIR("(risk)"),
                                "replace": StringIR("\\\\1"),
                            }
                        )
                    ]
                )
            }
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_expansion_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("backreferences" in e for e in result.errors))

    def test_regex_locale_flag_errors(self) -> None:
        persona = _expanded_persona()
        persona.fields["expand"] = MapIR(
            entries={
                "regex": ListIR(
                    items=[
                        MapIR(
                            entries={
                                "match": StringIR("risk"),
                                "replace": StringIR("safe"),
                                "flags": StringIR("L"),
                            }
                        )
                    ]
                )
            }
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_expansion_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("locale" in e for e in result.errors))


class TestX55A8TransformationExpansionSemantics(unittest.TestCase):
    def test_transformations_are_deterministic(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        a = build_persona_expansion_semantics(canonical)
        b = build_persona_expansion_semantics(canonical)
        self.assertEqual(a.enforcement["runtime_projection"], b.enforcement["runtime_projection"])

    def test_forbidden_transformation_ops_error(self) -> None:
        persona = _expanded_persona()
        persona.fields["expand"] = MapIR(entries={"transform": ListIR(items=[StringIR("random")])})
        canonical = build_persona_canonical(persona)
        result = validate_persona_expansion_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("forbidden" in e for e in result.errors))


class TestX55A8RuntimeEnforcement(unittest.TestCase):
    def test_runtime_expansions_apply_deterministically(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        a = build_persona_expansion_semantics(canonical)
        b = build_persona_expansion_semantics(canonical)
        self.assertEqual(a.enforcement, b.enforcement)

    def test_runtime_transform_is_applied(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        result = build_persona_expansion_semantics(canonical)
        self.assertEqual(result.enforcement["runtime_projection"]["context"]["mode"], "strict")

    def test_semantics_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        before = canonical.to_dict()
        _ = build_persona_expansion_semantics(canonical)
        self.assertEqual(before, canonical.to_dict())


class TestX55A8RegistryIntegration(unittest.TestCase):
    def test_registry_resolution_deterministic(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        regs = _registries()
        a = validate_persona_expansion_semantics(canonical, registries=regs)
        b = validate_persona_expansion_semantics(canonical, registries=regs)
        self.assertEqual(a.errors, b.errors)

    def test_missing_expansion_ref_errors(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        regs = {**_registries(), "expansion": {"alpha@1.0": {}}}
        result = validate_persona_expansion_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("expansion 'beta@1.0'" in e for e in result.errors))

    def test_metadata_registry_target_policy_enforced(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        regs = {**_registries(), "metadata": {"expansion_allowed_targets": ["context"]}}
        result = validate_persona_expansion_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("not allowed by metadata registry policy" in e for e in result.errors))


class TestX55A8ScenaLoweringAndTypes(unittest.TestCase):
    def test_scena_lowering_unchanged(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        _ = build_persona_expansion_semantics(canonical)
        stage = lower_persona_to_scena_stage(canonical)
        self.assertEqual(stage["config"]["provider"], "openai")

    def test_validation_result_type(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        result = validate_persona_expansion_semantics(canonical)
        self.assertIsInstance(result, PersonaExpansionValidationResult)

    def test_semantics_result_type(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        result = build_persona_expansion_semantics(canonical)
        self.assertIsInstance(result, PersonaExpansionSemantics)

    def test_build_expansion_canonical_raises_on_invalid(self) -> None:
        persona = _expanded_persona()
        persona.fields["expand"] = MapIR(entries={"transform": ListIR(items=[StringIR("random")])})
        canonical = build_persona_canonical(persona)
        with self.assertRaises(ChordIRError):
            build_persona_expansion_canonical(canonical)


class TestX55A8MetadataAbuseDetection(unittest.TestCase):
    def test_detect_permissive_expansion_concerns(self) -> None:
        persona = _expanded_persona()
        persona.fields["expand"] = MapIR(
            entries={
                "uses": ListIR(items=[StringIR(f"x{i}@1.0") for i in range(10)]),
                "regex": ListIR(items=[MapIR(entries={"match": StringIR(".*unsafe"), "replace": StringIR("safe")})]),
            }
        )
        canonical = build_persona_canonical(persona)
        profile = validate_persona_expansion_semantics(canonical).expansion_profile
        concerns = detect_persona_expansion_metadata_concerns(canonical, profile)
        self.assertGreater(len(concerns), 0)

    def test_dc_draft_generated_when_concerns_exist(self) -> None:
        persona = _expanded_persona()
        persona.fields["expand"] = MapIR(
            entries={
                "uses": ListIR(items=[StringIR(f"x{i}@1.0") for i in range(10)]),
            }
        )
        canonical = build_persona_canonical(persona)
        profile = validate_persona_expansion_semantics(canonical).expansion_profile
        concerns = detect_persona_expansion_metadata_concerns(canonical, profile)
        draft = draft_persona_expansion_dc_ticket(canonical, concerns)
        self.assertIn("DC-DRAFT Persona Expansion Metadata Permissiveness", draft)

    def test_no_dc_draft_when_no_concerns(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        profile = validate_persona_expansion_semantics(canonical).expansion_profile
        concerns = detect_persona_expansion_metadata_concerns(canonical, profile)
        draft = draft_persona_expansion_dc_ticket(canonical, concerns)
        self.assertEqual(concerns, ())
        self.assertEqual(draft, "")


class TestX55A8BackwardCompatibility(unittest.TestCase):
    def test_existing_a7_context_semantics_still_work(self) -> None:
        canonical = build_persona_canonical(_expanded_persona())
        semantics = build_persona_context_semantics(canonical)
        self.assertEqual(semantics.context_canonical.persona_id, canonical.persona_id)

    def test_existing_a1_interpretation_still_works(self) -> None:
        semantics = interpret_persona_declaration(_expanded_persona())
        self.assertEqual(semantics.runtime.id, semantics.canonical_form.canonical.persona_id)

    def test_minimal_persona_defaults_valid(self) -> None:
        canonical = build_persona_canonical(_minimal_persona())
        result = validate_persona_expansion_semantics(canonical)
        self.assertTrue(result.is_valid, result.errors)


if __name__ == "__main__":
    unittest.main()
