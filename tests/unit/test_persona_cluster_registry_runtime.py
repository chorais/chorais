from __future__ import annotations

import unittest

from chorais.cluster.registry import ClusterCapabilities, ClusterRegistry
from chorais.execution.compat import coerce_runtime_registry_hub
from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chorais.execution.runtime_registry import RegistryProtocolError, RuntimeRegistry
from chorais.persona.registry import PersonaCapabilities, PersonaRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.memory.registry import MemoryRegistry
from chorais.safety.registry import SafetyRegistry


class _BrokenRegistryMissingList:
    def get(self, name: str):
        return None

    def capabilities(self, name: str):
        return {}


class TestPersonaRegistry(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = PersonaRegistry()

    def test_register_and_get(self) -> None:
        self.registry.register("Analyst@1.0", {"provider": "openai", "model": "gpt-4"})
        payload = self.registry.get("Analyst@1.0")
        self.assertEqual(payload["provider"], "openai")

    def test_register_capabilities_and_lookup(self) -> None:
        self.registry.register("Analyst@1.0", {"provider": "openai", "model": "gpt-4"})
        self.registry.register_capabilities(
            "Analyst@1.0",
            PersonaCapabilities(supports_provider_mapping=True, metadata={"tier": "core"}),
        )
        caps = self.registry.capabilities("Analyst@1.0")
        self.assertTrue(caps.supports_provider_mapping)
        self.assertEqual(caps.metadata["tier"], "core")

    def test_resolve_provider_mapping_from_payload(self) -> None:
        self.registry.register("Analyst@1.0", {"provider": "openai", "model": "gpt-4"})
        mapping = self.registry.resolve_provider_mapping("Analyst@1.0")
        self.assertEqual(mapping.provider, "openai")
        self.assertEqual(mapping.model, "gpt-4")

    def test_resolve_provider_mapping_from_explicit_override(self) -> None:
        self.registry.register("Analyst@1.0", {"provider": "openai", "model": "gpt-4"})
        self.registry.register_provider_mapping(
            "Analyst@1.0",
            provider="azure",
            model="gpt-4o",
            metadata={"reason": "policy"},
        )
        mapping = self.registry.resolve_provider_mapping("Analyst@1.0")
        self.assertEqual(mapping.provider, "azure")
        self.assertEqual(mapping.model, "gpt-4o")
        self.assertEqual(mapping.metadata["reason"], "policy")


class TestClusterRegistry(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = ClusterRegistry()

    def test_register_and_get(self) -> None:
        self.registry.register("Review@1.0", {"personas": ["Analyst@1.0", "Reviewer@1.0"]})
        payload = self.registry.get("Review@1.0")
        self.assertEqual(payload["personas"], ["Analyst@1.0", "Reviewer@1.0"])

    def test_register_capabilities_and_lookup(self) -> None:
        self.registry.register("Review@1.0", {"personas": ["Analyst@1.0"]})
        self.registry.register_capabilities(
            "Review@1.0",
            ClusterCapabilities(supports_persona_routing=True, metadata={"mode": "broadcast"}),
        )
        caps = self.registry.capabilities("Review@1.0")
        self.assertTrue(caps.supports_persona_routing)
        self.assertEqual(caps.metadata["mode"], "broadcast")

    def test_resolve_persona_mapping_from_payload(self) -> None:
        self.registry.register("Review@1.0", {"personas": ["Analyst@1.0"]})
        mapping = self.registry.resolve_persona_mapping("Review@1.0")
        self.assertEqual(mapping.personas, ["Analyst@1.0"])

    def test_resolve_persona_mapping_from_explicit_override(self) -> None:
        self.registry.register("Review@1.0", {"personas": ["Analyst@1.0"]})
        self.registry.register_persona_mapping("Review@1.0", ["Reviewer@1.0"], metadata={"strategy": "canary"})
        mapping = self.registry.resolve_persona_mapping("Review@1.0")
        self.assertEqual(mapping.personas, ["Reviewer@1.0"])
        self.assertEqual(mapping.metadata["strategy"], "canary")


class TestRuntimeRegistryProtocolAndHub(unittest.TestCase):
    def test_category_registries_conform_to_protocol(self) -> None:
        self.assertIsInstance(ProviderRegistry(), RuntimeRegistry)
        self.assertIsInstance(MemoryRegistry(), RuntimeRegistry)
        self.assertIsInstance(SafetyRegistry(), RuntimeRegistry)
        self.assertIsInstance(PersonaRegistry(), RuntimeRegistry)
        self.assertIsInstance(ClusterRegistry(), RuntimeRegistry)

    def test_hub_accepts_protocol_compliant_registries(self) -> None:
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            personas=PersonaRegistry(),
            clusters=ClusterRegistry(),
        )
        self.assertIsInstance(hub, RuntimeRegistryHub)

    def test_hub_rejects_non_protocol_registry(self) -> None:
        with self.assertRaises(RegistryProtocolError):
            RuntimeRegistryHub(
                providers=_BrokenRegistryMissingList(),  # type: ignore[arg-type]
                memory=MemoryRegistry(),
                safety=SafetyRegistry(),
            )

    def test_hub_exposes_persona_and_cluster_registries(self) -> None:
        personas = PersonaRegistry()
        personas.register("Analyst@1.0", {"provider": "openai", "model": "gpt-4"})

        clusters = ClusterRegistry()
        clusters.register("Review@1.0", {"personas": ["Analyst@1.0"]})

        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            personas=personas,
            clusters=clusters,
        )
        self.assertEqual(hub.get_persona("Analyst@1.0")["model"], "gpt-4")
        self.assertEqual(hub.get_cluster("Review@1.0")["personas"], ["Analyst@1.0"])
        self.assertIs(hub.get_registry("personas"), personas)
        self.assertIs(hub.get_registry("clusters"), clusters)

    def test_coerce_hub_wraps_legacy_persona_and_cluster_lookup(self) -> None:
        legacy = MockProviderRegistry()
        legacy.register_backend("openai", MockProviderBackend(response={"text": "ok"}), identity_version="1.0")
        legacy.register_persona_payload("Analyst", "1.0", {"provider": "openai", "model": "gpt-4"})
        legacy.register_cluster_payload("Review", "1.0", {"personas": ["Analyst@1.0"]})

        hub = coerce_runtime_registry_hub(legacy)
        self.assertEqual(hub.personas.get("Analyst@1.0")["model"], "gpt-4")
        self.assertEqual(hub.clusters.get("Review@1.0")["personas"], ["Analyst@1.0"])


if __name__ == "__main__":
    unittest.main()
