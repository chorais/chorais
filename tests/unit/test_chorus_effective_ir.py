from __future__ import annotations

import unittest
from pathlib import Path

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import BooleanIR, ChorusEffectiveIR, EffectiveAssemblyIR, StringIR
from chord.ir.validator import IRValidator
from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "chorus"


def _load_file_ir(name: str):
    return IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))


class TestChorusEffectiveIRFromFixtures(unittest.TestCase):
    def test_minimal_fixture_builds_effective_chorus(self):
        file_ir = _load_file_ir("minimal.chord")
        IRValidator().validate_file(file_ir)

        builder = EffectiveIRBuilder(file_ir)
        effective = builder.build_chorus_effective_ir(file_ir.choruses["MinimalSuite@1.0"])

        self.assertIsInstance(effective, ChorusEffectiveIR)
        self.assertEqual(list(effective.assemblies.keys()), ["main"])
        self.assertIsInstance(effective.assemblies["main"], EffectiveAssemblyIR)
        self.assertEqual(effective.assemblies["main"].name, "Main")
        self.assertEqual(effective.routing, {})

    def test_full_fixture_builds_effective_chorus_with_multiple_assemblies(self):
        file_ir = _load_file_ir("full.chord")
        IRValidator().validate_file(file_ir)

        builder = EffectiveIRBuilder(file_ir)
        effective = builder.build_chorus_effective_ir(file_ir.choruses["FullSuite@1.0.0"])

        self.assertEqual(sorted(effective.assemblies.keys()), ["alpha", "beta"])
        self.assertEqual(effective.routing["default"], StringIR("alpha"))
        self.assertEqual(effective.routing["fallback"], StringIR("beta"))
        self.assertEqual(effective.providers["llm"], StringIR("ollama"))
        self.assertEqual(effective.memory["enabled"], BooleanIR(True))
        self.assertEqual(effective.safety["mode"], StringIR("strict"))
        self.assertEqual(effective.execution["default_timeout"], StringIR("30s"))


if __name__ == "__main__":
    unittest.main()