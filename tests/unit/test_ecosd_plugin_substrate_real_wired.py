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
* A plugin category whose registry lacks ``get_entry``/``list`` resolves
  through the hub ``get_entry`` fallback. Characterisation finding (recorded
  as an ECOS-D:4 contract gap): the ``BoundaryContext.source`` marker
  (``runtime_hub_fallback``) is consumed at construction and is NOT carried
  on the synthesised entry — the entry is indistinguishable from a
  registry-carried entry by inspection alone.
"""

from __future__ import annotations

import importlib
import os
import sys
import tempfile
import textwrap
import unittest

from chorais.execution.discovery import RegistryCategoryLoader, RuntimeRegistryHubBuilder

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
    """ECOS-D:4 — H1 intake → get_entry fallback / list_entries population (U-C4-2)."""

    def test_get_entry_fallback_synthesises_entry_for_registry_without_get_entry(self) -> None:
        with _RealInstalledDistribution():
            hub = RuntimeRegistryHubBuilder().discover().build()
            entry = hub.get_entry("ledgers", "ledger-a")

        self.assertEqual(entry.id, "ledger-a")
        self.assertEqual(
            (entry.version.major, entry.version.minor, entry.version.patch),
            (1, 0, 0),
            "fallback-synthesised entries carry the hardcoded 1.0.0 version (PG-3)",
        )
        self.assertEqual(
            entry.namespace,
            "workspace",
            "fallback hardcodes the workspace namespace even for plugin-injected categories",
        )
        # Characterisation of the found architecture (ECOS-D:4 contract gap):
        # hub.get_entry's fallback builds the synthetic entry with
        # BoundaryContext(source="runtime_hub_fallback"), but
        # construct_registry_entry (registry_entry_boundary_adapter.py) consumes
        # the boundary context without carrying source onto the entry, so the
        # returned entry carries no fallback marker at all.
        self.assertEqual(
            entry.metadata_extensions,
            {},
            "fallback-synthesised entries carry no runtime_hub_fallback marker "
            "(source is dropped at construction)",
        )

    def test_list_entries_empty_for_fallback_only_plugin_registries(self) -> None:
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