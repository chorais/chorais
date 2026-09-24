from __future__ import annotations

import unittest
from pathlib import Path

from chord.ir.builder import IRBuilder
from chord.ir.types import BooleanIR, ChorusIR, StringIR
from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "chorus"


def _load_file_ir(name: str):
    return IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))


class TestChorusIRFromFixtures(unittest.TestCase):
    def test_minimal_fixture_builds_chorus_ir(self):
        file_ir = _load_file_ir("minimal.chord")

        self.assertIn("MinimalSuite@1.0", file_ir.choruses)
        chorus = file_ir.choruses["MinimalSuite@1.0"]

        self.assertIsInstance(chorus, ChorusIR)
        self.assertEqual(list(chorus.assemblies.keys()), ["main"])
        self.assertEqual(chorus.assemblies["main"].name, "Main")
        self.assertIsNone(chorus.routing)

    def test_full_fixture_builds_full_chorus_ir(self):
        file_ir = _load_file_ir("full.chord")

        self.assertIn("FullSuite@1.0.0", file_ir.choruses)
        self.assertIn("Main@1.0.0", file_ir.assemblies)
        self.assertIn("Backup@1.0.0", file_ir.assemblies)

        chorus = file_ir.choruses["FullSuite@1.0.0"]
        self.assertEqual(sorted(chorus.assemblies.keys()), ["alpha", "beta"])
        self.assertIsNotNone(chorus.routing)
        self.assertIsNotNone(chorus.providers)
        self.assertIsNotNone(chorus.memory)
        self.assertIsNotNone(chorus.safety)
        self.assertIsNotNone(chorus.execution)
        self.assertIsNotNone(chorus.metadata)
        self.assertEqual(len(chorus.uses), 2)
        self.assertEqual(chorus.routing.values["default"], StringIR("alpha"))
        self.assertEqual(chorus.providers.values["llm"], StringIR("ollama"))
        self.assertEqual(chorus.memory.values["enabled"], BooleanIR(True))


if __name__ == "__main__":
    unittest.main()