from __future__ import annotations

import unittest

from chorais.runtime.provider_binding_v1 import (
    DefaultProviderBindingV1,
    ProviderBindingErrorV1,
    ProviderRegistryRecordV1,
)
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock


class TestProviderBindingV1X1355(unittest.TestCase):
    def setUp(self) -> None:
        self.binding = DefaultProviderBindingV1()

    def test_llm_generate_golden(self) -> None:
        providers = (
            ProviderRegistryRecordV1(
                provider_id="p1",
                provider_name="Alpha",
                provider_version="1.0.0",
                capabilities=("llm.generate",),
                enabled=True,
            ),
        )
        result = self.binding.bind_provider(capability="llm.generate", providers=providers)
        self.assertEqual(result.provider_id, "p1")
        envelope = result.envelope.to_canonical_dict()
        self.assertEqual(envelope["provider_name"], "Alpha")
        self.assertEqual(envelope["provider_version"], "1.0.0")
        self.assertEqual(envelope["capability"], "llm.generate")

    def test_embed_multiple_providers_deterministic_selection(self) -> None:
        providers = (
            ProviderRegistryRecordV1(
                provider_id="z",
                provider_name="Zeta",
                provider_version="1.0.0",
                capabilities=("embed",),
                enabled=True,
            ),
            ProviderRegistryRecordV1(
                provider_id="a",
                provider_name="Alpha",
                provider_version="2.0.0",
                capabilities=("embed",),
                enabled=True,
            ),
            ProviderRegistryRecordV1(
                provider_id="b",
                provider_name="Alpha",
                provider_version="1.0.0",
                capabilities=("embed",),
                enabled=True,
            ),
        )
        result = self.binding.bind_provider(capability="embed", providers=providers)
        self.assertEqual(result.provider_id, "b")
        self.assertEqual(result.envelope.to_canonical_dict()["provider_name"], "Alpha")
        self.assertEqual(result.envelope.to_canonical_dict()["provider_version"], "1.0.0")

    def test_http_fetch_with_provider_hint(self) -> None:
        providers = (
            ProviderRegistryRecordV1(
                provider_id="alpha",
                provider_name="Alpha",
                provider_version="1.0.0",
                capabilities=("http.fetch",),
                enabled=True,
            ),
            ProviderRegistryRecordV1(
                provider_id="beta",
                provider_name="Beta",
                provider_version="1.0.0",
                capabilities=("http.fetch",),
                enabled=True,
            ),
        )
        result = self.binding.bind_provider(
            capability="http.fetch",
            provider_hint="beta",
            provider_parameters={"timeout_ms": 1000},
            providers=providers,
        )
        self.assertEqual(result.provider_id, "beta")
        envelope = result.envelope.to_canonical_dict()
        self.assertEqual(envelope["capability"], "http.fetch")
        self.assertEqual(envelope["provider_parameters"]["timeout_ms"], 1000)

    def test_dark_no_provider_for_capability(self) -> None:
        providers = (
            ProviderRegistryRecordV1(
                provider_id="p1",
                provider_name="Alpha",
                provider_version="1.0.0",
                capabilities=("embed",),
                enabled=True,
            ),
        )
        with self.assertRaises(ProviderBindingErrorV1) as raised:
            self.binding.bind_provider(capability="llm.generate", providers=providers)
        self.assertEqual(raised.exception.error_type, "binding_error")
        self.assertEqual(raised.exception.error_code, "runtime.binding.capability_mismatch")

    def test_dark_provider_hint_not_found(self) -> None:
        providers = (
            ProviderRegistryRecordV1(
                provider_id="p1",
                provider_name="Alpha",
                provider_version="1.0.0",
                capabilities=("embed",),
                enabled=True,
            ),
        )
        with self.assertRaises(ProviderBindingErrorV1) as raised:
            self.binding.bind_provider(capability="embed", provider_hint="missing", providers=providers)
        self.assertEqual(raised.exception.error_code, "runtime.binding.provider_not_found")
        self.assertEqual(raised.exception.error_type, "binding_error")

    def test_dark_capability_mismatch_with_hint(self) -> None:
        providers = (
            ProviderRegistryRecordV1(
                provider_id="p1",
                provider_name="Alpha",
                provider_version="1.0.0",
                capabilities=("embed",),
                enabled=True,
            ),
        )
        with self.assertRaises(ProviderBindingErrorV1) as raised:
            self.binding.bind_provider(capability="rerank", provider_hint="p1", providers=providers)
        self.assertEqual(raised.exception.error_code, "runtime.binding.capability_mismatch")

    def test_dark_provider_disabled(self) -> None:
        providers = (
            ProviderRegistryRecordV1(
                provider_id="p1",
                provider_name="Alpha",
                provider_version="1.0.0",
                capabilities=("embed",),
                enabled=False,
            ),
        )
        with self.assertRaises(ProviderBindingErrorV1) as raised:
            self.binding.bind_provider(capability="embed", provider_hint="p1", providers=providers)
        self.assertEqual(raised.exception.error_code, "runtime.binding.provider_disabled")
        self.assertEqual(raised.exception.error_type, "binding_error")

    def test_dark_malformed_input_schema_error(self) -> None:
        with self.assertRaises(ProviderBindingErrorV1) as raised:
            self.binding.bind_provider(capability="", providers=())
        self.assertEqual(raised.exception.error_type, "schema_error")
        self.assertEqual(raised.exception.error_code, "runtime.binding.schema_error")

    def test_integration_provider_adapter_uses_binding(self) -> None:
        workspace = ProviderBackedWorkspaceAdapter()
        adapter = DefaultProviderAdapter(workspace_adapter=workspace)
        context = PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=("llm_generate",), providers=("provider.default",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
        )

        target = adapter.bind_target(
            provider_id="provider.default",
            tool_id="llm_generate",
            call_kind="tool",
            context=context,
            request_metadata={},
        )
        binding = target.binding_metadata["provider_binding"]
        self.assertEqual(binding["capability"], "llm.generate")
        self.assertEqual(binding["provider_name"], "Provider Default")
        self.assertEqual(binding["provider_version"], "1.0.0")


if __name__ == "__main__":
    unittest.main()
