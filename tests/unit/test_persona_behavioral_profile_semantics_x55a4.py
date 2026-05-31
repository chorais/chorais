from __future__ import annotations

import unittest
from dataclasses import replace

from chord.errors import ChordIRError
from chord.ir.types import BooleanIR, ListIR, MapIR, PersonaEffectiveIR, StringIR
from chorais.runtime.orchestration import (
    PersonaBehavioralProfileCanonical,
    PersonaBehavioralSemantics,
    PersonaBehavioralValidationResult,
    build_persona_behavioral_profile_canonical,
    build_persona_behavioral_semantics,
    build_persona_canonical,
    build_persona_runtime_contract,
    detect_persona_behavioral_metadata_concerns,
    draft_persona_behavioral_dc_ticket,
    interpret_persona_declaration,
    lower_persona_to_scena_stage,
    validate_persona_behavioral_profile,
)


def _persona_with_behavior() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Analyst",
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "tools": ListIR(items=[StringIR("search"), StringIR("calc")]),
            "memory": ListIR(items=[StringIR("long_term")]),
            "governance": MapIR(entries={"profile": StringIR("strict")}),
            "context": MapIR(entries={"behavior": MapIR(entries={"communication_style": StringIR("formal")})}),
            "meta": MapIR(
                entries={
                    "behavior": MapIR(
                        entries={
                            "profile": StringIR("analyst"),
                            "reasoning_mode": StringIR("structured_reasoning"),
                            "tool_use_strategy": StringIR("tool-first"),
                            "memory_strategy": StringIR("memory-first"),
                            "safety_posture": StringIR("strict"),
                        }
                    )
                }
            ),
            "expand": MapIR(entries={"uses": ListIR(items=[StringIR("alpha@1.0"), StringIR("beta@1.0")])}),
        },
    )


def _minimal_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Simple",
        version="1.0",
        fields={"provider": StringIR("openai")},
    )


def _registries() -> dict:
    return {
        "provider": {"openai": {"type": "llm"}},
        "tool": {"search": {}, "calc": {}},
        "memory": {"long_term": {}},
        "governance": {"strict": {}},
        "expansion": {"alpha@1.0": {}, "beta@1.0": {}},
        "behavioral_profile": {
            "analyst": {"reasoning_mode": "structured reasoning"},
            "default": {},
        },
    }


class TestX55A4BehavioralCanonicalisation(unittest.TestCase):
    def test_behavioral_profile_canonical_stable_across_runs(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        a = build_persona_behavioral_profile_canonical(canonical)
        b = build_persona_behavioral_profile_canonical(canonical)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_behavioral_profile_canonical_type(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        profile = build_persona_behavioral_profile_canonical(canonical)
        self.assertIsInstance(profile, PersonaBehavioralProfileCanonical)

    def test_behavioral_profile_hash_stable(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        a = build_persona_behavioral_profile_canonical(canonical)
        b = build_persona_behavioral_profile_canonical(canonical)
        self.assertEqual(a.behavioral_hash, b.behavioral_hash)

    def test_behavioral_profile_hash_changes_with_profile_change(self) -> None:
        a = build_persona_behavioral_profile_canonical(build_persona_canonical(_persona_with_behavior()))
        modified = _persona_with_behavior()
        modified.fields["meta"] = MapIR(entries={"behavior": MapIR(entries={"profile": StringIR("critic")})})
        b = build_persona_behavioral_profile_canonical(build_persona_canonical(modified))
        self.assertNotEqual(a.behavioral_hash, b.behavioral_hash)

    def test_behavior_fields_normalised(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        profile = build_persona_behavioral_profile_canonical(canonical)
        self.assertEqual(profile.reasoning_mode, "structured reasoning")
        self.assertEqual(profile.tool_use_strategy, "tool-first")


class TestX55A4BehavioralEnforcement(unittest.TestCase):
    def test_reasoning_mode_enforcement_deterministic(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        a = build_persona_behavioral_semantics(canonical)
        b = build_persona_behavioral_semantics(canonical)
        self.assertEqual(a.enforcement["reasoning_mode"], b.enforcement["reasoning_mode"])

    def test_communication_style_enforcement_deterministic(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        result = build_persona_behavioral_semantics(canonical)
        self.assertEqual(result.enforcement["communication_style"], "formal")

    def test_tool_use_strategy_enforcement_deterministic(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        result = build_persona_behavioral_semantics(canonical)
        self.assertEqual(result.enforcement["tool_use_strategy"], "tool-first")

    def test_memory_strategy_enforcement_deterministic(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        result = build_persona_behavioral_semantics(canonical)
        self.assertEqual(result.enforcement["memory_strategy"], "memory-first")

    def test_safety_posture_enforcement_deterministic(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        result = build_persona_behavioral_semantics(canonical)
        self.assertEqual(result.enforcement["safety_posture"], "strict")

    def test_behavioral_semantics_type(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        result = build_persona_behavioral_semantics(canonical)
        self.assertIsInstance(result, PersonaBehavioralSemantics)


class TestX55A4RegistryResolution(unittest.TestCase):
    def test_behavioral_registry_resolution_deterministic(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        regs = _registries()
        a = validate_persona_behavioral_profile(canonical, registries=regs)
        b = validate_persona_behavioral_profile(canonical, registries=regs)
        self.assertEqual(a.errors, b.errors)

    def test_missing_behavioral_profile_in_registry_errors(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        regs = {**_registries(), "behavioral_profile": {"critic": {}}}
        result = validate_persona_behavioral_profile(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("behavioral profile" in e for e in result.errors))

    def test_uk_spelling_registry_supported(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        regs = _registries()
        regs.pop("behavioral_profile")
        regs["behavioural_profile"] = {"analyst": {}, "default": {}}
        result = validate_persona_behavioral_profile(canonical, registries=regs)
        self.assertTrue(result.is_valid, result.errors)


class TestX55A4ScenaLowering(unittest.TestCase):
    def test_behavioral_semantics_scena_behavior_deterministic(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        a = build_persona_behavioral_semantics(canonical)
        b = build_persona_behavioral_semantics(canonical)
        self.assertEqual(a.scena_behavior, b.scena_behavior)

    def test_existing_scena_lowering_unchanged(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        _ = build_persona_behavioral_semantics(canonical)
        stage = lower_persona_to_scena_stage(canonical)
        self.assertEqual(stage["config"]["provider"], "openai")

    def test_scena_behavior_has_expected_surfaces(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        result = build_persona_behavioral_semantics(canonical)
        self.assertIn("profile", result.scena_behavior)
        self.assertIn("reasoning_mode", result.scena_behavior)
        self.assertIn("tool_use_strategy", result.scena_behavior)


class TestX55A4ErrorModel(unittest.TestCase):
    def test_conflict_governance_forbid_tools_and_tool_strategy_errors(self) -> None:
        persona = _persona_with_behavior()
        persona.fields["governance"] = MapIR(entries={"forbid_tools": BooleanIR(True)})
        canonical = build_persona_canonical(persona)
        result = validate_persona_behavioral_profile(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("forbids tools" in e for e in result.errors))

    def test_conflict_memory_first_without_memory_errors(self) -> None:
        persona = _persona_with_behavior()
        persona.fields["memory"] = ListIR(items=[])
        canonical = build_persona_canonical(persona)
        result = validate_persona_behavioral_profile(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("memory-first" in e for e in result.errors))

    def test_unsupported_reasoning_mode_errors(self) -> None:
        persona = _persona_with_behavior()
        persona.fields["meta"] = MapIR(
            entries={
                "behavior": MapIR(
                    entries={
                        "profile": StringIR("analyst"),
                        "reasoning_mode": StringIR("chaotic"),
                    }
                )
            }
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_behavioral_profile(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("unsupported reasoning_mode" in e for e in result.errors))

    def test_non_deterministic_expansion_order_errors(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        bad = replace(
            canonical,
            metadata=replace(canonical.metadata, expansions={"uses": ["beta@1.0", "alpha@1.0"]}),
        )
        result = validate_persona_behavioral_profile(bad)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("must be sorted" in e for e in result.errors))

    def test_build_behavioral_profile_raises_on_error(self) -> None:
        persona = _persona_with_behavior()
        persona.fields["meta"] = MapIR(entries={"behavior": MapIR(entries={"reasoning_mode": StringIR("chaotic")})})
        canonical = build_persona_canonical(persona)
        with self.assertRaises(ChordIRError):
            build_persona_behavioral_profile_canonical(canonical)


class TestX55A4ValidationResult(unittest.TestCase):
    def test_validation_result_type(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        result = validate_persona_behavioral_profile(canonical)
        self.assertIsInstance(result, PersonaBehavioralValidationResult)

    def test_validation_result_deterministic(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        a = validate_persona_behavioral_profile(canonical)
        b = validate_persona_behavioral_profile(canonical)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_validation_with_minimal_persona_defaults(self) -> None:
        canonical = build_persona_canonical(_minimal_persona())
        result = validate_persona_behavioral_profile(canonical)
        self.assertTrue(result.is_valid, result.errors)
        self.assertEqual(result.profile["profile_id"], "default")


class TestX55A4MetadataAbuseDetection(unittest.TestCase):
    def test_permissive_concern_detected(self) -> None:
        persona = _persona_with_behavior()
        persona.fields["governance"] = MapIR(entries={"allow_all_tools": BooleanIR(True), "safety_posture": StringIR("permissive")})
        canonical = build_persona_canonical(persona)
        profile = validate_persona_behavioral_profile(canonical).profile
        concerns = detect_persona_behavioral_metadata_concerns(canonical, profile)
        self.assertGreater(len(concerns), 0)

    def test_dc_draft_generated_for_concerns(self) -> None:
        persona = _persona_with_behavior()
        persona.fields["governance"] = MapIR(entries={"allow_all_tools": BooleanIR(True), "safety_posture": StringIR("permissive")})
        canonical = build_persona_canonical(persona)
        profile = validate_persona_behavioral_profile(canonical).profile
        concerns = detect_persona_behavioral_metadata_concerns(canonical, profile)
        draft = draft_persona_behavioral_dc_ticket(canonical, concerns)
        self.assertIn("DC-DRAFT Persona Behavioral Metadata Permissiveness", draft)

    def test_no_dc_draft_when_no_concern(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        profile = validate_persona_behavioral_profile(canonical).profile
        concerns = detect_persona_behavioral_metadata_concerns(canonical, profile)
        draft = draft_persona_behavioral_dc_ticket(canonical, concerns)
        self.assertEqual(concerns, ())
        self.assertEqual(draft, "")

    def test_behavioral_semantics_includes_concerns_and_draft(self) -> None:
        persona = _persona_with_behavior()
        persona.fields["governance"] = MapIR(entries={"allow_all_tools": BooleanIR(True), "safety_posture": StringIR("permissive")})
        canonical = build_persona_canonical(persona)
        semantics = build_persona_behavioral_semantics(canonical)
        self.assertGreater(len(semantics.concerns), 0)
        self.assertTrue(semantics.dc_ticket_draft)


class TestX55A4BackwardCompatibility(unittest.TestCase):
    def test_existing_a3_runtime_contract_works(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        runtime_contract = build_persona_runtime_contract(canonical)
        self.assertEqual(runtime_contract.runtime.id, canonical.persona_id)

    def test_existing_a1_interpretation_works(self) -> None:
        semantics = interpret_persona_declaration(_persona_with_behavior())
        self.assertEqual(semantics.runtime.id, semantics.canonical_form.canonical.persona_id)

    def test_behavioral_semantics_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_persona_with_behavior())
        before = canonical.to_dict()
        _ = build_persona_behavioral_semantics(canonical)
        after = canonical.to_dict()
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
