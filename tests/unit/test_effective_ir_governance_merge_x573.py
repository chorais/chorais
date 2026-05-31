import unittest

from chord.ir.effective_builder import EffectiveIRBuilder, GovernanceValidationError
from chord.ir.types import (
    AssemblyIR,
    AssemblyRefIR,
    ChordFileIR,
    ChorusIR,
    ClusterIR,
    GraphIR,
    MapIR,
    PostureDefinitionIR,
    ProfileDefinitionIR,
    PersonaIR,
    RunChorusIR,
    ScenaIR,
    StringIR,
)


class _RegistryStub:
    def __init__(self, choruses: dict[str, object]) -> None:
        self.choruses = choruses

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, StringIR]:
        return {}


class TestEffectiveIRGovernanceMergeX573(unittest.TestCase):
    def _base_graph(self) -> GraphIR:
        return GraphIR(nodes={}, edges=[], directives=[], event_routes=[], error_routes=[])

    def _base_assembly(self) -> AssemblyIR:
        return AssemblyIR(
            name="Main",
            version="1.0",
            description=None,
            inputs={},
            outputs={},
            uses=[],
            graph=self._base_graph(),
            nodes={},
            overrides=[],
            hooks={},
            signals={},
            memory={},
            metadata={},
            profile_refs=["base@1.0"],
        )

    def _base_chorus(self) -> ChorusIR:
        return ChorusIR(
            name="Host",
            version="1.0",
            assemblies={
                "main": AssemblyRefIR(alias="main", name="Main", version="1.0"),
            },
            profile_refs=["base@1.0"],
        )

    def _base_scena(self) -> ScenaIR:
        return ScenaIR(
            name="Scene",
            version="1.0",
            run=RunChorusIR(name="Host", version="1.0"),
            profile_refs=["base@1.0"],
        )

    def test_profile_merge_order_and_inline_override_persona(self) -> None:
        persona = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["base@1.0", "regulated@1.0"],
            governance={"risk_class": StringIR("override")},
        )

        profiles = {
            "base@1.0": ProfileDefinitionIR(
                name="base",
                version="1.0",
                governance={"risk_class": StringIR("low"), "mode": StringIR("open")},
            ),
            "regulated@1.0": ProfileDefinitionIR(
                name="regulated",
                version="1.0",
                governance={"risk_class": StringIR("medium")},
            ),
        }

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona},
            clusters={},
            assemblies={},
            profiles=profiles,
            postures={},
            choruses={},
            scenas={},
            expansions={},
        )

        effective = EffectiveIRBuilder(file_ir).build_effective_persona(persona)
        self.assertEqual(effective.governance_envelope.governance["risk_class"], StringIR("override"))
        self.assertEqual(effective.governance_envelope.governance["mode"], StringIR("open"))

    def test_posture_defaults_apply_before_requires(self) -> None:
        persona = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["base@1.0"],
        )

        profile = ProfileDefinitionIR(
            name="base",
            version="1.0",
            posture="raise@1.0",
        )
        posture = PostureDefinitionIR(
            name="raise",
            version="1.0",
            defaults={
                "governance": MapIR(entries={"risk_class": StringIR("high")}),
            },
            requires={
                "governance": MapIR(entries={"risk_class": StringIR("high")}),
            },
        )

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona},
            clusters={},
            assemblies={},
            profiles={"base@1.0": profile},
            postures={"raise@1.0": posture},
            choruses={},
            scenas={},
            expansions={},
        )

        effective = EffectiveIRBuilder(file_ir).build_effective_persona(persona)
        self.assertEqual(effective.governance_envelope.governance["risk_class"], StringIR("high"))

    def test_posture_forbids_violation_raises_structured_error(self) -> None:
        persona = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["base@1.0"],
            governance={"risk_class": StringIR("forbidden")},
        )

        profile = ProfileDefinitionIR(name="base", version="1.0", posture="raise@1.0")
        posture = PostureDefinitionIR(
            name="raise",
            version="1.0",
            forbids={
                "governance": MapIR(entries={"risk_class": StringIR("forbidden")}),
            },
        )

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona},
            clusters={},
            assemblies={},
            profiles={"base@1.0": profile},
            postures={"raise@1.0": posture},
            choruses={},
            scenas={},
            expansions={},
        )

        with self.assertRaises(GovernanceValidationError) as ctx:
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

        diagnostic_codes = {
            d["code"]
            for d in ctx.exception.diagnostics_as_dicts()
        }
        self.assertIn("governance.posture.forbids_violation", diagnostic_codes)

    def test_posture_resolution_conflict_raises(self) -> None:
        persona = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["base@1.0", "regulated@1.0"],
        )

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona},
            clusters={},
            assemblies={},
            profiles={
                "base@1.0": ProfileDefinitionIR(name="base", version="1.0", posture="raise@1.0"),
                "regulated@1.0": ProfileDefinitionIR(name="regulated", version="1.0", posture="strict@1.0"),
            },
            postures={
                "raise@1.0": PostureDefinitionIR(name="raise", version="1.0"),
                "strict@1.0": PostureDefinitionIR(name="strict", version="1.0"),
            },
            choruses={},
            scenas={},
            expansions={},
        )

        with self.assertRaises(GovernanceValidationError) as ctx:
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

        diagnostic_codes = {
            d["code"]
            for d in ctx.exception.diagnostics_as_dicts()
        }
        self.assertIn("governance.posture.conflicting_declaration", diagnostic_codes)

    def test_governance_envelope_present_on_all_effective_entities(self) -> None:
        persona = PersonaIR(name="Analyst", version="1.0", cognition={}, config={}, profile_refs=["base@1.0"])
        cluster = ClusterIR(name="Team", version="1.0", cognition={}, config={}, profile_refs=["base@1.0"])
        assembly = self._base_assembly()
        chorus = self._base_chorus()
        scena = ScenaIR(name="Scene", version="1.0", profile_refs=["base@1.0"])
        scena.run.name = "Host"
        scena.run.version = "1.0"

        profile = ProfileDefinitionIR(name="base", version="1.0")

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona},
            clusters={"Team@1.0": cluster},
            assemblies={"Main@1.0": assembly},
            profiles={"base@1.0": profile},
            postures={},
            choruses={"Host@1.0": chorus},
            scenas={"Scene@1.0": scena},
            expansions={},
        )

        builder = EffectiveIRBuilder(file_ir)
        persona_eff = builder.build_effective_persona(persona)
        cluster_eff = builder.build_effective_cluster(cluster)
        assembly_eff = builder.build_effective_assembly(assembly)
        chorus_eff = builder.build_chorus_effective_ir(chorus)
        scena_eff = builder.build_scena_effective_ir(scena, _RegistryStub({"Host@1.0": object()}))

        self.assertEqual(persona_eff.governance_envelope.profiles, ["base@1.0"])
        self.assertEqual(cluster_eff.governance_envelope.profiles, ["base@1.0"])
        self.assertEqual(assembly_eff.governance_envelope.profiles, ["base@1.0"])
        self.assertEqual(chorus_eff.governance_envelope.profiles, ["base@1.0"])
        self.assertEqual(scena_eff.governance_envelope.profiles, ["base@1.0"])


if __name__ == "__main__":
    unittest.main()
