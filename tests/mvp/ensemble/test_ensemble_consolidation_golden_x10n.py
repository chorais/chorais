from __future__ import annotations

import importlib
import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chorais.cli.main import main as cli_main
from ensemble.docs.site_builder import build_site
from ensemble.examples import load_gallery_index
from ensemble.lsp.server import ChoraisLSPServer
from ensemble.cli.onboard import run_onboarding


class TestEnsembleConsolidationGoldenX10N(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[3]

    def test_imports_resolve_for_ensemble_surfaces(self) -> None:
        modules = (
            "ensemble.providers",
            "ensemble.personas",
            "ensemble.scena_library",
            "ensemble.cli",
            "ensemble.lsp",
            "ensemble.docs",
            "ensemble.examples",
            "ensemble.onboarding",
            "ensemble.persona_legacy",
            "ensemble.providers_legacy",
            "ensemble.pipes_legacy",
            "ensemble.ingress_legacy",
            "ensemble.governor_legacy",
            "ensemble.cluster_legacy",
        )
        for module in modules:
            with self.subTest(module=module):
                imported = importlib.import_module(module)
                self.assertIsNotNone(imported)

    def test_docs_site_builds_deterministically(self) -> None:
        with tempfile.TemporaryDirectory() as out1, tempfile.TemporaryDirectory() as out2:
            first = build_site(project_root=self.root, output_dir=Path(out1))
            second = build_site(project_root=self.root, output_dir=Path(out2))
            self.assertEqual(first["digest"], second["digest"])

    def test_example_gallery_and_onboarding_load(self) -> None:
        gallery = load_gallery_index(project_root=self.root)
        self.assertTrue(gallery.all_examples())

        text1 = run_onboarding(example="example1_basic", show_commands=True)
        text2 = run_onboarding(example="example1_basic", show_commands=True)
        self.assertEqual(text1, text2)
        self.assertIn("Curated onboarding examples", text1)

    def test_lsp_workspace_symbols_resolve_deterministically(self) -> None:
        server = ChoraisLSPServer()
        symbols_a = server.workspace_symbols()
        symbols_b = server.workspace_symbols()
        self.assertEqual(symbols_a, symbols_b)
        names = [item["name"] for item in symbols_a]
        self.assertIn("provider:echo-basic", names)

    def test_cli_commands_resolve_deterministically(self) -> None:
        source_path = self.root / "ensemble/examples/cli/cli_pipeline_walkthrough/source.chord"

        out1 = io.StringIO()
        err1 = io.StringIO()
        with redirect_stdout(out1), redirect_stderr(err1):
            code1 = cli_main(["fmt", str(source_path)])

        out2 = io.StringIO()
        err2 = io.StringIO()
        with redirect_stdout(out2), redirect_stderr(err2):
            code2 = cli_main(["fmt", str(source_path)])

        self.assertEqual(code1, 0)
        self.assertEqual(code2, 0)
        self.assertEqual(err1.getvalue(), "")
        self.assertEqual(err2.getvalue(), "")
        self.assertEqual(out1.getvalue(), out2.getvalue())


if __name__ == "__main__":
    unittest.main()
