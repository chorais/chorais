from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ensemble.docs.site_builder import build_site


class TestDocsSiteDarkX106(unittest.TestCase):
    def test_missing_bundle_metadata_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            bundles = root / "bundles"
            templates = root / "templates"
            source = root / "docs"
            out = root / "site"

            (bundles / "x").mkdir(parents=True, exist_ok=True)
            (templates).mkdir(parents=True, exist_ok=True)
            source.mkdir(parents=True, exist_ok=True)

            (templates / "base.html").write_text("{{title}}{{nav}}{{content}}", encoding="utf-8")
            (templates / "page.html").write_text("{{page_title}}{{page_body}}", encoding="utf-8")
            (templates / "index.html").write_text("{{index_body}}", encoding="utf-8")
            (templates / "search.html").write_text("{{search_body}}", encoding="utf-8")

            (bundles / "x" / "bundle.json").write_text(
                json.dumps({"label": "Missing Version", "docs": []}, indent=2),
                encoding="utf-8",
            )

            with self.assertRaises(ValueError):
                build_site(project_root=root, bundles_dir=bundles, templates_dir=templates, output_dir=out)

    def test_invalid_markdown_link_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            bundles = root / "bundles"
            templates = root / "templates"
            source = root / "docs"
            out = root / "site"

            (bundles / "x").mkdir(parents=True, exist_ok=True)
            templates.mkdir(parents=True, exist_ok=True)
            source.mkdir(parents=True, exist_ok=True)

            (templates / "base.html").write_text("{{title}}{{nav}}{{content}}", encoding="utf-8")
            (templates / "page.html").write_text("{{page_title}}{{page_body}}", encoding="utf-8")
            (templates / "index.html").write_text("{{index_body}}", encoding="utf-8")
            (templates / "search.html").write_text("{{search_body}}", encoding="utf-8")

            (source / "a.md").write_text("# A\nSee [missing](./missing.md)", encoding="utf-8")

            (bundles / "x" / "bundle.json").write_text(
                json.dumps(
                    {
                        "version": "x",
                        "label": "X",
                        "docs": [
                            {"slug": "a", "title": "A", "source_path": "docs/a.md"}
                        ],
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )

            with self.assertRaises(ValueError):
                build_site(project_root=root, bundles_dir=bundles, templates_dir=templates, output_dir=out)

    def test_malformed_markdown_unterminated_code_fence_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            bundles = root / "bundles"
            templates = root / "templates"
            source = root / "docs"
            out = root / "site"

            (bundles / "x").mkdir(parents=True, exist_ok=True)
            templates.mkdir(parents=True, exist_ok=True)
            source.mkdir(parents=True, exist_ok=True)

            (templates / "base.html").write_text("{{title}}{{nav}}{{content}}", encoding="utf-8")
            (templates / "page.html").write_text("{{page_title}}{{page_body}}", encoding="utf-8")
            (templates / "index.html").write_text("{{index_body}}", encoding="utf-8")
            (templates / "search.html").write_text("{{search_body}}", encoding="utf-8")

            (source / "a.md").write_text("# A\n```\nunterminated", encoding="utf-8")

            (bundles / "x" / "bundle.json").write_text(
                json.dumps(
                    {
                        "version": "x",
                        "label": "X",
                        "docs": [
                            {"slug": "a", "title": "A", "source_path": "docs/a.md"}
                        ],
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )

            with self.assertRaises(ValueError):
                build_site(project_root=root, bundles_dir=bundles, templates_dir=templates, output_dir=out)

    def test_non_deterministic_ordering_attempt_sorted(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            bundles = root / "bundles"
            templates = root / "templates"
            source = root / "docs"
            out = root / "site"

            (bundles / "x").mkdir(parents=True, exist_ok=True)
            templates.mkdir(parents=True, exist_ok=True)
            source.mkdir(parents=True, exist_ok=True)

            (templates / "base.html").write_text("{{title}}{{nav}}{{content}}", encoding="utf-8")
            (templates / "page.html").write_text("{{page_title}}{{page_body}}", encoding="utf-8")
            (templates / "index.html").write_text("{{index_body}}", encoding="utf-8")
            (templates / "search.html").write_text("{{search_body}}", encoding="utf-8")

            (source / "a.md").write_text("# A", encoding="utf-8")
            (source / "b.md").write_text("# B", encoding="utf-8")

            (bundles / "x" / "bundle.json").write_text(
                json.dumps(
                    {
                        "version": "x",
                        "label": "X",
                        "docs": [
                            {"slug": "b", "title": "B", "source_path": "docs/b.md"},
                            {"slug": "a", "title": "A", "source_path": "docs/a.md"}
                        ],
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )

            build_site(project_root=root, bundles_dir=bundles, templates_dir=templates, output_dir=out)
            index = (out / "index.html").read_text(encoding="utf-8")
            self.assertLess(index.find("/x/a/"), index.find("/x/b/"))


if __name__ == "__main__":
    unittest.main()
