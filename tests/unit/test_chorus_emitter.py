from __future__ import annotations

import unittest
from pathlib import Path

from chord.emitter import emit_canonical, emit_chorus, emit_chorus_developer
from chord.ir.builder import IRBuilder
from chord.parser.ast import parse_chord_file, parse_chord_text


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "chorus"


def _load_file_ir(name: str):
    return IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))


class TestChorusEmitterFromFixtures(unittest.TestCase):
    def test_canonical_chorus_round_trips_from_full_fixture(self):
        file_ir = _load_file_ir("full.chord")
        chorus = file_ir.choruses["FullSuite@1.0.0"]

        rendered = emit_chorus(chorus)
        rebuilt = IRBuilder().build_file_ir(parse_chord_text(rendered))

        self.assertIn("FullSuite@1.0.0", rebuilt.choruses)
        self.assertEqual(sorted(rebuilt.choruses["FullSuite@1.0.0"].assemblies.keys()), ["alpha", "beta"])

    def test_developer_chorus_from_minimal_fixture_omits_scaffolding(self):
        file_ir = _load_file_ir("minimal.chord")
        chorus = file_ir.choruses["MinimalSuite@1.0"]

        rendered = emit_chorus_developer(chorus)

        self.assertTrue(rendered.startswith("chorus > MinimalSuite@1.0 {"))
        self.assertNotIn("// TODO: Add routing config", rendered)
        self.assertNotIn("// TODO: Add provider config", rendered)
        self.assertNotIn("// TODO: Add safety rules", rendered)

    def test_file_level_canonical_emits_chorus_fixture(self):
        file_ir = _load_file_ir("full.chord")

        rendered = emit_canonical(file_ir)

        self.assertIn("assembly Main@1.0.0 {", rendered)
        self.assertIn("assembly Backup@1.0.0 {", rendered)
        self.assertIn("chorus > FullSuite@1.0.0 {", rendered)


if __name__ == "__main__":
    unittest.main()