"""
Unit tests for Task 6.3: ProviderRegistry Interface.

Tests verify:
- ProviderBackend is an abstract base class
- ProviderBackend.execute() is abstract
- ProviderRegistry is an abstract base class
- ProviderRegistry lookups are abstract
- Metadata types (CapabilityMetadata, ModelMetadata, ProviderMetadata)
- Concrete implementations can inherit from both interfaces
- Mock implementations for testing
"""

import unittest
from abc import ABC
from typing import Any

from chorais.execution.mock_engine import (
    MockProviderBackend,
    MockProviderRegistry,
)
from chorais.execution.registry import (
    CapabilityMetadata,
    ModelMetadata,
    ProviderBackend,
    ProviderMetadata,
    ProviderRegistry,
)
from chorais.execution.types import ExecutionContext


class TestCapabilityMetadata(unittest.TestCase):
    """Tests for CapabilityMetadata."""

    def test_capability_creation_minimal(self):
        """Can create a capability with minimal fields."""
        cap = CapabilityMetadata(name="streaming")
        self.assertEqual(cap.name, "streaming")
        self.assertTrue(cap.supported)
        self.assertEqual(cap.details, {})

    def test_capability_creation_full(self):
        """Can create a capability with all fields."""
        cap = CapabilityMetadata(
            name="tool_use",
            supported=True,
            details={"max_tools": 10, "formatted": True},
        )
        self.assertEqual(cap.name, "tool_use")
        self.assertTrue(cap.supported)
        self.assertEqual(cap.details["max_tools"], 10)

    def test_capability_unsupported(self):
        """Can mark a capability as unsupported."""
        cap = CapabilityMetadata(name="vision", supported=False)
        self.assertFalse(cap.supported)


class TestModelMetadata(unittest.TestCase):
    """Tests for ModelMetadata."""

    def test_model_creation_minimal(self):
        """Can create model metadata with minimal fields."""
        model = ModelMetadata(
            provider="openai",
            model_name="gpt-4",
        )
        self.assertEqual(model.provider, "openai")
        self.assertEqual(model.model_name, "gpt-4")
        self.assertIsNone(model.version)
        self.assertEqual(model.capabilities, [])

    def test_model_creation_with_capabilities(self):
        """Can create model metadata with capabilities."""
        caps = [
            CapabilityMetadata(name="streaming"),
            CapabilityMetadata(name="tool_use"),
        ]
        model = ModelMetadata(
            provider="openai",
            model_name="gpt-4",
            version="turbo-2024-01",
            capabilities=caps,
        )
        self.assertEqual(model.provider, "openai")
        self.assertEqual(len(model.capabilities), 2)
        self.assertEqual(model.capabilities[0].name, "streaming")

    def test_model_with_metadata(self):
        """Can include additional metadata with model."""
        model = ModelMetadata(
            provider="anthropic",
            model_name="claude-3-opus",
            metadata={"max_tokens": 200000, "input_cost": 0.015},
        )
        self.assertEqual(model.metadata["max_tokens"], 200000)


class TestProviderMetadata(unittest.TestCase):
    """Tests for ProviderMetadata."""

    def test_provider_creation_minimal(self):
        """Can create provider metadata with minimal fields."""
        provider = ProviderMetadata(
            name="openai",
            provider_type="llm",
        )
        self.assertEqual(provider.name, "openai")
        self.assertEqual(provider.provider_type, "llm")
        self.assertIsNone(provider.version)

    def test_provider_creation_with_models(self):
        """Can create provider with models."""
        models = [
            ModelMetadata(provider="openai", model_name="gpt-4"),
            ModelMetadata(provider="openai", model_name="gpt-3.5-turbo"),
        ]
        provider = ProviderMetadata(
            name="openai",
            provider_type="llm",
            version="2024-01",
            models=models,
        )
        self.assertEqual(len(provider.models), 2)
        self.assertEqual(provider.models[0].model_name, "gpt-4")

    def test_provider_types(self):
        """Provider types are flexible."""
        llm_provider = ProviderMetadata(name="openai", provider_type="llm")
        http_provider = ProviderMetadata(name="custom_api", provider_type="http")
        func_provider = ProviderMetadata(name="local_func", provider_type="function")

        self.assertEqual(llm_provider.provider_type, "llm")
        self.assertEqual(http_provider.provider_type, "http")
        self.assertEqual(func_provider.provider_type, "function")


class TestProviderBackend(unittest.TestCase):
    """Tests for ProviderBackend abstract interface."""

    def test_provider_backend_is_abstract(self):
        """ProviderBackend is an abstract base class."""
        self.assertTrue(issubclass(ProviderBackend, ABC))

    def test_execute_is_abstract(self):
        """ProviderBackend.execute() is abstract."""
        self.assertTrue(hasattr(ProviderBackend, "execute"))
        self.assertTrue(hasattr(ProviderBackend.execute, "__isabstractmethod__"))

    def test_cannot_instantiate_provider_backend(self):
        """Cannot instantiate ProviderBackend directly."""
        with self.assertRaises(TypeError):
            ProviderBackend()

    def test_concrete_backend_implementation(self):
        """Concrete backend can be implemented."""

        backend = MockProviderBackend(response={"result": "success", "model": "test-model"})
        self.assertIsInstance(backend, ProviderBackend)

        ctx = ExecutionContext()
        result = backend.execute("test-model", {"input": "test"}, ctx)
        self.assertEqual(result["result"], "success")

    def test_backend_with_context_access(self):
        """Backend can access execution context."""

        class ContextAwareBackend(ProviderBackend):
            def execute(
                self, model: str, args: dict[str, Any], context: ExecutionContext
            ) -> Any:
                # Access context
                context.set_memory("backend_called", True)
                return {"memory_set": True}

        backend = ContextAwareBackend()
        ctx = ExecutionContext()
        result = backend.execute("test", {}, ctx)

        self.assertTrue(result["memory_set"])
        self.assertTrue(ctx.get_memory("backend_called"))


class TestProviderRegistry(unittest.TestCase):
    """Tests for ProviderRegistry abstract interface."""

    def test_provider_registry_is_abstract(self):
        """ProviderRegistry is an abstract base class."""
        self.assertTrue(issubclass(ProviderRegistry, ABC))

    def test_abstract_methods_exist(self):
        """ProviderRegistry has required abstract methods."""
        required_methods = ["get_backend"]
        for method in required_methods:
            self.assertTrue(hasattr(ProviderRegistry, method))

    def test_persona_cluster_lookup_not_required_on_legacy_provider_registry(self):
        """Persona/cluster lookup moved to dedicated category registries."""
        self.assertFalse(hasattr(ProviderRegistry, "get_persona_payload"))
        self.assertFalse(hasattr(ProviderRegistry, "get_cluster_payload"))

    def test_cannot_instantiate_registry(self):
        """Cannot instantiate ProviderRegistry directly."""
        with self.assertRaises(TypeError):
            ProviderRegistry()

    def test_concrete_registry_implementation(self):
        """Concrete registry can be implemented."""

        registry = MockProviderRegistry()
        self.assertIsInstance(registry, ProviderRegistry)

    def test_mock_registry_with_backends(self):
        """Can register and retrieve backends from mock registry."""

        registry = MockProviderRegistry()
        backend = MockProviderBackend(response={"executed": True})
        registry.register_backend("test_provider", backend, identity_version="1.0")

        retrieved = registry.get_backend("test_provider")
        self.assertIs(retrieved, backend)

    def test_mock_registry_with_personas(self):
        """Can register and retrieve personas from mock registry."""

        registry = MockProviderRegistry()
        registry.register_persona_payload("analyst", "v1", {"name": "analyst", "description": "Data analyst"})
        registry.register_persona_payload("researcher", "v1", {"name": "researcher", "description": "Researcher"})
        payload = registry.get_persona_payload("analyst", "v1")

        self.assertEqual(payload["name"], "analyst")
        self.assertEqual(payload["description"], "Data analyst")

    def test_mock_registry_with_clusters(self):
        """Can register and retrieve clusters from mock registry."""

        registry = MockProviderRegistry()
        registry.register_cluster_payload("prod", "v1", {"name": "prod", "region": "us-east-1"})
        registry.register_cluster_payload("staging", "v1", {"name": "staging", "region": "us-west-2"})
        payload = registry.get_cluster_payload("prod", "v1")

        self.assertEqual(payload["name"], "prod")
        self.assertEqual(payload["region"], "us-east-1")

    def test_full_mock_registry_scenario(self):
        """Test realistic registry scenario."""

        registry = MockProviderRegistry()
        registry.register_backend("openai", MockProviderBackend(side_effect=lambda model, _args, _ctx: {"model": model, "status": "success"}), identity_version="1.0")
        registry.register_backend("anthropic", MockProviderBackend(side_effect=lambda model, _args, _ctx: {"model": model, "status": "success"}), identity_version="1.0")
        registry.register_persona_payload("analyst", "v1", {"role": "data-analyst"})
        registry.register_persona_payload("developer", "v1", {"role": "developer"})
        registry.register_cluster_payload("prod", "v1", {"tier": "production"})
        registry.register_cluster_payload("dev", "v1", {"tier": "development"})
        ctx = ExecutionContext()

        # Get backend and execute
        backend = registry.get_backend("openai")
        result = backend.execute("gpt-4", {"prompt": "test"}, ctx)
        self.assertEqual(result["status"], "success")

        # Get personas
        analyst = registry.get_persona_payload("analyst", "v1")
        self.assertEqual(analyst["role"], "data-analyst")

        # Get clusters
        prod = registry.get_cluster_payload("prod", "v1")
        self.assertEqual(prod["tier"], "production")


if __name__ == "__main__":
    unittest.main()
