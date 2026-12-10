"""Unit tests for Chord compile-time interpolation filter registry."""

from __future__ import annotations

import unittest

from chord.ir.filter_registry import (
    FilterNotFoundError,
    FilterRegexError,
    FilterRegexGroupError,
    FilterRegistry,
    parse_regex_flags,
)
from chorais.pipes.registry import PipeRegistry as GovernedPipeRegistry


class TestFilterRegistry(unittest.TestCase):
    def test_register_get_and_execute_custom_filter(self):
        registry = FilterRegistry(builtins={})
        registry.register("reverse", lambda value: str(value)[::-1])

        fn = registry.get("reverse")
        self.assertEqual(fn("chorus"), "surohc")
        self.assertEqual(registry.execute("reverse", "abc"), "cba")

    def test_builtin_and_custom_filters_coexist(self):
        registry = FilterRegistry()
        registry.register("prefix", lambda value, p: f"{p}{value}")

        self.assertEqual(registry.execute("upper", "chorus"), "CHORUS")
        self.assertEqual(registry.execute("prefix", "core", "runtime:"), "runtime:core")

    def test_lookup_is_deterministic_and_normalized(self):
        registry = FilterRegistry(builtins={})
        registry.register(" TrimCase ", lambda value: str(value).strip())

        self.assertEqual(registry.execute("trimcase", "  x  "), "x")
        self.assertEqual(registry.execute("TRIMCASE", "  y  "), "y")
        self.assertEqual(registry.names(), ("trimcase",))

    def test_unknown_filter_raises_structured_error(self):
        registry = FilterRegistry(builtins={"lower": lambda value: str(value).lower()})

        with self.assertRaises(FilterNotFoundError) as ctx:
            registry.get("missing_filter")

        err = ctx.exception
        self.assertEqual(err.code, "pipe.not_found")
        self.assertEqual(err.filter_name, "missing_filter")


class TestBuiltInFilters(unittest.TestCase):
    def setUp(self):
        self.registry = FilterRegistry()

    def test_chained_split_join_helpers(self):
        split = self.registry.execute("split", "a,b,c", ",")
        self.assertEqual(self.registry.execute("join", split, "-"), "a-b-c")

    def test_length_filter_counts_containers(self):
        self.assertEqual(self.registry.execute("length", "hello"), 5)
        self.assertEqual(self.registry.execute("length", [1, 2, 3]), 3)
        self.assertEqual(self.registry.execute("length", ("a", "b")), 2)
        self.assertEqual(self.registry.execute("length", {"a": 1, "b": 2}), 2)

    def test_length_filter_rejects_scalars(self):
        with self.assertRaises(TypeError):
            self.registry.execute("length", 42)

    def test_regex_errors_are_structured(self):
        with self.assertRaises(FilterRegexError):
            self.registry.execute("regex_match", "abc", "(")

        with self.assertRaises(FilterRegexGroupError):
            self.registry.execute("regex_extract", "foo=bar", "(.*)=(.*)", 3)


class TestRegexFlagParsing(unittest.TestCase):
    def test_parse_regex_flags_combined_flags(self):
        import re

        self.assertEqual(parse_regex_flags("im"), re.IGNORECASE | re.MULTILINE)


class TestFilterRuntimeBoundary(unittest.TestCase):
    def test_filters_do_not_appear_in_governed_pipe_registry_snapshot(self):
        registry = GovernedPipeRegistry()
        registry.register_pipes_pack_v1()
        names = set(registry.list_pipes())

        self.assertIn("sanitize@1.0", names)
        self.assertNotIn("upper", names)
        self.assertNotIn("upper@1.0", names)


if __name__ == "__main__":
    unittest.main()
