from __future__ import annotations

import unittest
from pathlib import Path

from chord.emitter import emit_chorus
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import BooleanIR, ListIR, MapIR, NullIR, NumberIR, StringIR
from chord.ir.validator import IRValidator
from chord.parser.ast import parse_chord_file, parse_chord_text
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "chorus"


def _load_file_ir(name: str):
    file_ir = IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))
    if not file_ir.profiles:
        file_ir.profiles = canonical_profiles()
    if not file_ir.postures:
        file_ir.postures = canonical_postures()
    for persona in file_ir.personas.values():
        persona.profile = "base@1.0"
        persona.profile_refs = ["base@1.0"]
    for cluster in file_ir.clusters.values():
        cluster.profile = "base@1.0"
        cluster.profile_refs = ["base@1.0"]
    for assembly in file_ir.assemblies.values():
        assembly.profile = "base@1.0"
        assembly.profile_refs = ["base@1.0"]
    for chorus in file_ir.choruses.values():
        chorus.profile_refs = ["base@1.0"]
    return file_ir


class TestChorusIRLiteralTyping(unittest.TestCase):
    def test_literal_fixture_maps_to_typed_ir_values(self):
        file_ir = _load_file_ir("literals.chord")
        chorus = file_ir.choruses["LiteralSuite@1.0"]

        providers = chorus.providers.values
        self.assertIsInstance(providers["enabled"], BooleanIR)
        self.assertEqual(providers["enabled"], BooleanIR(True))
        self.assertIsInstance(providers["retries"], NumberIR)
        self.assertEqual(providers["retries"], NumberIR(3))
        self.assertIsInstance(providers["threshold"], NumberIR)
        self.assertEqual(providers["threshold"], NumberIR(0.75))
        self.assertEqual(providers["true_string"], StringIR("true"))
        self.assertIsInstance(providers["nullable"], NullIR)

        nested = providers["nested"]
        self.assertIsInstance(nested, MapIR)
        self.assertEqual(nested.entries["dry_run"], BooleanIR(False))
        self.assertEqual(nested.entries["mode"], StringIR("strict"))
        self.assertEqual(nested.entries["max_tokens"], NumberIR(1024))
        self.assertEqual(nested.entries["ratio"], NumberIR(1.5))
        self.assertIsInstance(nested.entries["metadata"], NullIR)

        list_mix = providers["list_mix"]
        self.assertIsInstance(list_mix, ListIR)
        self.assertEqual(list_mix.items[0], BooleanIR(True))
        self.assertEqual(list_mix.items[1], BooleanIR(False))
        self.assertIsInstance(list_mix.items[2], NullIR)
        self.assertEqual(list_mix.items[3], NumberIR(1))
        self.assertEqual(list_mix.items[4], NumberIR(2.5))
        self.assertEqual(list_mix.items[5], StringIR("yes"))
        self.assertIsInstance(list_mix.items[6], MapIR)

        inline_map = list_mix.items[6]
        self.assertEqual(inline_map.entries["flag"], BooleanIR(True))
        self.assertEqual(inline_map.entries["note"], StringIR("ok"))
        self.assertIsInstance(inline_map.entries["inner"], MapIR)
        self.assertIsInstance(inline_map.entries["inner"].entries["x"], NullIR)

        memory = chorus.memory.values
        self.assertEqual(memory["enabled"], BooleanIR(True))
        self.assertEqual(memory["scope"], StringIR("session"))
        self.assertIsInstance(memory["options"], MapIR)
        self.assertEqual(memory["options"].entries["ttl"], NumberIR(30))
        self.assertEqual(memory["options"].entries["strict"], BooleanIR(False))
        self.assertIsInstance(memory["options"].entries["fallback"], NullIR)

        execution = chorus.execution.values
        self.assertEqual(execution["default_timeout"], StringIR("30s"))
        self.assertEqual(execution["stream"], BooleanIR(False))
        self.assertEqual(execution["retries"], NumberIR(2))

    def test_effective_ir_preserves_chorus_literal_types(self):
        file_ir = _load_file_ir("literals.chord")
        IRValidator().validate_file(file_ir)

        builder = EffectiveIRBuilder(file_ir)
        effective = builder.build_chorus_effective_ir(file_ir.choruses["LiteralSuite@1.0"])

        self.assertEqual(effective.providers["enabled"], BooleanIR(True))
        self.assertEqual(effective.providers["retries"], NumberIR(3))
        self.assertEqual(effective.providers["threshold"], NumberIR(0.75))
        self.assertEqual(effective.providers["true_string"], StringIR("true"))
        self.assertIsInstance(effective.providers["nullable"], NullIR)
        self.assertEqual(effective.memory["enabled"], BooleanIR(True))
        self.assertEqual(effective.execution["stream"], BooleanIR(False))

    def test_canonical_chorus_roundtrip_preserves_literal_types(self):
        file_ir = _load_file_ir("literals.chord")
        chorus = file_ir.choruses["LiteralSuite@1.0"]

        rendered = emit_chorus(chorus)
        rebuilt = IRBuilder().build_file_ir(parse_chord_text(rendered))
        rebuilt_chorus = rebuilt.choruses["LiteralSuite@1.0"]

        providers = rebuilt_chorus.providers.values
        self.assertEqual(providers["enabled"], BooleanIR(True))
        self.assertEqual(providers["retries"], NumberIR(3))
        self.assertEqual(providers["threshold"], NumberIR(0.75))
        self.assertEqual(providers["true_string"], StringIR("true"))
        self.assertIsInstance(providers["nullable"], NullIR)


if __name__ == "__main__":
    unittest.main()
