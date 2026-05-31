from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ensemble.scena_library import ScenaLibraryLoader, ScenaLibraryValidationError


class TestScenaLibraryDarkX103(unittest.TestCase):
    def _write_library(self, root: Path, bundle_name: str, payload: dict) -> None:
        target = root / bundle_name
        target.mkdir(parents=True, exist_ok=True)
        (target / "library.json").write_text(
            json.dumps(payload, sort_keys=True, indent=2),
            encoding="utf-8",
        )

    def _valid_payload(self, library_id: str = "library-a") -> dict:
        return {
            "schema_version": "x10.scena.library.v1",
            "library_id": library_id,
            "version": "1.0.0",
            "metadata": {"author": "tests"},
            "templates": [
                {
                    "template_id": "template-a",
                    "description": "Template A",
                    "expansion_metadata": {"kind": "data-only"},
                    "scena_compatibility": {"pipeline": "xm3-frozen"},
                    "deterministic_lowering_guarantees": ["stable-order"],
                    "parameter_schema": [
                        {"name": "scena_name", "type": "string", "required": True}
                    ],
                    "scena_source": "profile chorais@1.0 {\\n  posture: \"chorais@1.0.0\"\\n  compatibility: { postures [\"chorais@1.0.0\"] }\\n}\\n\\nassembly Main@1.0 {}\\n\\nchorus > Suite@1.0 {\\n  assemblies {\\n    main Main@1.0\\n  }\\n}\\n\\nscena > ${scena_name}@1.0.0 {\\n  stage Start {\\n    tool bootstrap(mode: \"safe\")\\n  }\\n\\n  run {\\n    chorus: Suite@1.0\\n  }\\n}\\n"
                }
            ],
            "macros": [
                {
                    "macro_id": "macro-a",
                    "description": "Macro A",
                    "template_id": "template-a",
                    "parameter_schema": [
                        {"name": "scena_name", "type": "string", "required": True}
                    ],
                    "expansion_mapping": {"tool_mode": "safe"}
                }
            ]
        }

    def test_malformed_template_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            payload = self._valid_payload()
            payload["templates"][0].pop("template_id")
            self._write_library(root, "bad_template", payload)

            registry = ScenaLibraryLoader(bundle_roots=[root])
            with self.assertRaises(ScenaLibraryValidationError):
                registry.load()

    def test_invalid_macro_parameters(self) -> None:
        registry = ScenaLibraryLoader()
        registry.load()

        with self.assertRaises(ScenaLibraryValidationError):
            registry.render_macro("quickstart_bootstrap", {})

    def test_incompatible_scena_shapes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            payload = self._valid_payload()
            payload["templates"][0]["scena_source"] = "profile chorais@1.0 {}"
            self._write_library(root, "bad_shape", payload)

            registry = ScenaLibraryLoader(bundle_roots=[root])
            with self.assertRaises(ScenaLibraryValidationError):
                registry.load()

    def test_invalid_registry_entries(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            first = self._valid_payload(library_id="same-id")
            second = self._valid_payload(library_id="same-id")
            second["version"] = "1.0.1"
            self._write_library(root, "a", first)
            self._write_library(root, "b", second)

            registry = ScenaLibraryLoader(bundle_roots=[root])
            with self.assertRaises(ScenaLibraryValidationError):
                registry.load()

    def test_non_deterministic_expansion_attempt(self) -> None:
        registry = ScenaLibraryLoader()
        registry.load()

        with self.assertRaises(ScenaLibraryValidationError):
            registry.render_template(
                "single_stage_bootstrap",
                {"scena_name": "${RANDOM}", "tool_mode": "safe"},
            )


if __name__ == "__main__":
    unittest.main()
