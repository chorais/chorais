from __future__ import annotations

import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from chorais.execution.admission import RegistryCategoryLoader, RuntimeRegistryHubBuilder
from chorais.execution.runtime_registry import RegistryProvider


class _ToolsRegistry:
    def __init__(self, values: dict[str, dict] | None = None) -> None:
        self._values = dict(values or {"json": {"name": "json"}})

    def get(self, name: str) -> dict:
        return self._values[name]

    def list(self) -> list[str]:
        return sorted(self._values)

    def capabilities(self, name: str) -> dict:
        return {"dynamic": True, "name": name}


class _ToolsRegistryProvider(RegistryProvider):
    @property
    def category_name(self) -> str:
        return "tools"

    def create_registry(self) -> _ToolsRegistry:
        return _ToolsRegistry({"web": {"name": "web"}})


def _make_ep(name: str, value) -> MagicMock:
    # A-1 three-source version-carrier double: entry-point name encodes
    # Name@Version and EntryPoint.dist.version cross-validates it.
    ep = MagicMock()
    ep.name = f"{name}@1.0"
    ep.dist = SimpleNamespace(version="1.0")
    ep.load.return_value = value
    return ep


class TestRegistryCategoryLoader(unittest.TestCase):
    def test_dynamic_registry_provider_discovered(self) -> None:
        ep = _make_ep("tools_provider", _ToolsRegistryProvider)

        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.registry_providers" else []
            loader = RegistryCategoryLoader()
            loader.ingest_entry_points()

        self.assertIn("tools", loader.registries)
        self.assertEqual(loader.registries["tools"].get("web")["name"], "web")

    def test_invalid_provider_is_captured_as_discovery_error(self) -> None:
        class _Invalid:
            pass

        ep = _make_ep("bad_provider", _Invalid)
        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.registry_providers" else []
            loader = RegistryCategoryLoader()
            loader.ingest_entry_points()

        self.assertEqual(loader.registries, {})
        self.assertEqual(len(loader.load_errors), 1)
        self.assertEqual(loader.load_errors[0].entry_point, "bad_provider@1.0")


class TestRuntimeRegistryHubBuilderCategoryPlugins(unittest.TestCase):
    def test_static_registry_wiring_for_new_category(self) -> None:
        static_tools = _ToolsRegistry({"static": {"name": "static"}})
        hub = RuntimeRegistryHubBuilder().with_registry("tools", static_tools).build()

        self.assertEqual(hub.get_registry("tools").get("static")["name"], "static")

    def test_discover_injects_new_category_registry(self) -> None:
        ep = _make_ep("tools_provider", _ToolsRegistryProvider)
        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.registry_providers" else []
            hub = RuntimeRegistryHubBuilder().ingest().build()

        self.assertEqual(hub.get_registry("tools").get("web")["name"], "web")

    def test_static_precedence_over_dynamic_by_default(self) -> None:
        static_tools = _ToolsRegistry({"static": {"name": "static"}})
        ep = _make_ep("tools_provider", _ToolsRegistryProvider)

        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.registry_providers" else []
            hub = (
                RuntimeRegistryHubBuilder()
                .with_registry("tools", static_tools)
                .ingest()
                .build()
            )

        self.assertEqual(hub.get_registry("tools").get("static")["name"], "static")

    def test_dynamic_precedence_overrides_static_when_requested(self) -> None:
        static_tools = _ToolsRegistry({"static": {"name": "static"}})
        ep = _make_ep("tools_provider", _ToolsRegistryProvider)

        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.registry_providers" else []
            hub = (
                RuntimeRegistryHubBuilder()
                .with_registry("tools", static_tools)
                .ingest(override_precedence="dynamic")
                .build()
            )

        self.assertEqual(hub.get_registry("tools").get("web")["name"], "web")


if __name__ == "__main__":
    unittest.main()
