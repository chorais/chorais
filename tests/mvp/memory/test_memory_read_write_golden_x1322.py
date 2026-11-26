from __future__ import annotations

import tempfile
import unittest

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.backends.in_memory import InMemoryMemoryBackend
from chorais.memory.backends.sqlite_memory import SQLiteMemoryBackend
from chorais.memory.memory_runtime import MemoryRuntime
from chorais.memory.registry import MemoryCapabilities, MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry
from tests.mvp.memory._fixtures_memory import fixture_payload


def _hub_with_registry(registry: MemoryRegistry) -> RuntimeRegistryHub:
    return RuntimeRegistryHub(
        providers=ProviderRegistry(),
        memory=registry,
        safety=SafetyRegistry(),
    )


class TestMemoryReadWriteGoldenX1322(unittest.TestCase):
    def test_deterministic_read_write_inmemory_and_sqlite_with_persona_namespaces(self) -> None:
        registry = MemoryRegistry()
        registry.register_ephemeral_backend(
            "memory.in_memory",
            InMemoryMemoryBackend(),
            capabilities=MemoryCapabilities(supports_embedding=True, supports_persistence=False),
         identity_version="1.0")
        with tempfile.NamedTemporaryFile(suffix=".db") as tmp:
            registry.register_durable_backend(
                "memory.sqlite",
                SQLiteMemoryBackend(tmp.name),
                capabilities=MemoryCapabilities(supports_embedding=True, supports_persistence=True),
             identity_version="1.0")

            hub = _hub_with_registry(registry)
            runtime = MemoryRuntime(hub)

            write_a = runtime.write_json(
                "memory.in_memory",
                persona_id="Analyst@1.0",
                key="k1",
                value=fixture_payload("a"),
                scope="journal",
            )
            write_b = runtime.write_json(
                "memory.sqlite",
                persona_id="Analyst@1.0",
                key="k1",
                value=fixture_payload("b"),
                scope="journal",
            )

            read_a = runtime.read_json(
                "memory.in_memory",
                persona_id="Analyst@1.0",
                key="k1",
                scope="journal",
                required=True,
            )
            read_b = runtime.read_json(
                "memory.sqlite",
                persona_id="Analyst@1.0",
                key="k1",
                scope="journal",
                required=True,
            )

            self.assertEqual(read_a.payload["topic"], "a")
            self.assertEqual(read_b.payload["topic"], "b")
            self.assertTrue(write_a.namespace.startswith("persona:Analyst@1.0:"))
            self.assertTrue(write_b.namespace.startswith("persona:Analyst@1.0:"))
            self.assertEqual(write_a.provenance["operation"], "write")
            self.assertEqual(read_a.provenance["operation"], "read")

            self.assertEqual(registry.backend_kind("memory.in_memory"), "ephemeral")
            self.assertEqual(registry.backend_kind("memory.sqlite"), "durable")

            memory_snapshot = hub.get_memory_snapshot()
            self.assertIn("snapshot_id", memory_snapshot)
            self.assertEqual(memory_snapshot["snapshot_kind"], "memory")


if __name__ == "__main__":
    unittest.main()
