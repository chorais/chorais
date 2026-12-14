"""WS-1 CS-P2 canonical YAML plugin-manifest loader conformance tests.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §6 (A2)
and CS-P2 of the ratified CS-B certified-surface grant. The loader feeds the
existing canonical ``admit_plugin`` pipeline unchanged and grants no execution
authority; these tests pin that boundary plus the D9 manifest-agreement leg
(exact-match, fail-closed, no normalisation).
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from chorais.execution.plugin_admission import (
    InMemoryPluginRegistrySink,
    admit_plugin,
    plugin_origin_from_metadata,
)
from chorais.execution.plugin_manifest_contract import PluginManifest
from chorais.execution.plugin_manifest_loader import (
    PluginManifestLoadError,
    PluginManifestVersionAgreementError,
    enforce_manifest_version_agreement,
    load_plugin_manifest,
)

MINIMAL_YAML = """\
name: probe
version: 0.1.0
namespace: plugins
"""

FULL_YAML = """\
name: probe
version: 0.1.0
namespace: plugins
metadata:
  provenance: probe-side
declarations:
  schemas: reserved
registrations:
  - name: probe.provider
    category: providers
    payload:
      adapter: probe.adapter:ProbeProviderAdapter
distribution:
  distribution_id: dist:chorais-probe
"""


def _write(tmp: str, text: str) -> Path:
    path = Path(tmp) / "plugin_manifest.yaml"
    path.write_text(text, encoding="utf-8")
    return path


class TestLoadPluginManifest(unittest.TestCase):
    def test_minimal_manifest_loads(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            manifest = load_plugin_manifest(_write(tmp, MINIMAL_YAML))
        self.assertEqual((manifest.name, manifest.version, manifest.namespace), ("probe", "0.1.0", "plugins"))
        self.assertEqual(manifest.registrations, ())
        self.assertEqual(manifest.metadata, {})

    def test_full_manifest_loads_registrations_as_tuple(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            manifest = load_plugin_manifest(_write(tmp, FULL_YAML))
        self.assertEqual(len(manifest.registrations), 1)
        self.assertEqual(manifest.registrations[0]["name"], "probe.provider")
        self.assertEqual(manifest.registrations[0]["category"], "providers")
        self.assertEqual(manifest.distribution["distribution_id"], "dist:chorais-probe")
        self.assertEqual(manifest.metadata["provenance"], "probe-side")

    def test_missing_required_key_fails_loud(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(PluginManifestLoadError) as ctx:
                load_plugin_manifest(_write(tmp, "name: probe\nversion: 0.1.0\n"))
        self.assertIn("namespace", str(ctx.exception))

    def test_unknown_top_level_key_fails_loud(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(PluginManifestLoadError) as ctx:
                load_plugin_manifest(_write(tmp, MINIMAL_YAML + "registraions: []\n"))
        self.assertIn("registraions", str(ctx.exception))
        self.assertIn("EBC-1A", str(ctx.exception))

    def test_non_mapping_document_fails_loud(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(PluginManifestLoadError) as ctx:
                load_plugin_manifest(_write(tmp, "- a\n- b\n"))
        self.assertIn("mapping", str(ctx.exception))

    def test_invalid_yaml_fails_loud(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(PluginManifestLoadError) as ctx:
                load_plugin_manifest(_write(tmp, "name: [unclosed\n"))
        self.assertIn("valid YAML", str(ctx.exception))

    def test_unreadable_manifest_fails_loud(self) -> None:
        with self.assertRaises(PluginManifestLoadError) as ctx:
            load_plugin_manifest(Path("/nonexistent/chorais/plugin_manifest.yaml"))
        self.assertIn("unreadable", str(ctx.exception))

    def test_non_string_version_is_not_coerced(self) -> None:
        # YAML `version: 1.0` parses as a float; normalising it to the string
        # "1.0" would violate exact-match versioning (D9). It must fail loud.
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(PluginManifestLoadError) as ctx:
                load_plugin_manifest(_write(tmp, "name: probe\nversion: 1.0\nnamespace: plugins\n"))
        self.assertIn("non-empty string", str(ctx.exception))
        self.assertIn("float", str(ctx.exception))

    def test_empty_identity_value_fails_loud(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(PluginManifestLoadError) as ctx:
                load_plugin_manifest(_write(tmp, "name: probe\nversion: \"\"\nnamespace: plugins\n"))
        self.assertIn("version", str(ctx.exception))

    def test_non_mapping_optional_field_fails_loud(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(PluginManifestLoadError) as ctx:
                load_plugin_manifest(_write(tmp, MINIMAL_YAML + "metadata: oops\n"))
        self.assertIn("metadata", str(ctx.exception))

    def test_non_mapping_registration_item_fails_loud(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(PluginManifestLoadError) as ctx:
                load_plugin_manifest(_write(tmp, MINIMAL_YAML + "registrations:\n  - just-a-string\n"))
        self.assertIn("registration #0", str(ctx.exception))


class TestManifestVersionAgreement(unittest.TestCase):
    def _manifest(self, name: str = "probe", version: str = "0.1.0") -> PluginManifest:
        return PluginManifest(name=name, version=version, namespace="plugins")

    def test_agreement_passes_when_all_three_legs_match(self) -> None:
        enforce_manifest_version_agreement(
            self._manifest(),
            entry_point_name="probe@0.1.0",
            distribution_version="0.1.0",
        )

    def test_manifest_version_disagreement_fails_closed(self) -> None:
        with self.assertRaises(PluginManifestVersionAgreementError) as ctx:
            enforce_manifest_version_agreement(
                self._manifest(version="0.1.1"),
                entry_point_name="probe@0.1.0",
                distribution_version="0.1.0",
            )
        self.assertIn("0.1.1", str(ctx.exception))
        self.assertIn("0.1.0", str(ctx.exception))

    def test_manifest_name_disagreement_fails_closed(self) -> None:
        with self.assertRaises(PluginManifestVersionAgreementError) as ctx:
            enforce_manifest_version_agreement(
                self._manifest(name="other"),
                entry_point_name="probe@0.1.0",
                distribution_version="0.1.0",
            )
        self.assertIn("manifest name", str(ctx.exception))

    def test_distribution_version_disagreement_fails_closed(self) -> None:
        with self.assertRaises(PluginManifestVersionAgreementError) as ctx:
            enforce_manifest_version_agreement(
                self._manifest(),
                entry_point_name="probe@0.1.0",
                distribution_version="0.2.0",
            )
        self.assertIn("distribution version", str(ctx.exception))

    def test_missing_distribution_version_fails_closed(self) -> None:
        with self.assertRaises(PluginManifestVersionAgreementError) as ctx:
            enforce_manifest_version_agreement(
                self._manifest(),
                entry_point_name="probe@0.1.0",
                distribution_version="",
            )
        self.assertIn("distribution", str(ctx.exception))

    def test_versionless_entry_point_name_fails_closed(self) -> None:
        with self.assertRaises(PluginManifestVersionAgreementError) as ctx:
            enforce_manifest_version_agreement(
                self._manifest(),
                entry_point_name="probe",
                distribution_version="0.1.0",
            )
        self.assertIn("Name@Version", str(ctx.exception))


class TestLoaderFeedsCanonicalAdmission(unittest.TestCase):
    """CS-P2 boundary: the loader output feeds ``admit_plugin`` unchanged."""

    def test_loaded_manifest_admits_through_canonical_pipeline(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            manifest = load_plugin_manifest(_write(tmp, FULL_YAML))
        enforce_manifest_version_agreement(
            manifest,
            entry_point_name="probe@0.1.0",
            distribution_version="0.1.0",
        )
        sink = InMemoryPluginRegistrySink()
        outcome = admit_plugin(manifest, sink)

        self.assertTrue(outcome.admitted)
        self.assertEqual(outcome.plugin_identity, "probe@0.1.0")
        self.assertEqual(len(outcome.registry_object_addresses), 1)
        entry = sink.get(outcome.registry_object_addresses[0])
        assert entry is not None
        # §6.7: registrations inherit the plugin version — no independent one.
        self.assertEqual(entry.version, "0.1.0")
        origin = plugin_origin_from_metadata(entry.metadata_extensions)
        self.assertEqual(origin.plugin_version, "0.1.0")
        self.assertEqual(origin.namespace, "plugins")

    def test_disagreeing_manifest_is_refused_before_registration(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            manifest = load_plugin_manifest(_write(tmp, FULL_YAML))
        sink = InMemoryPluginRegistrySink()
        with self.assertRaises(PluginManifestVersionAgreementError):
            enforce_manifest_version_agreement(
                manifest,
                entry_point_name="probe@0.1.0",
                distribution_version="9.9.9",
            )
        self.assertEqual(sink.objects(), ())


if __name__ == "__main__":
    unittest.main()
