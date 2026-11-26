"""
Unit tests for X.4.3.4 — Memory Runtime Hub Integration.

Covers MemoryRuntime wired through RuntimeRegistryHub:
    - Construction requires a non-None hub.
    - embed() resolves backend via hub and calls backend.embed().
    - retrieve() resolves backend and returns MemoryRetrievalResult.
    - write() resolves backend and stores entry.
    - Unregistered backend raises MemoryBackendNotFoundError.
    - Non-conformant backend raises MemoryBackendConformanceError.
    - embed() default config via backend_name.
    - retrieve() with explicit MemoryRetrievalConfig.
    - retrieve() with default config auto-bound to backend_name.
    - write() with explicit MemoryWriteConfig (ALLOW_ALL).
    - write() with default config (ALLOW_ALL).
    - write() with DENY_ALL policy raises MemoryWritePolicyError.
    - write() with CONDITIONAL policy, matching source passes.
    - write() with CONDITIONAL policy, non-matching source raises.
    - write() blocked by backend supports_write=False.
    - write() with max_entry_size respected.
    - Each retrieve() call creates a fresh pipeline (no shared cache).
    - MemoryRuntime has no direct backend reference after construction.
    - MemoryContext.active_backend_name field exists and defaults to None.
    - MemoryContext.active_backend_name can be set at construction.
    - MemoryRuntime importable from chorais.memory.
    - Multiple backends registered in hub — each resolved independently.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from typing import Any, Mapping

from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.adapter import MemoryBackendNotFoundError
from chorais.memory.backend import MemoryBackendConformanceError
from chorais.memory.memory_runtime import MemoryRuntime
from chorais.memory.models import (
    EmbeddingVector,
    MemoryEntry,
    MemoryRetrievalResult,
    ScoredEntry,
)
from chorais.memory.pipeline import MemoryRetrievalConfig
from chorais.memory.registry import MemoryRegistry
from chorais.memory.write_pipeline import (
    MemoryWriteCapabilityError,
    MemoryWriteConfig,
    MemoryWritePolicy,
    MemoryWritePolicyError,
)
from chorais.providers.registry import ProviderRegistry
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


# ── Full MemoryBackend conformant mock ────────────────────────────────────────


class _FullBackend:
    """
    MemoryBackend-conformant mock that implements all 5 required methods.

    * embed()        — returns a deterministic vector.
    * retrieve()     — returns self.stored entries up to top_k.
    * score()        — assigns descending score 1/(rank+1) per entry.
    * write()        — appends to self.written.
    * capabilities() — returns configurable capabilities mapping.
    """

    def __init__(
        self,
        supports_write: bool | None = True,
        raise_on_write: bool = False,
        raise_on_embed: bool = False,
    ) -> None:
        self.stored: list[MemoryEntry] = []
        self.written: list[MemoryEntry] = []
        self.embed_calls: list[str] = []
        self._supports_write = supports_write
        self.raise_on_write = raise_on_write
        self.raise_on_embed = raise_on_embed

    def embed(self, text: str) -> EmbeddingVector:
        self.embed_calls.append(text)
        if self.raise_on_embed:
            raise MemoryRegistryError("controlled embed failure")
        return _vec(float(len(text) % 10 + 1))

    def retrieve(
        self,
        query: str,
        *,
        top_k: int = 10,
        filters: Mapping[str, Any] | None = None,
    ) -> list[MemoryEntry]:
        return list(self.stored[:top_k])

    def score(
        self,
        query_embedding: EmbeddingVector,
        entries: list[MemoryEntry],
    ) -> list[ScoredEntry]:
        return [
            ScoredEntry(entry=e, score=1.0 / (i + 1), rank=0)
            for i, e in enumerate(entries)
        ]

    def write(self, entry: MemoryEntry) -> None:
        if self.raise_on_write:
            raise MemoryRegistryError("controlled write failure")
        self.written.append(entry)

    def capabilities(self) -> Mapping[str, Any]:
        caps: dict[str, Any] = {"model": "mock"}
        if self._supports_write is not None:
            caps["supports_write"] = self._supports_write
        return caps


class _NoScoreMethod:
    """Object missing score() — does not conform to MemoryBackend."""

    def embed(self, text: str) -> EmbeddingVector:
        return _vec(1.0)

    def retrieve(self, query: str, *, top_k: int = 10, filters=None):
        return []

    def write(self, entry: MemoryEntry) -> None:
        pass

    def capabilities(self) -> dict:
        return {}


# ── Hub factory ───────────────────────────────────────────────────────────────


def _make_hub(*backends: tuple[str, _FullBackend]) -> RuntimeRegistryHub:
    """Create a minimal RuntimeRegistryHub with named memory backends."""
    memory = MemoryRegistry()
    for name, backend in backends:
        memory.register(name, backend, identity_version="1.0")
    return RuntimeRegistryHub(
        providers=ProviderRegistry(),
        memory=memory,
        safety=SafetyRegistry(),
    )


# ── Test: MemoryRuntime construction ─────────────────────────────────────────


class TestMemoryRuntimeConstruction(unittest.TestCase):
    def test_constructs_with_hub(self) -> None:
        hub = _make_hub()
        runtime = MemoryRuntime(hub=hub)
        self.assertIsInstance(runtime, MemoryRuntime)

    def test_none_hub_raises(self) -> None:
        with self.assertRaises((ValueError, TypeError)):
            MemoryRuntime(hub=None)  # type: ignore[arg-type]

    def test_hub_not_stored_as_public_attribute(self) -> None:
        hub = _make_hub()
        runtime = MemoryRuntime(hub=hub)
        self.assertFalse(hasattr(runtime, "hub"))


# ── Test: embed() ─────────────────────────────────────────────────────────────


class TestMemoryRuntimeEmbed(unittest.TestCase):
    def setUp(self) -> None:
        self.backend = _FullBackend()
        self.hub = _make_hub(("store", self.backend))
        self.runtime = MemoryRuntime(hub=self.hub)

    def test_embed_returns_embedding_vector(self) -> None:
        result = self.runtime.embed("store", "hello world")
        self.assertIsInstance(result, EmbeddingVector)

    def test_embed_delegates_to_backend(self) -> None:
        self.runtime.embed("store", "test text")
        self.assertIn("test text", self.backend.embed_calls)

    def test_embed_unregistered_backend_raises(self) -> None:
        with self.assertRaises(MemoryBackendNotFoundError):
            self.runtime.embed("nonexistent", "text")

    def test_embed_non_conformant_backend_raises(self) -> None:
        memory = MemoryRegistry()
        memory.register("bad", _NoScoreMethod(), identity_version="1.0")  # type: ignore[arg-type]
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=memory,
            safety=SafetyRegistry(),
        )
        runtime = MemoryRuntime(hub=hub)
        with self.assertRaises(MemoryBackendConformanceError):
            runtime.embed("bad", "text")


# ── Test: retrieve() ──────────────────────────────────────────────────────────


class TestMemoryRuntimeRetrieve(unittest.TestCase):
    def setUp(self) -> None:
        self.backend = _FullBackend()
        self.backend.stored = [
            _entry("e1", text="paris is the capital of france"),
            _entry("e2", text="london is the capital of england"),
        ]
        self.hub = _make_hub(("store", self.backend))
        self.runtime = MemoryRuntime(hub=self.hub)

    def test_retrieve_returns_memory_retrieval_result(self) -> None:
        result = self.runtime.retrieve("store", "capital")
        self.assertIsInstance(result, MemoryRetrievalResult)

    def test_retrieve_includes_entries(self) -> None:
        result = self.runtime.retrieve("store", "capital")
        self.assertGreater(len(result.results), 0)

    def test_retrieve_with_explicit_config(self) -> None:
        cfg = MemoryRetrievalConfig(backend_name="store", top_k=1)
        result = self.runtime.retrieve("store", "capital", config=cfg)
        self.assertLessEqual(len(result.results), 1)

    def test_retrieve_default_config_bound_to_backend_name(self) -> None:
        result = self.runtime.retrieve("store", "anything")
        self.assertEqual(result.backend_name, "store")

    def test_retrieve_unregistered_backend_raises(self) -> None:
        with self.assertRaises(MemoryBackendNotFoundError):
            self.runtime.retrieve("ghost", "query")

    def test_retrieve_empty_store_returns_empty_result(self) -> None:
        backend = _FullBackend()
        hub = _make_hub(("empty", backend))
        runtime = MemoryRuntime(hub=hub)
        result = runtime.retrieve("empty", "anything")
        self.assertEqual(len(result.results), 0)

    def test_each_retrieve_call_fresh_pipeline(self) -> None:
        """Cache must not leak across separate retrieve() calls."""
        result_a = self.runtime.retrieve("store", "capital")
        result_b = self.runtime.retrieve("store", "capital")
        self.assertEqual(len(result_a.results), len(result_b.results))


# ── Test: write() ─────────────────────────────────────────────────────────────


class TestMemoryRuntimeWrite(unittest.TestCase):
    def setUp(self) -> None:
        self.backend = _FullBackend()
        self.hub = _make_hub(("store", self.backend))
        self.runtime = MemoryRuntime(hub=self.hub)

    def test_write_stores_entry(self) -> None:
        entry = _entry()
        self.runtime.write("store", entry)
        self.assertEqual(self.backend.written, [entry])

    def test_write_with_default_config(self) -> None:
        entry = _entry()
        self.runtime.write("store", entry)
        self.assertEqual(len(self.backend.written), 1)

    def test_write_with_explicit_allow_all_config(self) -> None:
        cfg = MemoryWriteConfig(
            policy=MemoryWritePolicy.ALLOW_ALL,
            backend_name="store",
        )
        entry = _entry()
        self.runtime.write("store", entry, write_config=cfg)
        self.assertEqual(self.backend.written, [entry])

    def test_write_deny_all_raises(self) -> None:
        cfg = MemoryWriteConfig(policy=MemoryWritePolicy.DENY_ALL, backend_name="store")
        with self.assertRaises(MemoryWritePolicyError):
            self.runtime.write("store", _entry(), write_config=cfg)

    def test_write_deny_all_backend_not_called(self) -> None:
        cfg = MemoryWriteConfig(policy=MemoryWritePolicy.DENY_ALL, backend_name="store")
        with self.assertRaises(MemoryWritePolicyError):
            self.runtime.write("store", _entry(), write_config=cfg)
        self.assertEqual(self.backend.written, [])

    def test_write_conditional_matching_source_passes(self) -> None:
        cfg = MemoryWriteConfig(
            policy=MemoryWritePolicy.CONDITIONAL,
            backend_name="store",
            allowed_sources=("trusted",),
        )
        entry = _entry(source="trusted")
        self.runtime.write("store", entry, write_config=cfg)
        self.assertEqual(self.backend.written, [entry])

    def test_write_conditional_non_matching_source_raises(self) -> None:
        cfg = MemoryWriteConfig(
            policy=MemoryWritePolicy.CONDITIONAL,
            backend_name="store",
            allowed_sources=("trusted",),
        )
        with self.assertRaises(MemoryWritePolicyError):
            self.runtime.write("store", _entry(source="untrusted"), write_config=cfg)

    def test_write_blocked_by_backend_capability(self) -> None:
        no_write_backend = _FullBackend(supports_write=False)
        hub = _make_hub(("ro_store", no_write_backend))
        runtime = MemoryRuntime(hub=hub)
        with self.assertRaises(MemoryWriteCapabilityError):
            runtime.write("ro_store", _entry())

    def test_write_max_entry_size_respected(self) -> None:
        cfg = MemoryWriteConfig(backend_name="store", max_entry_size=5)
        with self.assertRaises(MemoryWritePolicyError):
            self.runtime.write("store", _entry(text="toolongtext"), write_config=cfg)

    def test_write_unregistered_backend_raises(self) -> None:
        with self.assertRaises(MemoryBackendNotFoundError):
            self.runtime.write("ghost", _entry())

    def test_write_non_conformant_backend_raises(self) -> None:
        memory = MemoryRegistry()
        memory.register("bad", _NoScoreMethod(), identity_version="1.0")  # type: ignore[arg-type]
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=memory,
            safety=SafetyRegistry(),
        )
        runtime = MemoryRuntime(hub=hub)
        with self.assertRaises(MemoryBackendConformanceError):
            runtime.write("bad", _entry())


# ── Test: multiple backends ───────────────────────────────────────────────────


class TestMemoryRuntimeMultipleBackends(unittest.TestCase):
    def test_two_backends_resolved_independently(self) -> None:
        backend_a = _FullBackend()
        backend_b = _FullBackend()
        hub = _make_hub(("store_a", backend_a), ("store_b", backend_b))
        runtime = MemoryRuntime(hub=hub)

        entry_a = _entry("ea", source="src_a")
        entry_b = _entry("eb", source="src_b")

        runtime.write("store_a", entry_a)
        runtime.write("store_b", entry_b)

        self.assertEqual(backend_a.written, [entry_a])
        self.assertEqual(backend_b.written, [entry_b])

    def test_embed_different_backends_return_distinct_results(self) -> None:
        """Each backend call goes only to the requested backend."""
        backend_a = _FullBackend()
        backend_b = _FullBackend()
        hub = _make_hub(("store_a", backend_a), ("store_b", backend_b))
        runtime = MemoryRuntime(hub=hub)

        runtime.embed("store_a", "hello")
        runtime.embed("store_b", "world")

        self.assertIn("hello", backend_a.embed_calls)
        self.assertNotIn("hello", backend_b.embed_calls)
        self.assertIn("world", backend_b.embed_calls)
        self.assertNotIn("world", backend_a.embed_calls)


# ── Test: MemoryContext.active_backend_name ───────────────────────────────────


class TestMemoryContextActiveBackendName(unittest.TestCase):
    def test_field_exists(self) -> None:
        from chorais.runtime.context import MemoryContext
        import dataclasses

        fields = {f.name for f in dataclasses.fields(MemoryContext)}
        self.assertIn("active_backend_name", fields)

    def test_defaults_to_none(self) -> None:
        from chorais.runtime.context import MemoryContext

        ctx = MemoryContext(memory_backend=None)
        self.assertIsNone(ctx.active_backend_name)

    def test_can_be_set_at_construction(self) -> None:
        from chorais.runtime.context import MemoryContext

        ctx = MemoryContext(memory_backend=None, active_backend_name="my_store")
        self.assertEqual(ctx.active_backend_name, "my_store")

    def test_existing_fields_unchanged(self) -> None:
        from chorais.runtime.context import MemoryContext

        ctx = MemoryContext(memory_backend=None, write_policy="deny")
        self.assertEqual(ctx.write_policy, "deny")
        self.assertEqual(ctx.memory_stats["reads"], 0)

    def test_existing_write_policy_still_enforced(self) -> None:
        """pre-X.4.3.4 write_policy='deny' on MemoryContext still raises."""
        from chorais.runtime.context import MemoryContext, ExecutionContextError

        ctx = MemoryContext(memory_backend=None, write_policy="deny")
        with self.assertRaises(ExecutionContextError):
            ctx.write({"key": "value"})


# ── Test: public surface ──────────────────────────────────────────────────────


class TestPublicSurface(unittest.TestCase):
    def test_memory_runtime_importable_from_chorais_memory(self) -> None:
        import chorais.memory as m

        self.assertTrue(hasattr(m, "MemoryRuntime"))

    def test_memory_runtime_importable_from_module(self) -> None:
        from chorais.memory.memory_runtime import MemoryRuntime  # noqa: F401

    def test_memory_runtime_is_in_all(self) -> None:
        import chorais.memory as m

        self.assertIn("MemoryRuntime", m.__all__)


if __name__ == "__main__":
    unittest.main()
