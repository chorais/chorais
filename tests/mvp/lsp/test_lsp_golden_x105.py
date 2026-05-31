from __future__ import annotations

import unittest

from ensemble.lsp.server import ChoraisLSPServer


def _source() -> str:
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

scena > LSPSample@1.0.0 {
  stage Start {
    tool bootstrap(mode: \"safe\")
    goto Done
  }

  stage Done {}

  run {
    chorus: Suite@1.0
  }
}
"""


class TestLspGoldenX105(unittest.TestCase):
    def setUp(self) -> None:
        self.server = ChoraisLSPServer()
        self.uri = "file:///workspace/sample.chord"
        self.server.did_open(self.uri, _source())

    def test_diagnostics_are_deterministic(self) -> None:
        first = self.server.diagnostics(self.uri)
        second = self.server.diagnostics(self.uri)
        self.assertEqual(first, second)
        hard_errors = [item for item in first if item.get("severity") == 1]
        self.assertEqual(hard_errors, [])

    def test_hover_uses_pipeline_metadata(self) -> None:
        line = 14
        character = 10
        hover = self.server.hover(self.uri, line=line, character=character)
        self.assertIsNotNone(hover)
        assert hover is not None
        self.assertIn("Stage", hover["contents"]["value"])

    def test_definition_resolves_stage(self) -> None:
        line = 16
        character = 10
        defs = self.server.definition(self.uri, line=line, character=character)
        self.assertTrue(defs)
        self.assertEqual(defs[0]["range"]["start"]["line"], 19)

    def test_formatting_is_deterministic(self) -> None:
        first = self.server.formatting(self.uri)
        second = self.server.formatting(self.uri)
        self.assertEqual(first, second)

    def test_completions_include_keywords_templates_providers_personas(self) -> None:
        items = self.server.completions(self.uri, line=0, character=0)
        labels = {item["label"] for item in items}
        self.assertIn("profile", labels)
        self.assertIn("echo-basic", labels)
        self.assertIn("analyst-core", labels)
        self.assertIn("single_stage_bootstrap", labels)

    def test_document_symbols_are_deterministic(self) -> None:
        first = self.server.document_symbols(self.uri)
        second = self.server.document_symbols(self.uri)
        self.assertEqual(first, second)
        names = [item["name"] for item in first]
        self.assertIn("scena:LSPSample@1.0.0", names)
        self.assertIn("stage:Start", names)

    def test_syntax_tokens_and_workspace_symbols(self) -> None:
        tokens = self.server.tokenize(self.uri)
        self.assertTrue(tokens)

        workspace = self.server.workspace_symbols()
        self.assertTrue(workspace)
        workspace_names = [item["name"] for item in workspace]
        self.assertIn("provider:echo-basic", workspace_names)
        self.assertIn("persona:analyst-core", workspace_names)


if __name__ == "__main__":
    unittest.main()
