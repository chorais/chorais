"""WS-1 A-1 three-source version-carrier conformance tests (negative paths).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §3
(A-1 three-source version carrier; D9 ratified via
AUTHORITY-CHORAIS-MVP-ER-PLUGIN-VERSION-CARRIER-01).

Entry-point admission under ADR-0151 fail-closed versioning:

1. The entry-point name encodes ``Name@Version`` — the explicit,
   authoritative version-bearing declaration (§3.1).
2. The supplying distribution's ``EntryPoint.dist.version`` independently
   cross-validates it by exact string equality (§3.2).
3. Any missing, empty or inconsistent version fails closed (§3.4): no
   fabricated version, no default ``1.0``, no silent normalisation
   (``1.0`` is never widened to ``1.0.0``), no identity aliasing, no
   substitution of distribution metadata for an absent declaration.
"""

from __future__ import annotations

import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from chorais.execution.admission import RegistryExtensionLoader
from chorais.registry_errors import RegistryIdentityVersionError


class _StubProvider:
    pass


def _make_ep(name: str, dist_version: str | None = "1.0.0") -> MagicMock:
    ep = MagicMock()
    ep.name = name
    ep.value = "tests.plugins:stub"
    ep.dist = None if dist_version is None else SimpleNamespace(version=dist_version)
    ep.signature_status = "verified"
    ep.signature_authority = "registry-hub"
    ep.signature_revoked = False
    ep.signature_expired = False
    ep.provenance_chain = [{"source": "entry_point", "entry_name": name}]
    ep.load.return_value = _StubProvider
    return ep


class TestVersionCarrierExactMatch(unittest.TestCase):
    def test_exact_match_admits_under_versioned_identity(self) -> None:
        ep = _make_ep("probe@0.1.0", dist_version="0.1.0")

        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.providers" else []
            )
            loader = RegistryExtensionLoader()
            loader.ingest_entry_points()

        self.assertEqual(loader.load_errors, [])
        self.assertIn("probe@0.1.0", loader.providers)
        self.assertIsInstance(loader.providers["probe@0.1.0"], _StubProvider)
        self.assertEqual(loader.entry_point_versions, {"probe@0.1.0": "0.1.0"})

    def test_declared_version_is_not_normalised(self) -> None:
        # 1.0 must never be silently widened to 1.0.0: exact string equality.
        ep = _make_ep("carrier@1.0", dist_version="1.0")

        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.providers" else []
            )
            loader = RegistryExtensionLoader()
            loader.ingest_entry_points()

        self.assertEqual(loader.load_errors, [])
        self.assertIn("carrier@1.0", loader.providers)
        self.assertNotIn("carrier@1.0.0", loader.providers)
        self.assertEqual(loader.entry_point_versions, {"carrier@1.0": "1.0"})


class TestVersionCarrierFailClosed(unittest.TestCase):
    def _assert_refused(
        self,
        ep: MagicMock,
        expected_substrings: tuple[str, ...],
    ) -> None:
        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.providers" else []
            )
            loader = RegistryExtensionLoader()
            loader.ingest_entry_points()

        self.assertEqual(loader.providers, {})
        self.assertEqual(len(loader.load_errors), 1)
        err = loader.load_errors[0]
        self.assertIs(err.cause.__class__, RegistryIdentityVersionError)
        for substring in expected_substrings:
            self.assertIn(substring, str(err.cause))

    def test_name_without_version_refused(self) -> None:
        self._assert_refused(
            _make_ep("versionless"),
            ("declares no version", "fail-closed versioning"),
        )

    def test_empty_name_version_refused(self) -> None:
        self._assert_refused(
            _make_ep("empty@"),
            ("declares no version", "fail-closed versioning"),
        )

    def test_missing_distribution_version_refused(self) -> None:
        self._assert_refused(
            _make_ep("probe@0.1.0", dist_version=None),
            ("no supplying distribution version", "fail-closed versioning"),
        )

    def test_version_mismatch_refused(self) -> None:
        self._assert_refused(
            _make_ep("probe@1.0.0", dist_version="1.0.1"),
            ("declares inconsistent versions", "versions match exactly"),
        )

    def test_missing_version_is_not_substituted_from_distribution(self) -> None:
        # A versionless name must fail closed even though the distribution
        # declares a version: distribution metadata never substitutes for an
        # absent name-encoded declaration.
        self._assert_refused(
            _make_ep("versionless", dist_version="2.5.0"),
            ("declares no version", "fail-closed versioning"),
        )


if __name__ == "__main__":
    unittest.main()
