from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ensemble.docs.site_builder import build_site


def _digest_dir(path: Path) -> str:
    digest = hashlib.sha256()
    files = sorted((item for item in path.rglob("*") if item.is_file()), key=lambda item: item.as_posix())
    for file_path in files:
        digest.update(file_path.relative_to(path).as_posix().encode("utf-8"))
        digest.update(file_path.read_bytes())
    return digest.hexdigest()


class TestDocsSiteGoldenX106(unittest.TestCase):
    def test_deterministic_build_output(self) -> None:
        root = Path(__file__).resolve().parents[3]

        with tempfile.TemporaryDirectory() as first_dir, tempfile.TemporaryDirectory() as second_dir:
            first = build_site(project_root=root, output_dir=Path(first_dir))
            second = build_site(project_root=root, output_dir=Path(second_dir))

            self.assertEqual(first["versions"], ["xm8", "x10"])
            self.assertEqual(first["digest"], second["digest"])
            self.assertEqual(_digest_dir(Path(first_dir)), _digest_dir(Path(second_dir)))

    def test_navigation_and_versioned_urls(self) -> None:
        root = Path(__file__).resolve().parents[3]

        with tempfile.TemporaryDirectory() as out_dir:
            build_site(project_root=root, output_dir=Path(out_dir))

            index_html = (Path(out_dir) / "index.html").read_text(encoding="utf-8")
            self.assertIn("/xm8/chord-language-spec/", index_html)
            self.assertIn("/x10/chord-lsp-server/", index_html)
            self.assertIn("/x10/example-gallery/", index_html)

            nav_page = (Path(out_dir) / "x10" / "chord-lsp-server" / "index.html").read_text(encoding="utf-8")
            self.assertIn("/x10/chord-cli-extensions/", nav_page)

    def test_search_index_is_deterministic_and_cross_version(self) -> None:
        root = Path(__file__).resolve().parents[3]

        with tempfile.TemporaryDirectory() as out_dir:
            build_site(project_root=root, output_dir=Path(out_dir))
            payload = json.loads((Path(out_dir) / "search-index.json").read_text(encoding="utf-8"))

            self.assertIn("pages", payload)
            self.assertIn("terms", payload)
            page_urls = [item["url"] for item in payload["pages"]]
            self.assertIn("/xm8/chord-cli/", page_urls)
            self.assertIn("/x10/chord-provider-registry/", page_urls)


if __name__ == "__main__":
    unittest.main()
