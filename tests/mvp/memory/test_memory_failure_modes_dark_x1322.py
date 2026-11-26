from __future__ import annotations

import unittest

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.backends.faiss_vector_memory import FaissVectorMemoryBackend
from chorais.memory.backends.in_memory import InMemoryMemoryBackend
from chorais.memory.memory_runtime import MemoryRuntime
from chorais.memory.registry import MemoryCapabilities, MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.errors import (
    TypedMemoryMissingKeyError,
    TypedMemoryReadError,
    TypedMemoryWriteError,
    TypedVectorIndexError,
)
from chorais.safety.registry import SafetyRegistry
from tests.mvp.memory._fixtures_vectors import deterministic_embedding_fixture


class _FailWriteBackend(InMemoryMemoryBackend):
    def write_json(self, *, namespace: str, key: str, value, metadata=None) -> None:  # type: ignore[override]
        del namespace, key, value, metadata
        raise RuntimeError("forced write failure")


class _FailReadBackend(InMemoryMemoryBackend):
    def read_json(self, *, namespace: str, key: str):  # type: ignore[override]
        del namespace, key
        raise RuntimeError("forced read failure")


class TestMemoryFailureModesDarkX1322(unittest.TestCase):
    def test_typed_memory_and_vector_errors_are_deterministic(self) -> None:
        registry = MemoryRegistry()
        registry.register_ephemeral_backend("memory.fail.write", _FailWriteBackend(), identity_version="1.0")
        registry.register_ephemeral_backend("memory.fail.read", _FailReadBackend(), identity_version="1.0")
        vector_backend = FaissVectorMemoryBackend(embedding_fn=deterministic_embedding_fixture)
        registry.register_vector_backend(
            "memory.vector.faiss",
            vector_backend,
            capabilities=MemoryCapabilities(supports_embedding=True, supports_persistence=True),
         identity_version="1.0")

        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=registry,
            safety=SafetyRegistry(),
        )
        runtime = MemoryRuntime(hub)

        with self.assertRaises(TypedMemoryWriteError) as write_err:
            runtime.write_json(
                "memory.fail.write",
                persona_id="Analyst@1.0",
                key="k1",
                value={"v": 1},
                scope="dark",
            )
        self.assertEqual(write_err.exception.error_code, "runtime.memory.write_failed")
        self.assertEqual(write_err.exception.error_type, "TypedMemoryWriteError")

        with self.assertRaises(TypedMemoryReadError) as read_err:
            runtime.read_json(
                "memory.fail.read",
                persona_id="Analyst@1.0",
                key="k1",
                scope="dark",
            )
        self.assertEqual(read_err.exception.error_code, "runtime.memory.read_failed")
        self.assertEqual(read_err.exception.error_type, "TypedMemoryReadError")

        with self.assertRaises(TypedMemoryMissingKeyError) as missing_err:
            runtime.read_json(
                "memory.vector.faiss",
                persona_id="Analyst@1.0",
                key="missing",
                scope="dark",
                required=True,
            )
        self.assertEqual(missing_err.exception.error_code, "runtime.memory.missing_key")
        self.assertEqual(missing_err.exception.error_type, "TypedMemoryMissingKeyError")

        vector_backend.corrupt_index_for_test("persona:Analyst@1.0:dark")
        with self.assertRaises(TypedVectorIndexError) as vector_err:
            runtime.search_json(
                "memory.vector.faiss",
                persona_id="Analyst@1.0",
                query="boom",
                scope="dark",
            )
        self.assertEqual(vector_err.exception.error_code, "runtime.memory.vector_index_failed")
        self.assertEqual(vector_err.exception.error_type, "TypedVectorIndexError")


if __name__ == "__main__":
    unittest.main()
