from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import BooleanIR, ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from chorais.runtime.orchestration import (
    PersonaSchedulingCanonical,
    PersonaSchedulingSemantics,
    PersonaSchedulingValidationResult,
    build_persona_canonical,
    build_persona_governance_semantics,
    build_persona_scheduling_canonical,
    build_persona_scheduling_semantics,
    detect_persona_scheduling_metadata_concerns,
    draft_persona_scheduling_dc_ticket,
    interpret_persona_declaration,
    lower_persona_to_scena_stage,
    validate_persona_scheduling_semantics,
)


def _scheduled_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Planner",
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "tools": ListIR(items=[StringIR("search"), StringIR("plan")]),
            "memory": ListIR(items=[StringIR("short_term")]),
            "governance": MapIR(entries={"profile": StringIR("strict"), "safety_posture": StringIR("strict")}),
            "schedule": MapIR(
                entries={
                    "profile": StringIR("deterministic"),
                    "before": ListIR(items=[StringIR("Reviewer@1.0")]),
                    "after": ListIR(items=[StringIR("InputGate@1.0")]),
                    "priority": StringIR("high"),
                    "order": NumberIR(5),
                    "gate": StringIR("on_success(InputGate@1.0)"),
                    "parallel": BooleanIR(False),
                    "parallel_group": StringIR("analysis"),
                    "concurrency_hint": NumberIR(1),
                }
            ),
            "meta": MapIR(entries={"schedule_profile": StringIR("deterministic")}),
            "expand": MapIR(entries={"uses": ListIR(items=[StringIR("alpha@1.0"), StringIR("beta@1.0")])}),
        },
    )


def _minimal_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(name="Simple", version="1.0", fields={"provider": StringIR("openai")})


def _registries() -> dict:
    return {
        "provider": {"openai": {}},
        "tool": {"search": {}, "plan": {}},
        "memory": {"short_term": {}},
        "governance": {"strict": {}, "default": {}},
        "scheduling": {"deterministic": {}, "default": {}},
        "persona": {
            "Reviewer@1.0": {},
            "InputGate@1.0": {},
        },
        "expansion": {"alpha@1.0": {}, "beta@1.0": {}},
    }


class TestX55A6SchedulingCanonicalisation(unittest.TestCase):
    def test_scheduling_canonical_stable_across_runs(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        a = build_persona_scheduling_canonical(canonical)
        b = build_persona_scheduling_canonical(canonical)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_scheduling_canonical_type(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        result = build_persona_scheduling_canonical(canonical)
        self.assertIsInstance(result, PersonaSchedulingCanonical)

    def test_schedule_hash_stable(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        a = build_persona_scheduling_canonical(canonical)
        b = build_persona_scheduling_canonical(canonical)
        self.assertEqual(a.schedule_hash, b.schedule_hash)

    def test_schedule_hash_changes_with_priority_change(self) -> None:
        a = build_persona_scheduling_canonical(build_persona_canonical(_scheduled_persona()))
        persona = _scheduled_persona()
        persona.fields["schedule"] = MapIR(entries={"priority": StringIR("low")})
        b = build_persona_scheduling_canonical(build_persona_canonical(persona))
        self.assertNotEqual(a.schedule_hash, b.schedule_hash)


class TestX55A6OrderingSemantics(unittest.TestCase):
    def test_ordering_is_deterministic(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        a = build_persona_scheduling_semantics(canonical)
        b = build_persona_scheduling_semantics(canonical)
        self.assertEqual(a.enforcement["ordering"], b.enforcement["ordering"])

    def test_conflicting_before_after_errors(self) -> None:
        persona = _scheduled_persona()
        persona.fields["schedule"] = MapIR(
            entries={
                "before": ListIR(items=[StringIR("X@1.0")]),
                "after": ListIR(items=[StringIR("X@1.0")]),
            }
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_scheduling_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("conflicting ordering constraints" in e for e in result.errors))

    def test_self_reference_in_ordering_errors(self) -> None:
        persona = _scheduled_persona()
        persona.fields["schedule"] = MapIR(entries={"before": ListIR(items=[StringIR("Planner@1.0")])})
        canonical = build_persona_canonical(persona)
        result = validate_persona_scheduling_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("cannot reference persona itself" in e for e in result.errors))


class TestX55A6GatingSemantics(unittest.TestCase):
    def test_gating_is_deterministic(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        a = build_persona_scheduling_semantics(canonical)
        b = build_persona_scheduling_semantics(canonical)
        self.assertEqual(a.enforcement["gating"], b.enforcement["gating"])

    def test_invalid_gating_mode_errors(self) -> None:
        persona = _scheduled_persona()
        persona.fields["schedule"] = MapIR(entries={"gate": StringIR("sometimes")})
        canonical = build_persona_canonical(persona)
        result = validate_persona_scheduling_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("unsupported gating mode" in e for e in result.errors))

    def test_on_value_without_path_errors(self) -> None:
        persona = _scheduled_persona()
        persona.fields["schedule"] = MapIR(entries={"gate": StringIR("on_value(InputGate@1.0)")})
        canonical = build_persona_canonical(persona)
        result = validate_persona_scheduling_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("must include dotted output path" in e for e in result.errors))


class TestX55A6ConcurrencySemantics(unittest.TestCase):
    def test_concurrency_is_deterministic(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        a = build_persona_scheduling_semantics(canonical)
        b = build_persona_scheduling_semantics(canonical)
        self.assertEqual(a.enforcement["concurrency"], b.enforcement["concurrency"])

    def test_parallel_with_conditional_gate_errors(self) -> None:
        persona = _scheduled_persona()
        persona.fields["schedule"] = MapIR(
            entries={
                "parallel": BooleanIR(True),
                "gate": StringIR("on_success(InputGate@1.0)"),
            }
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_scheduling_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("parallel concurrency is incompatible with conditional gating" in e for e in result.errors))

    def test_parallel_with_strict_safety_errors(self) -> None:
        persona = _scheduled_persona()
        persona.fields["schedule"] = MapIR(entries={"parallel": BooleanIR(True), "gate": StringIR("always")})
        canonical = build_persona_canonical(persona)
        result = validate_persona_scheduling_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("strict/validator-first/risk-averse" in e for e in result.errors))

    def test_concurrency_hint_must_be_positive(self) -> None:
        persona = _scheduled_persona()
        persona.fields["schedule"] = MapIR(entries={"concurrency_hint": NumberIR(0)})
        canonical = build_persona_canonical(persona)
        result = validate_persona_scheduling_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("concurrency_hint must be >= 1" in e for e in result.errors))


class TestX55A6RegistryIntegration(unittest.TestCase):
    def test_scheduling_registry_resolution_deterministic(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        regs = _registries()
        a = validate_persona_scheduling_semantics(canonical, registries=regs)
        b = validate_persona_scheduling_semantics(canonical, registries=regs)
        self.assertEqual(a.errors, b.errors)

    def test_missing_scheduling_profile_errors(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        regs = {**_registries(), "scheduling": {"batch": {}}}
        result = validate_persona_scheduling_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("scheduling profile" in e for e in result.errors))

    def test_missing_persona_reference_errors(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        regs = {**_registries(), "persona": {"Reviewer@1.0": {}}}
        result = validate_persona_scheduling_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("is not declared in persona registry" in e for e in result.errors))


class TestX55A6ScenaLowering(unittest.TestCase):
    def test_scena_scheduling_deterministic(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        a = build_persona_scheduling_semantics(canonical)
        b = build_persona_scheduling_semantics(canonical)
        self.assertEqual(a.scena_scheduling, b.scena_scheduling)

    def test_existing_stage_lowering_unchanged(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        _ = build_persona_scheduling_semantics(canonical)
        stage = lower_persona_to_scena_stage(canonical)
        self.assertEqual(stage["config"]["provider"], "openai")

    def test_scena_scheduling_has_expected_keys(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        result = build_persona_scheduling_semantics(canonical)
        self.assertIn("profile", result.scena_scheduling)
        self.assertIn("ordering", result.scena_scheduling)
        self.assertIn("gating", result.scena_scheduling)
        self.assertIn("concurrency", result.scena_scheduling)


class TestX55A6ValidationAndSemantics(unittest.TestCase):
    def test_validation_result_type(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        result = validate_persona_scheduling_semantics(canonical)
        self.assertIsInstance(result, PersonaSchedulingValidationResult)

    def test_semantics_result_type(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        result = build_persona_scheduling_semantics(canonical)
        self.assertIsInstance(result, PersonaSchedulingSemantics)

    def test_build_scheduling_canonical_raises_on_invalid(self) -> None:
        persona = _scheduled_persona()
        persona.fields["schedule"] = MapIR(entries={"gate": StringIR("sometimes")})
        canonical = build_persona_canonical(persona)
        with self.assertRaises(ChordIRError):
            build_persona_scheduling_canonical(canonical)

    def test_minimal_persona_defaults_valid(self) -> None:
        canonical = build_persona_canonical(_minimal_persona())
        result = validate_persona_scheduling_semantics(canonical)
        self.assertTrue(result.is_valid, result.errors)


class TestX55A6MetadataAbuseDetection(unittest.TestCase):
    def test_detect_permissive_scheduling_concerns(self) -> None:
        persona = _scheduled_persona()
        persona.fields["governance"] = MapIR(entries={"safety_posture": StringIR("balanced")})
        persona.fields["schedule"] = MapIR(
            entries={
                "parallel": BooleanIR(True),
                "gate": StringIR("always"),
                "concurrency_hint": NumberIR(5),
                "priority": StringIR("high"),
            }
        )
        canonical = build_persona_canonical(persona)
        profile = validate_persona_scheduling_semantics(canonical).scheduling
        concerns = detect_persona_scheduling_metadata_concerns(canonical, profile)
        self.assertGreater(len(concerns), 0)

    def test_dc_draft_generated_when_concerns_exist(self) -> None:
        persona = _scheduled_persona()
        persona.fields["governance"] = MapIR(entries={"safety_posture": StringIR("balanced")})
        persona.fields["schedule"] = MapIR(entries={"parallel": BooleanIR(True), "gate": StringIR("always")})
        canonical = build_persona_canonical(persona)
        profile = validate_persona_scheduling_semantics(canonical).scheduling
        concerns = detect_persona_scheduling_metadata_concerns(canonical, profile)
        draft = draft_persona_scheduling_dc_ticket(canonical, concerns)
        self.assertIn("DC-DRAFT Persona Scheduling Metadata Permissiveness", draft)

    def test_no_dc_draft_when_no_concerns(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        profile = validate_persona_scheduling_semantics(canonical).scheduling
        concerns = detect_persona_scheduling_metadata_concerns(canonical, profile)
        draft = draft_persona_scheduling_dc_ticket(canonical, concerns)
        self.assertEqual(concerns, ())
        self.assertEqual(draft, "")


class TestX55A6BackwardCompatibility(unittest.TestCase):
    def test_existing_a5_governance_semantics_still_work(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        semantics = build_persona_governance_semantics(canonical)
        self.assertEqual(semantics.governance_canonical.persona_id, canonical.persona_id)

    def test_existing_a1_interpretation_still_works(self) -> None:
        semantics = interpret_persona_declaration(_scheduled_persona())
        self.assertEqual(semantics.runtime.id, semantics.canonical_form.canonical.persona_id)

    def test_scheduling_semantics_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_scheduled_persona())
        before = canonical.to_dict()
        _ = build_persona_scheduling_semantics(canonical)
        after = canonical.to_dict()
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
