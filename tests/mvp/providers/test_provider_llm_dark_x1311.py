from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.providers.lmstudio_llm import LMStudioLLMProviderBackend
from chorais.providers.ollama_llm import OllamaLLMProviderBackend
from chorais.providers.openai_llm import OpenAILLMProviderBackend
from chorais.providers.registry import ProviderRegistry
from chorais.providers.vllm_llm import VLLMLLMProviderBackend
from chorais.runtime.context import ExecutionContext, MemoryContext, ProviderContext
from chorais.runtime.errors import ProviderInvocationRuntimeError
from chorais.runtime.provider_runtime import invoke_provider
from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaRegistry
from tests.mvp.providers._fixtures_lmstudio import lmstudio_llm_failure_transport
from tests.mvp.providers._fixtures_ollama import ollama_llm_failure_transport
from tests.mvp.providers._fixtures_openai import openai_llm_failure_transport
from tests.mvp.providers._fixtures_vllm import vllm_llm_failure_transport


def _build_hub(registry: ProviderRegistry) -> RuntimeRegistryHub:
    return RuntimeRegistryHub(
        providers=registry,
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
        scenas=ScenaRegistry(),
    )


def _context(registry: ProviderRegistry, hub: RuntimeRegistryHub) -> ExecutionContext:
    return ExecutionContext(
        request_id="req-x1311-llm-dark",
        timestamp=datetime.now(timezone.utc),
        persona_id="Analyst@1.0",
        cluster_id=None,
        assembly_id=None,
        metadata={},
        provider_context=ProviderContext(provider_registry=registry, registry_hub=hub, provider_config={}),
        memory_context=MemoryContext(memory_backend="default", active_backend_name="default"),
        provider_info={},
        registry_hub=hub,
        registry=hub,
    )


class TestProviderLLMDarkX1311(unittest.TestCase):
    def test_all_llm_backends_emit_typed_provider_errors(self) -> None:
        registry = ProviderRegistry()
        registry.register_llm_backend("openai.llm", OpenAILLMProviderBackend(transport=openai_llm_failure_transport), identity_version="1.0")
        registry.register_llm_backend("ollama.llm", OllamaLLMProviderBackend(transport=ollama_llm_failure_transport), identity_version="1.0")
        registry.register_llm_backend("vllm.llm", VLLMLLMProviderBackend(transport=vllm_llm_failure_transport), identity_version="1.0")
        registry.register_llm_backend("lmstudio.llm", LMStudioLLMProviderBackend(transport=lmstudio_llm_failure_transport), identity_version="1.0")

        hub = _build_hub(registry)
        ctx = _context(registry, hub)

        for provider_name, model in [
            ("openai.llm", "gpt-4o-mini"),
            ("ollama.llm", "llama3.2"),
            ("vllm.llm", "meta-llama/Llama-3.1-8B-Instruct"),
            ("lmstudio.llm", "lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF"),
        ]:
            with self.assertRaises(ProviderInvocationRuntimeError) as cm:
                invoke_provider(ctx, provider_name, {"model": model, "prompt": "boom"})
            self.assertEqual(cm.exception.error_code, "runtime.provider.failed")
            self.assertEqual(cm.exception.error_type, "ProviderInvocationRuntimeError")


if __name__ == "__main__":
    unittest.main()
