from __future__ import annotations

from pathlib import Path
import unittest

from chord.ir.types import ClusterIR, PersonaIR, StringIR
from chord.stdlib.loader import StdlibRegistry
from chorais.cluster.registry import ClusterRegistry
from chorais.cluster.registry import ClusterCapabilities
from chorais.cluster.registry import ClusterCapabilityError
from chorais.execution.federation_metadata_bridge import (
    FederationContext,
    project_federation_metadata,
    validate_federation_metadata,
)
from chorais.execution.governance_metadata_bridge import (
    GovernanceBridgeContext,
    project_governance_metadata,
    validate_governance_metadata_authoritative,
)
from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.registry_errors import RegistryIdentityVersionError
from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.shim_lifecycle_bridge import (
    RegistryShimMetadata,
    ShimLifecycleContext,
    attach_shim_coupling_metadata,
    attach_shim_metadata,
    validate_shim_metadata,
)
from chorais.memory.adapter import MemoryBackendNotFoundError
from chorais.memory.registry import MemoryCapabilities, MemoryCapabilityError, MemoryRegistry
from chorais.persona.registry import PersonaRegistry
from chorais.persona.registry import PersonaCapabilities, PersonaCapabilityError
from chorais.persona.registry import PersonaNotFoundError
from chorais.providers.adapter import ProviderNotFoundError
from chorais.providers.registry import (
    ProviderCapabilities,
    ProviderCapabilityError,
    ProviderMetadataError,
    ProviderRegistry,
)
from chorais.registry_entry_boundary_adapter import RegistryEntry
from chorais.safety.adapter import SafetyPipelineNotFoundError
from chorais.safety.registry import SafetyCapabilities, SafetyCapabilityError, SafetyRegistry


class _ProviderAdapter:
    pass


class _MemoryAdapter:
    pass


class _SafetyAdapter:
    pass


class TestX81AuthoritativeStorageRegistries(unittest.TestCase):
    def test_provider_registry_stores_entry_and_adapter(self) -> None:
        registry = ProviderRegistry()
        adapter = _ProviderAdapter()

        registry.register("openai", adapter, identity_version="1.0")

        self.assertIs(registry.get("openai"), adapter)
        entry = registry.get_entry("openai")
        self.assertIsInstance(entry, RegistryEntry)
        self.assertIn("adapter", entry.adapter_config)
        self.assertIs(entry.adapter_config["adapter"], adapter)

    def test_provider_registry_metadata_is_snapshot(self) -> None:
        registry = ProviderRegistry()
        adapter = _ProviderAdapter()
        metadata = {
            "security_contract": {"trust_level": "authorized"},
            "governance_contract": {"risk_class": "medium", "impact_class": "medium"},
            "provenance_contract": {"source": "test"},
            "federation_contract": {"source": "test"},
            "version_contract": {"schema_version": "1.0.0"},
        }

        registry.register("openai", adapter, metadata_extensions=metadata, identity_version="1.0")
        metadata["security_contract"]["trust_level"] = "tampered"

        self.assertEqual(
            registry.get_entry("openai").metadata_extensions["security_contract"]["trust_level"],
            "authorized",
        )

    def test_provider_registry_rejects_structurally_invalid_metadata(self) -> None:
        registry = ProviderRegistry()
        with self.assertRaises(ProviderMetadataError):
            registry.register(
                "openai",
                _ProviderAdapter(),
                metadata_extensions={"security_contract": "not-a-mapping"},
             identity_version="1.0")

    def test_registry_preserves_canonical_metadata_contract_keys(self) -> None:
        # B-category test retirement: legacy side-channel normalization assertions are obsolete post-P02.
        registry = ProviderRegistry()
        registry.register(
            "openai",
            _ProviderAdapter(),
            metadata_extensions={
                "security_contract": {"trust_level": "authorized"},
                "governance_contract": {"risk_class": "medium", "impact_class": "medium"},
                "provenance_contract": {"source": "workspace"},
                "federation_contract": {
                    "source_id": "workspace:openai",
                    "source_type": "workspace",
                    "source_uri": "workspace://openai",
                    "trust_level": "local",
                    "precedence_policy": "local-default",
                    "conflict_policy": "local-default",
                    "federation_boundary": "local",
                    "extension_points": [],
                    "source_lineage": ["workspace:openai"],
                },
                "version_contract": {"schema_version": "1.0.0"},
            },
         identity_version="1.0")

        metadata = registry.get_entry("openai").metadata_extensions
        self.assertIn("security_contract", metadata)
        self.assertIn("governance_contract", metadata)
        self.assertIn("provenance_contract", metadata)
        self.assertIn("federation_contract", metadata)
        self.assertNotIn("security_metadata", metadata)
        self.assertNotIn("governance_metadata", metadata)
        self.assertNotIn("provenance_metadata", metadata)
        self.assertNotIn("federation_metadata", metadata)

    def test_persona_registry_stores_entry_and_payload(self) -> None:
        registry = PersonaRegistry()
        payload = {"provider": "openai", "model": "gpt-4"}

        registry.register("Analyst@1.0", payload)

        self.assertEqual(registry.get("Analyst@1.0")["model"], "gpt-4")
        entry = registry.get_entry("Analyst@1.0")
        self.assertIsInstance(entry, RegistryEntry)
        self.assertEqual(entry.adapter_config["adapter"]["provider"], "openai")

    def test_cluster_registry_stores_entry_and_payload(self) -> None:
        registry = ClusterRegistry()
        payload = {"personas": ["Analyst@1.0", "Reviewer@1.0"]}

        registry.register("Review@1.0", payload)

        self.assertEqual(registry.get("Review@1.0")["personas"], ["Analyst@1.0", "Reviewer@1.0"])
        entry = registry.get_entry("Review@1.0")
        self.assertIsInstance(entry, RegistryEntry)
        self.assertEqual(entry.adapter_config["adapter"]["personas"], ["Analyst@1.0", "Reviewer@1.0"])

    def test_registry_get_missing_is_keyerror_compatible(self) -> None:
        registries = [ProviderRegistry(), MemoryRegistry(), SafetyRegistry()]
        for registry in registries:
            with self.assertRaises(KeyError):
                registry.get("missing")

    def test_capabilities_dual_storage_provider_registry(self) -> None:
        registry = ProviderRegistry()
        adapter = _ProviderAdapter()
        caps = ProviderCapabilities(supports_streaming=True, supports_tools=True)

        registry.register("openai", adapter, capabilities=caps, identity_version="1.0")

        self.assertIs(registry.get_capabilities("openai"), caps)
        self.assertIs(
            registry.get_entry("openai").metadata_extensions["capabilities_contract"],
            caps,
        )

    def test_capabilities_dual_storage_memory_safety_persona_cluster(self) -> None:
        memory = MemoryRegistry()
        safety = SafetyRegistry()
        persona = PersonaRegistry()
        cluster = ClusterRegistry()

        memory_caps = MemoryCapabilities(supports_embedding=True)
        safety_caps = SafetyCapabilities(supports_streaming=True)
        persona_caps = PersonaCapabilities(supports_provider_mapping=True)
        cluster_caps = ClusterCapabilities(supports_persona_routing=True)

        memory.register("vec", _MemoryAdapter(), capabilities=memory_caps, identity_version="1.0")
        safety.register("safe", _SafetyAdapter(), capabilities=safety_caps, identity_version="1.0")
        persona.register("Analyst@1.0", {"provider": "openai"}, capabilities=persona_caps)
        cluster.register("Review@1.0", {"personas": ["Analyst@1.0"]}, capabilities=cluster_caps)

        self.assertIs(memory.get_capabilities("vec"), memory_caps)
        self.assertIs(safety.get_capabilities("safe"), safety_caps)
        self.assertIs(persona.capabilities("Analyst@1.0"), persona_caps)
        self.assertIs(cluster.capabilities("Review@1.0"), cluster_caps)

        self.assertIs(memory.get_entry("vec").metadata_extensions["capabilities_contract"], memory_caps)
        self.assertIs(safety.get_entry("safe").metadata_extensions["capabilities_contract"], safety_caps)
        self.assertIs(
            persona.get_entry("Analyst@1.0").metadata_extensions["capabilities_contract"],
            persona_caps,
        )
        self.assertIs(
            cluster.get_entry("Review@1.0").metadata_extensions["capabilities_contract"],
            cluster_caps,
        )

    def test_validate_capabilities_rejects_wrong_types(self) -> None:
        with self.assertRaises(ProviderCapabilityError):
            ProviderRegistry().register("openai", _ProviderAdapter(), capabilities="bad", identity_version="1.0")  # type: ignore[arg-type]
        with self.assertRaises(MemoryCapabilityError):
            MemoryRegistry().register("vec", _MemoryAdapter(), capabilities="bad", identity_version="1.0")  # type: ignore[arg-type]
        with self.assertRaises(SafetyCapabilityError):
            SafetyRegistry().register("safe", _SafetyAdapter(), capabilities="bad", identity_version="1.0")  # type: ignore[arg-type]
        with self.assertRaises(PersonaCapabilityError):
            PersonaRegistry().register("Analyst@1.0", {}, capabilities="bad")  # type: ignore[arg-type]
        with self.assertRaises(ClusterCapabilityError):
            ClusterRegistry().register("Review@1.0", {}, capabilities="bad")  # type: ignore[arg-type]


class TestX81AuthoritativeStorageHubIntegration(unittest.TestCase):
    def test_hub_get_entry_and_unwrap(self) -> None:
        providers = ProviderRegistry()
        memory = MemoryRegistry()
        safety = SafetyRegistry()

        provider_adapter = _ProviderAdapter()
        memory_adapter = _MemoryAdapter()
        safety_adapter = _SafetyAdapter()

        providers.register("openai", provider_adapter, identity_version="1.0")
        memory.register("vector", memory_adapter, identity_version="1.0")
        safety.register("content_filter", safety_adapter, identity_version="1.0")

        hub = RuntimeRegistryHub(
            providers=providers,
            memory=memory,
            safety=safety,
        )

        provider_entry = hub.get_entry("providers", "openai")
        self.assertIsInstance(provider_entry, RegistryEntry)
        self.assertIs(provider_entry.adapter_config["adapter"], provider_adapter)

        self.assertIs(hub.get_provider("openai"), provider_adapter)
        self.assertIs(hub.get_memory_backend("vector"), memory_adapter)
        self.assertIs(hub.get_safety_pipeline("content_filter"), safety_adapter)

    def test_hub_metadata_contract_accessors(self) -> None:
        providers = ProviderRegistry()
        providers.register(
            "openai",
            _ProviderAdapter(),
            metadata_extensions={
                "security_contract": {"trust_level": "authorized", "source": "workspace"},
                "governance_contract": {"risk_class": "medium", "impact_class": "medium"},
                "provenance_contract": {"source": "workspace", "source_type": "workspace"},
                "federation_contract": {
                    "source_id": "workspace:openai",
                    "source_type": "workspace",
                    "source_uri": "workspace://openai",
                    "trust_level": "local",
                    "precedence_policy": "local-default",
                    "conflict_policy": "local-default",
                    "federation_boundary": "local",
                    "extension_points": [],
                    "source_lineage": ["workspace:openai"],
                },
                "precedence_contract": {
                    "layer": "runtime_registry_hub",
                    "source_type": "workspace",
                    "overlay_depth": 0,
                    "override_flags": {},
                    "precedence_policy": "authoritative",
                    "federation_precedence": None,
                },
            },
         identity_version="1.0")

        hub = RuntimeRegistryHub(
            providers=providers,
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
        )

        metadata = hub.get_metadata("providers", "openai")
        self.assertIn("security_contract", metadata)
        self.assertIn("governance_contract", metadata)
        self.assertIsNotNone(hub.get_security_contract("providers", "openai"))
        self.assertIsNotNone(hub.get_governance_contract("providers", "openai"))
        self.assertIsNotNone(hub.get_provenance_contract("providers", "openai"))
        self.assertIsNotNone(hub.get_federation_contract("providers", "openai"))
        self.assertIsNotNone(hub.get_precedence_contract("providers", "openai"))

    def test_hub_get_capabilities_accessor_returns_registry_capabilities_contract(self) -> None:
        providers = ProviderRegistry()
        caps = ProviderCapabilities(supports_streaming=True)
        providers.register("openai", _ProviderAdapter(), capabilities=caps, identity_version="1.0")

        hub = RuntimeRegistryHub(
            providers=providers,
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
        )

        self.assertIs(hub.get_capabilities("providers", "openai"), caps)
        self.assertIs(hub.get_provider_capabilities("openai"), caps)

    def test_builder_populates_registry_entries_and_missing_metadata_diagnostics(self) -> None:
        provider_adapter = _ProviderAdapter()

        hub = (
            RuntimeRegistryHubBuilder()
            .with_provider("openai", provider_adapter, identity_version="1.0")
            .with_persona("Analyst@1.0", {"provider": "openai", "model": "gpt-4"})
            .with_cluster("Review@1.0", {"personas": ["Analyst@1.0"]})
            .build()
        )

        provider_entry = hub.get_entry("providers", "openai")
        persona_entry = hub.get_entry("personas", "Analyst@1.0")
        cluster_entry = hub.get_entry("clusters", "Review@1.0")

        for entry in (provider_entry, persona_entry, cluster_entry):
            self.assertIsInstance(entry, RegistryEntry)

        self.assertTrue(hub.providers.boundary_diagnostics)
        self.assertTrue(hub.personas.boundary_diagnostics)
        self.assertTrue(hub.clusters.boundary_diagnostics)

    def test_alias_views_use_single_store(self) -> None:
        safety = SafetyRegistry()
        persona = PersonaRegistry()
        cluster = ClusterRegistry()

        self.assertIs(safety._pipelines, safety._adapters)
        self.assertIs(persona._payloads, persona._adapters)
        self.assertIs(cluster._payloads, cluster._adapters)

    def test_iter_entries_returns_registered_entries(self) -> None:
        providers = ProviderRegistry()
        providers.register("openai", _ProviderAdapter(), identity_version="1.0")
        providers.register("anthropic", _ProviderAdapter(), identity_version="1.0")

        ids = sorted(entry.id for entry in providers.iter_entries())
        self.assertEqual(ids, ["anthropic", "openai"])

    def test_hub_list_registries_and_entries(self) -> None:
        providers = ProviderRegistry()
        memory = MemoryRegistry()
        safety = SafetyRegistry()

        providers.register("openai", _ProviderAdapter(), identity_version="1.0")
        providers.register("anthropic", _ProviderAdapter(), identity_version="1.0")

        hub = RuntimeRegistryHub(providers=providers, memory=memory, safety=safety)
        self.assertIn("providers", hub.list_registries())
        entries = hub.list_entries("providers")
        self.assertEqual(sorted(entry.id for entry in entries), ["anthropic", "openai"])

    def test_hub_get_entry_aliases_and_keyerror_contract(self) -> None:
        providers = ProviderRegistry()
        memory = MemoryRegistry()
        safety = SafetyRegistry()
        providers.register("openai", _ProviderAdapter(), identity_version="1.0")
        hub = RuntimeRegistryHub(providers=providers, memory=memory, safety=safety)

        self.assertIsInstance(hub.get_entry("provider", "openai"), RegistryEntry)

        with self.assertRaises(KeyError):
            hub.get_entry("providers", "missing")

        with self.assertRaises(KeyError):
            hub.get_entry("unknown-category", "openai")

    def test_hub_typed_accessors_preserve_domain_errors(self) -> None:
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            personas=PersonaRegistry(),
            clusters=ClusterRegistry(),
        )

        with self.assertRaises(ProviderNotFoundError):
            hub.get_provider("missing")
        with self.assertRaises(MemoryBackendNotFoundError):
            hub.get_memory_backend("missing")
        with self.assertRaises(SafetyPipelineNotFoundError):
            hub.get_safety_pipeline("missing")
        with self.assertRaises(PersonaNotFoundError):
            hub.get_persona("missing")


class TestX81StdlibCanonicalEntries(unittest.TestCase):
    def test_stdlib_registers_canonical_registry_entries(self) -> None:
        registry = StdlibRegistry()

        persona = PersonaIR(name="Analyst", version="1.0.0", cognition={}, config={})
        cluster = ClusterIR(name="Review", version="1.0.0", cognition={}, config={})

        registry.register_persona("Analyst@1.0", persona, Path("standard_library/personas/analyst.chord"))
        registry.register_cluster("Review@1.0", cluster, Path("standard_library/clusters/review.chord"))

        persona_entry = registry.get_registry_entry("persona", "Analyst@1.0")
        cluster_entry = registry.get_registry_entry("cluster", "Review@1.0")

        self.assertIsNotNone(persona_entry)
        self.assertIsNotNone(cluster_entry)
        assert persona_entry is not None
        assert cluster_entry is not None
        self.assertEqual(persona_entry.category.value, "persona")
        self.assertEqual(cluster_entry.category.value, "cluster")
        self.assertIn("precedence_contract", persona_entry.metadata_extensions)
        self.assertIn("federation_contract", persona_entry.metadata_extensions)
        self.assertIn("governance_contract", persona_entry.metadata_extensions)
        self.assertIn("security_contract", persona_entry.metadata_extensions)

    def test_stdlib_overlay_materialization_returns_registry_entries(self) -> None:
        registry = StdlibRegistry()
        registry.replace_registry_overlay(
            "standard_library",
            {"default_profile": StringIR("chorais@1.0")},
            identity_version="1.0.0",
        )

        merged = registry.merged_registry_entries()
        self.assertIn("default_profile", merged)
        self.assertIsInstance(merged["default_profile"], RegistryEntry)
        self.assertIn("precedence_contract", merged["default_profile"].metadata_extensions)

    def test_stdlib_overlay_materialization_fails_closed_without_declared_version(self) -> None:
        # SF-2 REMOVED (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6): a non-empty
        # overlay written without a declared identity version fails closed
        # instead of materializing a fabricated "1.0.0" (ADR-0151).
        registry = StdlibRegistry()
        with self.assertRaises(RegistryIdentityVersionError):
            registry.replace_registry_overlay("standard_library", {"default_profile": StringIR("chorais@1.0")})
        with self.assertRaises(RegistryIdentityVersionError):
            registry.merge_registry_overlay("workspace", {"default_profile": StringIR("workspace@1.0")})


class TestX81MetadataBridgeConsolidation(unittest.TestCase):
    def test_governance_validator_reads_metadata_extensions_contract(self) -> None:
        governance_contract = project_governance_metadata(
            {
                "governance": {},
                "compatibility": {},
                "metadata": {"category": "providers"},
            },
            GovernanceBridgeContext(
                category="providers",
                entry_name="openai",
                source_type="workspace",
                layer="runtime_registry_hub",
            ),
        )
        entry = {
            "category": "providers",
            "entry_name": "openai",
            "metadata_extensions": {
                "governance_contract": governance_contract,
            },
        }

        # X.8.8.14: Use authoritative validation (shadow validation removed)
        diagnostics = validate_governance_metadata_authoritative(entry, diagnostic_mode=True)
        self.assertFalse(any(diag.get("code") == "X8830" for diag in diagnostics))

    def test_federation_validator_reads_metadata_extensions_contract(self) -> None:
        context = FederationContext(
            category="providers",
            entry_name="openai",
            source_id="workspace:openai",
            source_type="workspace",
            source_uri="workspace://openai",
            boundary="runtime_hub_construction",
        )
        federation_contract = project_federation_metadata(context)

        entry = {
            "metadata_extensions": {
                "federation_contract": federation_contract,
                "provenance_contract": {"source_type": "workspace"},
                "governance_contract": {"extensions": {"source_type": "workspace"}},
            }
        }

        diagnostics = validate_federation_metadata(entry, context)
        self.assertFalse(any(diag.get("code") == "X7900" for diag in diagnostics))

    def test_shim_coupling_attaches_contracts_to_metadata_extensions(self) -> None:
        entry = {"metadata_extensions": {}}
        attach_shim_metadata(
            entry,
            RegistryShimMetadata(
                shim_source="compat",
                shim_lifecycle_stage="deprecated",
                shim_reason="compatibility",
                shim_path="tests",
                shim_deprecation_level="warning",
            ),
        )
        attach_shim_coupling_metadata(entry)

        context = ShimLifecycleContext(
            category="providers",
            entry_name="legacy-openai",
            boundary="runtime_hub_construction",
            source_type="shim",
            lifecycle_stage="deprecated",
        )
        diagnostics = validate_shim_metadata(entry, context)

        self.assertIn("shim_contract", entry["metadata_extensions"])
        self.assertIn("provenance_contract", entry["metadata_extensions"])
        self.assertIn("security_contract", entry["metadata_extensions"])
        self.assertFalse(any(diag.get("code") == "X7709" for diag in diagnostics))


if __name__ == "__main__":
    unittest.main()
