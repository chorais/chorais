"""ECOS-D real-wired plugin-substrate validation (ECOS-D:1 registration / ECOS-D:4 fallback).

Every other loader test in this suite patches
``chorais.execution.discovery.entry_points`` — recorded in the ECOS-D:1
formalisation record as contract gap PG-10 (the plugin registration surface
was never exercised against a genuinely installed distribution). These tests
close that gap for the discovery/registration substrate: they install a real
distribution on ``sys.path`` (on-disk ``.dist-info`` with ``METADATA`` and
``entry_points.txt`` plus an importable fixture module) and drive the
production path through the real ``importlib.metadata.entry_points``
implementation.

Validated for real, with no entry_points mocking anywhere in this file
(P-S5 real-wired discipline; DP-7 claim boundary):

* ``chorus.registry_providers`` entry points are discovered from a real
  installed distribution (ECOS-D:1 registration-surface contract).
* Provider objects pass the discovery X.9 gate and plugin categories are
  integrated into the hub by ``RuntimeRegistryHubBuilder`` (H1 intake).
* A plugin category whose registry lacks ``get_entry``/``list`` is refused
  loudly by ``hub.get_entry``: ADR-0104 §11.5 resolves the ECOS-D:4 contract
  gap (finding FB-3) in favour of loud failure — the former
  ``runtime_hub_fallback`` synthesis path is removed. The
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

from chorais.execution.discovery import RegistryCategoryLoader, RuntimeRegistryHubBuilder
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
    """ECOS-D:1 — plugin registration surface against a real installed distribution."""

    def test_registry_provider_entry_points_discovered_from_real_dist_info(self) -> None:
        with _RealInstalledDistribution():
            loader = RegistryCategoryLoader()
            loader.scan_entry_points()

        self.assertEqual(loader.load_errors, [])
        self.assertEqual(
            loader.boundary_diagnostics,
            [],
            "X.9 discovery gate must accept a benign real entry point",
        )
        self.assertIn("tools", loader.registries)
        self.assertIn("ledgers", loader.registries)
        self.assertEqual(loader.registries["tools"].list(), ["ecosd1-tool"])
        self.assertEqual(loader.registries["ledgers"].get("ledger-a")["name"], "ledger-a")

    def test_builder_integrates_real_plugin_categories_into_hub(self) -> None:
        with _RealInstalledDistribution():
            hub = RuntimeRegistryHubBuilder().discover().build()

        self.assertIn("tools", hub.categories())
        self.assertIn("ledgers", hub.categories())
        self.assertEqual(hub.get_registry("tools").list(), ["ecosd1-tool"])
        self.assertEqual(hub.get_registry("ledgers").get("ledger-a")["name"], "ledger-a")


class TestRealWiredFallbackPopulation(unittest.TestCase):
    """ECOS-D:4 — H1 intake → get_entry loud refusal / list_entries population (U-C4-2).

    Characterisation updated under ECOS-CORE Stratum 3 (ADR-0104 §11.5, FB-3
    removal): the former synthesis path is replaced by loud failure.
    """

    def test_get_entry_loudly_refuses_registry_without_get_entry(self) -> None:
        with _RealInstalledDistribution():
            hub = RuntimeRegistryHubBuilder().discover().build()
            with self.assertRaises(RuntimeRegistryHub.RegistryEntrySynthesisForbiddenError) as ctx:
                hub.get_entry("ledgers", "ledger-a")

        message = str(ctx.exception)
        self.assertIn("ADR-0104 §11.5", message, "loud failure cites the resolving ADR section")
        self.assertIn("FB-3", message, "loud failure cites the estate finding")
        self.assertIn(
            "ledgers",
            message,
            "loud failure identifies the category whose registry lacks get_entry",
        )

    def test_list_entries_empty_for_registry_without_population_surfaces(self) -> None:
        with _RealInstalledDistribution():
            hub = RuntimeRegistryHubBuilder().discover().build()

        # Minimal registry (get only): no iter_entries, no list+get_entry pair.
        self.assertEqual(hub.list_entries("ledgers"), [])
        # RuntimeRegistry-compliant, but no get_entry/iter_entries: the middle
        # list_entries stage requires BOTH list and get_entry, so the
        # population remains fallback-only — the U-C4-2 shape.
        self.assertEqual(hub.list_entries("tools"), [])


if __name__ == "__main__":
    unittest.main()