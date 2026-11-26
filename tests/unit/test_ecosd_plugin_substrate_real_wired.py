"""ECOS-D real-wired plugin-substrate validation (ECOS-D:1 registration / ECOS-D:4 fallback).

Every other loader test in this suite patches
``chorais.execution.admission.entry_points`` — recorded in the ECOS-D:1
formalisation record as contract gap PG-10 (the plugin registration surface
was never exercised against a genuinely installed distribution). These tests
close that gap for the admission/registration substrate: they install a real
distribution on ``sys.path`` (on-disk ``.dist-info`` with ``METADATA`` and
``entry_points.txt`` plus an importable fixture module) and drive the
production path through the real ``importlib.metadata.entry_points``
implementation.

Validated for real, with no entry_points mocking anywhere in this file
(P-S5 real-wired discipline; DP-7 claim boundary), updated under the
identity-exceptions dispositions (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §5,
A3-A REMOVED):

* ``chorus.registry_providers`` entry points are loaded from a real
  installed distribution (ECOS-D:1 registration-surface contract).
* A real distribution's entry points carry no version attribute and no
  dist-info version carrier is defined, so admission now refuses them
  fail-closed (ADR-0151) instead of fabricating a version. The
  entry-point version carrier for real distributions remains undefined
  (routed to Authority); until one exists, real distributions register no
  plugin categories.
* Versionless provider entry points therefore never reach the hub: the
  builder integrates no plugin categories, and category lookups for the
  refused categories fail loudly (KeyError, unknown category).
* The FB-3 loud-refusal (``RegistryEntrySynthesisForbiddenError``) and
  U-C4-2 fallback-population characterisations formerly exercised through
  this fixture's minimal registries remain covered by
  ``tests/dark/test_ecoscore_resolution_pipeline_dark.py``
  (``test_dark_hub_get_entry_loudly_refuses_synthesis``), which drives the
  real ``hub.get_entry`` dispatch. The
  ``FABRICATED_SOURCE_MARKERS`` detection machinery in ``plugin_admission``
  is retained unchanged (ADR-0101 §13.4).
"""

from __future__ import annotations

import importlib
import os
import sys
import tempfile
import textwrap
import unittest

from chorais.execution.admission import RegistryCategoryLoader, RuntimeRegistryHubBuilder
from chorais.execution.hub import RuntimeRegistryHub

_FIXTURE_MODULE_NAME = "ecosd1_plugin_fixture"

_FIXTURE_MODULE_SOURCE = textwrap.dedent(
    '''
    from chorais.execution.runtime_registry import RegistryProvider


    class _EcosD1ToolsRegistry:
        """Registry-shaped object with list/get/capabilities but no get_entry."""

        def __init__(self) -> None:
            self._values = {"ecosd1-tool": {"name": "ecosd1-tool", "kind": "tool"}}

        def get(self, name):
            return self._values[name]

        def list(self):
            return sorted(self._values)

        def capabilities(self, name):
            return {"dynamic": True, "name": name}


    class _EcosD1LedgersRegistry:
        """RuntimeRegistry-compliant registry without ``get_entry`` — the
        governor/ingress fallback-population shape (U-C4-2)."""

        def __init__(self) -> None:
            self._values = {"ledger-a": {"name": "ledger-a"}}

        def get(self, name):
            return self._values[name]

        def list(self):
            return sorted(self._values)

        def capabilities(self, name):
            return {"dynamic": True, "name": name}


    class EcosD1ToolsProvider(RegistryProvider):
        @property
        def category_name(self) -> str:
            return "tools"

        def create_registry(self):
            return _EcosD1ToolsRegistry()


    class EcosD1LedgersProvider(RegistryProvider):
        @property
        def category_name(self) -> str:
            return "ledgers"

        def create_registry(self):
            return _EcosD1LedgersRegistry()
    '''
)

_DIST_METADATA = "Metadata-Version: 2.1\nName: ecosd1-real-wired-plugin\nVersion: 1.0.0\n"
_DIST_ENTRY_POINTS = (
    "[chorus.registry_providers]\n"
    "ecosd1_tools = ecosd1_plugin_fixture:EcosD1ToolsProvider\n"
    "ecosd1_ledgers = ecosd1_plugin_fixture:EcosD1LedgersProvider\n"
)


class _RealInstalledDistribution:
    """Install a genuine distribution (dist-info + module) on sys.path for a block."""

    def __enter__(self) -> str:
        self._tmp = tempfile.TemporaryDirectory(prefix="ecosd1-real-wired-")
        root = self._tmp.name
        with open(os.path.join(root, _FIXTURE_MODULE_NAME + ".py"), "w", encoding="utf-8") as fh:
            fh.write(_FIXTURE_MODULE_SOURCE)
        dist_info = os.path.join(root, "ecosd1_real_wired_plugin-1.0.0.dist-info")
        os.makedirs(dist_info)
        with open(os.path.join(dist_info, "METADATA"), "w", encoding="utf-8") as fh:
            fh.write(_DIST_METADATA)
        with open(os.path.join(dist_info, "entry_points.txt"), "w", encoding="utf-8") as fh:
            fh.write(_DIST_ENTRY_POINTS)
        if root not in sys.path:
            sys.path.insert(0, root)
        importlib.invalidate_caches()
        return root

    def __exit__(self, *exc) -> None:
        if self._tmp.name in sys.path:
            sys.path.remove(self._tmp.name)
        sys.modules.pop(_FIXTURE_MODULE_NAME, None)
        importlib.invalidate_caches()
        self._tmp.cleanup()


class TestRealWiredRegistrationSurface(unittest.TestCase):
    """ECOS-D:1 — plugin registration surface against a real installed distribution.

    Updated under A3-A REMOVED (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §5):
    admission refuses versionless registry-provider entry points fail-closed,
    so a real distribution without a version carrier registers nothing.
    """

    def test_registry_provider_entry_points_without_declared_version_fail_closed(self) -> None:
        with _RealInstalledDistribution():
            loader = RegistryCategoryLoader()
            loader.ingest_entry_points()

        self.assertNotIn("tools", loader.registries)
        self.assertNotIn("ledgers", loader.registries)
        self.assertEqual(
            len(loader.load_errors),
            2,
            "both versionless real entry points are refused fail-closed",
        )
        for error in loader.load_errors:
            self.assertIn("declares no version", str(error.cause))
            self.assertIn("fail-closed versioning", str(error.cause))
        self.assertEqual(
            loader.boundary_diagnostics,
            [],
            "version refusal precedes the X.9 admission gate, so no boundary diagnostics fire",
        )

    def test_builder_excludes_versionless_real_plugin_categories(self) -> None:
        with _RealInstalledDistribution():
            hub = RuntimeRegistryHubBuilder().ingest().build()

        self.assertNotIn("tools", hub.categories())
        self.assertNotIn("ledgers", hub.categories())


class TestRealWiredRefusedCategoryLookups(unittest.TestCase):
    """ECOS-D:4 — refused versionless plugin categories never enter the hub.

    Formerly this class characterised FB-3 loud refusal and the U-C4-2
    fallback population through the minimal registries the real distribution
    used to register. Under A3-A REMOVED those categories no longer register
    at all, so the lookups fail as unknown categories; the FB-3 loud refusal
    and U-C4-2 population characterisations remain covered by
    ``tests/dark/test_ecoscore_resolution_pipeline_dark.py``.
    """

    def test_get_entry_refuses_category_from_versionless_distribution(self) -> None:
        with _RealInstalledDistribution():
            hub = RuntimeRegistryHubBuilder().ingest().build()
            with self.assertRaises(KeyError) as ctx:
                hub.get_entry("ledgers", "ledger-a")

        self.assertIn("ledgers", str(ctx.exception))

    def test_list_entries_refuses_category_from_versionless_distribution(self) -> None:
        with _RealInstalledDistribution():
            hub = RuntimeRegistryHubBuilder().ingest().build()

        with self.assertRaises(KeyError) as ctx:
            hub.list_entries("ledgers")
        self.assertIn("ledgers", str(ctx.exception))
        with self.assertRaises(KeyError) as ctx:
            hub.list_entries("tools")
        self.assertIn("tools", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()