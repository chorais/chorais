"""Tests for interpolation filter parsing in IRBuilder."""

from __future__ import annotations

import unittest

from chord.ir.builder import IRBuilder
from chord.ir.types import FilterCallIR, InterpolatedStringIR, InterpolationIR, StringIR


class TestIRBuilderFilters(unittest.TestCase):
    def setUp(self):
        self.builder = IRBuilder()

    def test_filter_chain_parses_from_interpolation(self):
        value = self.builder.convert_string('Data: ${node.output | replace("a","b") | upper}')
        self.assertIsInstance(value, InterpolatedStringIR)

        interp = next((p for p in value.parts if isinstance(p, InterpolationIR)), None)
        self.assertIsNotNone(interp)
        self.assertEqual(interp.reference.path, ["node", "output"])
        self.assertIsNone(interp.format)
        self.assertEqual(len(interp.filters), 2)
        self.assertIsInstance(interp.filters[0], FilterCallIR)
        self.assertEqual(interp.filters[0].name, "replace")
        self.assertEqual([arg.value for arg in interp.filters[0].args if isinstance(arg, StringIR)], ["a", "b"])
        self.assertEqual(interp.filters[1].name, "upper")

    def test_legacy_format_syntax_still_supported(self):
        value = self.builder.convert_string("Data: ${node.output:json}")
        self.assertIsInstance(value, InterpolatedStringIR)

        interp = next((p for p in value.parts if isinstance(p, InterpolationIR)), None)
        self.assertIsNotNone(interp)
        self.assertEqual(interp.reference.path, ["node", "output"])
        self.assertEqual(interp.format, "json")
        self.assertEqual(interp.filters, [])


if __name__ == "__main__":
    unittest.main()
