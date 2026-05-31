from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from ensemble.docs.site_builder import build_site
from ensemble.examples.gallery import load_gallery_index
from ensemble.cli.onboard import run_onboarding


class TestEnsembleConsolidationDarkX10N(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[3]

    def test_invalid_gallery_index_path_fails(self) -> None:
        with self.assertRaises(FileNotFoundError):
            load_gallery_index(project_root=self.root, index_path=self.root / "ensemble/examples/missing-index.json")

    def test_missing_module_import_fails(self) -> None:
        with self.assertRaises(ModuleNotFoundError):
            __import__("ensemble.missing_surface")

    def test_invalid_onboarding_example_fails(self) -> None:
        with self.assertRaises(ValueError):
            run_onboarding(example="does_not_exist", show_commands=False)

    def test_docs_builder_missing_template_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            bundles = root / "bundles"
            templates = root / "templates"
            source = root / "docs"

            (bundles / "x").mkdir(parents=True, exist_ok=True)
            templates.mkdir(parents=True, exist_ok=True)
            source.mkdir(parents=True, exist_ok=True)

            (templates / "base.html").write_text("{{title}}{{nav}}{{content}}", encoding="utf-8")
            (templates / "index.html").write_text("{{index_body}}", encoding="utf-8")
            (templates / "search.html").write_text("{{search_body}}", encoding="utf-8")
            (source / "a.md").write_text("# A", encoding="utf-8")

            (bundles / "x" / "bundle.json").write_text(
                "{\n"
                "  \"version\": \"x\",\n"
                "  \"label\": \"X\",\n"
                "  \"docs\": [{\"slug\": \"a\", \"title\": \"A\", \"source_path\": \"docs/a.md\"}]\n"
                "}\n",
                encoding="utf-8",
            )

            with self.assertRaises(ValueError):
                build_site(project_root=root, bundles_dir=bundles, templates_dir=templates, output_dir=root / "site")

    def test_non_deterministic_ordering_attempt_sorted(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            examples = root / "ensemble" / "examples"
            examples.mkdir(parents=True, exist_ok=True)

            (examples / "one.json").write_text(
                '{"example_id":"x.b","domain":"d","order":2,"title":"B","description":"B","tags":["b"],"source":"ensemble/examples/b.chord","docs_page":"fugue_docs/specs/chord/chord-onboarding.md"}',
                encoding="utf-8",
            )
            (examples / "two.json").write_text(
                '{"example_id":"x.a","domain":"d","order":1,"title":"A","description":"A","tags":["a"],"source":"ensemble/examples/a.chord","docs_page":"fugue_docs/specs/chord/chord-onboarding.md"}',
                encoding="utf-8",
            )
            (root / "ensemble" / "examples" / "a.chord").write_text("scena > A@1.0.0 { stage S {} run { chorus: C@1.0 } }", encoding="utf-8")
            (root / "ensemble" / "examples" / "b.chord").write_text("scena > B@1.0.0 { stage S {} run { chorus: C@1.0 } }", encoding="utf-8")
            (root / "fugue_docs" / "specs" / "chord").mkdir(parents=True, exist_ok=True)
            (root / "fugue_docs" / "specs" / "chord" / "chord-onboarding.md").write_text("# ok", encoding="utf-8")

            (examples / "index.json").write_text(
                "{\n"
                "  \"schema_version\": \"x10.examples.gallery.v1\",\n"
                "  \"gallery_id\": \"g\",\n"
                "  \"version\": \"x10n\",\n"
                "  \"title\": \"t\",\n"
                "  \"description\": \"d\",\n"
                "  \"domains\": [{\"domain\": \"d\", \"title\": \"D\", \"order\": 1, \"examples\": [{\"example_id\": \"x.b\", \"order\": 2, \"path\": \"ensemble/examples/one.json\"}, {\"example_id\": \"x.a\", \"order\": 1, \"path\": \"ensemble/examples/two.json\"}]}]\n"
                "}\n",
                encoding="utf-8",
            )

            gallery = load_gallery_index(project_root=root)
            ids = [item.example_id for item in gallery.all_examples()]
            self.assertEqual(ids, ["x.a", "x.b"])


if __name__ == "__main__":
    unittest.main()
