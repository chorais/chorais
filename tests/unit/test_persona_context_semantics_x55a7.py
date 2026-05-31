from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import BooleanIR, ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from chorais.runtime.orchestration import (
    PersonaContextCanonical,
    PersonaContextSemantics,
    PersonaContextValidationResult,
    build_persona_canonical,
    build_persona_context_canonical,
    build_persona_context_semantics,
    build_persona_scheduling_semantics,
    detect_persona_context_metadata_concerns,
    draft_persona_context_dc_ticket,
    interpret_persona_declaration,
    lower_persona_to_scena_stage,
    propagate_persona_context,
    validate_persona_context_semantics,
)


def _context_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Analyst",
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "tools": ListIR(items=[StringIR("search")]),
            "memory": ListIR(items=[StringIR("short_term")]),
            "governance": MapIR(entries={"profile": StringIR("strict"), "safety_posture": StringIR("strict")}),
            "schedule": MapIR(entries={"profile": StringIR("deterministic"), "gate": StringIR("always")}),
            "context": MapIR(entries={"topic": StringIR("risk"), "locale": StringIR("en-GB"), "uses": ListIR(items=[StringIR("persona.defaults@1.0")])}),
            "meta": MapIR(
                entries={
                    "context_profile": StringIR("analyst"),
                    "context": MapIR(
                        entries={
                            "propagation": MapIR(
                                entries={
                                    "cluster_overrides": MapIR(entries={"locale": StringIR("en-US")}),
                                    "chorus_overrides": MapIR(entries={"region": StringIR("eu")}),
                                }
                            ),
                            "execution": MapIR(entries={"timeout_hint": NumberIR(30)}),
                            "modifiers": MapIR(entries={"verbosity": StringIR("high")}),
                            "preferences": MapIR(entries={"tool_preference": StringIR("search")}),
                        }
                    ),
                }
            ),
            "expand": MapIR(entries={"uses": ListIR(items=[StringIR("alpha@1.0"), StringIR("beta@1.0")])}),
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
        "expansion": {"alpha@1.0": {}, "beta@1.0": {}},
    }


class TestX55A7ContextCanonicalisation(unittest.TestCase):
    def test_context_canonical_stable_across_runs(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        a = build_persona_context_canonical(canonical)
        b = build_persona_context_canonical(canonical)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_context_canonical_type(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        result = build_persona_context_canonical(canonical)
        self.assertIsInstance(result, PersonaContextCanonical)

    def test_context_hash_stable(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        a = build_persona_context_canonical(canonical)
        b = build_persona_context_canonical(canonical)
        self.assertEqual(a.context_hash, b.context_hash)

    def test_context_hash_changes_with_context_change(self) -> None:
        a = build_persona_context_canonical(build_persona_canonical(_context_persona()))
        persona = _context_persona()
        persona.fields["context"] = MapIR(entries={"topic": StringIR("compliance")})
        b = build_persona_context_canonical(build_persona_canonical(persona))
        self.assertNotEqual(a.context_hash, b.context_hash)


class TestX55A7ContextInitialisation(unittest.TestCase):
    def test_context_initialisation_deterministic(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        a = build_persona_context_semantics(canonical)
        b = build_persona_context_semantics(canonical)
        self.assertEqual(a.runtime_context.to_dict(), b.runtime_context.to_dict())

    def test_non_mapping_propagation_errors(self) -> None:
        persona = _context_persona()
        persona.fields["meta"] = MapIR(entries={"context": MapIR(entries={"propagation": StringIR("invalid")})})
        canonical = build_persona_canonical(persona)
        result = validate_persona_context_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("propagation must be mapping-like" in e for e in result.errors))

    def test_timeout_hint_must_be_integer(self) -> None:
        persona = _context_persona()
        persona.fields["meta"] = MapIR(entries={"context": MapIR(entries={"execution": MapIR(entries={"timeout_hint": StringIR("30")})})})
        canonical = build_persona_canonical(persona)
        result = validate_persona_context_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("timeout_hint" in e for e in result.errors))


class TestX55A7ContextPropagation(unittest.TestCase):
    def test_explicit_override_propagation_order(self) -> None:
        merged = propagate_persona_context(
            {"a": 1, "shared": "persona"},
            cluster_context={"shared": "cluster", "b": 2},
            chorus_context={"shared": "chorus", "c": 3},
        )
        self.assertEqual(merged["a"], 1)
        self.assertEqual(merged["b"], 2)
        self.assertEqual(merged["c"], 3)
        self.assertEqual(merged["shared"], "chorus")

    def test_ambiguous_override_errors(self) -> None:
        persona = _context_persona()
        persona.fields["meta"] = MapIR(
            entries={
                "context": MapIR(
                    entries={
                        "propagation": MapIR(
                            entries={
                                "cluster_overrides": MapIR(entries={"x": StringIR("1")}),
                                "chorus_overrides": MapIR(entries={"x": StringIR("2")}),
                            }
                        )
                    }
                )
            }
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_context_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("ambiguous overrides" in e for e in result.errors))

    def test_implicit_inherit_errors(self) -> None:
        persona = _context_persona()
        persona.fields["meta"] = MapIR(
            entries={
                "context": MapIR(
                    entries={
                        "propagation": MapIR(entries={"inherit": BooleanIR(True)})
                    }
                )
            }
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_context_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("implicit inheritance" in e for e in result.errors))


class TestX55A7RegistryIntegration(unittest.TestCase):
    def test_context_registry_resolution_deterministic(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        regs = _registries()
        a = validate_persona_context_semantics(canonical, registries=regs)
        b = validate_persona_context_semantics(canonical, registries=regs)
        self.assertEqual(a.errors, b.errors)

    def test_missing_context_profile_errors(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        regs = {**_registries(), "context": {"default": {}}}
        result = validate_persona_context_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("context profile" in e for e in result.errors))

    def test_context_ref_must_be_version_exact(self) -> None:
        persona = _context_persona()
        persona.fields["context"] = MapIR(entries={"uses": ListIR(items=[StringIR("persona.defaults")])})
        canonical = build_persona_canonical(persona)
        result = validate_persona_context_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("must be version-exact" in e for e in result.errors))


class TestX55A7RuntimeEnforcement(unittest.TestCase):
    def test_context_enforcement_deterministic(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        a = build_persona_context_semantics(canonical)
        b = build_persona_context_semantics(canonical)
        self.assertEqual(a.enforcement, b.enforcement)

    def test_context_influences_scheduling_governance_behavioral_chain(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        result = build_persona_context_semantics(canonical)
        self.assertIn("scheduling_enforcement", result.enforcement)
        self.assertIn("governance_enforcement", result.scheduling_semantics.enforcement)

    def test_context_state_ephemeral(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        result = build_persona_context_semantics(canonical)
        self.assertTrue(result.context_state["ephemeral"])


class TestX55A7ScenaLowering(unittest.TestCase):
    def test_scena_context_deterministic(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        a = build_persona_context_semantics(canonical)
        b = build_persona_context_semantics(canonical)
        self.assertEqual(a.scena_context, b.scena_context)

    def test_existing_stage_lowering_unchanged(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        _ = build_persona_context_semantics(canonical)
        stage = lower_persona_to_scena_stage(canonical)
        self.assertEqual(stage["config"]["provider"], "openai")

    def test_scena_context_has_expected_keys(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        result = build_persona_context_semantics(canonical)
        self.assertIn("profile", result.scena_context)
        self.assertIn("context", result.scena_context)
        self.assertIn("propagation", result.scena_context)


class TestX55A7ValidationAndSemantics(unittest.TestCase):
    def test_validation_result_type(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        result = validate_persona_context_semantics(canonical)
        self.assertIsInstance(result, PersonaContextValidationResult)

    def test_semantics_result_type(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        result = build_persona_context_semantics(canonical)
        self.assertIsInstance(result, PersonaContextSemantics)

    def test_build_context_canonical_raises_on_invalid(self) -> None:
        persona = _context_persona()
        persona.fields["meta"] = MapIR(entries={"context": MapIR(entries={"propagation": StringIR("invalid")})})
        canonical = build_persona_canonical(persona)
        with self.assertRaises(ChordIRError):
            build_persona_context_canonical(canonical)

    def test_minimal_persona_defaults_valid(self) -> None:
        canonical = build_persona_canonical(_minimal_persona())
        result = validate_persona_context_semantics(canonical)
        self.assertTrue(result.is_valid, result.errors)


class TestX55A7MetadataAbuseDetection(unittest.TestCase):
    def test_detect_permissive_context_concerns(self) -> None:
        persona = _context_persona()
        persona.fields["context"] = MapIR(entries={"raw_prompt": StringIR("{{unsafe}}")})
        persona.fields["meta"] = MapIR(entries={"context": MapIR(entries={"propagation": MapIR(entries={"share_with_all": BooleanIR(True)})})})
        canonical = build_persona_canonical(persona)
        profile = validate_persona_context_semantics(canonical).context_profile
        concerns = detect_persona_context_metadata_concerns(canonical, profile)
        self.assertGreater(len(concerns), 0)

    def test_dc_draft_generated_when_concerns_exist(self) -> None:
        persona = _context_persona()
        persona.fields["context"] = MapIR(entries={"raw_prompt": StringIR("{{unsafe}}")})
        canonical = build_persona_canonical(persona)
        profile = validate_persona_context_semantics(canonical).context_profile
        concerns = detect_persona_context_metadata_concerns(canonical, profile)
        draft = draft_persona_context_dc_ticket(canonical, concerns)
        self.assertIn("DC-DRAFT Persona Context Metadata Permissiveness", draft)

    def test_no_dc_draft_when_no_concerns(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        profile = validate_persona_context_semantics(canonical).context_profile
        concerns = detect_persona_context_metadata_concerns(canonical, profile)
        draft = draft_persona_context_dc_ticket(canonical, concerns)
        self.assertEqual(concerns, ())
        self.assertEqual(draft, "")


class TestX55A7BackwardCompatibility(unittest.TestCase):
    def test_existing_a6_scheduling_semantics_still_work(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        semantics = build_persona_scheduling_semantics(canonical)
        self.assertEqual(semantics.scheduling_canonical.persona_id, canonical.persona_id)

    def test_existing_a1_interpretation_still_works(self) -> None:
        semantics = interpret_persona_declaration(_context_persona())
        self.assertEqual(semantics.runtime.id, semantics.canonical_form.canonical.persona_id)

    def test_context_semantics_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_context_persona())
        before = canonical.to_dict()
        _ = build_persona_context_semantics(canonical)
        after = canonical.to_dict()
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
