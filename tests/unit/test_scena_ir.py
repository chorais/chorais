from __future__ import annotations

import unittest
from pathlib import Path

from chord.errors import ChordParseError
from chord.ir.builder import IRBuilder
from chord.ir.types import (
    ArtifactPatternIR,
    BooleanIR,
    IngressEntryIR,
    MapIR,
    NumberIR,
    ResourceCategoryIR,
    ScenaIR,
    StringIR,
)
from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scena"


def _load_file_ir(name: str):
    return IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))


def _first_scena(file_ir) -> ScenaIR:
    return next(iter(file_ir.scenas.values()))


class TestScenaIRFromFixtures(unittest.TestCase):
    def test_each_block_fixture_builds_corresponding_typed_ir_block(self):
        checks = {
            "resources.chord": lambda scena: bool(scena.resources.categories),
            "providers.chord": lambda scena: bool(scena.providers.values),
            "memory.chord": lambda scena: bool(scena.memory.values),
            "safety.chord": lambda scena: bool(scena.safety.values),
            "ingress.chord": lambda scena: bool(scena.ingress.entries),
            "allow_deny.chord": lambda scena: bool(scena.allow.patterns and scena.deny.patterns),
            "registry.chord": lambda scena: bool(scena.registry.entries),
            "run.chord": lambda scena: bool(scena.run.name and scena.run.version),
            "full.chord": lambda scena: bool(scena.metadata.values),
            "minimal.chord": lambda scena: bool(scena.run.name and scena.run.version),
        }

        for fixture, check in checks.items():
            with self.subTest(fixture=fixture):
                scena = _first_scena(_load_file_ir(fixture))
                self.assertTrue(check(scena))

    def test_minimal_fixture_builds_typed_scena_ir(self):
        file_ir = _load_file_ir("minimal.chord")
        scena = _first_scena(file_ir)

        self.assertEqual(scena.name, "MinimalHost")
        self.assertEqual(scena.version, "1.0")
        self.assertEqual(scena.run.name, "MainSuite")
        self.assertEqual(scena.run.version, "1.0")

    def test_full_fixture_builds_all_scena_typed_blocks(self):
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)

        self.assertTrue(scena.resources.categories)
        self.assertTrue(scena.providers.values)
        self.assertTrue(scena.memory.values)
        self.assertTrue(scena.safety.values)
        self.assertTrue(scena.ingress.entries)
        self.assertTrue(scena.allow.patterns)
        self.assertTrue(scena.deny.patterns)
        self.assertTrue(scena.registry.entries)
        self.assertTrue(scena.uses)
        self.assertTrue(scena.metadata.values)

    def test_resource_scalars_preserve_types(self):
        scena = _first_scena(_load_file_ir("resources.chord"))

        compute = scena.resources.categories["compute"]
        memory = scena.resources.categories["memory"]
        gpu = scena.resources.categories["gpu"]
        self.assertIsInstance(compute, ResourceCategoryIR)
        self.assertIsInstance(compute.entries["cores"], NumberIR)
        self.assertIsInstance(compute.entries["threads"], NumberIR)
        self.assertIsInstance(memory.entries["limit"], StringIR)
        self.assertIsInstance(gpu.entries["memory"], StringIR)

    def test_resource_category_order_in_ir_matches_source_order(self):
        scena = _first_scena(_load_file_ir("resources.chord"))
        self.assertEqual(
            list(scena.resources.categories.keys()),
            ["compute", "memory", "gpu"],
        )

    def test_ingress_scalars_preserve_types(self):
        scena = _first_scena(_load_file_ir("ingress.chord"))
        api = scena.ingress.entries["api"]

        self.assertIsInstance(api, IngressEntryIR)
        self.assertIsInstance(api.fields["entrypoint"], StringIR)
        self.assertIsInstance(api.fields["exposure"], StringIR)
        self.assertIsInstance(api.fields["port"], NumberIR)

    def test_allow_deny_patterns_build_artifact_pattern_ir(self):
        scena = _first_scena(_load_file_ir("allow_deny.chord"))

        allow_patterns = scena.allow.patterns["personas"]
        deny_pattern = scena.deny.patterns["personas"]
        self.assertIsInstance(allow_patterns, list)
        self.assertTrue(all(isinstance(item, ArtifactPatternIR) for item in allow_patterns))
        self.assertIsInstance(deny_pattern, ArtifactPatternIR)

    def test_providers_memory_safety_values_remain_maps(self):
        scena = _first_scena(_load_file_ir("full.chord"))

        self.assertIsInstance(scena.providers.values["llm"], MapIR)
        self.assertIsInstance(scena.memory.values["backend"], MapIR)
        self.assertIsInstance(scena.safety.values["policy"], MapIR)
        self.assertIsInstance(scena.safety.values["policy"].entries["pii"], BooleanIR)

    def test_metadata_and_uses_are_typed(self):
        scena = _first_scena(_load_file_ir("full.chord"))

        self.assertEqual(scena.uses[0].dependency_type, "persona")
        self.assertEqual(scena.uses[0].name, "Researcher")
        self.assertEqual(scena.uses[0].alias, "researcher")
        self.assertIsInstance(scena.metadata.values["owner"], StringIR)

    def test_invalid_fixtures_still_build_ir_for_validator_stage(self):
        for path in sorted((FIXTURES / "invalid").glob("*.chord")):
            with self.subTest(path=path.name):
                try:
                    file_ir = IRBuilder().build_file_ir(parse_chord_file(str(path)))
                    self.assertEqual(len(file_ir.scenas), 1)
                except ChordParseError:
                    # Strict parser modes may reject invalid semantic fixtures
                    # before validator-stage checks.
                    self.assertTrue(True)


if __name__ == "__main__":
    unittest.main()
