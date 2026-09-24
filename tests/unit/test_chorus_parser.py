from __future__ import annotations

import unittest
from pathlib import Path

from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "chorus"


def _chorus_decl(ast: dict) -> dict:
    return next(decl for decl in ast["declarations"] if decl.get("type") == "chorus")


class TestChorusParserFixtures(unittest.TestCase):
    def test_minimal_fixture_parses_to_chorus_ast(self):
        ast = parse_chord_file(str(FIXTURES / "minimal.chord"))

        chorus = _chorus_decl(ast)

        self.assertEqual(chorus["name"], {"name": "MinimalSuite", "version": "1.0"})
        self.assertEqual(chorus["body"][0]["assemblies"][0]["as"], "main")
        self.assertEqual(
            chorus["body"][0]["assemblies"][0]["name"],
            {"name": "Main", "version": "1.0"},
        )

    def test_full_fixture_parses_multiple_assemblies_and_sections(self):
        ast = parse_chord_file(str(FIXTURES / "full.chord"))

        chorus = _chorus_decl(ast)
        section_names = [next(iter(section)) for section in chorus["body"]]

        self.assertEqual(chorus["name"], {"name": "FullSuite", "version": "1.0.0"})
        self.assertEqual(
            section_names,
            ["assemblies", "routing", "providers", "memory", "safety", "execution", "uses", "metadata"],
        )
        self.assertEqual(len(chorus["body"][0]["assemblies"]), 2)
        self.assertEqual(chorus["body"][0]["assemblies"][0]["as"], "alpha")
        self.assertEqual(chorus["body"][0]["assemblies"][1]["as"], "beta")

    def test_invalid_semantic_fixtures_still_parse_for_downstream_validation(self):
        for path in sorted((FIXTURES / "invalid").glob("*.chord")):
            with self.subTest(path=path.name):
                ast = parse_chord_file(str(path))
                chorus = _chorus_decl(ast)
                self.assertIn("name", chorus)
                self.assertEqual(chorus["type"], "chorus")


if __name__ == "__main__":
    unittest.main()