from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chord.bootstrap.run_chord import run_chord_source
from chorais.cli.main import main as cli_main
from chord.cli_helpers.pipeline import build_pipeline_artifacts
from chorais.runtime.runtime_classes import to_canonical_dict
from ensemble.personas.loader import PersonaBundleLoader
from ensemble.providers.loader import ProviderBundleLoader
from ensemble.scena_library.loader import ScenaLibraryLoader
from ensemble.docs.site_builder import build_site
from ensemble.examples import load_gallery_index
from ensemble.lsp.server import ChoraisLSPServer
from tests.fastlane._fastlane_helpers import digest


class TestExamplesGoldenX107(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[3]
        self.gallery = load_gallery_index(project_root=self.root)

    def test_gallery_index_and_example_metadata_are_deterministic(self) -> None:
        second = load_gallery_index(project_root=self.root)

        self.assertEqual(digest(self.gallery), digest(second))
        self.assertEqual(len(self.gallery.all_examples()), 8)
        self.assertEqual(
            [domain.domain for domain in self.gallery.domains],
            ["language", "providers", "personas", "scena_library", "cli", "lsp"],
        )

    def test_all_example_sources_lower_and_canonicalise_deterministically(self) -> None:
        for example in self.gallery.all_examples():
            with self.subTest(example=example.example_id):
                source = (self.root / example.source).read_text(encoding="utf-8")
                first = build_pipeline_artifacts(source, filename=f"{example.example_id}-first")
                second = build_pipeline_artifacts(source, filename=f"{example.example_id}-second")

                self.assertEqual(digest(first.file_ir), digest(second.file_ir))
                self.assertEqual(digest(first.effective_ir), digest(second.effective_ir))
                self.assertEqual(digest(to_canonical_dict(first.canonical_scena)), digest(to_canonical_dict(second.canonical_scena)))

    def test_all_example_sources_execute_deterministically(self) -> None:
        for example in self.gallery.all_examples():
            with self.subTest(example=example.example_id):
                source = (self.root / example.source).read_text(encoding="utf-8")
                first = to_canonical_dict(run_chord_source(source, filename=f"{example.example_id}-exec-1"))
                second = to_canonical_dict(run_chord_source(source, filename=f"{example.example_id}-exec-2"))

                self.assertEqual(first["status"], "terminated")
                self.assertEqual(second["status"], "terminated")
                self.assertEqual(digest(first), digest(second))

    def test_cli_run_is_deterministic_for_all_examples(self) -> None:
        for example in self.gallery.all_examples():
            with self.subTest(example=example.example_id):
                source_path = self.root / example.source

                out1 = io.StringIO()
                err1 = io.StringIO()
                with redirect_stdout(out1), redirect_stderr(err1):
                    code1 = cli_main(["run", str(source_path)])

                out2 = io.StringIO()
                err2 = io.StringIO()
                with redirect_stdout(out2), redirect_stderr(err2):
                    code2 = cli_main(["run", str(source_path)])

                self.assertEqual(code1, 0)
                self.assertEqual(code2, 0)
                self.assertEqual(err1.getvalue(), "")
                self.assertEqual(err2.getvalue(), "")
                self.assertEqual(digest(out1.getvalue()), digest(out2.getvalue()))

    def test_cli_extensions_workflow_example_is_deterministic(self) -> None:
        source_path = self.root / "ensemble/examples/cli/cli_pipeline_walkthrough/source.chord"

        command_payloads: dict[str, str] = {}
        for command in ("fmt", "lint", "explain", "inspect", "graph"):
            out1 = io.StringIO()
            err1 = io.StringIO()
            with redirect_stdout(out1), redirect_stderr(err1):
                code1 = cli_main([command, str(source_path)])

            out2 = io.StringIO()
            err2 = io.StringIO()
            with redirect_stdout(out2), redirect_stderr(err2):
                code2 = cli_main([command, str(source_path)])

            self.assertEqual(code1, 0)
            self.assertEqual(code2, 0)
            self.assertEqual(err1.getvalue(), "")
            self.assertEqual(err2.getvalue(), "")
            self.assertEqual(digest(out1.getvalue()), digest(out2.getvalue()))
            command_payloads[command] = out1.getvalue()

        lint_payload = json.loads(command_payloads["lint"])
        explain_payload = json.loads(command_payloads["explain"])
        inspect_payload = json.loads(command_payloads["inspect"])

        self.assertEqual(lint_payload["status"], "ok")
        self.assertIn("canonical_scena", explain_payload)
        self.assertIn("governance_envelope", inspect_payload)
        self.assertIn("Start -> Done [goto]", command_payloads["graph"])

    def test_provider_persona_and_scena_library_workflows_are_deterministic(self) -> None:
        providers = ProviderBundleLoader()
        providers.load()

        personas = PersonaBundleLoader()
        personas.load()

        library = ScenaLibraryLoader()
        library.load()

        self.assertEqual(providers.list_provider_ids(), ("echo-basic", "upper-ops"))
        self.assertEqual(personas.list_persona_ids(), ("analyst-core", "operator-guard"))

        provider_selection = providers.select_provider(
            required_model="upper-v1",
            require_streaming=True,
            persona_id="analyst",
            governance_envelope="strict",
        )
        self.assertEqual(provider_selection, "upper-ops")

        persona_selection = personas.select_persona(
            required_decision_style="deliberative",
            governance_envelope="strict",
            provider_id="upper-ops",
        )
        self.assertEqual(persona_selection, "analyst-core")

        rendered_template_1 = library.render_template(
            "two_stage_handoff",
            {"scena_name": "GalleryTemplate", "source_mode": "expand"},
        )
        rendered_template_2 = library.render_template(
            "two_stage_handoff",
            {"scena_name": "GalleryTemplate", "source_mode": "expand"},
        )
        self.assertEqual(rendered_template_1, rendered_template_2)

        rendered_macro_1 = library.render_macro("strict_guard_check", {"scena_name": "GalleryMacro"})
        rendered_macro_2 = library.render_macro("strict_guard_check", {"scena_name": "GalleryMacro"})
        self.assertEqual(rendered_macro_1, rendered_macro_2)

    def test_lsp_example_and_docs_site_gallery_page_are_deterministic(self) -> None:
        lsp_source = (self.root / "ensemble/examples/lsp/lsp_editor_workflow/source.chord").read_text(
            encoding="utf-8"
        )
        uri = "file:///workspace/x107-lsp-workflow.chord"
        server = ChoraisLSPServer()
        server.did_open(uri, lsp_source)

        hover1 = server.hover(uri, line=14, character=10)
        hover2 = server.hover(uri, line=14, character=10)
        self.assertEqual(hover1, hover2)

        defs1 = server.definition(uri, line=16, character=10)
        defs2 = server.definition(uri, line=16, character=10)
        self.assertEqual(defs1, defs2)

        completions1 = server.completions(uri, line=0, character=0)
        completions2 = server.completions(uri, line=0, character=0)
        self.assertEqual(completions1, completions2)

        doc_symbols = server.document_symbols(uri)
        workspace_symbols = server.workspace_symbols(query="provider")
        self.assertTrue(doc_symbols)
        self.assertTrue(workspace_symbols)

        with tempfile.TemporaryDirectory() as out1, tempfile.TemporaryDirectory() as out2:
            build_a = build_site(project_root=self.root, output_dir=Path(out1))
            build_b = build_site(project_root=self.root, output_dir=Path(out2))

            gallery_a = (Path(out1) / "x10" / "example-gallery" / "index.html").read_text(encoding="utf-8")
            gallery_b = (Path(out2) / "x10" / "example-gallery" / "index.html").read_text(encoding="utf-8")

            self.assertEqual(build_a["digest"], build_b["digest"])
            self.assertEqual(digest(gallery_a), digest(gallery_b))
            self.assertIn("Chorais Example Gallery", gallery_a)
            self.assertIn("/x10/chord-example-cli-workflow/", gallery_a)


if __name__ == "__main__":
    unittest.main()
