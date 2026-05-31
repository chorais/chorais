from __future__ import annotations

import unittest

from chord.ir.effective_builder import EffectiveIRBuilder, GovernanceValidationError
from chord.ir.types import (
    AssemblyIR,
    AssemblyRefIR,
    ChordFileIR,
    ChorusIR,
    ClusterIR,
    GraphIR,
    NodeIR,
    PersonaIR,
    ProfileDefinitionIR,
    RunChorusIR,
    ScenaIR,
    UseIR,
)


class _RegistryStub:
    def __init__(self, choruses: dict[str, object]) -> None:
        self.choruses = choruses

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, object]:
        return {}


class TestGovernanceFailureSemanticsX577A(unittest.TestCase):
    def _node_using_alias(self, *, alias: str) -> NodeIR:
        return NodeIR(
            id="node1",
            using=alias,
            args={},
            routing={},
            providers={},
            models={},
            execution={},
            memory={},
            generic_blocks={},
            hooks={},
            signals={},
        )

    def _assembly_using_persona(self) -> AssemblyIR:
        node = self._node_using_alias(alias="persona_a")
        return AssemblyIR(
            name="Main",
            version="1.0",
            description="",
            inputs={},
            outputs={},
            uses=[UseIR(kind="persona", name="Analyst", version="1.0", alias="persona_a")],
            graph=GraphIR(nodes={"node1": node}, edges=[], directives=[], event_routes=[], error_routes=[]),
            nodes={"node1": node},
            overrides=[],
            hooks={},
            signals={},
            memory={},
            metadata={},
            profile_refs=["base@1.0"],
        )

    def _assembly_using_cluster(self) -> AssemblyIR:
        node = self._node_using_alias(alias="cluster_a")
        return AssemblyIR(
            name="Main",
            version="1.0",
            description="",
            inputs={},
            outputs={},
            uses=[UseIR(kind="cluster", name="Team", version="1.0", alias="cluster_a")],
            graph=GraphIR(nodes={"node1": node}, edges=[], directives=[], event_routes=[], error_routes=[]),
            nodes={"node1": node},
            overrides=[],
            hooks={},
            signals={},
            memory={},
            metadata={},
            profile_refs=["base@1.0"],
        )

    def _chorus(self) -> ChorusIR:
        return ChorusIR(
            name="Host",
            version="1.0",
            assemblies={"main": AssemblyRefIR(alias="main", name="Main", version="1.0")},
            profile_refs=["base@1.0"],
        )

    def _scena(self) -> ScenaIR:
        return ScenaIR(
            name="Scene",
            version="1.0",
            run=RunChorusIR(name="Host", version="1.0"),
            profile_refs=["base@1.0"],
        )

    def test_missing_default_profile_without_explicit_refs_hard_fails(self) -> None:
        persona = PersonaIR(name="Analyst", version="1.0", cognition={}, config={})
        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona},
            clusters={},
            assemblies={},
            profiles={},
            postures={},
            choruses={},
            scenas={},
            expansions={},
        )

        with self.assertRaises(GovernanceValidationError) as ctx:
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

        diagnostics = ctx.exception.diagnostics_as_dicts()
        self.assertEqual(diagnostics[0]["code"], "governance.profile.unknown_reference")
        self.assertEqual(diagnostics[0]["details"]["profile_ref"], "chorais@1.0")

    def test_persona_governance_failure_propagates_to_parent_entities(self) -> None:
        persona = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["missing@1.0"],
        )
        assembly = self._assembly_using_persona()
        chorus = self._chorus()
        scena = self._scena()

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona},
            clusters={},
            assemblies={"Main@1.0": assembly},
            profiles={"base@1.0": ProfileDefinitionIR(name="base", version="1.0")},
            postures={},
            choruses={"Host@1.0": chorus},
            scenas={"Scene@1.0": scena},
            expansions={},
        )
        builder = EffectiveIRBuilder(file_ir)

        with self.assertRaises(GovernanceValidationError):
            builder.build_effective_assembly(assembly)

        with self.assertRaises(GovernanceValidationError):
            builder.build_chorus_effective_ir(chorus)

        with self.assertRaises(GovernanceValidationError):
            builder.build_scena_effective_ir(scena, _RegistryStub({"Host@1.0": object()}))

    def test_cluster_governance_failure_propagates_to_parent_entities(self) -> None:
        cluster = ClusterIR(
            name="Team",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["missing@1.0"],
        )
        assembly = self._assembly_using_cluster()
        chorus = self._chorus()
        scena = self._scena()

        file_ir = ChordFileIR(
            personas={},
            clusters={"Team@1.0": cluster},
            assemblies={"Main@1.0": assembly},
            profiles={"base@1.0": ProfileDefinitionIR(name="base", version="1.0")},
            postures={},
            choruses={"Host@1.0": chorus},
            scenas={"Scene@1.0": scena},
            expansions={},
        )
        builder = EffectiveIRBuilder(file_ir)

        with self.assertRaises(GovernanceValidationError):
            builder.build_effective_assembly(assembly)

        with self.assertRaises(GovernanceValidationError):
            builder.build_chorus_effective_ir(chorus)

        with self.assertRaises(GovernanceValidationError):
            builder.build_scena_effective_ir(scena, _RegistryStub({"Host@1.0": object()}))


if __name__ == "__main__":
    unittest.main()
