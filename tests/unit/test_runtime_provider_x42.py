from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import MappingProxyType

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.providers.adapter import ProviderAdapter, ProviderRequest, ProviderResponse
from chorais.providers.models import ProviderBackendCapabilities, ProviderSignal
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderCapabilities, ProviderRegistry
from chorais.safety.registry import SafetyRegistry
from chorais.runtime.context import (
    ExecutionContext,
    MemoryContext,
    ProviderContext,
    ScenaRuntimeContext,
    TokenBudgetContext,
)
from chorais.runtime.errors import (
    ProviderFallbackRuntimeError,
    ProviderInvocationRuntimeError,
    ProviderMalformedResponseRuntimeError,
    ProviderSelectionRuntimeError,
    ProviderTokenLimitRuntimeError,
)
from chorais.runtime.provider_runtime import (
    fallback_to_next_provider,
    invoke_provider,
    select_provider,
)


class _BadAdapter(ProviderAdapter):
    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities()

    def invoke(self, request: ProviderRequest, context):  # type: ignore[override]
        return {"broken": True}


class _StreamingAdapter(ProviderAdapter):
    def capabilities(self) -> ProviderCapabilities:
        return ProviderCapabilities(supports_streaming=True, metadata={"source": "adapter"})

    def invoke(self, request: ProviderRequest, context):  # type: ignore[override]
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text="streamed-output",
            raw_output={"chunks": ["streamed", "-output"], "usage": {"prompt_tokens": 3, "completion_tokens": 7}},
            metadata={"streaming": True},
        )


def _hub(registry: ProviderRegistry) -> RuntimeRegistryHub:
    return RuntimeRegistryHub(
        providers=registry,
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
    )


class TestX421ProviderSelectionEngine(unittest.TestCase):
    def _context(self) -> ExecutionContext:
        registry = ProviderRegistry()
        registry.register("openai", MockProviderAdapter(default_output="openai"), identity_version="1.0")
        registry.register("anthropic", MockProviderAdapter(default_output="anthropic"), identity_version="1.0")
        registry.register("azure", MockProviderAdapter(default_output="azure"), identity_version="1.0")
        hub = _hub(registry)
        return ExecutionContext(
            request_id="req-select",
            timestamp=datetime.now(tz=timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            scena_context=ScenaRuntimeContext(resources_effective_ir={}),
            registry_hub=hub,
            provider_context=ProviderContext(
                provider_registry=registry,
                registry_hub=hub,
                provider_config={
                    "priority": ["azure", "openai", "anthropic"],
                    "fallbacks": {"azure": ["openai", "anthropic"]},
                },
            ),
            memory_context=MemoryContext(memory_backend=None),
            safety_context={},
            token_budget_context=TokenBudgetContext(),
            metadata={},
            runtime_state=MappingProxyType({}),
        )

    def test_single_provider(self):
        registry = ProviderRegistry()
        registry.register("openai", MockProviderAdapter(default_output="ok"), identity_version="1.0")
        hub = _hub(registry)
        ctx = self._context().shallow_update(
            registry_hub=hub,
            provider_context=ProviderContext(provider_registry=registry, registry_hub=hub, provider_config={})
        )
        selected = select_provider(ctx, {"model": "gpt-4", "prompt": "hi"})
        self.assertEqual(selected, "openai")

    def test_multiple_providers_respect_priority_ordering(self):
        ctx = self._context()
        selected = select_provider(ctx, {"model": "gpt-4", "prompt": "hi"})
        self.assertEqual(selected, "azure")

    def test_fallback_chain_loaded_for_selected_provider(self):
        ctx = self._context()
        selected = select_provider(ctx, {"model": "gpt-4", "prompt": "hi"})
        self.assertEqual(selected, "azure")
        self.assertEqual(ctx.provider_context.fallback_providers, ["anthropic", "openai"])

    def test_invalid_provider_reference_raises_typed_error(self):
        ctx = self._context()
        with self.assertRaises(ProviderSelectionRuntimeError):
            select_provider(ctx, {"provider": "missing", "model": "gpt-4", "prompt": "hi"})


class TestX422ProviderInvocationRuntime(unittest.TestCase):
    def _context(self, adapter: ProviderAdapter | None = None) -> ExecutionContext:
        registry = ProviderRegistry()
        registry.register("openai", adapter or MockProviderAdapter(default_output="ok"), identity_version="1.0")
        hub = _hub(registry)
        return ExecutionContext(
            request_id="req-invoke",
            timestamp=datetime.now(tz=timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            scena_context=ScenaRuntimeContext(resources_effective_ir={}, token_ceiling=100),
            registry_hub=hub,
            provider_context=ProviderContext(
                provider_registry=registry,
                registry_hub=hub,
                active_provider="openai",
                provider_config={"temperature": 0.1, "max_tokens": 50},
            ),
            memory_context=MemoryContext(memory_backend=None),
            safety_context={},
            token_budget_context=TokenBudgetContext(token_ceiling=100),
            metadata={},
            runtime_state=MappingProxyType({}),
        )

    def test_success_path(self):
        ctx = self._context()
        response = invoke_provider(
            ctx,
            "openai",
            {"model": "gpt-4", "prompt": "hello"},
        )
        self.assertEqual(response.output, "ok")
        self.assertEqual(ctx.provider_info["provider"], "openai")

    def test_streaming_response_supported(self):
        ctx = self._context(adapter=_StreamingAdapter())
        response = invoke_provider(
            ctx,
            "openai",
            {"model": "gpt-4", "prompt": "hello", "stream": True},
        )
        self.assertEqual(response.output, "streamed-output")
        self.assertTrue(response.provider_metadata["streaming"])
        self.assertEqual(ctx.provider_context.get_total_tokens("openai"), 10)
        self.assertTrue(ctx.provider_info["capabilities"]["supports_streaming"])
        self.assertEqual(ctx.provider_info["capabilities"]["source"], "adapter")

    def test_provider_errors_wrapped(self):
        ctx = self._context(adapter=MockProviderAdapter(should_fail=True, failure_message="boom"))
        with self.assertRaises(ProviderInvocationRuntimeError):
            invoke_provider(ctx, "openai", {"model": "gpt-4", "prompt": "hello"})

    def test_malformed_response_raises_typed_error(self):
        ctx = self._context(adapter=_BadAdapter())
        with self.assertRaises(ProviderMalformedResponseRuntimeError):
            invoke_provider(ctx, "openai", {"model": "gpt-4", "prompt": "hello"})

    def test_token_accounting(self):
        adapter = MockProviderAdapter(
            default_output="ok",
            raw_template={"usage": {"prompt_tokens": 11, "completion_tokens": 7}},
        )
        ctx = self._context(adapter=adapter)
        invoke_provider(ctx, "openai", {"model": "gpt-4", "prompt": "hello"})
        self.assertEqual(ctx.provider_context.get_total_tokens("openai"), 18)
        self.assertEqual(ctx.provider_context.get_total_tokens_all_providers(), 18)


class TestX423ProviderFallbackLogic(unittest.TestCase):
    def _context(self) -> ExecutionContext:
        registry = ProviderRegistry()
        registry.register("primary", MockProviderAdapter(should_fail=True, failure_message="down"), identity_version="1.0")
        registry.register("secondary", MockProviderAdapter(default_output="recovered"), identity_version="1.0")
        registry.register("tertiary", MockProviderAdapter(default_output="backup"), identity_version="1.0")
        hub = _hub(registry)
        return ExecutionContext(
            request_id="req-fallback",
            timestamp=datetime.now(tz=timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            scena_context=ScenaRuntimeContext(resources_effective_ir={}),
            registry_hub=hub,
            provider_context=ProviderContext(
                provider_registry=registry,
                registry_hub=hub,
                active_provider="primary",
                fallback_providers=["secondary", "tertiary"],
                provider_config={},
            ),
            memory_context=MemoryContext(memory_backend=None),
            safety_context={},
            token_budget_context=TokenBudgetContext(),
            metadata={},
            runtime_state=MappingProxyType({}),
        )

    def test_fallback_success(self):
        ctx = self._context()
        response = fallback_to_next_provider(ctx, {"model": "gpt-4", "prompt": "hello"})
        self.assertEqual(response.output, "recovered")
        self.assertEqual(ctx.provider_context.active_provider, "secondary")

    def test_fallback_exhaustion(self):
        ctx = self._context().shallow_update(
            provider_context=ProviderContext(
                provider_registry=self._context().provider_context.provider_registry,
                registry_hub=self._context().registry_hub,
                active_provider="primary",
                fallback_providers=[],
                provider_config={},
            )
        )
        with self.assertRaises(ProviderFallbackRuntimeError):
            fallback_to_next_provider(ctx, {"model": "gpt-4", "prompt": "hello"})

    def test_fallback_loop_detected(self):
        ctx = self._context().shallow_update(
            provider_context=ProviderContext(
                provider_registry=self._context().provider_context.provider_registry,
                registry_hub=self._context().registry_hub,
                active_provider="primary",
                fallback_providers=["primary"],
                provider_config={},
                fallback_attempts=[],
            )
        )
        with self.assertRaises(ProviderFallbackRuntimeError):
            fallback_to_next_provider(ctx, {"model": "gpt-4", "prompt": "hello"})


class TestX424ProviderTokenAccounting(unittest.TestCase):
    def _registry(self) -> ProviderRegistry:
        registry = ProviderRegistry()
        registry.register(
            "openai",
            MockProviderAdapter(default_output="ok", raw_template={"usage": {"prompt_tokens": 5, "completion_tokens": 4}}),
         identity_version="1.0")
        registry.register(
            "anthropic",
            MockProviderAdapter(default_output="ok", raw_template={"usage": {"prompt_tokens": 7, "completion_tokens": 3}}),
         identity_version="1.0")
        return registry

    def _context(self, scena_context: ScenaRuntimeContext) -> ExecutionContext:
        registry = self._registry()
        hub = _hub(registry)
        return ExecutionContext(
            request_id="req-token",
            timestamp=datetime.now(tz=timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            scena_context=scena_context,
            registry_hub=hub,
            provider_context=ProviderContext(
                provider_registry=registry,
                registry_hub=hub,
                provider_config={},
            ),
            memory_context=MemoryContext(memory_backend=None),
            safety_context={},
            token_budget_context=TokenBudgetContext(token_ceiling=scena_context.token_ceiling),
            metadata={},
            runtime_state=MappingProxyType({}),
        )

    def test_single_provider_tokens(self):
        ctx = self._context(ScenaRuntimeContext(resources_effective_ir={}, token_ceiling=20))
        invoke_provider(ctx, "openai", {"model": "gpt-4", "prompt": "hello"})
        self.assertEqual(ctx.provider_context.get_total_tokens("openai"), 9)

    def test_multi_provider_aggregation(self):
        ctx = self._context(ScenaRuntimeContext(resources_effective_ir={}, token_ceiling=30))
        invoke_provider(ctx, "openai", {"model": "gpt-4", "prompt": "hello"})
        invoke_provider(ctx, "anthropic", {"model": "claude", "prompt": "hello"})
        self.assertEqual(ctx.provider_context.get_total_tokens_all_providers(), 19)

    def test_fallback_chain_token_aggregation(self):
        registry = self._registry()
        registry.register("primary", MockProviderAdapter(should_fail=True, failure_message="down"), identity_version="1.0")
        hub = _hub(registry)
        ctx = ExecutionContext(
            request_id="req-token-fallback",
            timestamp=datetime.now(tz=timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            scena_context=ScenaRuntimeContext(resources_effective_ir={}, token_ceiling=30),
            registry_hub=hub,
            provider_context=ProviderContext(
                provider_registry=registry,
                registry_hub=hub,
                active_provider="primary",
                fallback_providers=["openai"],
            ),
            memory_context=MemoryContext(memory_backend=None),
            safety_context={},
            token_budget_context=TokenBudgetContext(token_ceiling=30),
            metadata={},
            runtime_state=MappingProxyType({}),
        )
        response = fallback_to_next_provider(ctx, {"model": "gpt-4", "prompt": "hello"})
        self.assertEqual(response.output, "ok")
        self.assertEqual(ctx.provider_context.get_total_tokens_all_providers(), 9)

    def test_token_ceiling_violation(self):
        ctx = self._context(ScenaRuntimeContext(resources_effective_ir={}, token_ceiling=5))
        with self.assertRaises(ProviderTokenLimitRuntimeError):
            invoke_provider(ctx, "openai", {"model": "gpt-4", "prompt": "hello"})

    def test_per_provider_ceiling_violation(self):
        ctx = self._context(
            ScenaRuntimeContext(
                resources_effective_ir={},
                token_ceiling=30,
                provider_token_ceilings={"openai": 8},
            )
        )
        with self.assertRaises(ProviderTokenLimitRuntimeError):
            invoke_provider(ctx, "openai", {"model": "gpt-4", "prompt": "hello"})


if __name__ == "__main__":
    unittest.main()
