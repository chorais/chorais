from __future__ import annotations

import time
import unittest
from datetime import datetime, timezone

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.providers.ollama_embeddings import OllamaEmbeddingsProviderBackend
from chorais.providers.ollama_llm import OllamaLLMProviderBackend
from chorais.providers.openai_llm import OpenAILLMProviderBackend
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContext, MemoryContext, ProviderContext
from chorais.runtime.provider_runtime import invoke_provider
from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaRegistry
from tests.fastlane.x1011._helpers import build_executor, build_registered_hub
from tests.mvp.providers._fixtures_ollama import (
    ollama_embeddings_success_transport,
    ollama_llm_success_transport,
)
from tests.mvp.providers._fixtures_openai import openai_llm_success_transport


def _build_runtime_hub(provider_registry: ProviderRegistry) -> RuntimeRegistryHub:
    return RuntimeRegistryHub(
        providers=provider_registry,
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
        scenas=ScenaRegistry(),
    )


def _provider_context(provider_registry: ProviderRegistry, hub: RuntimeRegistryHub) -> ExecutionContext:
    return ExecutionContext(
        request_id="req-fastlane-x13",
        timestamp=datetime.now(timezone.utc),
        persona_id="Analyst@1.0",
        cluster_id=None,
        assembly_id=None,
        metadata={},
        provider_context=ProviderContext(provider_registry=provider_registry, registry_hub=hub, provider_config={}),
        memory_context=MemoryContext(memory_backend="default", active_backend_name="default"),
        provider_info={},
        registry_hub=hub,
        registry=hub,
    )


class TestFastlaneX13ProviderMinimal(unittest.TestCase):
    def test_minimal_cloud_local_embedding_path_runs_under_2_seconds(self) -> None:
        provider_registry = ProviderRegistry()
        provider_registry.register_llm_backend("openai.llm", OpenAILLMProviderBackend(transport=openai_llm_success_transport), identity_version="1.0")
        provider_registry.register_llm_backend("ollama.llm", OllamaLLMProviderBackend(transport=ollama_llm_success_transport), identity_version="1.0")
        provider_registry.register_embeddings_backend(
            "ollama.embeddings",
            OllamaEmbeddingsProviderBackend(transport=ollama_embeddings_success_transport),
         identity_version="1.0")

        runtime_hub = _build_runtime_hub(provider_registry)
        ctx = _provider_context(provider_registry, runtime_hub)
        embedding = invoke_provider(ctx, "ollama.embeddings", {"model": "nomic-embed-text", "prompt": "hello"})
        self.assertEqual(embedding.metadata["backend_kind"], "embeddings")

        run_id = "run-fastlane-x13-provider"
        hub = build_registered_hub(run_id)
        executor, _provider_engine = build_executor(hub)

        spec = {
            "run_id": run_id,
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "provider": "openai.llm",
                    "model": "gpt-4o-mini",
                    "prompt": "cloud",
                    "output_name": "o1",
                },
                {
                    "id": "n2",
                    "kind": "provider",
                    "depends_on": ["n1"],
                    "provider": "ollama.llm",
                    "model": "llama3.2",
                    "prompt": "local",
                    "output_name": "o2",
                },
            ],
        }

        started = time.perf_counter()
        result = executor.execute_spec(spec, initial_context={"variables": {}})
        elapsed = time.perf_counter() - started

        self.assertEqual(result.status, "success")
        self.assertLess(elapsed, 2.0)


if __name__ == "__main__":
    unittest.main()
