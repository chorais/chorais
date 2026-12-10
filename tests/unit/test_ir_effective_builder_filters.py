"""Tests for effective interpolation filter application in EffectiveIRBuilder."""

from __future__ import annotations

import unittest

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder, ResolutionContext
from chord.ir.filter_registry import FilterNotFoundError
from chord.ir.types import ChordFileIR, InterpolatedStringIR, StringIR


class TestIREffectiveBuilderFilters(unittest.TestCase):
    def setUp(self):
        self.ir_builder = IRBuilder()
        self.builder = EffectiveIRBuilder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        self.context = ResolutionContext(assembly_inputs={}, node_ids=set(), uses={}, alias_fields={})

    def test_filter_chain_applies_left_to_right(self):
        value = self.ir_builder.convert_string('${"a,b" | split(",") | join("-")}')
        self.assertIsInstance(value, InterpolatedStringIR)

        resolved = self.builder.resolve_value(value, self.context)

        self.assertIsInstance(resolved, StringIR)
        self.assertEqual(resolved.value, "a-b")

    def test_exists_filter_short_circuits_static_resolution(self):
        value = self.ir_builder.convert_string('${"hello" | exists}')
        self.assertIsInstance(value, InterpolatedStringIR)

        resolved = self.builder.resolve_value(value, self.context)

        self.assertIsInstance(resolved, StringIR)
        self.assertEqual(resolved.value, "true")

    def test_default_filter_is_noop_on_static_value(self):
        value = self.ir_builder.convert_string('${"hello" | default("x")}')
        self.assertIsInstance(value, InterpolatedStringIR)

        resolved = self.builder.resolve_value(value, self.context)

        self.assertIsInstance(resolved, StringIR)
        self.assertEqual(resolved.value, "hello")

    def test_default_filter_removed_from_chain_but_rest_applies(self):
        value = self.ir_builder.convert_string('${"hello" | default("x") | upper}')
        self.assertIsInstance(value, InterpolatedStringIR)

        resolved = self.builder.resolve_value(value, self.context)

        self.assertIsInstance(resolved, StringIR)
        self.assertEqual(resolved.value, "HELLO")

    def test_unknown_filter_raises_structured_error(self):
        value = self.ir_builder.convert_string('${"hello" | missing_filter}')
        self.assertIsInstance(value, InterpolatedStringIR)

        with self.assertRaises(FilterNotFoundError) as ctx:
            self.builder.resolve_value(value, self.context)

        self.assertEqual(ctx.exception.code, "pipe.not_found")


if __name__ == "__main__":
    unittest.main()
