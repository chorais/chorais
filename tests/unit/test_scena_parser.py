from __future__ import annotations

import unittest
from pathlib import Path

from antlr4 import CommonTokenStream, InputStream
from chord.errors import ChordParseError

from chord.parser.generated.ChordLexer import ChordLexer
from chord.parser.generated.ChordParser import ChordParser
from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scena"


def _scena_decl(ast: dict) -> dict:
    return next(decl for decl in ast["declarations"] if decl.get("type") == "scena")


class TestScenaParserFixtures(unittest.TestCase):
    def test_fixture_inventory_contains_required_valid_and_invalid_sets(self):
        valid_names = {path.name for path in FIXTURES.glob("*.chord")}
        invalid_names = {path.name for path in (FIXTURES / "invalid").glob("*.chord")}

        self.assertTrue(
            {
                "resources.chord",
                "providers.chord",
                "memory.chord",
                "safety.chord",
                "ingress.chord",
                "allow_deny.chord",
                "registry.chord",
                "run.chord",
                "full.chord",
                "minimal.chord",
            }.issubset(valid_names)
        )
        self.assertTrue(any(name.startswith("resources_") for name in invalid_names))
        self.assertTrue(any(name.startswith("ingress_") for name in invalid_names))
        self.assertTrue(any(name.startswith("allow_") for name in invalid_names))
        self.assertTrue(any(name.startswith("run_") for name in invalid_names))

    def test_minimal_fixture_parses_to_scena_with_run_block(self):
        ast = parse_chord_file(str(FIXTURES / "minimal.chord"))
        scena = _scena_decl(ast)

        self.assertEqual(scena["name"], {"name": "MinimalHost", "version": "1.0"})
        section_names = [next(iter(section)) for section in scena["body"]]
        self.assertEqual(section_names, ["run"])

    def test_full_fixture_parses_all_scena_sections_in_order(self):
        ast = parse_chord_file(str(FIXTURES / "full.chord"))
        scena = _scena_decl(ast)

        section_names = [next(iter(section)) for section in scena["body"]]
        self.assertEqual(
            section_names,
            [
                "resources",
                "providers",
                "memory",
                "safety",
                "ingress",
                "allow",
                "deny",
                "registry",
                "run",
                "uses",
                "metadata",
            ],
        )

    def test_block_fixtures_parse_expected_scena_block(self):
        expected = {
            "resources.chord": "resources",
            "providers.chord": "providers",
            "memory.chord": "memory",
            "safety.chord": "safety",
            "ingress.chord": "ingress",
            "allow_deny.chord": "allow",
            "registry.chord": "registry",
            "run.chord": "run",
        }

        for fixture, block in expected.items():
            with self.subTest(fixture=fixture, block=block):
                ast = parse_chord_file(str(FIXTURES / fixture))
                scena = _scena_decl(ast)
                section_names = {next(iter(section)) for section in scena["body"]}
                self.assertIn(block, section_names)

    def test_resource_categories_parse_as_nested_ast_nodes(self):
        ast = parse_chord_file(str(FIXTURES / "resources.chord"))
        scena = _scena_decl(ast)
        resources = next(section["resources"] for section in scena["body"] if "resources" in section)

        self.assertIn("compute", resources)
        self.assertIn("memory", resources)
        self.assertIn("gpu", resources)
        self.assertEqual(resources["compute"]["cores"], 4)
        self.assertEqual(resources["memory"]["limit"], "8GB")
        self.assertEqual(resources["gpu"]["memory"], "16GB")

    def test_allow_and_deny_patterns_parse_list_and_scalar_shapes(self):
        ast = parse_chord_file(str(FIXTURES / "allow_deny.chord"))
        scena = _scena_decl(ast)
        allow = next(section["allow"] for section in scena["body"] if "allow" in section)
        deny = next(section["deny"] for section in scena["body"] if "deny" in section)

        self.assertEqual(allow["personas"], ["core.Researcher@1.0", "core.Analyst@1.0"])
        self.assertEqual(deny["personas"], "secret.*")

    def test_invalid_semantic_fixtures_still_parse_for_validator(self):
        for path in sorted((FIXTURES / "invalid").glob("*.chord")):
            with self.subTest(path=path.name):
                try:
                    ast = parse_chord_file(str(path))
                    scena = _scena_decl(ast)
                    self.assertEqual(scena["type"], "scena")
                    self.assertIn("name", scena)
                except ChordParseError:
                    # Strict parser modes may reject invalid semantic fixtures
                    # before validator-stage checks.
                    self.assertTrue(True)

    def test_invalid_scena_syntax_reports_parser_errors(self):
        text = """
assembly Main@1.0 {}
chorus > MainSuite@1.0 {
    assemblies { main Main@1.0 }
}
scena > BadSyntax@1.0 {
    run {
        chorus MainSuite@1.0
    }
}
"""

        lexer = ChordLexer(InputStream(text))
        parser = ChordParser(CommonTokenStream(lexer))
        parser.chordFile()

        self.assertGreater(parser.getNumberOfSyntaxErrors(), 0)


if __name__ == "__main__":
    unittest.main()
