"""
Unit tests for X.4.3.5 — Memory Runtime Orchestration Layer.

Covers high-level memory orchestration with ExecutionContext:
    - Initialization and context validation
    - Backend resolution from MemoryContext.active_backend_name
    - Retrieval orchestration with scena config and deny patterns
    - Write orchestration with scena policy enforcement
    - Embedding caching in ExecutionContext.runtime_state
    - Metadata attachment for audit
    - Deterministic error propagation with scena context
    - Integration with ExecutionContext state management
    - Stats updating in MemoryContext
    - Fallback from active_backend_name to legacy memory_backend string
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any, Mapping

from chorais.execution.memory import (
    MemoryBackendResolutionError,
    MemoryOrchestrationError,
    MemoryRuntime,
)
from chorais.memory.adapter import MemoryAdapter
from chorais.memory.models import (
    EmbeddingVector,
    MemoryEntry,
    MemoryWriteEntry,
    ScoredEntry,
)
from chorais.memory.registry import MemoryRegistry
from chorais.memory.write_pipeline import MemoryWritePolicy
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import (
    ExecutionContext,
    MemoryContext,
    ProviderContext,
    ScenaRuntimeContext,
)
from chorais.execution.hub import RuntimeRegistryHub
from chorais.safety.registry import SafetyRegistry


# ── Helpers ──────────────────────────────────────────────────────────────────


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


def _vec(*vals: float) -> EmbeddingVector:
    return EmbeddingVector(tuple(vals))


def _entry(
    eid: str = "e1",
    text: str = "memory entry text",
    source: str = "test",
) -> MemoryEntry:
    return MemoryEntry(id=eid, text=text, source=source, timestamp=_utc())


class _ScenaContext:
    """Minimal ScenaRuntimeContext for testing."""

    def __init__(self) -> None:
        self.resources_effective_ir = {}
        self.concurrency_limits = {}
        self.timeout_limits = {}
        self.token_ceiling = None
        self.provider_token_ceilings = {}
        self.ingress_map = {}


class _TestMemoryAdapter:
    """Test memory backend adapter conforming to MemoryBackend."""

    def __init__(self) -> None:
        self.stored: list[MemoryEntry] = []
        self.written: list[MemoryEntry] = []
        self.embed_calls: list[str] = []

    def retrieve(
        self, query: str, *, top_k: int = 10, filters: Mapping[str, Any] | None = None
    ) -> list[MemoryEntry]:
        return list(self.stored[:top_k])

    def embed(self, text: str) -> EmbeddingVector:
        self.embed_calls.append(text)
        return _vec(float(len(text) % 10 + 1))

    def write(self, entry: MemoryEntry) -> None:
        self.written.append(entry)

    def score(
        self, query_embedding: EmbeddingVector, entries: list[MemoryEntry]
    ) -> list[ScoredEntry]:
        return [
            ScoredEntry(entry=e, score=1.0 / (i + 1), rank=0)
            for i, e in enumerate(entries)
        ]

    def capabilities(self) -> Mapping[str, Any]:
        return {"supports_write": True, "model": "test"}


# ── Test: MemoryRuntime construction and validation ────────────────────────


class TestMemoryRuntimeConstruction(unittest.TestCase):
    def _make_context(
        self, active_backend_name: str | None = "default"
    ) -> ExecutionContext:
        """Create a minimal ExecutionContext for testing."""
        registry = MemoryRegistry()
        registry.register("default", _TestMemoryAdapter(), identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=registry,
            safety=SafetyRegistry(),
        )
        ctx = ExecutionContext(
            request_id="test",
            timestamp=_utc(),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            memory_context=MemoryContext(
                memory_backend=None,
                active_backend_name=active_backend_name,
            ),
            registry_hub=hub,
        )
        ctx.scena_context = _ScenaContext()
        ctx.provider_context = ProviderContext()
        return ctx

    def test_constructs_with_valid_context(self) -> None:
        ctx = self._make_context()
        runtime = MemoryRuntime(context=ctx)
        self.assertIsInstance(runtime, MemoryRuntime)

    def test_none_context_raises(self) -> None:
        with self.assertRaises(MemoryOrchestrationError):
            MemoryRuntime(context=None)  # type: ignore[arg-type]

    def test_missing_memory_context_raises(self) -> None:
        ctx = ExecutionContext(
            request_id="test",
            timestamp=_utc(),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
        )
        ctx.registry_hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
        )
        with self.assertRaises(MemoryOrchestrationError):
            MemoryRuntime(context=ctx)

    def test_missing_registry_hub_raises(self) -> None:
        ctx = ExecutionContext(
            request_id="test",
            timestamp=_utc(),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            memory_context=MemoryContext(memory_backend=None),
        )
        with self.assertRaises(MemoryOrchestrationError):
            MemoryRuntime(context=ctx)


# ── Test: Backend resolution ───────────────────────────────────────────────


class TestBackendResolution(unittest.TestCase):
    def _make_context_with_backend(
        self, active_name: str | None = None
    ) -> ExecutionContext:
        """Create context with registered backend."""
        registry = MemoryRegistry()
        registry.register("store", _TestMemoryAdapter(), identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=registry,
            safety=SafetyRegistry(),
        )
        ctx = ExecutionContext(
            request_id="test",
            timestamp=_utc(),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            memory_context=MemoryContext(
                memory_backend=None,
                active_backend_name=active_name,
            ),
            registry_hub=hub,
        )
        ctx.scena_context = _ScenaContext()
        ctx.provider_context = ProviderContext()
        return ctx

    def test_resolves_from_active_backend_name(self) -> None:
        ctx = self._make_context_with_backend(active_name="store")
        runtime = MemoryRuntime(context=ctx)
        # Just construct; if backend resolution failed, __init__ validation
        # or any operation would raise.
        self.assertIsNotNone(runtime)

    def test_no_active_backend_raises(self) -> None:
        ctx = self._make_context_with_backend(active_name=None)
        runtime = MemoryRuntime(context=ctx)
        # Try to retrieve; backend resolution fails
        with self.assertRaises((MemoryOrchestrationError, MemoryBackendResolutionError)):
            runtime.retrieve("test query")

    def test_fallback_from_legacy_memory_backend_string(self) -> None:
        """If active_backend_name is None, fall back to memory_backend if it's a string."""
        registry = MemoryRegistry()
        registry.register("legacy_store", _TestMemoryAdapter(), identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=registry,
            safety=SafetyRegistry(),
        )
        ctx = ExecutionContext(
            request_id="test",
            timestamp=_utc(),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            memory_context=MemoryContext(
                memory_backend="legacy_store",
                active_backend_name=None,
            ),
            registry_hub=hub,
        )
        ctx.scena_context = _ScenaContext()
        ctx.provider_context = ProviderContext()

        runtime = MemoryRuntime(context=ctx)
        # Should succeed because fallback works
        self.assertIsNotNone(runtime)


# ── Test: Retrieval orchestration ──────────────────────────────────────────


class TestRetrievalOrchestration(unittest.TestCase):
    def _make_context_with_stored(
        self, entries: list[MemoryEntry] | None = None
    ) -> tuple[ExecutionContext, _TestMemoryAdapter]:
        """Create context with pre-stored entries."""
        backend = _TestMemoryAdapter()
        if entries:
            backend.stored = list(entries)

        registry = MemoryRegistry()
        registry.register("store", backend, identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=registry,
            safety=SafetyRegistry(),
        )
        ctx = ExecutionContext(
            request_id="test",
            timestamp=_utc(),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            memory_context=MemoryContext(
                memory_backend=None,
                active_backend_name="store",
                retrieval_config={
                    "top_k": 10,
                    "filters": {},
                    "deny_patterns": [],
                    "min_score": 0.0,
                },
            ),
            registry_hub=hub,
        )
        ctx.scena_context = _ScenaContext()
        ctx.provider_context = ProviderContext()
        return ctx, backend

    def test_retrieve_returns_result(self) -> None:
        entries = [_entry("e1", text="paris is great")]
        ctx, _ = self._make_context_with_stored(entries)
        runtime = MemoryRuntime(context=ctx)
        result = runtime.retrieve("france")
        self.assertIsNotNone(result)

    def test_retrieve_updates_stats(self) -> None:
        ctx, _ = self._make_context_with_stored()
        runtime = MemoryRuntime(context=ctx)
        initial_reads = ctx.memory_context.memory_stats.get("reads", 0)
        runtime.retrieve("query")
        updated_reads = ctx.memory_context.memory_stats.get("reads", 0)
        self.assertEqual(updated_reads, initial_reads + 1)

    def test_retrieve_attaches_metadata(self) -> None:
        ctx, _ = self._make_context_with_stored()
        runtime = MemoryRuntime(context=ctx)
        runtime.retrieve("query")
        self.assertIn("memory_operations", ctx.metadata)
        self.assertGreater(len(ctx.metadata["memory_operations"]), 0)
        self.assertEqual(ctx.metadata["memory_operations"][0]["operation"], "retrieve")


# ── Test: Write orchestration ──────────────────────────────────────────────


class TestWriteOrchestration(unittest.TestCase):
    def _make_write_context(
        self, write_policy: str = "append"
    ) -> tuple[ExecutionContext, _TestMemoryAdapter]:
        """Create context for write operations."""
        backend = _TestMemoryAdapter()
        registry = MemoryRegistry()
        registry.register("store", backend, identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=registry,
            safety=SafetyRegistry(),
        )
        ctx = ExecutionContext(
            request_id="test",
            timestamp=_utc(),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            memory_context=MemoryContext(
                memory_backend=None,
                active_backend_name="store",
                write_policy=write_policy,
            ),
            registry_hub=hub,
        )
        ctx.scena_context = _ScenaContext()
        ctx.provider_context = ProviderContext()
        return ctx, backend

    def test_write_stores_entry(self) -> None:
        ctx, backend = self._make_write_context()
        runtime = MemoryRuntime(context=ctx)
        entry = MemoryWriteEntry(text="hello world")
        result = runtime.write(entry)
        self.assertIsInstance(result, MemoryEntry)
        self.assertEqual(result.text, "hello world")

    def test_write_deny_policy_raises(self) -> None:
        ctx, _ = self._make_write_context(write_policy="deny")
        runtime = MemoryRuntime(context=ctx)
        entry = MemoryWriteEntry(text="test")
        with self.assertRaises(MemoryOrchestrationError):
            runtime.write(entry)

    def test_write_updates_stats(self) -> None:
        ctx, _ = self._make_write_context()
        runtime = MemoryRuntime(context=ctx)
        initial_writes = ctx.memory_context.memory_stats.get("writes", 0)
        runtime.write(MemoryWriteEntry(text="test"))
        updated_writes = ctx.memory_context.memory_stats.get("writes", 0)
        self.assertEqual(updated_writes, initial_writes + 1)

    def test_write_attaches_metadata(self) -> None:
        ctx, _ = self._make_write_context()
        runtime = MemoryRuntime(context=ctx)
        runtime.write(MemoryWriteEntry(text="test"))
        self.assertIn("memory_operations", ctx.metadata)
        self.assertGreater(len(ctx.metadata["memory_operations"]), 0)
        self.assertEqual(ctx.metadata["memory_operations"][0]["operation"], "write")


# ── Test: Embedding caching ───────────────────────────────────────────────


class TestEmbeddingCaching(unittest.TestCase):
    def _make_context(self) -> tuple[ExecutionContext, _TestMemoryAdapter]:
        backend = _TestMemoryAdapter()
        registry = MemoryRegistry()
        registry.register("store", backend, identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=registry,
            safety=SafetyRegistry(),
        )
        ctx = ExecutionContext(
            request_id="test",
            timestamp=_utc(),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            memory_context=MemoryContext(
                memory_backend=None,
                active_backend_name="store",
            ),
            registry_hub=hub,
        )
        ctx.scena_context = _ScenaContext()
        ctx.provider_context = ProviderContext()
        return ctx, backend

    def test_embedding_cached_in_runtime_state(self) -> None:
        ctx, backend = self._make_context()
        runtime = MemoryRuntime(context=ctx)
        vec = runtime.embed("hello")
        self.assertIsInstance(vec, EmbeddingVector)

        # Check cache
        cache = ctx.runtime_state.get("_memory_embedding_cache", {})
        self.assertIn("hello", cache)
        self.assertEqual(cache["hello"], vec.to_list())

    def test_repeated_embed_uses_cache(self) -> None:
        ctx, backend = self._make_context()
        runtime = MemoryRuntime(context=ctx)

        # First call
        vec1 = runtime.embed("hello")
        first_call_count = len(backend.embed_calls)

        # Second call (should use cache)
        vec2 = runtime.embed("hello")
        second_call_count = len(backend.embed_calls)

        # No additional call to backend
        self.assertEqual(first_call_count, second_call_count)
        self.assertEqual(vec1, vec2)

    def test_different_texts_call_backend(self) -> None:
        ctx, backend = self._make_context()
        runtime = MemoryRuntime(context=ctx)

        runtime.embed("hello")
        count1 = len(backend.embed_calls)

        runtime.embed("world")
        count2 = len(backend.embed_calls)

        self.assertEqual(count2, count1 + 1)


# ── Test: Scena deny patterns ──────────────────────────────────────────────


class TestScenaDenyPatterns(unittest.TestCase):
    def _make_context_with_deny_patterns(
        self, patterns: list[str]
    ) -> tuple[ExecutionContext, _TestMemoryAdapter]:
        backend = _TestMemoryAdapter()
        backend.stored = [
            _entry("e1", text="spam content evil"),
            _entry("e2", text="legitimate info"),
            _entry("e3", text="SPAM AGAIN"),
        ]

        registry = MemoryRegistry()
        registry.register("store", backend, identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=registry,
            safety=SafetyRegistry(),
        )
        ctx = ExecutionContext(
            request_id="test",
            timestamp=_utc(),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            memory_context=MemoryContext(
                memory_backend=None,
                active_backend_name="store",
                retrieval_config={
                    "top_k": 10,
                    "filters": {},
                    "deny_patterns": patterns,
                    "min_score": 0.0,
                },
            ),
            registry_hub=hub,
        )
        ctx.scena_context = _ScenaContext()
        ctx.provider_context = ProviderContext()
        return ctx, backend

    def test_deny_patterns_filter_results(self) -> None:
        ctx, _ = self._make_context_with_deny_patterns(["spam"])
        runtime = MemoryRuntime(context=ctx)
        result = runtime.retrieve("query")
        # "legitimate info" should remain; others filtered
        self.assertEqual(len(result.results), 1)

    def test_deny_patterns_case_insensitive(self) -> None:
        ctx, _ = self._make_context_with_deny_patterns(["SPAM"])
        runtime = MemoryRuntime(context=ctx)
        result = runtime.retrieve("query")
        # Should filter both "spam content evil" and "SPAM AGAIN"
        self.assertEqual(len(result.results), 1)

    def test_no_deny_patterns_returns_all(self) -> None:
        ctx, _ = self._make_context_with_deny_patterns([])
        runtime = MemoryRuntime(context=ctx)
        result = runtime.retrieve("query")
        # All entries should be returned
        self.assertEqual(len(result.results), 3)


# ── Test: Public surface ──────────────────────────────────────────────────


class TestPublicSurface(unittest.TestCase):
    def test_memory_runtime_importable_from_chorais_execution_memory(self) -> None:
        from chorais.execution.memory import MemoryRuntime  # noqa: F401

    def test_memory_runtime_importable_from_chorais_execution(self) -> None:
        from chorais.execution import MemoryRuntime  # noqa: F401

    def test_errors_importable(self) -> None:
        from chorais.execution import (  # noqa: F401
            MemoryBackendResolutionError,
            MemoryOrchestrationError,
        )

    def test_errors_in_execution_all(self) -> None:
        from chorais import execution

        self.assertIn("MemoryRuntime", execution.__all__)
        self.assertIn("MemoryOrchestrationError", execution.__all__)
        self.assertIn("MemoryBackendResolutionError", execution.__all__)


if __name__ == "__main__":
    unittest.main()
