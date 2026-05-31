from __future__ import annotations

import unittest
from unittest.mock import MagicMock, patch

from chorais.execution.discovery import RegistryCategoryLoader, RuntimeRegistryHubBuilder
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
    ep = MagicMock()
    ep.name = name
    ep.load.return_value = value
    return ep


class TestRegistryCategoryLoader(unittest.TestCase):
    def test_dynamic_registry_provider_discovered(self) -> None:
        ep = _make_ep("tools_provider", _ToolsRegistryProvider)

        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.registry_providers" else []
            loader = RegistryCategoryLoader()
            loader.scan_entry_points()

        self.assertIn("tools", loader.registries)
        self.assertEqual(loader.registries["tools"].get("web")["name"], "web")

    def test_invalid_provider_is_captured_as_discovery_error(self) -> None:
        class _Invalid:
            pass

        ep = _make_ep("bad_provider", _Invalid)
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.registry_providers" else []
            loader = RegistryCategoryLoader()
            loader.scan_entry_points()

        self.assertEqual(loader.registries, {})
        self.assertEqual(len(loader.load_errors), 1)
        self.assertEqual(loader.load_errors[0].entry_point, "bad_provider")


class TestRuntimeRegistryHubBuilderCategoryPlugins(unittest.TestCase):
    def test_static_registry_wiring_for_new_category(self) -> None:
        static_tools = _ToolsRegistry({"static": {"name": "static"}})
        hub = RuntimeRegistryHubBuilder().with_registry("tools", static_tools).build()

        self.assertEqual(hub.get_registry("tools").get("static")["name"], "static")

    def test_discover_injects_new_category_registry(self) -> None:
        ep = _make_ep("tools_provider", _ToolsRegistryProvider)
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.registry_providers" else []
            hub = RuntimeRegistryHubBuilder().discover().build()

        self.assertEqual(hub.get_registry("tools").get("web")["name"], "web")

    def test_static_precedence_over_dynamic_by_default(self) -> None:
        static_tools = _ToolsRegistry({"static": {"name": "static"}})
        ep = _make_ep("tools_provider", _ToolsRegistryProvider)

        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.registry_providers" else []
            hub = (
                RuntimeRegistryHubBuilder()
                .with_registry("tools", static_tools)
                .discover()
                .build()
            )

        self.assertEqual(hub.get_registry("tools").get("static")["name"], "static")

    def test_dynamic_precedence_overrides_static_when_requested(self) -> None:
        static_tools = _ToolsRegistry({"static": {"name": "static"}})
        ep = _make_ep("tools_provider", _ToolsRegistryProvider)

        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.registry_providers" else []
            hub = (
                RuntimeRegistryHubBuilder()
                .with_registry("tools", static_tools)
                .discover(override_precedence="dynamic")
                .build()
            )

        self.assertEqual(hub.get_registry("tools").get("web")["name"], "web")


if __name__ == "__main__":
    unittest.main()
