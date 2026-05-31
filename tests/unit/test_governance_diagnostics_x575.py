import unittest

from chord.ir.effective_builder import EffectiveIRBuilder, GovernanceValidationError
from chord.ir.types import (
    ChordFileIR,
    MapIR,
    PersonaIR,
    PostureDefinitionIR,
    ProfileDefinitionIR,
    StringIR,
)


class TestGovernanceDiagnosticsX575(unittest.TestCase):
    def _persona(self, *, profile_refs=None, identity=None, governance=None, compatibility=None) -> PersonaIR:
        return PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={},
            profile_refs=list(profile_refs or []),
            identity={} if identity is None else identity,
            governance={} if governance is None else governance,
            compatibility={} if compatibility is None else compatibility,
        )

    def _build_file_ir(self, persona: PersonaIR, *, profiles=None, postures=None) -> ChordFileIR:
        return ChordFileIR(
            personas={"Analyst@1.0": persona},
            clusters={},
            assemblies={},
            profiles=dict(profiles or {}),
            postures=dict(postures or {}),
            choruses={},
            scenas={},
            expansions={},
        )

    def test_unknown_profile_reference_emits_structured_diagnostic(self) -> None:
        persona = self._persona(profile_refs=["missing@1.0"])
        file_ir = self._build_file_ir(persona)

        with self.assertRaises(GovernanceValidationError) as ctx:
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

        diagnostics = ctx.exception.diagnostics_as_dicts()
        self.assertEqual(diagnostics[0]["code"], "governance.profile.unknown_reference")
        self.assertEqual(diagnostics[0]["entity"]["kind"], "persona")
        self.assertEqual(diagnostics[0]["entity"]["name_version"], "Analyst@1.0")
        self.assertEqual(diagnostics[0]["governance"]["profiles"], ["missing@1.0"])

    def test_unknown_posture_reference_emits_structured_diagnostic(self) -> None:
        persona = self._persona(profile_refs=["base@1.0"])
        profiles = {
            "base@1.0": ProfileDefinitionIR(name="base", version="1.0", posture="missing-posture@1.0"),
        }
        file_ir = self._build_file_ir(persona, profiles=profiles)

        with self.assertRaises(GovernanceValidationError) as ctx:
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

        diagnostics = ctx.exception.diagnostics_as_dicts()
        self.assertEqual(diagnostics[0]["code"], "governance.posture.unknown_reference")
        self.assertEqual(diagnostics[0]["governance"]["posture_ref"], "missing-posture@1.0")

    def test_conflicting_posture_declarations_emit_diagnostic(self) -> None:
        persona = self._persona(profile_refs=["base@1.0", "regulated@1.0"])
        profiles = {
            "base@1.0": ProfileDefinitionIR(name="base", version="1.0", posture="raise@1.0"),
            "regulated@1.0": ProfileDefinitionIR(name="regulated", version="1.0", posture="strict@1.0"),
        }
        postures = {
            "raise@1.0": PostureDefinitionIR(name="raise", version="1.0"),
            "strict@1.0": PostureDefinitionIR(name="strict", version="1.0"),
        }
        file_ir = self._build_file_ir(persona, profiles=profiles, postures=postures)

        with self.assertRaises(GovernanceValidationError) as ctx:
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

        diagnostics = ctx.exception.diagnostics_as_dicts()
        self.assertEqual(diagnostics[0]["code"], "governance.posture.conflicting_declaration")

    def test_requires_violation_emits_diagnostic(self) -> None:
        persona = self._persona(profile_refs=["base@1.0"], governance={"risk_class": StringIR("medium")})
        profiles = {
            "base@1.0": ProfileDefinitionIR(name="base", version="1.0", posture="raise@1.0"),
        }
        postures = {
            "raise@1.0": PostureDefinitionIR(
                name="raise",
                version="1.0",
                requires={"governance": MapIR(entries={"risk_class": StringIR("high")})},
            )
        }
        file_ir = self._build_file_ir(persona, profiles=profiles, postures=postures)

        with self.assertRaises(GovernanceValidationError) as ctx:
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

        codes = {d["code"] for d in ctx.exception.diagnostics_as_dicts()}
        self.assertIn("governance.posture.requires_violation", codes)

    def test_forbids_violation_emits_diagnostic(self) -> None:
        persona = self._persona(profile_refs=["base@1.0"], governance={"allow_unsafe": StringIR("true")})
        profiles = {
            "base@1.0": ProfileDefinitionIR(name="base", version="1.0", posture="raise@1.0"),
        }
        postures = {
            "raise@1.0": PostureDefinitionIR(
                name="raise",
                version="1.0",
                forbids={"governance": MapIR(entries={"allow_unsafe": StringIR("true")})},
            )
        }
        file_ir = self._build_file_ir(persona, profiles=profiles, postures=postures)

        with self.assertRaises(GovernanceValidationError) as ctx:
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

        codes = {d["code"] for d in ctx.exception.diagnostics_as_dicts()}
        self.assertIn("governance.posture.forbids_violation", codes)

    def test_invalid_posture_block_name_emits_diagnostic(self) -> None:
        persona = self._persona(profile_refs=["base@1.0"])
        profiles = {
            "base@1.0": ProfileDefinitionIR(name="base", version="1.0", posture="raise@1.0"),
        }
        postures = {
            "raise@1.0": PostureDefinitionIR(
                name="raise",
                version="1.0",
                requires={"unsupported": MapIR(entries={"flag": StringIR("x")})},
            )
        }
        file_ir = self._build_file_ir(persona, profiles=profiles, postures=postures)

        with self.assertRaises(GovernanceValidationError) as ctx:
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

        codes = {d["code"] for d in ctx.exception.diagnostics_as_dicts()}
        self.assertIn("governance.posture.invalid_block_name", codes)

    def test_invalid_posture_block_shape_emits_diagnostic(self) -> None:
        persona = self._persona(profile_refs=["base@1.0"])
        profiles = {
            "base@1.0": ProfileDefinitionIR(name="base", version="1.0", posture="raise@1.0"),
        }
        postures = {
            "raise@1.0": PostureDefinitionIR(
                name="raise",
                version="1.0",
                requires={"governance": StringIR("not-a-map")},
            )
        }
        file_ir = self._build_file_ir(persona, profiles=profiles, postures=postures)

        with self.assertRaises(GovernanceValidationError) as ctx:
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

        codes = {d["code"] for d in ctx.exception.diagnostics_as_dicts()}
        self.assertIn("governance.posture.invalid_block_shape", codes)

    def test_invalid_governance_merge_shape_and_unsupported_block_emit_diagnostics(self) -> None:
        persona = self._persona(profile_refs=["base@1.0"], identity=StringIR("bad-shape"))
        profiles = {"base@1.0": ProfileDefinitionIR(name="base", version="1.0")}
        file_ir = self._build_file_ir(persona, profiles=profiles)
        builder = EffectiveIRBuilder(file_ir)

        with self.assertRaises(GovernanceValidationError) as ctx:
            builder._resolve_governance_envelope(
                entity_kind="persona",
                entity_ref="Analyst@1.0",
                profile_refs=["base@1.0"],
                inline_blocks={
                    "identity": StringIR("bad-shape"),
                    "unsupported": {},
                },
            )

        codes = {d["code"] for d in ctx.exception.diagnostics_as_dicts()}
        self.assertIn("governance.merge.invalid_block_shape", codes)
        self.assertIn("governance.merge.unsupported_block_name", codes)


if __name__ == "__main__":
    unittest.main()
