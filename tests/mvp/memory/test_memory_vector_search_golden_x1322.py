from __future__ import annotations

import unittest

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.backends.faiss_vector_memory import FaissVectorMemoryBackend
from chorais.memory.memory_runtime import MemoryRuntime
from chorais.memory.registry import MemoryCapabilities, MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry
from tests.mvp.memory._fixtures_memory import fixture_payload
from tests.mvp.memory._fixtures_vectors import deterministic_embedding_fixture


class TestMemoryVectorSearchGoldenX1322(unittest.TestCase):
    def test_faiss_vector_search_uses_fixture_embedding_and_deterministic_top_k(self) -> None:
        registry = MemoryRegistry()
        registry.register_vector_backend(
            "memory.vector.faiss",
            FaissVectorMemoryBackend(embedding_fn=deterministic_embedding_fixture),
            capabilities=MemoryCapabilities(supports_embedding=True, supports_persistence=True),
         identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=registry,
            safety=SafetyRegistry(),
        )
        runtime = MemoryRuntime(hub)

        runtime.write_json(
            "memory.vector.faiss",
            persona_id="Analyst@1.0",
            key="alpha",
            value=fixture_payload("alpha"),
            scope="rag",
        )
        runtime.write_json(
            "memory.vector.faiss",
            persona_id="Analyst@1.0",
            key="beta",
            value=fixture_payload("beta"),
            scope="rag",
        )
        runtime.write_json(
            "memory.vector.faiss",
            persona_id="Analyst@1.0",
            key="gamma",
            value=fixture_payload("gamma"),
            scope="rag",
        )

        result = runtime.search_json(
            "memory.vector.faiss",
            persona_id="Analyst@1.0",
            query="alpha",
            scope="rag",
            top_k=2,
        )
        result_repeat = runtime.search_json(
            "memory.vector.faiss",
            persona_id="Analyst@1.0",
            query="alpha",
            scope="rag",
            top_k=2,
        )

        keys = [item["key"] for item in result.payload]
        self.assertEqual(len(keys), 2)
        scores = [float(item["score"]) for item in result.payload]
        self.assertGreaterEqual(scores[0], scores[1])
        self.assertEqual(result.payload, result_repeat.payload)
        self.assertEqual(registry.backend_kind("memory.vector.faiss"), "vector")


if __name__ == "__main__":
    unittest.main()
