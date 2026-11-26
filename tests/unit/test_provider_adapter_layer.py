from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chord.ir.types import PersonaIR, StringIR
from chorais.providers.adapter import (
    ProviderAdapter,
    ProviderInvocationError,
    ProviderNotFoundError,
    ProviderRequest,
    ProviderResponse,
)
from chorais.providers.models import ProviderSignal
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderCapabilities, ProviderRegistry
from chorais.runtime.context import ExecutionContextBuilder
from chorais.runtime.persona_executor import PersonaExecutor, PersonaProviderError


def _persona(provider: str = "openai", model: str = "gpt-4") -> PersonaIR:
    return PersonaIR(
        name="Analyst",
        version="1.0",
        cognition={},
        config={
            "provider": StringIR(provider),
            "model": StringIR(model),
        },
        profile="major",
    )


class TestProviderAdapterInterface(unittest.TestCase):
    def test_adapter_is_abstract(self):
        with self.assertRaises(TypeError):
            ProviderAdapter()


class TestProviderRequestResponseTypes(unittest.TestCase):
    def test_request_type_fields(self):
        signal = ProviderSignal(
            text="hello",
            metadata={"k": "v"},
            source="user",
            timestamp=datetime.now(timezone.utc),
        )
        request = ProviderRequest(
            provider_name="mock",
            model_name="gpt-4",
            signal=signal,
            parameters={"temperature": 0.2, "max_tokens": 128},
            metadata={"k": "v"},
        )
        self.assertEqual(request.model_name, "gpt-4")
        self.assertEqual(request.signal.text, "hello")
        self.assertEqual(request.temperature, 0.2)
        self.assertEqual(request.max_tokens, 128)
        self.assertEqual(request.metadata["k"], "v")

    def test_response_type_fields(self):
        response = ProviderResponse(
            provider_name="mock",
            model_name="gpt-4",
            output_text="world",
            raw_output={"id": "abc"},
            metadata={"provider": "mock"},
        )
        self.assertEqual(response.output_text, "world")
        self.assertEqual(response.raw_output["id"], "abc")
        self.assertEqual(response.metadata["provider"], "mock")


class TestProviderRegistry(unittest.TestCase):
    def test_register_and_get_adapter(self):
        registry = ProviderRegistry()
        adapter = MockProviderAdapter(default_output="ok")
        registry.register("mock", adapter, identity_version="1.0")

        resolved = registry.get("mock")
        self.assertIs(resolved, adapter)

    def test_get_missing_provider_raises_typed_error(self):
        registry = ProviderRegistry()
        with self.assertRaises(ProviderNotFoundError):
            registry.get("does-not-exist")

    def test_capability_registry(self):
        registry = ProviderRegistry()
        caps = ProviderCapabilities(supports_streaming=True, metadata={"tier": "gold"})
        registry.register_capabilities("openai", caps)

        resolved = registry.get_capabilities("openai")
        self.assertTrue(resolved.supports_streaming)
        self.assertEqual(resolved.metadata["tier"], "gold")


class TestMockProviderAdapter(unittest.TestCase):
    def test_mock_provider_deterministic_output(self):
        adapter = MockProviderAdapter(default_output="default", model_outputs={"gpt-4": "deterministic"})
        context = ExecutionContextBuilder().from_ir(_persona())

        response = adapter.invoke(
            ProviderRequest(
                provider_name="openai",
                model_name="gpt-4",
                signal=ProviderSignal(
                    text="hi",
                    metadata={},
                    source="user",
                    timestamp=datetime.now(timezone.utc),
                ),
                parameters={"temperature": 0.0, "max_tokens": 64},
                metadata={},
            ),
            context,
        )

        self.assertEqual(response.output, "deterministic")
        self.assertEqual(response.provider_metadata["model"], "gpt-4")

    def test_mock_provider_failure_typed_error(self):
        adapter = MockProviderAdapter(should_fail=True, failure_message="boom")
        context = ExecutionContextBuilder().from_ir(_persona())

        with self.assertRaises(ProviderInvocationError):
            adapter.invoke(
                ProviderRequest(
                    provider_name="openai",
                    model_name="gpt-4",
                    signal=ProviderSignal(
                        text="hi",
                        metadata={},
                        source="user",
                        timestamp=datetime.now(timezone.utc),
                    ),
                    parameters={"temperature": 0.0, "max_tokens": 64},
                    metadata={},
                ),
                context,
            )


class TestPersonaExecutorProviderIntegration(unittest.TestCase):
    def test_persona_executor_invokes_provider_adapter(self):
        registry = ProviderRegistry()
        adapter = MockProviderAdapter(model_outputs={"gpt-4": "adapter-ok"})
        registry.register("openai", adapter, identity_version="1.0")

        persona = _persona(provider="openai", model="gpt-4")
        context = ExecutionContextBuilder().from_ir(persona)

        result = PersonaExecutor(registry).execute(persona, {"prompt": "hello"}, context)

        self.assertEqual(result.output, "adapter-ok")
        self.assertEqual(adapter.invocation_count, 1)
        self.assertEqual(adapter.calls[0]["prompt"], "hello")

    def test_provider_selection_from_expansions(self):
        registry = ProviderRegistry()
        primary = MockProviderAdapter(model_outputs={"gpt-4": "primary"})
        override = MockProviderAdapter(model_outputs={"gpt-4o": "override"})
        registry.register("openai", primary, identity_version="1.0")
        registry.register("azure", override, identity_version="1.0")

        persona = _persona(provider="openai", model="gpt-4")
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [
            {
                "provider": "azure",
                "model": "gpt-4o",
                "temperature": 0.3,
                "max_tokens": 42,
            }
        ]

        result = PersonaExecutor(registry).execute(persona, {"prompt": "route via expansion"}, context)

        self.assertEqual(result.output, "override")
        self.assertEqual(primary.invocation_count, 0)
        self.assertEqual(override.invocation_count, 1)
        self.assertEqual(override.calls[0]["temperature"], 0.3)
        self.assertEqual(override.calls[0]["max_tokens"], 42)

    def test_missing_provider_emits_typed_persona_provider_error(self):
        registry = ProviderRegistry()
        persona = _persona(provider="openai", model="gpt-4")
        context = ExecutionContextBuilder().from_ir(persona)

        with self.assertRaises(PersonaProviderError) as cm:
            PersonaExecutor(registry).execute(persona, {"prompt": "x"}, context)

        self.assertIn("adapter lookup failed", str(cm.exception))

    def test_provider_normalization_failure_emits_typed_error(self):
        class BadAdapter(ProviderAdapter):
            def capabilities(self):
                return {}

            def invoke(self, request, context):  # type: ignore[override]
                return {"raw": {"broken": True}}

        registry = ProviderRegistry()
        registry.register("openai", BadAdapter(), identity_version="1.0")

        persona = _persona(provider="openai", model="gpt-4")
        context = ExecutionContextBuilder().from_ir(persona)

        with self.assertRaises(PersonaProviderError) as cm:
            PersonaExecutor(registry).execute(persona, {"prompt": "x"}, context)

        self.assertIn("missing string output/text", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
