import unittest

from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import (
    AssemblyIR,
    ChordFileIR,
    GraphIR,
    MapIR,
    PostureDefinitionIR,
    ProfileDefinitionIR,
    PersonaIR,
    StringIR,
)
from chord.stdlib.loader import StdlibRegistry


class TestGovernanceIntrospectionX576(unittest.TestCase):
    def _file_ir(self) -> ChordFileIR:
        profile = ProfileDefinitionIR(
            name="base",
            version="1.0",
            posture="raise@1.0",
            governance={"risk_class": StringIR("high")},
            identity={"owner": StringIR("risk-team")},
            compatibility={"provider_tier": StringIR("enterprise")},
        )
        posture = PostureDefinitionIR(
            name="raise",
            version="1.0",
            defaults={"governance": MapIR(entries={"auditability": StringIR("strict")})},
            requires={"governance": MapIR(entries={"risk_class": StringIR("high")})},
            forbids={"governance": MapIR(entries={"allow_unsafe": StringIR("true")})},
            compatibility={"provider_tier": StringIR("enterprise")},
        )
        persona = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["base@1.0"],
        )
        assembly = AssemblyIR(
            name="Main",
            version="1.0",
            description=None,
            inputs={},
            outputs={},
            uses=[],
            graph=GraphIR(nodes={}, edges=[], directives=[], event_routes=[], error_routes=[]),
            nodes={},
            overrides=[],
            hooks={},
            signals={},
            memory={},
            metadata={},
            profile_refs=["base@1.0"],
        )
        return ChordFileIR(
            personas={"Analyst@1.0": persona},
            clusters={},
            assemblies={"Main@1.0": assembly},
            profiles={"base@1.0": profile},
            postures={"raise@1.0": posture},
            choruses={},
            scenas={},
            expansions={},
        )

    def test_effective_entity_pretty_governance_is_deterministic(self) -> None:
        file_ir = self._file_ir()
        builder = EffectiveIRBuilder(file_ir)
        effective = builder.build_effective_persona(file_ir.personas["Analyst@1.0"])

        pretty_first = effective.pretty_governance()
        pretty_second = effective.pretty_governance()

        self.assertEqual(pretty_first, pretty_second)
        self.assertIn("Persona: Analyst@1.0", pretty_first)
        self.assertIn("Profiles: [base@1.0]", pretty_first)
        self.assertIn("Posture: raise@1.0", pretty_first)
        self.assertIn("governance:", pretty_first)
        self.assertIn("auditability: \"strict\"", pretty_first)

    def test_profile_and_posture_pretty_output(self) -> None:
        file_ir = self._file_ir()
        profile_pretty = file_ir.profiles["base@1.0"].pretty()
        posture_pretty = file_ir.postures["raise@1.0"].pretty()

        self.assertIn("Profile: base@1.0", profile_pretty)
        self.assertIn("Posture: raise@1.0", profile_pretty)
        self.assertIn("Posture: raise@1.0", posture_pretty)
        self.assertIn("requires:", posture_pretty)
        self.assertIn("forbids:", posture_pretty)
        self.assertIn("defaults:", posture_pretty)

    def test_registry_introspection_helpers(self) -> None:
        registry = StdlibRegistry()
        profile_keys = registry.list_profiles()
        posture_keys = registry.list_postures()

        self.assertIn("chorais@1.0", profile_keys)
        self.assertIn("raise-aligned@1.0", posture_keys)
        self.assertIsNotNone(registry.get_profile("chorais@1.0"))
        self.assertIsNotNone(registry.get_posture("raise-aligned@1.0"))

    def test_merge_trace_utility(self) -> None:
        file_ir = self._file_ir()
        builder = EffectiveIRBuilder(file_ir)
        trace = builder.trace_governance_merge(file_ir.personas["Analyst@1.0"])

        self.assertTrue(any("Starting merge" in line for line in trace))
        self.assertTrue(any("Applying profile base@1.0" in line for line in trace))
        self.assertTrue(any("Final envelope constructed" in line for line in trace))

    def test_posture_validation_trace_utility(self) -> None:
        file_ir = self._file_ir()
        builder = EffectiveIRBuilder(file_ir)
        trace = builder.trace_posture_validation(file_ir.personas["Analyst@1.0"])

        self.assertTrue(any("validation start" in line for line in trace))
        self.assertTrue(any("applied default governance.auditability" in line for line in trace))
        self.assertTrue(any("requires passed governance.risk_class" in line for line in trace))
        self.assertTrue(any("forbids passed governance.allow_unsafe" in line for line in trace))


if __name__ == "__main__":
    unittest.main()
