from __future__ import annotations

from pathlib import Path
import tomllib
import unittest


class TestPackagingMetadataX14(unittest.TestCase):
    def test_project_readme_exists(self) -> None:
        root = Path(__file__).resolve().parents[2]
        pyproject = root / "pyproject.toml"
        parsed = tomllib.loads(pyproject.read_text(encoding="utf-8"))
        readme = parsed["project"]["readme"]
        self.assertIsInstance(readme, str)
        self.assertTrue((root / readme).is_file(), msg=f"Missing project.readme target: {readme}")


if __name__ == "__main__":
    unittest.main()
