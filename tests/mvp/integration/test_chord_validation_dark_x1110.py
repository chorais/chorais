from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from chorais.cli.exec_scena import ChordValidationTransportError, validate_chord_transport


class TestChordValidationDarkX1110(unittest.TestCase):
    def test_missing_file_raises_typed_transport_error(self) -> None:
        with self.assertRaises(ChordValidationTransportError):
            validate_chord_transport(surface="file", file_path="missing-file.chord")

    def test_malformed_source_for_surface_raises_typed_transport_error(self) -> None:
        malformed = "scena > Broken@1.0.0 { stage Start { tool bootstrap(mode: \"safe\") }"
        with self.assertRaises(ChordValidationTransportError):
            validate_chord_transport(surface="persona", uri="file:///workspace/broken.chord", text=malformed)

    def test_unsupported_surface_raises_typed_transport_error(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "only_scena.chord"
            path.write_text(
                """profile chorais@1.0 { posture: \"chorais@1.0.0\" compatibility: { postures [\"chorais@1.0.0\"] } }\n"
                "scena > Only@1.0.0 { stage Start { tool bootstrap(mode: \"safe\") } }\n""",
                encoding="utf-8",
            )
            with self.assertRaises(ChordValidationTransportError):
                validate_chord_transport(surface="unsupported-surface", file_path=str(path))


if __name__ == "__main__":
    unittest.main()
