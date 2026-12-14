"""CS-P1 × CS-P2 × A-1 integration: the packaged probe manifest admits canonically.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §6 (A1/A2).
Demonstrates that the ``chorais-probe`` distribution's packaged
``plugin_manifest.yaml`` loads through the canonical CS-P2 loader, agrees
exactly with the A-1 three-source version carrier (D9), and admits through
the canonical admission substrate (``admit_plugin``) unchanged — with
fail-closed negatives for every agreement leg.
"""

from __future__ import annotations

import unittest
from pathlib import Path

from chorais.core_identity import split_name_and_version
from chorais.execution.plugin_admission import (
    InMemoryPluginRegistrySink,
    PLUGIN_ORIGIN_METADATA_KEY,
    admit_plugin,
)
from chorais.execution.plugin_manifest_loader import (
    PluginManifestVersionAgreementError,
    enforce_manifest_version_agreement,
    load_plugin_manifest,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_MANIFEST = REPO_ROOT / "distributions" / "chorais-probe" / "src" / "chorais_probe" / "plugin_manifest.yaml"

ENTRY_POINT_NAME = "probe@0.1.0"
DISTRIBUTION_VERSION = "0.1.0"


class TestProbeManifestAdmission(unittest.TestCase):
    def setUp(self):
        self.manifest = load_plugin_manifest(PROBE_MANIFEST)

    def test_manifest_identity_matches_the_declared_entry_point(self):
        base, version = split_name_and_version(ENTRY_POINT_NAME)
        self.assertEqual((self.manifest.name, self.manifest.version), (base, version))
        self.assertEqual(DISTRIBUTION_VERSION, version)

    def test_manifest_declares_the_plugins_namespace(self):
        self.assertEqual(self.manifest.namespace, "plugins")

    def test_manifest_declares_one_provider_registration(self):
        self.assertEqual(len(self.manifest.registrations), 1)
        registration = self.manifest.registrations[0]
        self.assertEqual(registration["name"], "probe.provider")
        self.assertEqual(registration["category"], "provider")
        payload = registration["payload"]
        self.assertEqual(payload["entry_point_group"], "chorus.providers")
        self.assertEqual(payload["entry_point_name"], ENTRY_POINT_NAME)
        self.assertEqual(payload["adapter"], "chorais_probe.adapter:ProbeProviderAdapter")

    def test_three_source_agreement_passes(self):
        # D9 §3.3 leg: manifest agrees with the validated entry-point identity.
        enforce_manifest_version_agreement(
            self.manifest,
            entry_point_name=ENTRY_POINT_NAME,
            distribution_version=DISTRIBUTION_VERSION,
        )

    def test_admission_succeeds_atomically_with_version_inheritance(self):
        # §12.1/§6.7: canonical admission, plugin version inherited by registrations.
        sink = InMemoryPluginRegistrySink()
        outcome = admit_plugin(self.manifest, sink)
        self.assertTrue(outcome.admitted)
        self.assertEqual(outcome.plugin_identity, "probe@0.1.0")
        self.assertEqual(len(outcome.registry_object_addresses), 1)
        entry = sink.get(outcome.registry_object_addresses[0])
        self.assertIsNotNone(entry)
        self.assertEqual(entry.version, "0.1.0")
        self.assertEqual(entry.namespace, "plugins")
        self.assertEqual(entry.category, "provider")
        origin = entry.metadata_extensions[PLUGIN_ORIGIN_METADATA_KEY]
        self.assertEqual(origin["distribution"], "chorais-probe")
        self.assertEqual(origin["plugin_identity"], "probe@0.1.0")


class TestProbeManifestAgreementNegatives(unittest.TestCase):
    """Every agreement leg fails closed — no normalisation, no aliasing (D9)."""

    def setUp(self):
        self.manifest = load_plugin_manifest(PROBE_MANIFEST)

    def test_manifest_version_disagreement_fails(self):
        with self.assertRaises(PluginManifestVersionAgreementError) as ctx:
            enforce_manifest_version_agreement(
                self.manifest,
                entry_point_name="probe@0.1.1",
                distribution_version=DISTRIBUTION_VERSION,
            )
        self.assertIn("fail-closed exact-match versioning", str(ctx.exception))

    def test_distribution_version_disagreement_fails(self):
        with self.assertRaises(PluginManifestVersionAgreementError):
            enforce_manifest_version_agreement(
                self.manifest,
                entry_point_name=ENTRY_POINT_NAME,
                distribution_version="0.1.1",
            )

    def test_version_normalisation_is_never_applied(self):
        # `1.0` must never be widened to `1.0.0`: 0.1 != 0.1.0 stays a failure.
        with self.assertRaises(PluginManifestVersionAgreementError):
            enforce_manifest_version_agreement(
                self.manifest,
                entry_point_name="probe@0.1",
                distribution_version=DISTRIBUTION_VERSION,
            )

    def test_missing_distribution_leg_fails(self):
        with self.assertRaises(PluginManifestVersionAgreementError):
            enforce_manifest_version_agreement(
                self.manifest,
                entry_point_name=ENTRY_POINT_NAME,
                distribution_version="",
            )


if __name__ == "__main__":
    unittest.main()
