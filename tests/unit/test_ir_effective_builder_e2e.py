import unittest

from chord.ir.effective_builder import EffectiveIRBuilder, MetadataPropagationError
from chord.ir.types import ChordFileIR, MapIR, NameVersionRef, NormalizedGraph, ReferenceIR
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles
from tests.unit.effective_ir_fixtures import (
    build_happy_path_fixture,
    build_metadata_conflict_fixture,
)


def _builder(file_ir: ChordFileIR) -> EffectiveIRBuilder:
    # C-category governance-hardened rewrite: supply canonical profile/posture map explicitly.
    if file_ir.profiles and file_ir.postures:
        return EffectiveIRBuilder(file_ir)
    if not file_ir.profiles:
        file_ir.profiles = canonical_profiles()
    if not file_ir.postures:
        file_ir.postures = canonical_postures()
    return EffectiveIRBuilder(file_ir)


class TestEffectiveIRBuilderE2E(unittest.TestCase):
    def test_e2e_happy_path_builds_fully_resolved_effective_assembly(self):
        file_ir, assembly_ir = build_happy_path_fixture()
        builder = _builder(file_ir)

        effective = builder.build_effective_assembly(assembly_ir)

        self.assertTrue(effective.overrides_applied)
        self.assertIsInstance(effective.uses["analyst"], NameVersionRef)
        self.assertIsInstance(effective.uses["debate"], NameVersionRef)

        self.assertIsInstance(effective.nodes["n1"].using, NameVersionRef)
        self.assertEqual(effective.nodes["n1"].using.name, "Analyst")
        self.assertEqual(effective.nodes["n2"].using.name, "Debate")

        # Persona default args are inherited and config overrides cognition.
        self.assertEqual(effective.nodes["n1"].args["tone"].value, "concise")
        self.assertEqual(effective.nodes["n1"].args["verbosity"].value, "high")

        # Alias references are canonicalized to Name@Version roots.
        strategy_ref = effective.nodes["n2"].providers["strategy_ref"]
        self.assertIsInstance(strategy_ref, ReferenceIR)
        self.assertEqual(strategy_ref.path, ["Debate@2.0", "providers", "strategy"])

        self.assertIsInstance(effective.graph, NormalizedGraph)
        self.assertEqual(effective.graph.nodes, ["n1", "n2"])
        self.assertEqual(effective.graph.adjacency["n1"], [])
        self.assertEqual(effective.graph.adjacency["n2"], [])

        # Metadata propagation: node metadata plus graph aggregate.
        node_meta = effective.nodes["n1"].generic_blocks["metadata"]
        self.assertEqual(node_meta["owner"].value, "assembly-owner")
        self.assertEqual(node_meta["persona_tag"].value, "p")
        self.assertEqual(node_meta["node_tag"].value, "n1")

        self.assertIn("graph_metadata", effective.metadata)
        self.assertIsInstance(effective.metadata["graph_metadata"], MapIR)

    def test_e2e_metadata_conflict_surfaces_structured_error(self):
        file_ir, assembly_ir = build_metadata_conflict_fixture()
        builder = _builder(file_ir)

        with self.assertRaises(MetadataPropagationError):
            builder.build_effective_assembly(assembly_ir)


if __name__ == "__main__":
    unittest.main()
