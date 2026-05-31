from __future__ import annotations

import unittest

from chorais.providers.models import ProviderRequest, ProviderSignal
from ensemble.providers import AdapterInvocationContext, ProviderBundleLoader


class TestProviderGoldenX101(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = ProviderBundleLoader()
        self.registry.load()

    def test_provider_bundles_load_deterministically(self) -> None:
        first = self.registry.list_provider_ids()
        second = self.registry.list_provider_ids()
        self.assertEqual(first, ("echo-basic", "upper-ops"))
        self.assertEqual(first, second)

    def test_provider_capabilities_resolve_deterministically(self) -> None:
        first = self.registry.resolve_capabilities("upper-ops")
        second = self.registry.resolve_capabilities("upper-ops")
        self.assertEqual(first, second)
        self.assertEqual(first["supported_models"], ["upper-v1", "upper-v2"])
        self.assertTrue(first["supports_streaming"])

    def test_provider_persona_compatibility(self) -> None:
        self.assertTrue(self.registry.validate_persona_compatibility("echo-basic", "initiator"))
        self.assertFalse(self.registry.validate_persona_compatibility("echo-basic", "operator"))

    def test_provider_governance_compatibility(self) -> None:
        self.assertTrue(self.registry.validate_governance_compatibility("echo-basic", "baseline"))
        self.assertFalse(self.registry.validate_governance_compatibility("upper-ops", "baseline"))

    def test_provider_selection_is_deterministic(self) -> None:
        selected = self.registry.select_provider(required_model="upper-v1", require_streaming=True)
        self.assertEqual(selected, "upper-ops")

        selected_by_tie = self.registry.select_provider(persona_id="analyst")
        self.assertEqual(selected_by_tie, "echo-basic")

    def test_provider_adapter_invocation(self) -> None:
        request = ProviderRequest(
            provider_name="echo-basic",
            model_name="echo-v1",
            signal=ProviderSignal(text="hello world"),
            parameters={"temperature": 0.0},
            metadata={"trace": "x101"},
        )

        response = self.registry.invoke(
            "echo-basic",
            request,
            context=AdapterInvocationContext(request_id="req-1"),
        )

        self.assertEqual(response.output_text, "echo:hello world")
        self.assertEqual(response.provider_name, "echo-basic")
        self.assertEqual(dict(response.metadata).get("request_id"), "req-1")


if __name__ == "__main__":
    unittest.main()
