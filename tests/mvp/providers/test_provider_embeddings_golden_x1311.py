from __future__ import annotations

import json
import unittest
from datetime import datetime, timezone

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.providers.ollama_embeddings import OllamaEmbeddingsProviderBackend
from chorais.providers.openai_embeddings import OpenAIEmbeddingsProviderBackend
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContext, MemoryContext, ProviderContext
from chorais.runtime.provider_runtime import invoke_provider
from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaRegistry
from tests.mvp.providers._fixtures_ollama import ollama_embeddings_success_transport
from tests.mvp.providers._fixtures_openai import openai_embeddings_success_transport


def _build_hub(registry: ProviderRegistry) -> RuntimeRegistryHub:
    return RuntimeRegistryHub(
        providers=registry,
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
        scenas=ScenaRegistry(),
    )


def _context(registry: ProviderRegistry, hub: RuntimeRegistryHub) -> ExecutionContext:
    return ExecutionContext(
        request_id="req-x1311-emb",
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


class TestProviderEmbeddingsGoldenX1311(unittest.TestCase):
    def test_openai_and_ollama_embeddings_backends_return_deterministic_vectors(self) -> None:
        registry = ProviderRegistry()
        registry.register_embeddings_backend(
            "openai.embeddings",
            OpenAIEmbeddingsProviderBackend(transport=openai_embeddings_success_transport),
         identity_version="1.0")
        registry.register_embeddings_backend(
            "ollama.embeddings",
            OllamaEmbeddingsProviderBackend(transport=ollama_embeddings_success_transport),
         identity_version="1.0")

        hub = _build_hub(registry)
        ctx = _context(registry, hub)

        openai_response = invoke_provider(
            ctx,
            "openai.embeddings",
            {"model": "text-embedding-3-small", "prompt": "hello"},
        )
        ollama_response = invoke_provider(
            ctx,
            "ollama.embeddings",
            {"model": "nomic-embed-text", "prompt": "hello"},
        )

        openai_vec = json.loads(openai_response.output_text)
        ollama_vec = json.loads(ollama_response.output_text)

        self.assertEqual(openai_response.metadata["backend_kind"], "embeddings")
        self.assertEqual(ollama_response.metadata["backend_kind"], "embeddings")
        self.assertEqual(openai_response.metadata["embedding_dim"], len(openai_vec))
        self.assertEqual(ollama_response.metadata["embedding_dim"], len(ollama_vec))
        self.assertEqual(registry.backend_kind("openai.embeddings"), "embeddings")
        self.assertEqual(registry.backend_kind("ollama.embeddings"), "embeddings")


if __name__ == "__main__":
    unittest.main()
