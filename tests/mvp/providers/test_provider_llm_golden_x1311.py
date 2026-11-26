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
from chorais.runtime.provider_runtime import invoke_provider
from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaRegistry
from tests.mvp.providers._fixtures_lmstudio import lmstudio_llm_success_transport
from tests.mvp.providers._fixtures_ollama import ollama_llm_success_transport
from tests.mvp.providers._fixtures_openai import openai_llm_success_transport
from tests.mvp.providers._fixtures_vllm import vllm_llm_success_transport


def _build_hub(registry: ProviderRegistry) -> RuntimeRegistryHub:
    return RuntimeRegistryHub(
        providers=registry,
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
        scenas=ScenaRegistry(),
    )


def _context(registry: ProviderRegistry, hub: RuntimeRegistryHub) -> ExecutionContext:
    return ExecutionContext(
        request_id="req-x1311-llm",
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


class TestProviderLLMGoldenX1311(unittest.TestCase):
    def test_cloud_and_local_llm_backends_invoke_deterministically(self) -> None:
        registry = ProviderRegistry()
        registry.register_llm_backend("openai.llm", OpenAILLMProviderBackend(transport=openai_llm_success_transport), identity_version="1.0")
        registry.register_llm_backend("ollama.llm", OllamaLLMProviderBackend(transport=ollama_llm_success_transport), identity_version="1.0")
        registry.register_llm_backend("vllm.llm", VLLMLLMProviderBackend(transport=vllm_llm_success_transport), identity_version="1.0")
        registry.register_llm_backend("lmstudio.llm", LMStudioLLMProviderBackend(transport=lmstudio_llm_success_transport), identity_version="1.0")

        hub = _build_hub(registry)
        ctx = _context(registry, hub)

        responses = {
            "openai": invoke_provider(ctx, "openai.llm", {"model": "gpt-4o-mini", "prompt": "hello"}),
            "ollama": invoke_provider(ctx, "ollama.llm", {"model": "llama3.2", "prompt": "hello"}),
            "vllm": invoke_provider(ctx, "vllm.llm", {"model": "meta-llama/Llama-3.1-8B-Instruct", "prompt": "hello"}),
            "lmstudio": invoke_provider(ctx, "lmstudio.llm", {"model": "lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF", "prompt": "hello"}),
        }

        self.assertEqual(responses["openai"].output_text, "openai:hello")
        self.assertEqual(responses["ollama"].output_text, "ollama:hello")
        self.assertEqual(responses["vllm"].output_text, "vllm:hello")
        self.assertEqual(responses["lmstudio"].output_text, "lmstudio:hello")

        for name in ["openai.llm", "ollama.llm", "vllm.llm", "lmstudio.llm"]:
            self.assertEqual(registry.backend_kind(name), "llm")

        self.assertEqual(
            registry.list_backend_names(backend_kind="llm"),
            ["lmstudio.llm", "ollama.llm", "openai.llm", "vllm.llm"],
        )


if __name__ == "__main__":
    unittest.main()
