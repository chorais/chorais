from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.execution.compat import (
    LegacyProviderAdapterShim,
    LegacyProviderRegistryShim,
    coerce_runtime_registry_hub,
)
from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chorais.providers.adapter import ProviderRequest
from chorais.providers.models import ProviderSignal


class _MetadataBackend(MockProviderBackend):
    def __init__(self) -> None:
        super().__init__(response={"text": "shim-ok"})
        self.metadata = {
            "supports_streaming": True,
            "supports_tools": False,
            "supports_vision": True,
            "metadata": {"tier": "legacy"},
        }


class TestLegacyProviderRegistryShim(unittest.TestCase):
    def test_get_returns_adapter_style_wrapper(self) -> None:
        registry = MockProviderRegistry()
        registry.register_backend("openai", MockProviderBackend(response={"text": "ok"}), identity_version="1.0")

        shim = LegacyProviderRegistryShim(registry)
        adapter = shim.get("openai")

        self.assertIsInstance(adapter, LegacyProviderAdapterShim)

    def test_adapter_invokes_legacy_backend(self) -> None:
        backend = MockProviderBackend(response={"text": "adapter-ok"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")

        adapter = LegacyProviderRegistryShim(registry).get("openai")
        response = adapter.invoke(
            ProviderRequest(
                provider_name="openai",
                model_name="gpt-4",
                signal=ProviderSignal(
                    text="hello",
                    metadata={},
                    source="user",
                    timestamp=datetime.now(timezone.utc),
                ),
                parameters={"temperature": 0.1, "max_tokens": 32},
                metadata={},
            ),
            context=type("Ctx", (), {"execution_id": None, "trace_id": None, "request_id": "r1"})(),
        )

        self.assertEqual(response.output, "adapter-ok")
        self.assertEqual(backend.call_count, 1)

    def test_capabilities_translate_from_legacy_backend_metadata(self) -> None:
        registry = MockProviderRegistry()
        registry.register_backend("openai", _MetadataBackend(), identity_version="1.0")

        caps = LegacyProviderRegistryShim(registry).get_capabilities("openai")

        self.assertTrue(caps.supports_streaming)
        self.assertTrue(caps.supports_vision)
        self.assertEqual(caps.metadata["tier"], "legacy")

    def test_list_providers_uses_legacy_backend_map(self) -> None:
        registry = MockProviderRegistry()
        registry.register_backend("zeta", MockProviderBackend(), identity_version="1.0")
        registry.register_backend("alpha", MockProviderBackend(), identity_version="1.0")

        self.assertEqual(LegacyProviderRegistryShim(registry).list_providers(), ["alpha", "zeta"])

    def test_coerce_runtime_registry_hub_wraps_legacy_registry(self) -> None:
        registry = MockProviderRegistry()
        registry.register_backend("openai", MockProviderBackend(), identity_version="1.0")

        hub = coerce_runtime_registry_hub(registry)

        self.assertIsInstance(hub, RuntimeRegistryHub)
        self.assertEqual(hub.providers.list_providers(), ["openai"])


if __name__ == "__main__":
    unittest.main()