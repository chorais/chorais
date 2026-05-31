"""Unit tests for Task 7.1: Pipe Function Registry."""

from __future__ import annotations

import unittest

from chord.ir.pipe_registry import (
    parse_regex_flags,
    PipeNotFoundError,
    PipeRegexError,
    PipeRegexGroupError,
    PipeRegistry,
)


class TestPipeRegistry(unittest.TestCase):
    def test_register_get_and_execute_custom_pipe(self):
        registry = PipeRegistry(builtins={})
        registry.register("reverse", lambda value: str(value)[::-1])

        fn = registry.get("reverse")
        self.assertEqual(fn("chorus"), "surohc")
        self.assertEqual(registry.execute("reverse", "abc"), "cba")

    def test_builtin_and_custom_pipes_coexist(self):
        registry = PipeRegistry()
        registry.register("prefix", lambda value, p: f"{p}{value}")

        self.assertEqual(registry.execute("upper", "chorus"), "CHORUS")
        self.assertEqual(registry.execute("prefix", "core", "runtime:"), "runtime:core")

    def test_lookup_is_deterministic_and_normalized(self):
        registry = PipeRegistry(builtins={})
        registry.register(" TrimCase ", lambda value: str(value).strip())

        self.assertEqual(registry.execute("trimcase", "  x  "), "x")
        self.assertEqual(registry.execute("TRIMCASE", "  y  "), "y")
        self.assertEqual(registry.names(), ("trimcase",))

    def test_unknown_pipe_raises_structured_error(self):
        registry = PipeRegistry(builtins={"lower": lambda value: str(value).lower()})

        with self.assertRaises(PipeNotFoundError) as ctx:
            registry.get("missing_pipe")

        err = ctx.exception
        self.assertEqual(err.code, "pipe.not_found")
        self.assertEqual(err.pipe_name, "missing_pipe")
        self.assertIn("lower", err.available_pipes)


class TestBuiltInPipes(unittest.TestCase):
    def setUp(self):
        self.registry = PipeRegistry()

    def test_upper_pipe(self):
        self.assertEqual(self.registry.execute("upper", "choRus"), "CHORUS")

    def test_lower_pipe(self):
        self.assertEqual(self.registry.execute("lower", "CHoRUS"), "chorus")

    def test_trim_pipe(self):
        self.assertEqual(self.registry.execute("trim", "  chorus  "), "chorus")

    def test_replace_pipe(self):
        self.assertEqual(
            self.registry.execute("replace", "hello world", "world", "chorus"),
            "hello chorus",
        )

    def test_json_pipe_is_deterministic(self):
        value = {"b": 1, "a": {"d": 2, "c": 3}}
        self.assertEqual(
            self.registry.execute("json", value),
            '{"a":{"c":3,"d":2},"b":1}',
        )

    def test_indent_pipe(self):
        self.assertEqual(
            self.registry.execute("indent", "line1\nline2", 2),
            "  line1\n  line2",
        )

    def test_split_pipe(self):
        self.assertEqual(
            self.registry.execute("split", "a,b,c", ","),
            ["a", "b", "c"],
        )

    def test_join_pipe(self):
        self.assertEqual(
            self.registry.execute("join", ["a", "b", "c"], "-"),
            "a-b-c",
        )

    def test_join_pipe_requires_list(self):
        with self.assertRaises(TypeError):
            self.registry.execute("join", "a,b,c", ",")

    def test_regex_match_pipe_partial_match(self):
        self.assertTrue(self.registry.execute("regex_match", "Hello", "^H"))

    def test_regex_match_pipe_case_insensitive_flag(self):
        self.assertTrue(self.registry.execute("regex_match", "Hello", "h", "i"))

    def test_regex_match_pipe_no_match(self):
        self.assertFalse(self.registry.execute("regex_match", "abc", "d"))

    def test_regex_match_pipe_full_match_supported_with_anchors(self):
        self.assertTrue(self.registry.execute("regex_match", "Hello", "^Hello$"))
        self.assertFalse(self.registry.execute("regex_match", "Hello", "^Hell$"))

    def test_regex_match_pipe_multiline_flag(self):
        value = "first\nsecond"
        self.assertTrue(self.registry.execute("regex_match", value, "^second$", "m"))

    def test_regex_match_pipe_dotall_flag(self):
        value = "a\nb"
        self.assertTrue(self.registry.execute("regex_match", value, "a.b", "s"))

    def test_regex_match_pipe_invalid_regex_raises_structured_error(self):
        with self.assertRaises(PipeRegexError) as ctx:
            self.registry.execute("regex_match", "abc", "(")

        err = ctx.exception
        self.assertEqual(err.code, "pipe.invalid_regex")
        self.assertEqual(err.pipe_name, "regex_match")
        self.assertEqual(err.pattern, "(")

    def test_regex_replace_pipe_basic_substitution(self):
        self.assertEqual(
            self.registry.execute("regex_replace", "abc123", "[0-9]+", "###"),
            "abc###",
        )

    def test_regex_replace_pipe_capture_groups_with_dollar_style(self):
        self.assertEqual(
            self.registry.execute(
                "regex_replace",
                "foo_bar",
                "(foo)_(bar)",
                "$1-$2",
            ),
            "foo-bar",
        )

    def test_regex_replace_pipe_capture_groups_with_backslash_style(self):
        self.assertEqual(
            self.registry.execute(
                "regex_replace",
                "foo_bar",
                "(foo)_(bar)",
                r"\1-\2",
            ),
            "foo-bar",
        )

    def test_regex_replace_pipe_case_insensitive_flag(self):
        self.assertEqual(
            self.registry.execute("regex_replace", "Hello", "h", "x", "i"),
            "xello",
        )

    def test_regex_replace_pipe_invalid_regex_raises_structured_error(self):
        with self.assertRaises(PipeRegexError) as ctx:
            self.registry.execute("regex_replace", "abc", "(", "x")

        err = ctx.exception
        self.assertEqual(err.code, "pipe.invalid_regex")
        self.assertEqual(err.pipe_name, "regex_replace")
        self.assertEqual(err.pattern, "(")

    def test_regex_extract_pipe_extracts_first_match(self):
        self.assertEqual(
            self.registry.execute("regex_extract", "abc123", "[0-9]+"),
            "123",
        )

    def test_regex_extract_pipe_extracts_named_group(self):
        self.assertEqual(
            self.registry.execute(
                "regex_extract",
                "foo=bar",
                "(?P<key>.*)=(?P<val>.*)",
                "val",
            ),
            "bar",
        )

    def test_regex_extract_pipe_extracts_specific_group_index(self):
        self.assertEqual(
            self.registry.execute("regex_extract", "foo=bar", "(.*)=(.*)", 2),
            "bar",
        )

    def test_regex_extract_pipe_returns_none_when_no_match(self):
        self.assertIsNone(self.registry.execute("regex_extract", "abc", "[0-9]+"))

    def test_regex_extract_pipe_supports_flags(self):
        self.assertEqual(
            self.registry.execute("regex_extract", "Hello", "h.*", 0, "i"),
            "Hello",
        )

    def test_regex_extract_pipe_invalid_group_raises_structured_error(self):
        with self.assertRaises(PipeRegexGroupError) as ctx:
            self.registry.execute("regex_extract", "foo=bar", "(.*)=(.*)", 3)

        err = ctx.exception
        self.assertEqual(err.code, "pipe.invalid_regex_group")
        self.assertEqual(err.pipe_name, "regex_extract")

    def test_regex_extract_pipe_missing_named_group_raises_structured_error(self):
        with self.assertRaises(PipeRegexGroupError):
            self.registry.execute(
                "regex_extract",
                "foo=bar",
                "(?P<key>.*)=(?P<val>.*)",
                "missing",
            )

    def test_regex_findall_pipe_returns_all_matches(self):
        self.assertEqual(
            self.registry.execute("regex_findall", "a1 b2 c3", "[0-9]"),
            ["1", "2", "3"],
        )

    def test_regex_findall_pipe_returns_group_tuples_for_multi_groups(self):
        self.assertEqual(
            self.registry.execute("regex_findall", "x=1 y=2", "([a-z])=([0-9])"),
            [("x", "1"), ("y", "2")],
        )

    def test_regex_findall_pipe_always_returns_list(self):
        result = self.registry.execute("regex_findall", "abc", "z")
        self.assertIsInstance(result, list)
        self.assertEqual(result, [])


class TestRegexFlagParsing(unittest.TestCase):
    def test_parse_regex_flags_single_flag(self):
        import re

        self.assertEqual(parse_regex_flags("i"), re.IGNORECASE)

    def test_parse_regex_flags_combined_flags(self):
        import re

        self.assertEqual(
            parse_regex_flags("im"),
            re.IGNORECASE | re.MULTILINE,
        )

    def test_parse_regex_flags_unknown_flag_raises(self):
        with self.assertRaises(ValueError):
            parse_regex_flags("x")


if __name__ == "__main__":
    unittest.main()
