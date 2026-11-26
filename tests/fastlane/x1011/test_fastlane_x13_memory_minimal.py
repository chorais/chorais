from __future__ import annotations

import time
import unittest

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.backends.faiss_vector_memory import FaissVectorMemoryBackend
from chorais.memory.backends.in_memory import InMemoryMemoryBackend
from chorais.memory.memory_runtime import MemoryRuntime
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.errors import TypedMemoryWriteError
from chorais.runtime.scena_executor import ScenaExecutor
from chorais.safety.registry import SafetyRegistry
from tests.mvp.memory._fixtures_memory import fixture_payload
from tests.mvp.memory._fixtures_vectors import deterministic_embedding_fixture
from tests.mvp.scena._helpers_large import DeterministicStressHub, StubClusterExecutor, StubPersonaExecutor


class _RuntimeBackedMemoryEngine:
    def __init__(self, runtime: MemoryRuntime, *, force_write_failure: bool = False) -> None:
        self._runtime = runtime
        self._force_write_failure = force_write_failure

    def write_from_node(self, context, node_descriptor, value_payload):
        del context
        if self._force_write_failure:
            raise TypedMemoryWriteError("forced fastlane write failure", details={"node_id": node_descriptor.get("id", "")})
        result = self._runtime.write_json(
            str(node_descriptor.get("memory_backend") or "memory.in_memory"),
            persona_id="Analyst@1.0",
            key=str(node_descriptor.get("id") or "node"),
            value={"payload": value_payload},
            scope="fastlane",
        )
        return type(
            "MemoryWriteResult",
            (),
            {
                "backend_name": result.backend_name,
                "payload": result.payload,
                "memory_provenance": {
                    "memory_backend_id": result.backend_name,
                    "operation": "write",
                    "read_count": 0,
                    "write_count": 1,
                    "policy": {},
                },
                "provenance": result.provenance,
                "diagnostics": [],
            },
        )()

    def read_for_node(self, context, node_descriptor, query_payload):
        del context
        operation = str(node_descriptor.get("operation") or "read").strip().lower()
        backend_name = str(node_descriptor.get("memory_backend") or "memory.in_memory")
        if operation == "search":
            result = self._runtime.search_json(
                backend_name,
                persona_id="Analyst@1.0",
                query=str(query_payload),
                scope="fastlane",
                top_k=2,
            )
            payload = result.payload
        else:
            result = self._runtime.read_json(
                backend_name,
                persona_id="Analyst@1.0",
                key="n1",
                scope="fastlane",
                required=False,
            )
            payload = [result.payload] if result.payload is not None else []

        return type(
            "MemoryReadResult",
            (),
            {
                "backend_name": backend_name,
                "payload": payload,
                "memory_provenance": {
                    "memory_backend_id": backend_name,
                    "operation": "read",
                    "read_count": len(payload) if isinstance(payload, list) else 1,
                    "write_count": 0,
                    "policy": {},
                },
                "provenance": result.provenance,
                "diagnostics": [],
            },
        )()


class TestFastlaneX13MemoryMinimal(unittest.TestCase):
    def test_minimal_memory_write_read_vector_search_under_2s_and_typed_failure(self) -> None:
        registry = MemoryRegistry()
        registry.register_ephemeral_backend("memory.in_memory", InMemoryMemoryBackend(), identity_version="1.0")
        registry.register_vector_backend("memory.vector", FaissVectorMemoryBackend(embedding_fn=deterministic_embedding_fixture), identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=registry,
            safety=SafetyRegistry(),
        )

        runtime = MemoryRuntime(hub)
        runtime.write_json("memory.vector", persona_id="Analyst@1.0", key="seed", value=fixture_payload("seed"), scope="fastlane")

        run_id = "run-fastlane-x13-memory"
        scena_hub = DeterministicStressHub(run_id)
        executor = ScenaExecutor(
            scena_hub,
            persona_executor=StubPersonaExecutor(),
            cluster_executor=StubClusterExecutor(),
            memory_engine=_RuntimeBackedMemoryEngine(runtime),
        )

        spec = {
            "run_id": run_id,
            "steps": [
                {"id": "n1", "kind": "memory", "operation": "write", "memory_backend": "memory.in_memory", "prompt": "hello", "output_name": "o1"},
                {"id": "n2", "kind": "memory", "operation": "read", "memory_backend": "memory.in_memory", "depends_on": ["n1"], "output_name": "o2"},
                {"id": "n3", "kind": "memory", "operation": "search", "memory_backend": "memory.vector", "prompt": "seed", "output_name": "o3"},
            ],
        }

        started = time.perf_counter()
        result = executor.execute_spec(spec, initial_context={"variables": {}})
        elapsed = time.perf_counter() - started
        self.assertEqual(result.status, "success")
        self.assertLess(elapsed, 2.0)

        fail_executor = ScenaExecutor(
            scena_hub,
            persona_executor=StubPersonaExecutor(),
            cluster_executor=StubClusterExecutor(),
            memory_engine=_RuntimeBackedMemoryEngine(runtime, force_write_failure=True),
        )
        fail_result = fail_executor.execute_spec(
            {
                "run_id": run_id,
                "steps": [{"id": "n1", "kind": "memory", "operation": "write", "memory_backend": "memory.in_memory", "prompt": "boom"}],
            },
            initial_context={"variables": {}},
        )
        self.assertEqual(fail_result.status, "failed")
        node_diag = next(item for item in fail_result.diagnostics if item.get("code") == "node_execution_failed")
        self.assertEqual(node_diag.get("error_code"), "runtime.memory.write_failed")
        self.assertEqual(node_diag.get("error_type"), "TypedMemoryWriteError")


if __name__ == "__main__":
    unittest.main()
