from __future__ import annotations

import unittest

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import ChordParseError


_PREAMBLE = """\
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}
"""


class TestParserDiagnosticsXM2(unittest.TestCase):
    def _assert_parse_error(self, source: str, *, expected_kind: str | None = None) -> ChordParseError:
        with self.assertRaises(ChordParseError) as ctx:
            chord_to_scena(source, filename="diagnostics.chord")

        err = ctx.exception
        self.assertEqual(err.code, "chord.parse_error")
        self.assertEqual(err.filename, "diagnostics.chord")
        self.assertIsNotNone(err.line)
        self.assertIsNotNone(err.column)
        self.assertTrue(bool(err.offending_token))
        self.assertIsInstance(err.expected_tokens, list)
        self.assertIn("offending_token=", err.format())
        if err.expected_tokens:
          self.assertIn("expected_tokens=", err.format())
        if err.snippet:
          self.assertIn("snippet=", err.format())
        if expected_kind is not None:
            self.assertEqual(err.error_kind, expected_kind)
        return err

    def test_mismatched_input_reports_structured_details(self) -> None:
        source = _PREAMBLE + """\
scena > Broken@1.0.0 {
  stage scena {}
  run { chorus: Suite@1.0 }
}
"""
        self._assert_parse_error(source, expected_kind="mismatched_input")

    def test_missing_token_reports_structured_details(self) -> None:
        source = _PREAMBLE + """\
scena > MissingClose@1.0.0 {
  stage Start {
    tool noop()
  }
  run { chorus: Suite@1.0 }
"""
        self._assert_parse_error(source, expected_kind="missing_token")

    def test_unexpected_token_reports_structured_details(self) -> None:
        source = _PREAMBLE + """\
scena > Unexpected@1.0.0 {
  run { , chorus: Suite@1.0 }
}
"""
        self._assert_parse_error(source, expected_kind="unexpected_token")

    def test_no_viable_alternative_reports_structured_details(self) -> None:
        source = _PREAMBLE + """\
scena > NoAlt@1.0.0 {
  stage Start {
    when -> End
  }
  run { chorus: Suite@1.0 }
}
"""
        err = self._assert_parse_error(source)
        self.assertIn(err.error_kind, {"no_viable_alternative", "mismatched_input"})

    def test_malformed_block_is_diagnostic_error(self) -> None:
        source = _PREAMBLE + """\
scena > BlockErr@1.0.0 {
  stage Start {
    tool noop(
  }
  run { chorus: Suite@1.0 }
}
"""
        self._assert_parse_error(source)

    def test_malformed_map_entry_is_diagnostic_error(self) -> None:
        source = _PREAMBLE + """\
profile invalid@1.0 {
  compatibility: { postures: }
}
"""
        self._assert_parse_error(source)

    def test_malformed_governance_block_is_diagnostic_error(self) -> None:
        source = _PREAMBLE + """\
scena > GovErr@1.0.0 {
  governance: { policy: }
  run { chorus: Suite@1.0 }
}
"""
        self._assert_parse_error(source)

    def test_malformed_profile_declaration_is_diagnostic_error(self) -> None:
        source = """\
profile @1.0 {
  posture: "chorais@1.0.0"
}
"""
        self._assert_parse_error(source)

    def test_malformed_posture_declaration_is_diagnostic_error(self) -> None:
        source = """\
posture MissingMap@1.0 {
  requires: []
}
"""
        self._assert_parse_error(source)

    def test_malformed_scena_declaration_is_diagnostic_error(self) -> None:
        source = _PREAMBLE + """\
scena Broken@1.0.0 {
  run { chorus: Suite@1.0 }
}
"""
        self._assert_parse_error(source)

    def test_malformed_heredoc_is_diagnostic_error(self) -> None:
        source = _PREAMBLE + """\
scena > HeredocErr@1.0.0 {
  metadata: { note: <<bad
hello
bad }
  run { chorus: Suite@1.0 }
}
"""
        self._assert_parse_error(source)

    def test_malformed_identifier_is_diagnostic_error(self) -> None:
        source = _PREAMBLE + """\
scena > BadId@1.0.0 {
  stage 123 {
    tool noop()
  }
  run { chorus: Suite@1.0 }
}
"""
        self._assert_parse_error(source)

    def test_malformed_literal_is_diagnostic_error(self) -> None:
        source = _PREAMBLE + """\
scena > BadLiteral@1.0.0 {
  metadata: { x: "unterminated }
  run { chorus: Suite@1.0 }
}
"""
        self._assert_parse_error(source)

    def test_whitespace_variants_keep_diagnostic_shape_stable(self) -> None:
        source_a = _PREAMBLE + """\
scena > WS@1.0.0 {
  stage scena {}
  run { chorus: Suite@1.0 }
}
"""
        source_b = _PREAMBLE + """\

scena   >   WS@1.0.0   {
	stage   scena   {}
  run   {    chorus:   Suite@1.0   }
}
"""
        err_a = self._assert_parse_error(source_a)
        err_b = self._assert_parse_error(source_b)

        self.assertEqual(err_a.error_kind, err_b.error_kind)
        self.assertEqual(err_a.offending_token, err_b.offending_token)
        self.assertEqual(err_a.expected_tokens, err_b.expected_tokens)


if __name__ == "__main__":
    unittest.main()
