from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chord.ir.types import PersonaIR
from chorais.memory.models import EmbeddingVector, MemoryEntry, ScoredEntry
from chorais.runtime.context import ExecutionContext, MemoryContext, ProviderContext
from chorais.runtime.scena_invocation import MemoryInvocationEngine, MemoryPolicyError


class _FakeMemoryBackend:
    def __init__(self) -> None:
        self.entries: list[MemoryEntry] = []

    def embed(self, text: str) -> EmbeddingVector:
        del text
        return EmbeddingVector(values=(0.0,))

    def retrieve(self, query: str, top_k: int = 10, filters=None):
        del query, top_k, filters
        return list(self.entries)

    def score(self, query_embedding, entries):
        del query_embedding
        return [ScoredEntry(entry=item, score=1.0) for item in entries]

    def write(self, entry: MemoryEntry) -> None:
        self.entries.append(entry)

    def capabilities(self):
        return {"supports_write": True}


class _FakeHub:
    def __init__(self) -> None:
        self.backend = _FakeMemoryBackend()

    def get_memory_backend(self, name: str):
        if name != "default":
            raise KeyError(name)
        return self.backend


class TestScenaMemoryPolicyDarkX113(unittest.TestCase):
    def _context(self) -> ExecutionContext:
        return ExecutionContext(
            request_id="req-x113-memory-dark",
            timestamp=datetime.now(timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            metadata={"runtime": {"provider": "provider.context", "model": "model.context"}},
            provider_context=ProviderContext(provider_registry={"provider.context": object()}, provider_config={}),
            memory_context=MemoryContext(memory_backend="default", active_backend_name="default"),
            provider_info={},
        )

    def test_invalid_merge_strategy_raises_memory_policy_error(self) -> None:
        engine = MemoryInvocationEngine(registry_hub=_FakeHub())
        with self.assertRaises(MemoryPolicyError):
            engine.write_from_node(
                self._context(),
                {
                    "id": "n1",
                    "memory_backend": "default",
                    "memory_write_policy": {
                        "merge_strategy": "invalid",
                        "retention_hint": "short",
                        "write_visibility": "local",
                    },
                },
                "data",
            )

    def test_invalid_read_filter_raises_memory_policy_error(self) -> None:
        engine = MemoryInvocationEngine(registry_hub=_FakeHub())
        with self.assertRaises(MemoryPolicyError):
            engine.read_for_node(
                self._context(),
                {
                    "id": "n2",
                    "memory_backend": "default",
                    "memory_read_policy": {"filter": "bad", "limit": 1, "sort": "id_asc"},
                },
                "q",
            )

    def test_invalid_read_limit_raises_memory_policy_error(self) -> None:
        engine = MemoryInvocationEngine(registry_hub=_FakeHub())
        with self.assertRaises(MemoryPolicyError):
            engine.read_for_node(
                self._context(),
                {
                    "id": "n3",
                    "memory_backend": "default",
                    "memory_read_policy": {"filter": {}, "limit": 0, "sort": "id_asc"},
                },
                "q",
            )

    def test_invalid_read_sort_type_raises_memory_policy_error(self) -> None:
        engine = MemoryInvocationEngine(registry_hub=_FakeHub())
        with self.assertRaises(MemoryPolicyError):
            engine.read_for_node(
                self._context(),
                {
                    "id": "n3b",
                    "memory_backend": "default",
                    "memory_read_policy": {"filter": {}, "limit": 1, "sort": 1},
                },
                "q",
            )

    def test_invalid_read_filter_key_raises_memory_policy_error(self) -> None:
        engine = MemoryInvocationEngine(registry_hub=_FakeHub())
        with self.assertRaises(MemoryPolicyError):
            engine.read_for_node(
                self._context(),
                {
                    "id": "n3c",
                    "memory_backend": "default",
                    "memory_read_policy": {"filter": {"": "x"}, "limit": 1, "sort": "id_asc"},
                },
                "q",
            )

    def test_policy_contradicts_persona_memory_rules(self) -> None:
        engine = MemoryInvocationEngine(registry_hub=_FakeHub())
        persona_ir = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={"memory_enabled": True, "memory_write_visibility": "local"},
            profile="major",
        )

        with self.assertRaises(MemoryPolicyError):
            engine.write_from_node(
                self._context(),
                {
                    "id": "n4",
                    "memory_backend": "default",
                    "memory_mode": "hooks",
                    "use_legacy_memory_hooks": True,
                    "persona_ir": persona_ir,
                    "memory_write_policy": {
                        "merge_strategy": "overwrite",
                        "retention_hint": "medium",
                        "write_visibility": "global",
                    },
                },
                "payload",
            )

    def test_policy_contradicts_persona_merge_strategy_rule(self) -> None:
        engine = MemoryInvocationEngine(registry_hub=_FakeHub())
        persona_ir = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={"memory_enabled": True, "memory_merge_strategy": "append"},
            profile="major",
        )

        with self.assertRaises(MemoryPolicyError):
            engine.write_from_node(
                self._context(),
                {
                    "id": "n5",
                    "memory_backend": "default",
                    "memory_mode": "hooks",
                    "use_legacy_memory_hooks": True,
                    "persona_ir": persona_ir,
                    "memory_write_policy": {
                        "merge_strategy": "overwrite",
                        "retention_hint": "medium",
                        "write_visibility": "local",
                    },
                },
                "payload",
            )


if __name__ == "__main__":
    unittest.main()
