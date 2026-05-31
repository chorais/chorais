from __future__ import annotations

import unittest
from dataclasses import replace

from chord.errors import ChordIRError
from chord.ir.types import BooleanIR, ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from chorais.runtime.orchestration import (
    PersonaGovernanceCanonical,
    PersonaGovernanceSemantics,
    PersonaGovernanceValidationResult,
    build_persona_behavioral_semantics,
    build_persona_canonical,
    build_persona_governance_canonical,
    build_persona_governance_semantics,
    detect_persona_governance_metadata_concerns,
    draft_persona_governance_dc_ticket,
    interpret_persona_declaration,
    lower_persona_to_scena_stage,
    validate_persona_governance_semantics,
)


def _governed_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Validator",
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "tools": ListIR(items=[StringIR("search"), StringIR("verify")]),
            "memory": ListIR(items=[StringIR("long_term"), StringIR("short_term")]),
            "governance": MapIR(
                entries={
                    "profile": StringIR("strict"),
                    "safety_posture": StringIR("validator_first"),
                    "allow_tools": ListIR(items=[StringIR("search"), StringIR("verify")]),
                    "deny_tools": ListIR(items=[]),
                    "allow_memory": ListIR(items=[StringIR("short_term")]),
                    "deny_memory": ListIR(items=[StringIR("long_term")]),
                    "allow_providers": ListIR(items=[StringIR("openai")]),
                    "error_handling": MapIR(
                        entries={
                            "fail_mode": StringIR("fail-fast"),
                            "retry_count": NumberIR(0),
                            "escalate": BooleanIR(True),
                        }
                    ),
                    "observability": MapIR(
                        entries={
                            "verbosity": StringIR("audit"),
                            "format": StringIR("structured"),
                            "destination": StringIR("scena"),
                            "trace_required": BooleanIR(True),
                            "audit_required": BooleanIR(True),
                        }
                    ),
                }
            ),
            "meta": MapIR(entries={"governance_profile": StringIR("strict")}),
            "expand": MapIR(entries={"uses": ListIR(items=[StringIR("alpha@1.0"), StringIR("beta@1.0")])}),
        },
    )


def _minimal_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(name="Simple", version="1.0", fields={"provider": StringIR("openai")})


def _registries() -> dict:
    return {
        "provider": {"openai": {"type": "llm"}},
        "tool": {"search": {}, "verify": {}},
        "memory": {"short_term": {}, "long_term": {}},
        "governance": {"strict": {}, "default": {}},
        "expansion": {"alpha@1.0": {}, "beta@1.0": {}},
    }


class TestX55A5GovernanceCanonicalisation(unittest.TestCase):
    def test_governance_canonical_stable_across_runs(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        a = build_persona_governance_canonical(canonical)
        b = build_persona_governance_canonical(canonical)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_governance_canonical_type(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        result = build_persona_governance_canonical(canonical)
        self.assertIsInstance(result, PersonaGovernanceCanonical)

    def test_governance_hash_stable(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        a = build_persona_governance_canonical(canonical)
        b = build_persona_governance_canonical(canonical)
        self.assertEqual(a.governance_hash, b.governance_hash)

    def test_governance_hash_changes_when_posture_changes(self) -> None:
        a = build_persona_governance_canonical(build_persona_canonical(_governed_persona()))
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(entries={"profile": StringIR("strict"), "safety_posture": StringIR("balanced")})
        b = build_persona_governance_canonical(build_persona_canonical(persona))
        self.assertNotEqual(a.governance_hash, b.governance_hash)


class TestX55A5SafetyPostureSemantics(unittest.TestCase):
    def test_validator_first_normalized(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        result = build_persona_governance_canonical(canonical)
        self.assertEqual(result.safety_posture, "validator-first")

    def test_unsupported_safety_posture_errors(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(entries={"safety_posture": StringIR("unsafe")})
        canonical = build_persona_canonical(persona)
        result = validate_persona_governance_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("unsupported safety_posture" in e for e in result.errors))

    def test_safety_posture_deterministic(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        a = build_persona_governance_semantics(canonical)
        b = build_persona_governance_semantics(canonical)
        self.assertEqual(a.enforcement["safety_posture"], b.enforcement["safety_posture"])


class TestX55A5CapabilityRestrictionSemantics(unittest.TestCase):
    def test_tool_allow_deny_overlap_errors(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(
            entries={
                "allow_tools": ListIR(items=[StringIR("search")]),
                "deny_tools": ListIR(items=[StringIR("search")]),
            }
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_governance_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("conflicting tool allow/deny" in e for e in result.errors))

    def test_unknown_tool_restriction_errors(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(entries={"deny_tools": ListIR(items=[StringIR("unknown")])})
        canonical = build_persona_canonical(persona)
        result = validate_persona_governance_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("unknown capability 'unknown'" in e for e in result.errors))

    def test_unknown_memory_restriction_errors(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(entries={"allow_memory": ListIR(items=[StringIR("cache")])})
        canonical = build_persona_canonical(persona)
        result = validate_persona_governance_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("memory restriction references unknown capability" in e for e in result.errors))

    def test_unknown_provider_restriction_errors(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(entries={"allow_providers": ListIR(items=[StringIR("anthropic")])})
        canonical = build_persona_canonical(persona)
        result = validate_persona_governance_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("provider restriction references unknown capability" in e for e in result.errors))


class TestX55A5ErrorHandlingSemantics(unittest.TestCase):
    def test_fail_fast_with_retry_conflict_errors(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(entries={"fail_mode": StringIR("fail-fast"), "retry_count": NumberIR(1)})
        canonical = build_persona_canonical(persona)
        result = validate_persona_governance_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("fail-fast is incompatible" in e for e in result.errors))

    def test_retry_count_must_be_integer(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(entries={"retry_count": StringIR("3")})
        canonical = build_persona_canonical(persona)
        result = validate_persona_governance_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("retry_count must be an integer" in e for e in result.errors))

    def test_error_handling_deterministic(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        a = build_persona_governance_semantics(canonical)
        b = build_persona_governance_semantics(canonical)
        self.assertEqual(a.enforcement["error_handling"], b.enforcement["error_handling"])


class TestX55A5ObservabilitySemantics(unittest.TestCase):
    def test_observability_deterministic(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        a = build_persona_governance_semantics(canonical)
        b = build_persona_governance_semantics(canonical)
        self.assertEqual(a.enforcement["observability"], b.enforcement["observability"])

    def test_unsupported_observability_format_errors(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(entries={"observability": MapIR(entries={"format": StringIR("yaml")})})
        canonical = build_persona_canonical(persona)
        result = validate_persona_governance_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("unsupported observability format" in e for e in result.errors))

    def test_unsupported_observability_destination_errors(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(entries={"observability": MapIR(entries={"destination": StringIR("stdout")})})
        canonical = build_persona_canonical(persona)
        result = validate_persona_governance_semantics(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("unsupported observability destination" in e for e in result.errors))


class TestX55A5RegistryIntegration(unittest.TestCase):
    def test_governance_registry_resolution_deterministic(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        regs = _registries()
        a = validate_persona_governance_semantics(canonical, registries=regs)
        b = validate_persona_governance_semantics(canonical, registries=regs)
        self.assertEqual(a.errors, b.errors)

    def test_missing_governance_profile_in_registry_errors(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        regs = {**_registries(), "governance": {"lenient": {}}}
        result = validate_persona_governance_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("is not declared in governance registry" in e for e in result.errors))


class TestX55A5ScenaLowering(unittest.TestCase):
    def test_scena_governance_deterministic(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        a = build_persona_governance_semantics(canonical)
        b = build_persona_governance_semantics(canonical)
        self.assertEqual(a.scena_governance, b.scena_governance)

    def test_existing_persona_stage_lowering_unchanged(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        _ = build_persona_governance_semantics(canonical)
        stage = lower_persona_to_scena_stage(canonical)
        self.assertEqual(stage["config"]["provider"], "openai")

    def test_scena_governance_contains_required_surfaces(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        result = build_persona_governance_semantics(canonical)
        self.assertIn("profile", result.scena_governance)
        self.assertIn("safety_posture", result.scena_governance)
        self.assertIn("error_handling", result.scena_governance)
        self.assertIn("observability", result.scena_governance)


class TestX55A5ValidationAndSemantics(unittest.TestCase):
    def test_validation_result_type(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        result = validate_persona_governance_semantics(canonical)
        self.assertIsInstance(result, PersonaGovernanceValidationResult)

    def test_semantics_result_type(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        result = build_persona_governance_semantics(canonical)
        self.assertIsInstance(result, PersonaGovernanceSemantics)

    def test_minimal_persona_governance_defaults_valid(self) -> None:
        canonical = build_persona_canonical(_minimal_persona())
        result = validate_persona_governance_semantics(canonical)
        self.assertTrue(result.is_valid, result.errors)

    def test_build_governance_canonical_raises_on_invalid(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(entries={"safety_posture": StringIR("unsafe")})
        canonical = build_persona_canonical(persona)
        with self.assertRaises(ChordIRError):
            build_persona_governance_canonical(canonical)


class TestX55A5MetadataAbuseDetection(unittest.TestCase):
    def test_detect_permissive_governance_concern(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(
            entries={
                "safety_posture": StringIR("permissive"),
                "allow_all_tools": BooleanIR(True),
                "observability": MapIR(entries={"verbosity": StringIR("minimal"), "audit_required": BooleanIR(False)}),
            }
        )
        canonical = build_persona_canonical(persona)
        governance_profile = validate_persona_governance_semantics(canonical).governance
        concerns = detect_persona_governance_metadata_concerns(canonical, governance_profile)
        self.assertGreater(len(concerns), 0)

    def test_dc_draft_generated_when_concerns_exist(self) -> None:
        persona = _governed_persona()
        persona.fields["governance"] = MapIR(
            entries={
                "safety_posture": StringIR("permissive"),
                "allow_all_tools": BooleanIR(True),
            }
        )
        canonical = build_persona_canonical(persona)
        governance_profile = validate_persona_governance_semantics(canonical).governance
        concerns = detect_persona_governance_metadata_concerns(canonical, governance_profile)
        draft = draft_persona_governance_dc_ticket(canonical, concerns)
        self.assertIn("DC-DRAFT Persona Governance Metadata Permissiveness", draft)

    def test_no_dc_draft_when_no_concerns(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        governance_profile = validate_persona_governance_semantics(canonical).governance
        concerns = detect_persona_governance_metadata_concerns(canonical, governance_profile)
        draft = draft_persona_governance_dc_ticket(canonical, concerns)
        self.assertEqual(concerns, ())
        self.assertEqual(draft, "")


class TestX55A5BackwardCompatibility(unittest.TestCase):
    def test_existing_a4_behavioral_semantics_still_work(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        result = build_persona_behavioral_semantics(canonical)
        self.assertEqual(result.runtime_contract.runtime.id, canonical.persona_id)

    def test_existing_a1_interpretation_still_works(self) -> None:
        semantics = interpret_persona_declaration(_governed_persona())
        self.assertEqual(semantics.runtime.id, semantics.canonical_form.canonical.persona_id)

    def test_governance_semantics_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_governed_persona())
        before = canonical.to_dict()
        _ = build_persona_governance_semantics(canonical)
        after = canonical.to_dict()
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
