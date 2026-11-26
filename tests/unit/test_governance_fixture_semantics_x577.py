from __future__ import annotations

import unittest

from chord.ir.effective_builder import EffectiveIRBuilder, GovernanceValidationError
from chord.ir.types import MapIR, ProfileDefinitionIR, StringIR
from chord.stdlib.loader import DefaultProfileResolutionError, StdlibRegistry
from tests.fixtures.governance import (
    build_failure_file_ir,
    build_success_file_ir,
    canonical_postures,
    canonical_profiles,
)


class _RegistryStub:
    def __init__(self, choruses: dict[str, object]) -> None:
        self.choruses = choruses

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, object]:
        return {}


class TestGovernanceFixtureSemanticsX577(unittest.TestCase):
    def test_canonical_profiles_and_postures_exist(self) -> None:
        profiles = canonical_profiles()
        postures = canonical_postures()

        self.assertTrue({"base@1.0", "regulated@1.0", "org-overrides@1.0", "chorais@1.0"}.issubset(profiles))
        self.assertTrue({"raise-aligned@1.0", "standard@1.0", "strict@1.0"}.issubset(postures))

    def test_profiles_cover_all_governance_blocks(self) -> None:
        required_meta_blocks = {"behavioral", "lifecycle", "forensics", "ethics", "metadata"}
        for key, profile in canonical_profiles().items():
            with self.subTest(profile=key):
                self.assertTrue(required_meta_blocks.issubset(set(profile.metadata.keys())))
                self.assertIsInstance(profile.identity, dict)
                self.assertIsInstance(profile.governance, dict)
                self.assertIsInstance(profile.compatibility, dict)

    def test_profile_resolution_unknown_and_valid(self) -> None:
        failure_ir = build_failure_file_ir("unknown_profile")
        success_ir = build_success_file_ir()

        with self.assertRaises(GovernanceValidationError):
            EffectiveIRBuilder(failure_ir).build_effective_persona(failure_ir.personas["PersonaFail@1.0"])

        effective = EffectiveIRBuilder(success_ir).build_effective_persona(success_ir.personas["PersonaSingle@1.0"])
        self.assertEqual(effective.governance_envelope.profiles, ["base@1.0"])

    def test_multiple_profiles_precedence_and_inline_override(self) -> None:
        file_ir = build_success_file_ir()
        effective = EffectiveIRBuilder(file_ir).build_effective_persona(file_ir.personas["PersonaMulti@1.0"])

        self.assertEqual(effective.governance_envelope.profiles, ["base@1.0", "org-overrides@1.0"])
        self.assertEqual(effective.governance_envelope.identity["owner"], StringIR("org"))
        self.assertEqual(effective.governance_envelope.governance["auditability"], StringIR("entity-override"))

    def test_posture_resolution_unknown_single_identical_conflicting(self) -> None:
        unknown_posture_ir = build_failure_file_ir("unknown_posture")
        conflicting_ir = build_failure_file_ir("conflicting_posture")

        with self.assertRaises(GovernanceValidationError):
            EffectiveIRBuilder(unknown_posture_ir).build_effective_persona(
                unknown_posture_ir.personas["PersonaFail@1.0"]
            )

        with self.assertRaises(GovernanceValidationError):
            EffectiveIRBuilder(conflicting_ir).build_effective_persona(
                conflicting_ir.personas["PersonaFail@1.0"]
            )

        success_ir = build_success_file_ir()
        builder = EffectiveIRBuilder(success_ir)
        persona = success_ir.personas["PersonaSingle@1.0"]
        duplicate_refs = ["base@1.0", "base@1.0"]
        envelope = builder._resolve_governance_envelope(
            entity_kind="persona",
            entity_ref=f"{persona.name}@{persona.version}",
            profile_refs=duplicate_refs,
            inline_blocks={
                "identity": dict(persona.identity),
                "governance": dict(persona.governance),
                "behavioral": {},
                "lifecycle": {},
                "forensics": {},
                "ethics": {},
                "compatibility": dict(persona.compatibility),
                "metadata": {},
            },
        )
        self.assertEqual(envelope.posture_ref, "standard@1.0")

    def test_invalid_governance_block_name_and_shape_errors(self) -> None:
        file_ir = build_success_file_ir()
        builder = EffectiveIRBuilder(file_ir)

        with self.assertRaises(GovernanceValidationError):
            builder._resolve_governance_envelope(
                entity_kind="persona",
                entity_ref="PersonaSingle@1.0",
                profile_refs=["base@1.0"],
                inline_blocks={
                    "identity": StringIR("bad-shape"),
                    "governance": {},
                    "behavioral": {},
                    "lifecycle": {},
                    "forensics": {},
                    "ethics": {},
                    "compatibility": {},
                    "metadata": {},
                    "unsupported": {},
                },
            )

    def test_posture_defaults_requires_forbids_and_violations(self) -> None:
        success_ir = build_success_file_ir()
        builder = EffectiveIRBuilder(success_ir)
        effective = builder.build_effective_persona(success_ir.personas["PersonaSingle@1.0"])
        self.assertEqual(effective.governance_envelope.governance["retention"], StringIR("90d"))

        with self.assertRaises(GovernanceValidationError):
            fail_requires_ir = build_failure_file_ir("requires_violation")
            EffectiveIRBuilder(fail_requires_ir).build_effective_persona(
                fail_requires_ir.personas["PersonaFail@1.0"]
            )

        with self.assertRaises(GovernanceValidationError):
            fail_forbids_ir = build_failure_file_ir("forbids_violation")
            EffectiveIRBuilder(fail_forbids_ir).build_effective_persona(
                fail_forbids_ir.personas["PersonaFail@1.0"]
            )

    def test_invalid_posture_key_and_value_type_error(self) -> None:
        file_ir = build_success_file_ir()
        bad_posture = canonical_postures()["standard@1.0"]
        bad_posture.requires = {
            "governance": MapIR(entries={"risk_class": StringIR("medium")}),
        }
        # type: ignore[arg-type]
        bad_posture.forbids = {
            "governance": MapIR(entries={"bad": "not-value-ir"}),
        }
        # type: ignore[arg-type]
        bad_posture.defaults = {
            "governance": MapIR(entries={1: StringIR("bad-key")}),
        }
        file_ir.postures["standard@1.0"] = bad_posture

        with self.assertRaises(GovernanceValidationError):
            EffectiveIRBuilder(file_ir).build_effective_persona(file_ir.personas["PersonaSingle@1.0"])

    def test_default_profile_injection_and_precedence(self) -> None:
        file_ir = build_success_file_ir()
        effective_default = EffectiveIRBuilder(file_ir).build_effective_persona(
            file_ir.personas["PersonaDefault@1.0"]
        )
        self.assertEqual(effective_default.governance_envelope.profiles, ["chorais@1.0"])

        registry = StdlibRegistry()
        registry.profiles["workspace@1.0"] = ProfileDefinitionIR(name="workspace", version="1.0")
        registry.profiles["scena@1.0"] = ProfileDefinitionIR(name="scena", version="1.0")
        persona = file_ir.personas["PersonaDefault@1.0"]
        registry.register_persona("PersonaDefault@1.0", persona, __import__("pathlib").Path("workspace/fixture.chord"))

        registry.merge_registry_overlay(
            "workspace", {"default_profile": StringIR("workspace@1.0")}, identity_version="1.0.0"
        )
        self.assertEqual(registry.personas["PersonaDefault@1.0"].profile_refs, ["workspace@1.0"])

        registry.merge_registry_overlay(
            "scena", {"default_profile": StringIR("scena@1.0")}, identity_version="1.0.0"
        )
        self.assertEqual(registry.personas["PersonaDefault@1.0"].profile_refs, ["scena@1.0"])

    def test_hard_stop_no_partial_ir_and_no_partial_registry_entry(self) -> None:
        fail_ir = build_failure_file_ir("unknown_profile")
        builder = EffectiveIRBuilder(fail_ir)
        effective = None

        with self.assertRaises(GovernanceValidationError):
            effective = builder.build_effective_persona(fail_ir.personas["PersonaFail@1.0"])

        self.assertIsNone(effective)

        registry = StdlibRegistry()
        registry.profiles.pop("chorais@1.0")
        with self.assertRaises(DefaultProfileResolutionError):
            registry.register_persona(
                "PersonaDefault@1.0",
                build_success_file_ir().personas["PersonaDefault@1.0"],
                __import__("pathlib").Path("workspace/fixture.chord"),
            )
        self.assertNotIn("PersonaDefault@1.0", registry.personas)

    def test_guarded_propagation_persona_cluster_and_assembly_chains(self) -> None:
        persona_chain_ir = build_failure_file_ir("persona_chain_failure")
        persona_builder = EffectiveIRBuilder(persona_chain_ir)
        persona_assembly = persona_chain_ir.assemblies["AssemblyMain@1.0"]
        persona_chorus = persona_chain_ir.choruses["ChorusMain@1.0"]
        persona_scena = persona_chain_ir.scenas["ScenaMain@1.0"]

        with self.assertRaises(GovernanceValidationError):
            persona_builder.build_effective_assembly(persona_assembly)
        with self.assertRaises(GovernanceValidationError):
            persona_builder.build_chorus_effective_ir(persona_chorus)
        with self.assertRaises(GovernanceValidationError):
            persona_builder.build_scena_effective_ir(persona_scena, _RegistryStub({"ChorusMain@1.0": object()}))

        cluster_chain_ir = build_failure_file_ir("cluster_chain_failure")
        cluster_builder = EffectiveIRBuilder(cluster_chain_ir)
        cluster_assembly = cluster_chain_ir.assemblies["AssemblyMain@1.0"]
        cluster_chorus = cluster_chain_ir.choruses["ChorusMain@1.0"]
        cluster_scena = cluster_chain_ir.scenas["ScenaMain@1.0"]

        with self.assertRaises(GovernanceValidationError):
            cluster_builder.build_effective_assembly(cluster_assembly)
        with self.assertRaises(GovernanceValidationError):
            cluster_builder.build_chorus_effective_ir(cluster_chorus)
        with self.assertRaises(GovernanceValidationError):
            cluster_builder.build_scena_effective_ir(cluster_scena, _RegistryStub({"ChorusMain@1.0": object()}))

        assembly_chain_ir = build_failure_file_ir("assembly_chain_failure")
        assembly_builder = EffectiveIRBuilder(assembly_chain_ir)
        assembly = assembly_chain_ir.assemblies["AssemblyMain@1.0"]
        chorus = assembly_chain_ir.choruses["ChorusMain@1.0"]
        scena = assembly_chain_ir.scenas["ScenaMain@1.0"]

        with self.assertRaises(GovernanceValidationError):
            assembly_builder.build_effective_assembly(assembly)
        with self.assertRaises(GovernanceValidationError):
            assembly_builder.build_chorus_effective_ir(chorus)
        with self.assertRaises(GovernanceValidationError):
            assembly_builder.build_scena_effective_ir(scena, _RegistryStub({"ChorusMain@1.0": object()}))


if __name__ == "__main__":
    unittest.main()
