from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ensemble.personas import PersonaBundleLoader
from ensemble.personas.schema import PersonaBundleValidationError


class TestPersonaDarkX102(unittest.TestCase):
    def _write_bundle(self, root: Path, bundle_name: str, payload: dict) -> None:
        target = root / bundle_name
        target.mkdir(parents=True, exist_ok=True)
        (target / "persona.json").write_text(
            json.dumps(payload, sort_keys=True, indent=2),
            encoding="utf-8",
        )

    def _valid_payload(self, persona_id: str = "persona-a") -> dict:
        return {
            "schema_version": "x10.persona.v1",
            "persona_id": persona_id,
            "description": "Persona A",
            "version": "1.0.0",
            "metadata": {"author": "tests", "tags": ["test"]},
            "capabilities": {
                "decision_styles": ["deliberative"],
                "tool_affinities": ["registry"],
                "interaction_modes": ["concise"],
                "metadata": {"family": "test"},
            },
            "governance_compatibility": {"supported_envelopes": ["strict"]},
            "provider_compatibility": {"supported_providers": ["upper-ops"]},
            "adapter": {
                "entrypoint": "ensemble.personas.adapters:AnalystPersonaAdapter",
                "metadata": {"adapter_id": "a"},
            },
        }

    def test_malformed_persona_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            payload = self._valid_payload()
            payload.pop("schema_version")
            self._write_bundle(root, "bad_meta", payload)

            registry = PersonaBundleLoader(bundle_roots=[root])
            with self.assertRaises(PersonaBundleValidationError):
                registry.load()

    def test_missing_capability_declarations(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            payload = self._valid_payload()
            payload["capabilities"].pop("decision_styles")
            self._write_bundle(root, "missing_caps", payload)

            registry = PersonaBundleLoader(bundle_roots=[root])
            with self.assertRaises(PersonaBundleValidationError):
                registry.load()

    def test_incompatible_governance_envelopes(self) -> None:
        registry = PersonaBundleLoader()
        registry.load()

        with self.assertRaises(PersonaBundleValidationError):
            registry.select_persona(governance_envelope="unknown-envelope")

    def test_incompatible_provider_compatibility(self) -> None:
        registry = PersonaBundleLoader()
        registry.load()

        with self.assertRaises(PersonaBundleValidationError):
            registry.select_persona(provider_id="provider-not-supported")

    def test_invalid_adapter_references(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            payload = self._valid_payload()
            payload["adapter"]["entrypoint"] = "missing.module:MissingAdapter"
            self._write_bundle(root, "bad_adapter", payload)

            registry = PersonaBundleLoader(bundle_roots=[root])
            registry.load()
            with self.assertRaises(PersonaBundleValidationError):
                registry.load_adapter("persona-a")

    def test_invalid_registry_entries_duplicate_persona_ids(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            first = self._valid_payload(persona_id="same-id")
            second = self._valid_payload(persona_id="same-id")
            second["description"] = "Persona B"

            self._write_bundle(root, "bundle_a", first)
            self._write_bundle(root, "bundle_b", second)

            registry = PersonaBundleLoader(bundle_roots=[root])
            with self.assertRaises(PersonaBundleValidationError):
                registry.load()


if __name__ == "__main__":
    unittest.main()
