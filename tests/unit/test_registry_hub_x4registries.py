"""
Tests for X.4.REGISTRIES.1 — RuntimeRegistryHub
     and X.4.REGISTRIES.2 — Category-Specific Runtime Registries

Covers:
- RuntimeRegistryHub construction and immutability (X.4.REGISTRIES.1)
- Delegation from hub to each category registry (X.4.REGISTRIES.1)
- get_registry() string-keyed accessor (X.4.REGISTRIES.1)
- ProviderRegistry — registration, lookup, capabilities, list (X.4.REGISTRIES.2)
- MemoryRegistry — registration, lookup, capabilities, list (X.4.REGISTRIES.2)
- SafetyRegistry — registration, lookup, capabilities, list (X.4.REGISTRIES.2)
- No cross-category leakage (X.4.REGISTRIES.2)
"""

from __future__ import annotations

import unittest
from abc import ABC
from typing import Any

from chorais.execution.hub import RuntimeRegistryHub
from chorais.governor.models import GovernorBackendCapabilities
from chorais.governor.registry import GovernorRegistry
from chorais.ingress.registry import IngressRegistry
from chorais.memory.adapter import (
    MemoryAdapter,
    MemoryAdapterInvocationError,
    MemoryBackendNotFoundError,
)
from chorais.memory.registry import MemoryCapabilities, MemoryRegistry
from chorais.providers.adapter import ProviderNotFoundError, ProviderRequest, ProviderResponse
from chorais.providers.registry import ProviderCapabilities, ProviderRegistry
from chorais.safety.adapter import (
    SafetyAdapter,
    SafetyAdapterInvocationError,
    SafetyPipelineNotFoundError,
)
from chorais.safety.registry import SafetyCapabilities, SafetyRegistry

# ---------------------------------------------------------------------------
# Minimal in-test adapter implementations
# ---------------------------------------------------------------------------


class _StubProviderAdapter:
    """Minimal provider adapter stub for hub delegation tests."""

    def invoke(self, request: ProviderRequest, context: Any) -> ProviderResponse:
        return ProviderResponse(
            provider_name="stub",
            model_name=None,
            output_text="stub",
            raw_output={},
            metadata={},
        )


class _StubMemoryAdapter(MemoryAdapter):
    """Minimal memory adapter stub."""

    def __init__(self, entries: list | None = None) -> None:
        self._entries: list = entries or []

    def retrieve(self, query: str, context: Any) -> list:
        return list(self._entries)

    def embed(self, text: str, context: Any) -> list[float]:
        return [0.1, 0.2, 0.3]

    def write(self, entry: dict, context: Any) -> None:
        self._entries.append(entry)


class _StubSafetyAdapter(SafetyAdapter):
    """Minimal safety adapter stub — always passes."""

    def check_input(self, input_data: Any, context: Any) -> None:
        pass

    def check_output(self, output_data: Any, context: Any) -> None:
        pass


class _StubGovernorBackend:
    """Minimal governor backend stub for hub delegation tests."""

    def evaluate_token_budget(self, usage: Any, budget: Any) -> Any:
        return {"is_allowed": True, "reason": "ok"}

    def evaluate_concurrency(self, current_concurrency: int, limit: Any) -> Any:
        return {"is_allowed": True, "reason": "ok", "count": current_concurrency}

    def evaluate_rate_limit(self, current_count: int, limit: Any) -> Any:
        return {"is_allowed": True, "reason": "ok", "count": current_count}

    def capabilities(self) -> GovernorBackendCapabilities:
        return GovernorBackendCapabilities()


# ---------------------------------------------------------------------------
# X.4.REGISTRIES.2 — ProviderRegistry
# ---------------------------------------------------------------------------


class TestX4Registries2ProviderRegistry(unittest.TestCase):
    """Category registry: ProviderRegistry."""

    def setUp(self) -> None:
        self.registry = ProviderRegistry()
        self.adapter = _StubProviderAdapter()

    def test_register_and_get(self) -> None:
        self.registry.register("openai", self.adapter, identity_version="1.0")
        result = self.registry.get("openai")
        self.assertIs(result, self.adapter)

    def test_get_unregistered_raises_not_found(self) -> None:
        with self.assertRaises(ProviderNotFoundError) as ctx:
            self.registry.get("nonexistent")
        self.assertEqual(ctx.exception.provider, "nonexistent")

    def test_register_capabilities_and_get(self) -> None:
        caps = ProviderCapabilities(supports_streaming=True, supports_tools=True)
        self.registry.register("openai", self.adapter, identity_version="1.0")
        self.registry.register_capabilities("openai", caps)
        result = self.registry.get_capabilities("openai")
        self.assertTrue(result.supports_streaming)
        self.assertTrue(result.supports_tools)

    def test_get_capabilities_default_when_unregistered(self) -> None:
        caps = self.registry.get_capabilities("unknown")
        self.assertIsInstance(caps, ProviderCapabilities)
        self.assertFalse(caps.supports_streaming)

    def test_list_providers_empty(self) -> None:
        self.assertEqual(self.registry.list_providers(), [])

    def test_list_providers_sorted(self) -> None:
        self.registry.register("zebra", self.adapter, identity_version="1.0")
        self.registry.register("alpha", self.adapter, identity_version="1.0")
        self.registry.register("mango", self.adapter, identity_version="1.0")
        self.assertEqual(self.registry.list_providers(), ["alpha", "mango", "zebra"])

    def test_overwrite_registration(self) -> None:
        adapter2 = _StubProviderAdapter()
        self.registry.register("openai", self.adapter, identity_version="1.0")
        self.registry.register("openai", adapter2, identity_version="1.0")
        self.assertIs(self.registry.get("openai"), adapter2)

    def test_no_cross_category_knowledge(self) -> None:
        """ProviderRegistry should have no memory or safety attributes."""
        self.assertFalse(hasattr(self.registry, "get_memory_backend"))
        self.assertFalse(hasattr(self.registry, "get_safety_pipeline"))
        self.assertFalse(hasattr(self.registry, "_pipelines"))
        self.assertFalse(hasattr(self.registry, "_backends"))


# ---------------------------------------------------------------------------
# X.4.REGISTRIES.2 — MemoryRegistry
# ---------------------------------------------------------------------------


class TestX4Registries2MemoryRegistry(unittest.TestCase):
    """Category registry: MemoryRegistry."""

    def setUp(self) -> None:
        self.registry = MemoryRegistry()
        self.adapter = _StubMemoryAdapter()

    def test_register_and_get(self) -> None:
        self.registry.register("vector_store", self.adapter, identity_version="1.0")
        result = self.registry.get("vector_store")
        self.assertIs(result, self.adapter)

    def test_get_unregistered_raises_not_found(self) -> None:
        with self.assertRaises(MemoryBackendNotFoundError) as ctx:
            self.registry.get("nonexistent")
        self.assertEqual(ctx.exception.backend, "nonexistent")
        self.assertIn("nonexistent", str(ctx.exception))

    def test_register_capabilities_and_get(self) -> None:
        caps = MemoryCapabilities(
            supports_embedding=True,
            supports_persistence=True,
        )
        self.registry.register("vector_store", self.adapter, identity_version="1.0")
        self.registry.register_capabilities("vector_store", caps)
        result = self.registry.get_capabilities("vector_store")
        self.assertTrue(result.supports_embedding)
        self.assertTrue(result.supports_persistence)

    def test_get_capabilities_default_when_unregistered(self) -> None:
        caps = self.registry.get_capabilities("unknown")
        self.assertIsInstance(caps, MemoryCapabilities)
        self.assertFalse(caps.supports_embedding)
        self.assertTrue(caps.supports_retrieval)

    def test_list_backends_empty(self) -> None:
        self.assertEqual(self.registry.list_backends(), [])

    def test_list_backends_sorted(self) -> None:
        self.registry.register("redis", self.adapter, identity_version="1.0")
        self.registry.register("chroma", self.adapter, identity_version="1.0")
        self.registry.register("pinecone", self.adapter, identity_version="1.0")
        self.assertEqual(self.registry.list_backends(), ["chroma", "pinecone", "redis"])

    def test_adapter_invoke_via_registry(self) -> None:
        self.registry.register("ephemeral", self.adapter, identity_version="1.0")
        adapter = self.registry.get("ephemeral")
        adapter.write({"text": "hello"}, context={})
        results = adapter.retrieve("hello", context={})
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["text"], "hello")

    def test_no_cross_category_knowledge(self) -> None:
        """MemoryRegistry should have no provider or safety attributes."""
        self.assertFalse(hasattr(self.registry, "get_backend"))
        self.assertFalse(hasattr(self.registry, "get_safety_pipeline"))
        self.assertFalse(hasattr(self.registry, "_pipelines"))
        self.assertFalse(hasattr(self.registry, "_adapters") and
                         hasattr(self.registry, "get_backend"))


# ---------------------------------------------------------------------------
# X.4.REGISTRIES.2 — SafetyRegistry
# ---------------------------------------------------------------------------


class TestX4Registries2SafetyRegistry(unittest.TestCase):
    """Category registry: SafetyRegistry."""

    def setUp(self) -> None:
        self.registry = SafetyRegistry()
        self.pipeline = _StubSafetyAdapter()

    def test_register_and_get(self) -> None:
        self.registry.register("content_filter", self.pipeline, identity_version="1.0")
        result = self.registry.get("content_filter")
        self.assertIs(result, self.pipeline)

    def test_get_unregistered_raises_not_found(self) -> None:
        with self.assertRaises(SafetyPipelineNotFoundError) as ctx:
            self.registry.get("nonexistent")
        self.assertEqual(ctx.exception.pipeline, "nonexistent")
        self.assertIn("nonexistent", str(ctx.exception))

    def test_register_capabilities_and_get(self) -> None:
        caps = SafetyCapabilities(
            supports_input_check=True,
            supports_output_check=True,
            supports_streaming=True,
        )
        self.registry.register("content_filter", self.pipeline, identity_version="1.0")
        self.registry.register_capabilities("content_filter", caps)
        result = self.registry.get_capabilities("content_filter")
        self.assertTrue(result.supports_input_check)
        self.assertTrue(result.supports_streaming)

    def test_get_capabilities_default_when_unregistered(self) -> None:
        caps = self.registry.get_capabilities("unknown")
        self.assertIsInstance(caps, SafetyCapabilities)
        self.assertTrue(caps.supports_input_check)
        self.assertTrue(caps.supports_output_check)
        self.assertFalse(caps.supports_streaming)

    def test_list_pipelines_empty(self) -> None:
        self.assertEqual(self.registry.list_pipelines(), [])

    def test_list_pipelines_sorted(self) -> None:
        self.registry.register("toxicity", self.pipeline, identity_version="1.0")
        self.registry.register("content_filter", self.pipeline, identity_version="1.0")
        self.registry.register("bias_check", self.pipeline, identity_version="1.0")
        self.assertEqual(
            self.registry.list_pipelines(),
            ["bias_check", "content_filter", "toxicity"],
        )

    def test_adapter_invoke_via_registry(self) -> None:
        self.registry.register("passthrough", self.pipeline, identity_version="1.0")
        pipeline = self.registry.get("passthrough")
        # Should not raise for a pass-through adapter
        pipeline.check_input("hello world", context={})
        pipeline.check_output("result text", context={})

    def test_no_cross_category_knowledge(self) -> None:
        """SafetyRegistry should have no provider or memory attributes."""
        self.assertFalse(hasattr(self.registry, "get_backend"))
        self.assertFalse(hasattr(self.registry, "get_memory_backend"))
        self.assertTrue(hasattr(self.registry, "_adapters"))
        self.assertIs(self.registry._pipelines, self.registry._adapters)


# ---------------------------------------------------------------------------
# X.4.REGISTRIES.2 — Adapter ABCs
# ---------------------------------------------------------------------------


class TestX4Registries2AdapterABCs(unittest.TestCase):
    """Verify adapter ABCs have correct abstract interface."""

    def test_memory_adapter_is_abstract(self) -> None:
        self.assertTrue(issubclass(MemoryAdapter, ABC))
        with self.assertRaises(TypeError):
            MemoryAdapter()  # type: ignore[abstract]

    def test_memory_adapter_abstract_methods(self) -> None:
        for method in ("retrieve", "embed", "write"):
            self.assertTrue(hasattr(MemoryAdapter, method))
            self.assertTrue(getattr(MemoryAdapter, method).__isabstractmethod__)

    def test_safety_adapter_is_abstract(self) -> None:
        self.assertTrue(issubclass(SafetyAdapter, ABC))
        with self.assertRaises(TypeError):
            SafetyAdapter()  # type: ignore[abstract]

    def test_safety_adapter_abstract_methods(self) -> None:
        for method in ("check_input", "check_output"):
            self.assertTrue(hasattr(SafetyAdapter, method))
            self.assertTrue(getattr(SafetyAdapter, method).__isabstractmethod__)

    def test_memory_backend_not_found_error_fields(self) -> None:
        err = MemoryBackendNotFoundError("my_backend")
        self.assertEqual(err.backend, "my_backend")
        self.assertIn("my_backend", str(err))

    def test_safety_pipeline_not_found_error_fields(self) -> None:
        err = SafetyPipelineNotFoundError("my_pipeline")
        self.assertEqual(err.pipeline, "my_pipeline")
        self.assertIn("my_pipeline", str(err))


# ---------------------------------------------------------------------------
# X.4.REGISTRIES.1 — RuntimeRegistryHub
# ---------------------------------------------------------------------------


class TestX4Registries1RuntimeRegistryHub(unittest.TestCase):
    """RuntimeRegistryHub construction, immutability, and delegation."""

    def setUp(self) -> None:
        self.providers = ProviderRegistry()
        self.memory = MemoryRegistry()
        self.safety = SafetyRegistry()

        self.provider_adapter = _StubProviderAdapter()
        self.memory_adapter = _StubMemoryAdapter()
        self.safety_adapter = _StubSafetyAdapter()

        self.providers.register("openai", self.provider_adapter, identity_version="1.0")
        self.memory.register("vector_store", self.memory_adapter, identity_version="1.0")
        self.safety.register("content_filter", self.safety_adapter, identity_version="1.0")

        self.hub = RuntimeRegistryHub(
            providers=self.providers,
            memory=self.memory,
            safety=self.safety,
        )

    def test_hub_holds_correct_registries(self) -> None:
        self.assertIs(self.hub.providers, self.providers)
        self.assertIs(self.hub.memory, self.memory)
        self.assertIs(self.hub.safety, self.safety)

    def test_immutable_cannot_set_attribute(self) -> None:
        with self.assertRaises(AttributeError):
            self.hub.providers = ProviderRegistry()  # type: ignore[misc]

    def test_immutable_cannot_delete_attribute(self) -> None:
        with self.assertRaises(AttributeError):
            del self.hub.providers  # type: ignore[misc]

    def test_immutable_cannot_set_new_attribute(self) -> None:
        with self.assertRaises(AttributeError):
            self.hub.ingress = object()  # type: ignore[attr-defined]

    def test_get_provider_delegates(self) -> None:
        adapter = self.hub.get_provider("openai")
        self.assertIs(adapter, self.provider_adapter)

    def test_get_provider_not_found_propagates(self) -> None:
        with self.assertRaises(ProviderNotFoundError):
            self.hub.get_provider("anthropic")

    def test_get_memory_backend_delegates(self) -> None:
        backend = self.hub.get_memory_backend("vector_store")
        self.assertIs(backend, self.memory_adapter)

    def test_get_memory_backend_not_found_propagates(self) -> None:
        with self.assertRaises(MemoryBackendNotFoundError):
            self.hub.get_memory_backend("redis")

    def test_get_safety_pipeline_delegates(self) -> None:
        pipeline = self.hub.get_safety_pipeline("content_filter")
        self.assertIs(pipeline, self.safety_adapter)

    def test_get_safety_pipeline_not_found_propagates(self) -> None:
        with self.assertRaises(SafetyPipelineNotFoundError):
            self.hub.get_safety_pipeline("toxicity")

    def test_get_registry_providers(self) -> None:
        reg = self.hub.get_registry("providers")
        self.assertIs(reg, self.providers)

    def test_get_registry_memory(self) -> None:
        reg = self.hub.get_registry("memory")
        self.assertIs(reg, self.memory)

    def test_get_registry_safety(self) -> None:
        reg = self.hub.get_registry("safety")
        self.assertIs(reg, self.safety)

    def test_get_registry_unknown_raises_key_error(self) -> None:
        with self.assertRaises(KeyError) as ctx:
            self.hub.get_registry("ingress")
        self.assertIn("ingress", str(ctx.exception))

    def test_hub_supports_first_class_ingress_registry(self) -> None:
        ingress = IngressRegistry()
        hub = RuntimeRegistryHub(
            providers=self.providers,
            memory=self.memory,
            safety=self.safety,
            ingress=ingress,
        )
        self.assertIs(hub.ingress, ingress)
        self.assertIs(hub.get_registry("ingress"), ingress)

    def test_hub_supports_first_class_governor_registry(self) -> None:
        governors = GovernorRegistry()
        backend = _StubGovernorBackend()
        governors.register_backend("default_governor", backend, identity_version="1.0")

        hub = RuntimeRegistryHub(
            providers=self.providers,
            memory=self.memory,
            safety=self.safety,
            governors=governors,
        )

        self.assertIs(hub.governors, governors)
        self.assertIs(hub.get_registry("governors"), governors)
        self.assertIs(hub.governors.get("default_governor"), backend)

    def test_categories_include_ingress_when_provided(self) -> None:
        ingress = IngressRegistry()
        hub = RuntimeRegistryHub(
            providers=self.providers,
            memory=self.memory,
            safety=self.safety,
            ingress=ingress,
        )
        self.assertIn("ingress", hub.categories())

    def test_categories_include_governors_when_provided(self) -> None:
        governors = GovernorRegistry()
        governors.register_backend("default_governor", _StubGovernorBackend(), identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=self.providers,
            memory=self.memory,
            safety=self.safety,
            governors=governors,
        )
        self.assertIn("governors", hub.categories())

    def test_hub_construction_requires_all_three_registries(self) -> None:
        # Missing safety should raise TypeError
        with self.assertRaises(TypeError):
            RuntimeRegistryHub(  # type: ignore[call-arg]
                providers=self.providers,
                memory=self.memory,
            )

    def test_hub_exposed_via_chorais_execution(self) -> None:
        """RuntimeRegistryHub is importable from chorais.execution."""
        from chorais.execution import RuntimeRegistryHub as HubFromPackage
        self.assertIs(HubFromPackage, RuntimeRegistryHub)


if __name__ == "__main__":
    unittest.main()
