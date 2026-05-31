from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from chorais.cli.exec_scena import validate_chord_transport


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

scena > Sample@1.0.0 {
    stage Start {
        tool bootstrap(mode: \"safe\")
    }

    run {
        chorus: Suite@1.0
    }
}
"""


class TestChordValidationGoldenX1110(unittest.TestCase):
    def test_validation_transport_supports_all_surfaces(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "sample.chord"
            path.write_text(_source(), encoding="utf-8")

            persona = validate_chord_transport(surface="persona", file_path=str(path))
            cluster = validate_chord_transport(surface="cluster", file_path=str(path))
            assembly = validate_chord_transport(surface="assembly", file_path=str(path))
            chorus = validate_chord_transport(surface="chorus", file_path=str(path))
            scena = validate_chord_transport(surface="scena", file_path=str(path))
            full_file = validate_chord_transport(surface="file", file_path=str(path))

        for payload in [persona, cluster, assembly, chorus, scena, full_file]:
            self.assertIn("runtime_validation", payload)
            self.assertIn("surface_inventory", payload)
            self.assertIn("diagnostics", payload["runtime_validation"])


if __name__ == "__main__":
    unittest.main()
