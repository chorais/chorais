from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from chorais.runtime.orchestration import (
    PersonaRegistryIntegrationCanonical,
    PersonaRegistryIntegrationSemantics,
    PersonaRegistryIntegrationValidationResult,
    build_persona_annotation_semantics,
    build_persona_canonical,
    build_persona_registry_integration_canonical,
    build_persona_registry_integration_semantics,
    detect_persona_registry_metadata_concerns,
    draft_persona_registry_dc_ticket,
    interpret_persona_declaration,
    lower_persona_to_scena_stage,
    validate_persona_registry_integration_semantics,
)


def _registry_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="RegistryBound",
        version="1.0",
        fields={
            "provider": StringIR("openai:gpt-4.1"),
            "tools": ListIR(items=[StringIR("search@1.0"), StringIR("plan@1.0")]),
            "memory": ListIR(items=[StringIR("short_term@1.0")]),
            "governance": MapIR(entries={"profile": StringIR("strict@1.0"), "safety_posture": StringIR("strict")}),
            "schedule": MapIR(entries={"profile": StringIR("deterministic@1.0")}),
            "context": MapIR(entries={"topic": StringIR("risk"), "uses": ListIR(items=[StringIR("persona.defaults@1.0")])}),
            "meta": MapIR(
                entries={
                    "context_profile": StringIR("analyst@1.0"),
                    "behavior_profile": StringIR("analyst@1.0"),
                    "context": MapIR(entries={"execution": MapIR(entries={"timeout_hint": NumberIR(30)})}),
                }
            ),
            "expand": MapIR(entries={"uses": ListIR(items=[StringIR("normalize@1.0")])}),
            "@audit": StringIR("true"),
        },
    )


def _minimal_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(name="Simple", version="1.0", fields={"provider": StringIR("openai")})


def _registries() -> dict:
    return {
        "provider": {
            "openai:gpt-4.1": {"kind": "provider", "capabilities": ["chat"]},
        },
        "tool": {
            "search@1.0": {"kind": "tool", "providers": ["openai:gpt-4.1"]},
            "plan@1.0": {"kind": "tool", "providers": ["openai:gpt-4.1"]},
        },
        "memory": {
            "short_term@1.0": {"kind": "memory", "providers": ["openai:gpt-4.1"]},
        },
        "behavioral_profile": {
            "analyst@1.0": {"kind": "behavior", "profile": "analyst"},
        },
        "governance": {
            "strict@1.0": {"kind": "governance", "safety_posture": "strict"},
        },
        "scheduling": {
            "deterministic@1.0": {"kind": "scheduling", "mode": "deterministic"},
        },
        "context": {
            "analyst@1.0": {"kind": "context"},
            "persona.defaults@1.0": {"kind": "context"},
        },
        "expansion": {
            "normalize@1.0": {"kind": "expansion"},
        },
        "annotation": {
            "audit": {"kind": "annotation", "effects": {"governance": {"observability": "audit"}}},
        },
        "metadata": {
            "annotation_allowed_targets": ["behavioral", "governance", "scheduling", "context", "expansions"],
            "expansion_allowed_targets": ["metadata", "context", "behavioral", "scheduling", "governance", "capability"],
        },
    }


class TestX55A10RegistryResolution(unittest.TestCase):
    def test_registry_resolution_stable_across_runs(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        regs = _registries()
        a = validate_persona_registry_integration_semantics(canonical, registries=regs)
        b = validate_persona_registry_integration_semantics(canonical, registries=regs)
        self.assertEqual(a.errors, b.errors)
        self.assertTrue(a.is_valid)

    def test_ambiguous_registry_entry_errors(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        regs = _registries()
        regs["tool"]["search@1.0"] = {"ambiguous": True}
        result = validate_persona_registry_integration_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("ambiguous" in e for e in result.errors))


class TestX55A10VersionResolution(unittest.TestCase):
    def test_version_exact_resolution_enforced(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        regs = _registries()
        result = validate_persona_registry_integration_semantics(canonical, registries=regs)
        self.assertTrue(result.is_valid, result.errors)

    def test_wildcard_or_implicit_versions_rejected(self) -> None:
        persona = _registry_persona()
        persona.fields["provider"] = StringIR("openai:*")
        persona.fields["tools"] = ListIR(items=[StringIR("search")])
        canonical = build_persona_canonical(persona)
        result = validate_persona_registry_integration_semantics(canonical, registries=_registries())
        self.assertFalse(result.is_valid)
        self.assertTrue(any("version-exact" in e for e in result.errors))

    def test_latest_versions_rejected(self) -> None:
        persona = _registry_persona()
        persona.fields["provider"] = StringIR("openai:gpt-latest")
        canonical = build_persona_canonical(persona)
        result = validate_persona_registry_integration_semantics(canonical, registries=_registries())
        self.assertFalse(result.is_valid)
        self.assertTrue(any("version-exact" in e for e in result.errors))


class TestX55A10AdapterSemantics(unittest.TestCase):
    def test_runtime_adapters_are_deterministic(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        regs = _registries()
        a = build_persona_registry_integration_semantics(canonical, registries=regs)
        b = build_persona_registry_integration_semantics(canonical, registries=regs)
        self.assertEqual(a.runtime_adapters, b.runtime_adapters)

    def test_runtime_adapters_are_scena_lowerable(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        result = build_persona_registry_integration_semantics(canonical, registries=_registries())
        self.assertIn("ProviderRuntimeAdapter", result.runtime_adapters)
        self.assertIn("ToolRuntimeAdapter", result.runtime_adapters)


class TestX55A10MetadataIntegration(unittest.TestCase):
    def test_registry_derived_metadata_integrates_deterministically(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        regs = _registries()
        a = build_persona_registry_integration_canonical(canonical, registries=regs)
        b = build_persona_registry_integration_canonical(canonical, registries=regs)
        self.assertEqual(a.to_dict(), b.to_dict())

    def test_registry_hash_changes_when_registry_ref_changes(self) -> None:
        a = build_persona_registry_integration_canonical(build_persona_canonical(_registry_persona()), registries=_registries())
        persona = _registry_persona()
        persona.fields["memory"] = ListIR(items=[StringIR("short_term@2.0")])
        regs = _registries()
        regs["memory"]["short_term@2.0"] = {"kind": "memory"}
        b = build_persona_registry_integration_canonical(build_persona_canonical(persona), registries=regs)
        self.assertNotEqual(a.registry_hash, b.registry_hash)


class TestX55A10ErrorModel(unittest.TestCase):
    def test_missing_registry_entries_error(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        regs = _registries()
        del regs["tool"]["search@1.0"]
        result = validate_persona_registry_integration_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("registry entry missing" in e for e in result.errors))

    def test_conflicting_registry_entries_error(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        regs = _registries()
        regs["tool"]["plan@1.0"]["providers"] = ["anthropic:claude-3.7"]
        result = validate_persona_registry_integration_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("incompatible with provider" in e for e in result.errors))

    def test_non_deterministic_registry_entry_error(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        regs = _registries()
        regs["expansion"]["normalize@1.0"] = {"dynamic": True}
        result = validate_persona_registry_integration_semantics(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("non-deterministic" in e for e in result.errors))


class TestX55A10ValidationAndTypes(unittest.TestCase):
    def test_validation_result_type(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        result = validate_persona_registry_integration_semantics(canonical, registries=_registries())
        self.assertIsInstance(result, PersonaRegistryIntegrationValidationResult)

    def test_canonical_result_type(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        result = build_persona_registry_integration_canonical(canonical, registries=_registries())
        self.assertIsInstance(result, PersonaRegistryIntegrationCanonical)

    def test_semantics_result_type(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        result = build_persona_registry_integration_semantics(canonical, registries=_registries())
        self.assertIsInstance(result, PersonaRegistryIntegrationSemantics)

    def test_build_registry_canonical_raises_on_invalid(self) -> None:
        persona = _registry_persona()
        persona.fields["provider"] = StringIR("openai:*")
        canonical = build_persona_canonical(persona)
        with self.assertRaises(ChordIRError):
            build_persona_registry_integration_canonical(canonical, registries=_registries())


class TestX55A10RuntimeEnforcementAndScena(unittest.TestCase):
    def test_runtime_enforcement_deterministic(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        regs = _registries()
        a = build_persona_registry_integration_semantics(canonical, registries=regs)
        b = build_persona_registry_integration_semantics(canonical, registries=regs)
        self.assertEqual(a.enforcement, b.enforcement)

    def test_scena_lowering_unchanged(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        _ = build_persona_registry_integration_semantics(canonical, registries=_registries())
        stage = lower_persona_to_scena_stage(canonical)
        self.assertEqual(stage["config"]["provider"], "openai:gpt-4.1")

    def test_registry_semantics_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        before = canonical.to_dict()
        _ = build_persona_registry_integration_semantics(canonical, registries=_registries())
        self.assertEqual(before, canonical.to_dict())


class TestX55A10MetadataAbuseDetection(unittest.TestCase):
    def test_detect_permissive_registry_concerns(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        profile = validate_persona_registry_integration_semantics(canonical, registries=_registries()).registry_profile
        concerns = detect_persona_registry_metadata_concerns(canonical, profile)
        self.assertEqual(concerns, ())

    def test_dc_draft_generated_when_concerns_exist(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        profile = validate_persona_registry_integration_semantics(canonical, registries=_registries()).registry_profile
        mutated = {
            **profile,
            "registry_refs": {
                **profile["registry_refs"],
                "expansion": tuple(f"x{i}@1.0" for i in range(12)),
            },
        }
        concerns = detect_persona_registry_metadata_concerns(canonical, mutated)
        draft = draft_persona_registry_dc_ticket(canonical, concerns)
        self.assertIn("DC-DRAFT Persona Registry Integration Permissiveness", draft)


class TestX55A10BackwardCompatibility(unittest.TestCase):
    def test_existing_a9_annotation_semantics_still_work(self) -> None:
        canonical = build_persona_canonical(_registry_persona())
        semantics = build_persona_annotation_semantics(canonical, registries=_registries())
        self.assertEqual(semantics.annotation_canonical.persona_id, canonical.persona_id)

    def test_existing_a1_interpretation_still_works(self) -> None:
        semantics = interpret_persona_declaration(_registry_persona(), registries=_registries())
        self.assertEqual(semantics.runtime.id, semantics.canonical_form.canonical.persona_id)

    def test_minimal_persona_defaults_valid(self) -> None:
        canonical = build_persona_canonical(_minimal_persona())
        result = validate_persona_registry_integration_semantics(canonical)
        self.assertTrue(result.is_valid, result.errors)


if __name__ == "__main__":
    unittest.main()
