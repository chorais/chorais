from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ensemble.providers import ProviderBundleLoader
from ensemble.providers.schema import ProviderBundleValidationError


class TestProviderDarkX101(unittest.TestCase):
    def _write_bundle(self, root: Path, bundle_name: str, payload: dict) -> None:
        target = root / bundle_name
        target.mkdir(parents=True, exist_ok=True)
        (target / "provider.json").write_text(
            json.dumps(payload, sort_keys=True, indent=2),
            encoding="utf-8",
        )

    def _valid_payload(self, provider_id: str = "provider-a") -> dict:
        return {
            "schema_version": "x10.provider.v1",
            "provider_id": provider_id,
            "display_name": "Provider A",
            "version": "1.0.0",
            "metadata": {"owner": "tests"},
            "capabilities": {
                "supports_streaming": False,
                "supports_batch": False,
                "supports_tools": False,
                "supports_vision": False,
                "supported_models": ["model-a"],
                "metadata": {"family": "test"},
            },
            "persona_compatibility": {"allowed_personas": ["analyst"]},
            "governance_compatibility": {"supported_envelopes": ["strict"]},
            "adapter": {
                "entrypoint": "ensemble.providers.adapters:EchoProviderAdapter",
                "metadata": {"adapter_id": "a"},
            },
        }

    def test_malformed_provider_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            payload = self._valid_payload()
            payload.pop("schema_version")
            self._write_bundle(root, "bad_meta", payload)

            registry = ProviderBundleLoader(bundle_roots=[root])
            with self.assertRaises(ProviderBundleValidationError):
                registry.load()

    def test_missing_capability_declarations(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            payload = self._valid_payload()
            payload["capabilities"].pop("supported_models")
            self._write_bundle(root, "missing_caps", payload)

            registry = ProviderBundleLoader(bundle_roots=[root])
            with self.assertRaises(ProviderBundleValidationError):
                registry.load()

    def test_incompatible_persona_declarations(self) -> None:
        registry = ProviderBundleLoader()
        registry.load()

        with self.assertRaises(ProviderBundleValidationError):
            registry.select_provider(persona_id="nonexistent-persona")

    def test_incompatible_governance_envelopes(self) -> None:
        registry = ProviderBundleLoader()
        registry.load()

        with self.assertRaises(ProviderBundleValidationError):
            registry.select_provider(governance_envelope="unknown-envelope")

    def test_invalid_adapter_references(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            payload = self._valid_payload()
            payload["adapter"]["entrypoint"] = "missing.module:MissingAdapter"
            self._write_bundle(root, "bad_adapter", payload)

            registry = ProviderBundleLoader(bundle_roots=[root])
            registry.load()
            with self.assertRaises(ProviderBundleValidationError):
                registry.load_adapter("provider-a")

    def test_invalid_registry_entries_duplicate_provider_ids(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            first = self._valid_payload(provider_id="same-id")
            second = self._valid_payload(provider_id="same-id")
            second["display_name"] = "Provider B"

            self._write_bundle(root, "bundle_a", first)
            self._write_bundle(root, "bundle_b", second)

            registry = ProviderBundleLoader(bundle_roots=[root])
            with self.assertRaises(ProviderBundleValidationError):
                registry.load()


if __name__ == "__main__":
    unittest.main()
