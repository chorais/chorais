from __future__ import annotations

from pathlib import Path
import unittest

from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ChordFileIR, PersonaIR, ProfileDefinitionIR, StringIR
from chord.stdlib.loader import DefaultProfileResolutionError, StdlibRegistry


class TestStdlibDefaultProfileInjectionX574(unittest.TestCase):
    def _persona(self, profile_refs: list[str] | None = None) -> PersonaIR:
        return PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={},
            profile_refs=list(profile_refs or []),
        )

    def test_registry_bootstraps_canonical_default_profile_and_posture(self) -> None:
        registry = StdlibRegistry()

        self.assertIn("chorais@1.0", registry.profiles)
        self.assertIn("raise-aligned@1.0", registry.postures)
        self.assertEqual(registry.profiles["chorais@1.0"].posture, "raise-aligned@1.0")

    def test_injects_stdlib_default_profile_when_entity_has_none(self) -> None:
        # X.8.8.14: Default profile injection removed; explicit governance required
        registry = StdlibRegistry()
        persona = self._persona()

        with self.assertRaises(DefaultProfileResolutionError):
            registry.register_persona("Analyst@1.0", persona, Path("workspace/persona.chord"))

    def test_explicit_profile_refs_are_not_overridden(self) -> None:
        registry = StdlibRegistry()
        registry.profiles["explicit@1.0"] = ProfileDefinitionIR(name="explicit", version="1.0")
        registry.profiles["workspace@1.0"] = ProfileDefinitionIR(name="workspace", version="1.0")
        registry.profiles["scena@1.0"] = ProfileDefinitionIR(name="scena", version="1.0")
        persona = self._persona(["explicit@1.0"])

        registry.register_persona("Analyst@1.0", persona, Path("workspace/persona.chord"))
        registry.merge_registry_overlay(
            "workspace", {"default_profile": StringIR("workspace@1.0")}, identity_version="1.0.0"
        )
        registry.merge_registry_overlay(
            "scena", {"default_profile": StringIR("scena@1.0")}, identity_version="1.0.0"
        )

        self.assertEqual(registry.personas["Analyst@1.0"].profile_refs, ["explicit@1.0"])

    def test_override_precedence_scena_workspace_stdlib(self) -> None:
        # X.8.8.14: Default profile injection removed; only explicit profiles are registered
        registry = StdlibRegistry()
        registry.profiles["workspace@1.0"] = ProfileDefinitionIR(name="workspace", version="1.0")
        registry.profiles["scena@1.0"] = ProfileDefinitionIR(name="scena", version="1.0")
        
        # Persona without explicit profiles cannot be registered (X.8.8.14)
        persona_without_profiles = self._persona()
        with self.assertRaises(DefaultProfileResolutionError):
            registry.register_persona("Analyst@1.0", persona_without_profiles, Path("workspace/persona.chord"))
        
        # Persona with explicit profiles succeeds
        persona_with_explicit = self._persona(["workspace@1.0"])
        registry.register_persona("Analyst@1.0", persona_with_explicit, Path("workspace/persona.chord"))
        self.assertEqual(registry.personas["Analyst@1.0"].profile_refs, ["workspace@1.0"])

    def test_effective_ir_surfaces_injected_profile_and_resolved_posture(self) -> None:
        # X.8.8.14: Explicit profile required; effective IR reflects explicit profiles only
        registry = StdlibRegistry()
        persona = self._persona(["chorais@1.0"])  # Now must provide explicit profile
        registry.register_persona("Analyst@1.0", persona, Path("workspace/persona.chord"))

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": registry.personas["Analyst@1.0"]},
            clusters={},
            assemblies={},
            profiles=dict(registry.profiles),
            postures=dict(registry.postures),
            expansions={},
            choruses={},
            scenas={},
        )

        effective = EffectiveIRBuilder(file_ir).build_effective_persona(file_ir.personas["Analyst@1.0"])

        self.assertEqual(effective.governance_envelope.profiles, ["chorais@1.0"])
        self.assertEqual(effective.governance_envelope.posture_ref, "raise-aligned@1.0")

    def test_overlay_with_missing_default_profile_is_rejected_without_mutation(self) -> None:
           # X.8.8.14: Default profile overlays are no longer supported; explicit governance required
           # This test now verifies that personas without explicit profiles cannot be registered
           registry = StdlibRegistry()
           persona_without_profile = self._persona()  # Empty profile_refs
       
           with self.assertRaises(DefaultProfileResolutionError):
               registry.register_persona("NoProfile@1.0", persona_without_profile, Path("workspace/test.chord"))

    def test_persona_registration_rolls_back_when_default_profile_invalid(self) -> None:
        registry = StdlibRegistry()
        registry.profiles.pop("chorais@1.0")

        with self.assertRaises(DefaultProfileResolutionError):
            registry.register_persona("Analyst@1.0", self._persona(), Path("workspace/persona.chord"))

        self.assertNotIn("Analyst@1.0", registry.personas)


if __name__ == "__main__":
    unittest.main()
