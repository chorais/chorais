"""
Architecture tests for X.4.6.4 — RuntimeRegistryHub provider integration.

Covers:
- ProviderExecutionRuntime backend resolution via context.registry.providers.get
- Provider runtime modules remain backend-agnostic (no direct backend imports)
- ProviderRetryFallbackRuntime remains registry-agnostic
- ProviderRegistry unified contract surface (get/list/capabilities)
"""

from __future__ import annotations

import unittest
from pathlib import Path

from chorais.providers.registry import ProviderRegistry


class TestX464ProviderRuntimeHubIntegration(unittest.TestCase):
    def test_provider_registry_exposes_unified_contract(self) -> None:
        registry = ProviderRegistry()
        for method in ("get", "list", "capabilities"):
            self.assertTrue(hasattr(registry, method))
            self.assertTrue(callable(getattr(registry, method)))

    def test_provider_registry_has_no_category_specific_lookup_methods(self) -> None:
        registry = ProviderRegistry()
        self.assertFalse(hasattr(registry, "get_provider"))
        self.assertFalse(hasattr(registry, "get_backend"))

    def test_execution_runtime_uses_registry_hub_get_for_backend_resolution(self) -> None:
        file_path = Path("chorais/execution/provider/execution_runtime.py")
        text = file_path.read_text(encoding="utf-8")
        self.assertIn("registry.providers.get(provider_name)", text)
        self.assertNotIn("get_backend(", text)
        self.assertNotIn("get_provider(", text)

    def test_provider_runtime_modules_avoid_direct_backend_imports(self) -> None:
        forbidden = (
            "from chorais.providers.backends",
            "import chorais.providers.backends",
            "from chorais.providers.registry import ProviderRegistry",
        )
        runtime_files = (
            Path("chorais/execution/provider/execution_runtime.py"),
            Path("chorais/execution/provider/retry_fallback_runtime.py"),
        )
        for file_path in runtime_files:
            text = file_path.read_text(encoding="utf-8")
            for pattern in forbidden:
                self.assertNotIn(pattern, text, msg=f"Found '{pattern}' in {file_path}")

    def test_retry_fallback_runtime_is_registry_agnostic(self) -> None:
        file_path = Path("chorais/execution/provider/retry_fallback_runtime.py")
        text = file_path.read_text(encoding="utf-8")
        self.assertNotIn("context.registry", text)
        self.assertNotIn("ProviderRegistry", text)


if __name__ == "__main__":
    unittest.main()
