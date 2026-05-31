"""
Architecture tests for X.4.5.4 — RuntimeRegistryHub ingress integration.

Covers:
- RuntimeRegistryHub first-class ingress wiring support
- IngressRegistry unified contract surface (get/list/capabilities)
- IngressRoutingRuntime backend resolution via context.registry.ingress.get
- Ingress runtime modules remain backend-agnostic (no direct backend imports)
- IngressPolicyRuntime remains registry-agnostic
"""

from __future__ import annotations

import unittest
from pathlib import Path

from chorais.execution.hub import RuntimeRegistryHub
from chorais.ingress.registry import IngressRegistry
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry


class TestX454IngressRuntimeHubIntegration(unittest.TestCase):
    def test_hub_accepts_ingress_registry_parameter(self) -> None:
        ingress = IngressRegistry()
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            ingress=ingress,
        )
        self.assertIs(hub.ingress, ingress)
        self.assertIs(hub.get_registry("ingress"), ingress)

    def test_hub_categories_include_ingress_when_wired(self) -> None:
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            ingress=IngressRegistry(),
        )
        self.assertIn("ingress", hub.categories())

    def test_ingress_registry_exposes_unified_contract(self) -> None:
        registry = IngressRegistry()
        for method in ("get", "list", "capabilities"):
            self.assertTrue(hasattr(registry, method))
            self.assertTrue(callable(getattr(registry, method)))

    def test_ingress_registry_has_no_category_specific_lookup_methods(self) -> None:
        registry = IngressRegistry()
        self.assertFalse(hasattr(registry, "get_backend"))
        self.assertFalse(hasattr(registry, "get_ingress_backend"))

    def test_routing_runtime_uses_registry_hub_get_for_backend_resolution(self) -> None:
        file_path = Path("chorais/execution/ingress/routing_runtime.py")
        text = file_path.read_text(encoding="utf-8")
        self.assertIn("context.registry.ingress.get", text)
        self.assertNotIn("get_backend(", text)

    def test_ingress_runtime_modules_avoid_direct_backend_imports(self) -> None:
        forbidden = (
            "from chorais.ingress.backends",
            "import chorais.ingress.backends",
            "from chorais.ingress.registry import IngressRegistry",
        )
        runtime_files = (
            Path("chorais/execution/ingress/routing_runtime.py"),
            Path("chorais/execution/ingress/policy_runtime.py"),
        )
        for file_path in runtime_files:
            text = file_path.read_text(encoding="utf-8")
            for pattern in forbidden:
                self.assertNotIn(pattern, text, msg=f"Found '{pattern}' in {file_path}")

    def test_policy_runtime_is_registry_agnostic(self) -> None:
        file_path = Path("chorais/execution/ingress/policy_runtime.py")
        text = file_path.read_text(encoding="utf-8")
        self.assertNotIn("context.registry", text)
        self.assertNotIn("IngressRegistry", text)


if __name__ == "__main__":
    unittest.main()
