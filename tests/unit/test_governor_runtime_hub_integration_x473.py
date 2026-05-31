"""Architecture tests for X.4.7.3 — RuntimeRegistryHub governor integration."""

from __future__ import annotations

import unittest
from pathlib import Path

from chorais.execution.hub import RuntimeRegistryHub
from chorais.governor.registry import GovernorRegistry
from chorais.ingress.registry import IngressRegistry
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry


class _StubGovernorBackend:
    def evaluate_token_budget(self, usage, budget):
        return object()

    def evaluate_concurrency(self, current_concurrency, limit):
        return object()

    def evaluate_rate_limit(self, current_count, limit):
        return object()

    def capabilities(self):
        from chorais.governor.models import GovernorBackendCapabilities

        return GovernorBackendCapabilities()


class TestX473GovernorRuntimeHubIntegration(unittest.TestCase):
    def test_hub_accepts_governor_registry_parameter(self) -> None:
        governors = GovernorRegistry()
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            ingress=IngressRegistry(),
            governors=governors,
        )
        self.assertIs(hub.governors, governors)
        self.assertIs(hub.get_registry("governors"), governors)

    def test_hub_categories_include_governors_when_wired(self) -> None:
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            governors=GovernorRegistry(),
        )
        self.assertIn("governors", hub.categories())

    def test_governor_registry_exposes_unified_contract(self) -> None:
        registry = GovernorRegistry()
        for method in ("get", "list", "capabilities"):
            self.assertTrue(hasattr(registry, method))
            self.assertTrue(callable(getattr(registry, method)))

    def test_governor_registry_has_no_category_specific_lookup_methods(self) -> None:
        registry = GovernorRegistry()
        self.assertFalse(hasattr(registry, "get_governor"))
        self.assertFalse(hasattr(registry, "get_default"))
        self.assertFalse(hasattr(registry, "get_token_governor"))

    def test_runtime_uses_hub_governors_get_for_backend_resolution(self) -> None:
        file_path = Path("chorais/execution/governor/runtime.py")
        text = file_path.read_text(encoding="utf-8")
        self.assertIn("registry.governors.get(backend_name)", text)
        self.assertNotIn("get_governor_backend(", text)
        self.assertNotIn("get_governor(", text)

    def test_runtime_module_avoids_direct_governor_backend_imports(self) -> None:
        forbidden = (
            "from chorais.governor.backends",
            "import chorais.governor.backends",
            "from chorais.governor.registry import GovernorRegistry",
            "DefaultGovernorBackend(",
        )
        text = Path("chorais/execution/governor/runtime.py").read_text(encoding="utf-8")
        for pattern in forbidden:
            self.assertNotIn(pattern, text)


if __name__ == "__main__":
    unittest.main()
