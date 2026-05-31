from __future__ import annotations

import unittest

from chorais.runtime import DefaultProviderBindingV1, ProviderBindingErrorV1, ProviderRegistryRecordV1


class TestProviderBindingFastlaneX13(unittest.TestCase):
    def setUp(self) -> None:
        self.binding = DefaultProviderBindingV1()

    def test_provider_not_found_capability_mismatch_and_provider_disabled(self) -> None:
        providers = (
            ProviderRegistryRecordV1(
                provider_id="provider.embedding-only",
                provider_name="Provider EmbeddingOnly",
                provider_version="1.0.0",
                capabilities=("embed",),
                enabled=True,
            ),
            ProviderRegistryRecordV1(
                provider_id="provider.disabled",
                provider_name="Provider Disabled",
                provider_version="1.0.0",
                capabilities=("llm.generate",),
                enabled=False,
            ),
        )

        with self.assertRaises(ProviderBindingErrorV1) as missing:
            self.binding.bind_provider(capability="llm.generate", provider_hint="provider.unknown", providers=providers)
        self.assertEqual(missing.exception.error_code, "runtime.binding.provider_not_found")

        with self.assertRaises(ProviderBindingErrorV1) as mismatch:
            self.binding.bind_provider(capability="llm.generate", provider_hint="provider.embedding-only", providers=providers)
        self.assertEqual(mismatch.exception.error_code, "runtime.binding.capability_mismatch")

        with self.assertRaises(ProviderBindingErrorV1) as disabled:
            self.binding.bind_provider(capability="llm.generate", provider_hint="provider.disabled", providers=providers)
        self.assertEqual(disabled.exception.error_code, "runtime.binding.provider_disabled")

    def test_deterministic_provider_selection_and_binding_envelope(self) -> None:
        providers = (
            ProviderRegistryRecordV1(
                provider_id="z",
                provider_name="Zeta",
                provider_version="1.0.0",
                capabilities=("llm.generate",),
            ),
            ProviderRegistryRecordV1(
                provider_id="b",
                provider_name="Alpha",
                provider_version="1.0.0",
                capabilities=("llm.generate",),
            ),
            ProviderRegistryRecordV1(
                provider_id="a",
                provider_name="Alpha",
                provider_version="2.0.0",
                capabilities=("llm.generate",),
            ),
        )
        one = self.binding.bind_provider(capability="llm.generate", providers=providers)
        two = self.binding.bind_provider(capability="llm.generate", providers=providers)
        self.assertEqual(one.provider_id, "b")
        self.assertEqual(one.provider_id, two.provider_id)
        self.assertEqual(one.envelope.to_canonical_dict(), two.envelope.to_canonical_dict())
        self.assertEqual(one.envelope.to_canonical_dict()["provider_name"], "Alpha")


if __name__ == "__main__":
    unittest.main()
