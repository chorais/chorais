import tempfile
import unittest
from pathlib import Path

from chord.stdlib.loader import StandardLibraryStructureError, validate_standard_library_structure


def _mkdir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


class TestStdlibStructureValidation(unittest.TestCase):
    def test_rejects_personas_clusters_misplacement(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "standard_library"
            _mkdir(root / "personas" / "clusters")
            _mkdir(root / "clusters")

            with self.assertRaises(StandardLibraryStructureError) as ctx:
                validate_standard_library_structure(root)

            self.assertTrue(any("personas/clusters" in issue.path.replace('\\\\', '/') for issue in ctx.exception.issues))

    def test_rejects_clusters_core_misplacement(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "standard_library"
            _mkdir(root / "personas" / "core")
            _mkdir(root / "clusters" / "core")

            with self.assertRaises(StandardLibraryStructureError) as ctx:
                validate_standard_library_structure(root)

            self.assertTrue(any("clusters/core" in issue.path.replace('\\\\', '/') for issue in ctx.exception.issues))

    def test_rejects_unknown_top_level_category(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "standard_library"
            _mkdir(root / "personas" / "core")
            _mkdir(root / "clusters")
            _mkdir(root / "rogue")

            with self.assertRaises(StandardLibraryStructureError) as ctx:
                validate_standard_library_structure(root)

            self.assertTrue(any(issue.code == "stdlib.structure.unknown_top_level" for issue in ctx.exception.issues))

    def test_accepts_canonical_structure_with_reserved_categories(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "standard_library"
            _mkdir(root / "personas" / "core")
            _mkdir(root / "personas" / "specialists")
            _mkdir(root / "personas" / "adversarial")
            _mkdir(root / "clusters")
            _mkdir(root / "assemblies")
            _mkdir(root / "pipes")
            _mkdir(root / "tools")
            _mkdir(root / "memory")
            _mkdir(root / "templates")

            validate_standard_library_structure(root)
