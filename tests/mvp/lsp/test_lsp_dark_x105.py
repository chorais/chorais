from __future__ import annotations

import unittest

from ensemble.lsp.server import ChoraisLSPServer


def _invalid_source() -> str:
    return """\
profile chorais@1.0 {
  posture: \"chorais@1.0.0\"
  compatibility: { postures [\"chorais@1.0.0\"] }
}

scena > Broken@1.0.0 {
  stage Start {
    tool bootstrap(mode: \"safe\")
"""


def _minimal_source() -> str:
    return """\
profile chorais@1.0 {
  posture: \"chorais@1.0.0\"
  compatibility: { postures [\"chorais@1.0.0\"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > Minimal@1.0.0 {
  stage Start {
    tool bootstrap(mode: \"safe\")
  }

  run {
    chorus: Suite@1.0
  }
}
"""


class TestLspDarkX105(unittest.TestCase):
    def test_malformed_document_reports_diagnostics(self) -> None:
        server = ChoraisLSPServer()
        uri = "file:///workspace/bad.chord"
        server.did_open(uri, _invalid_source())

        diagnostics = server.diagnostics(uri)
        self.assertTrue(diagnostics)
        self.assertEqual(diagnostics[0]["severity"], 1)

    def test_invalid_positions_are_handled_deterministically(self) -> None:
        server = ChoraisLSPServer()
        uri = "file:///workspace/minimal.chord"
        server.did_open(uri, _minimal_source())

        hover = server.hover(uri, line=999, character=999)
        self.assertIsNone(hover)

        defs = server.definition(uri, line=999, character=999)
        self.assertEqual(defs, [])

    def test_missing_metadata_paths_do_not_crash(self) -> None:
        server = ChoraisLSPServer()
        uri = "file:///workspace/minimal.chord"
        server.did_open(uri, _minimal_source())

        symbols = server.workspace_symbols(query="does-not-exist")
        self.assertEqual(symbols, [])

    def test_non_deterministic_ordering_attempts_are_stable(self) -> None:
        server = ChoraisLSPServer()
        uri = "file:///workspace/minimal.chord"
        server.did_open(uri, _minimal_source())

        first_completion = server.completions(uri, line=0, character=0)
        second_completion = server.completions(uri, line=0, character=0)
        self.assertEqual(first_completion, second_completion)

        first_symbols = server.workspace_symbols()
        second_symbols = server.workspace_symbols()
        self.assertEqual(first_symbols, second_symbols)


if __name__ == "__main__":
    unittest.main()
