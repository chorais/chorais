from __future__ import annotations

import unittest
from dataclasses import dataclass
from datetime import datetime, timezone

from chord.ir.types import PersonaIR
from chorais.memory.models import EmbeddingVector, MemoryEntry, ScoredEntry
from chorais.runtime.context import ExecutionContext, MemoryContext, ProviderContext
from chorais.runtime.scena_executor import ScenaExecutor
from chorais.runtime.scena_invocation import MemoryInvocationEngine
from tests.mvp.scena._snapshot_hub_stub import SnapshotAuthorityHubMixin


class _FakeMemoryBackend:
    def __init__(self) -> None:
        self.entries: list[MemoryEntry] = []
        self.last_top_k = 0
        self.last_filters = None

    def embed(self, text: str) -> EmbeddingVector:
        del text
        return EmbeddingVector(values=(0.0,))

    def retrieve(self, query: str, top_k: int = 10, filters=None):
        del query
        self.last_top_k = top_k
        self.last_filters = filters
        data = list(self.entries)
        if isinstance(filters, dict):
            for key, value in filters.items():
                data = [entry for entry in data if entry.metadata.get(key) == value]
        return data[:top_k]

    def score(self, query_embedding, entries):
        del query_embedding
        return [ScoredEntry(entry=item, score=float(idx + 1)) for idx, item in enumerate(entries)]

    def write(self, entry: MemoryEntry) -> None:
        self.entries.append(entry)

    def capabilities(self):
        return {"supports_write": True}


class _FakeHub(SnapshotAuthorityHubMixin):
    def __init__(self, run_id: str = "run-x113-memory") -> None:
        self._init_snapshot_state(run_id)
        self.backend = _FakeMemoryBackend()
        self.providers = {}
        self._run_id = run_id

    def get_memory_backend(self, name: str):
        if name != "default":
            raise KeyError(name)
        return self.backend

    def get_scena(self, run_id: str):
        if run_id != self._run_id:
            raise KeyError(run_id)
        return object()

    def get_registry(self, category: str):
        if category != "scenas":
            raise KeyError(category)
        return type(
            "Registry",
            (),
            {
                "get_entry": lambda _self, _run_id: type("Entry", (), {"metadata_extensions": {}})(),
                "list": lambda _self: [self._run_id],
                "_transition": lambda _self, _run_id, _target: None,
            },
        )()

    def evaluate_scena_execution_envelope(self, **kwargs):
        del kwargs
        return ({"allowed": True}, {"trace": []})

    def get_pipe(self, name: str):
        raise KeyError(name)


class _StubProviderEngine:
    def invoke(self, context, node_descriptor, prompt_payload, resolved_target=None):
        del context, node_descriptor, prompt_payload, resolved_target
        return type(
            "ProviderResult",
            (),
            {
                "output_text": "ok",
                "provider_name": "provider.context",
                "model_name": "model.context",
                "retry_attempts": 0,
                "retry_metadata": {},
                "fallback_chain": [],
                "fallbacks_used": [],
                "diagnostics": [],
            },
        )()


class _StubPersonaExecutor:
    def execute(self, persona_ir, input_data, context):
        del persona_ir, context
        return type("PersonaResult", (), {"output": str(input_data), "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir, input_data, context):
        del cluster_ir, context
        return type("ClusterResult", (), {"output": str(input_data), "logs": []})()


class TestScenaMemoryPolicyGoldenX113(unittest.TestCase):
    def _context(self) -> ExecutionContext:
        return ExecutionContext(
            request_id="req-x113-memory",
            timestamp=datetime.now(timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            metadata={"runtime": {"provider": "provider.context", "model": "model.context"}},
            provider_context=ProviderContext(provider_registry={"provider.context": object()}, provider_config={}),
            memory_context=MemoryContext(memory_backend="default", active_backend_name="default"),
            provider_info={},
        )

    def test_memory_write_merge_strategies_and_provenance_policy_metadata(self) -> None:
        hub = _FakeHub()
        engine = MemoryInvocationEngine(registry_hub=hub)
        context = self._context()

        overwrite = engine.write_from_node(
            context,
            {
                "id": "node-write-overwrite",
                "run_id": "run-x113-memory",
                "memory_backend": "default",
                "memory_write_policy": {
                    "merge_strategy": "overwrite",
                    "retention_hint": "short",
                    "write_visibility": "local",
                },
            },
            "A",
        )
        append = engine.write_from_node(
            context,
            {
                "id": "node-write-overwrite",
                "run_id": "run-x113-memory",
                "memory_backend": "default",
                "memory_write_policy": {
                    "merge_strategy": "append",
                    "retention_hint": "medium",
                    "write_visibility": "local",
                },
            },
            "B",
        )
        merged = engine.write_from_node(
            context,
            {
                "id": "node-write-overwrite",
                "run_id": "run-x113-memory",
                "memory_backend": "default",
                "memory_write_policy": {
                    "merge_strategy": "merge",
                    "retention_hint": "long",
                    "write_visibility": "global",
                },
            },
            "C",
        )

        self.assertEqual(overwrite.operation, "write")
        self.assertIn("memory_write_policy", overwrite.provenance)
        self.assertTrue(isinstance(append.payload, dict))
        self.assertIn("|", str(merged.payload.get("text", "")))

    def test_memory_read_policy_applies_filter_limit_sort(self) -> None:
        hub = _FakeHub()
        engine = MemoryInvocationEngine(registry_hub=hub)
        context = self._context()

        hub.backend.write(
            MemoryEntry(
                id="a",
                text="alpha",
                source="seed",
                timestamp=datetime(2026, 5, 30, tzinfo=timezone.utc),
                metadata={"topic": "x"},
            )
        )
        hub.backend.write(
            MemoryEntry(
                id="b",
                text="beta",
                source="seed",
                timestamp=datetime(2026, 5, 31, tzinfo=timezone.utc),
                metadata={"topic": "x"},
            )
        )
        hub.backend.write(
            MemoryEntry(
                id="c",
                text="gamma",
                source="seed",
                timestamp=datetime(2026, 5, 29, tzinfo=timezone.utc),
                metadata={"topic": "y"},
            )
        )

        result = engine.read_for_node(
            context,
            {
                "id": "node-read",
                "run_id": "run-x113-memory",
                "memory_backend": "default",
                "memory_read_policy": {
                    "filter": {"topic": "x"},
                    "limit": 1,
                    "sort": "timestamp_desc",
                },
            },
            "topic",
        )

        self.assertEqual(result.operation, "read")
        self.assertEqual(hub.backend.last_top_k, 1)
        self.assertEqual(hub.backend.last_filters, {"topic": "x"})
        self.assertEqual(len(result.payload), 1)
        self.assertIn("memory_read_policy", result.provenance)

    def test_scena_execution_records_memory_policy_diagnostics(self) -> None:
        hub = _FakeHub()
        memory_engine = MemoryInvocationEngine(registry_hub=hub)
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=memory_engine,
        )

        spec = {
            "run_id": "run-x113-memory",
            "steps": [
                {
                    "id": "n1",
                    "kind": "memory",
                    "operation": "write",
                    "input": "payload",
                    "memory_backend": "default",
                    "memory_write_policy": {
                        "merge_strategy": "overwrite",
                        "retention_hint": "medium",
                        "write_visibility": "local",
                    },
                    "bind": "w",
                },
                {
                    "id": "n2",
                    "kind": "memory",
                    "operation": "read",
                    "depends_on": ["n1"],
                    "memory_backend": "default",
                    "memory_read_policy": {"filter": {}, "limit": 2, "sort": "id_desc"},
                    "bind": "r",
                },
            ],
        }

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        node1_codes = [item.get("code") for item in result.node_results["n1"].diagnostics]
        node2_codes = [item.get("code") for item in result.node_results["n2"].diagnostics]
        self.assertIn("memory_policy_applied", node1_codes)
        self.assertIn("memory_policy_applied", node2_codes)


if __name__ == "__main__":
    unittest.main()
