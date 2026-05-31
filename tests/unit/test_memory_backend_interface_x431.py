"""
Unit tests for X.4.3.1 — Memory Backend Adapter Interface.

Covers:
    - MemoryBackend is a runtime_checkable Protocol.
    - Full conformance: isinstance() returns True for a complete implementation.
    - Partial conformance: isinstance() returns False when methods are missing.
    - assert_backend_conformance() helper: passes for conforming object,
      raises MemoryBackendConformanceError for non-conforming object.
    - All MemoryBackend methods are callable on a conforming implementation.
    - Error paths: all failures raise MemoryRegistryError subclasses.
    - capabilities() return type is a Mapping.
    - Public surface accessible via chorais.memory.
    - MemoryBackendConformanceError inherits from MemoryRegistryError.
"""

from __future__ import annotations

import math
import unittest
from datetime import datetime, timezone
from typing import Any, Mapping

from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.backend import (
    MemoryBackend,
    MemoryBackendConformanceError,
    assert_backend_conformance,
)
from chorais.memory.models import (
    EmbeddingError,
    EmbeddingVector,
    MemoryEntry,
    MemoryEntryError,
    MemoryScoringError,
    ScoredEntry,
)


# ── Helpers ──────────────────────────────────────────────────────────────────


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


def _vec(*vals: float) -> EmbeddingVector:
    return EmbeddingVector(tuple(vals))


def _entry(eid: str, text: str = "sample") -> MemoryEntry:
    return MemoryEntry(id=eid, text=text, source="test", timestamp=_utc())


# ── Conforming mock backend ───────────────────────────────────────────────────


class MockMemoryBackend:
    """
    Minimal conforming implementation of MemoryBackend used across tests.

    * embed() — returns a unit vector of length 3.
    * retrieve() — returns entries seeded at construction time, filtered by
      source if a 'source' filter is supplied.
    * score() — cosine similarity between query_embedding and each entry's
      stored test embedding (all use the same unit vector here).
    * write() — records the entry in self.written.
    * capabilities() — returns a static dict.
    """

    def __init__(
        self,
        entries: list[MemoryEntry] | None = None,
        raise_on_embed: bool = False,
        raise_on_retrieve: bool = False,
        raise_on_score: bool = False,
        raise_on_write: bool = False,
    ) -> None:
        self._entries: list[MemoryEntry] = entries or []
        self.written: list[MemoryEntry] = []
        self.embed_calls: list[str] = []
        self.retrieve_calls: list[dict] = []
        self.score_calls: int = 0
        self._raise_on_embed = raise_on_embed
        self._raise_on_retrieve = raise_on_retrieve
        self._raise_on_score = raise_on_score
        self._raise_on_write = raise_on_write

    def embed(self, text: str) -> EmbeddingVector:
        self.embed_calls.append(text)
        if self._raise_on_embed:
            raise EmbeddingError("mock embed failure")
        # Every text gets the same unit vector for simplicity.
        return _vec(1.0, 0.0, 0.0)

    def retrieve(
        self,
        query: str,
        *,
        top_k: int = 10,
        filters: Mapping[str, Any] | None = None,
    ) -> list[MemoryEntry]:
        self.retrieve_calls.append({"query": query, "top_k": top_k, "filters": filters})
        if self._raise_on_retrieve:
            raise MemoryEntryError("mock retrieve failure")
        candidates = list(self._entries)
        if filters and "source" in filters:
            candidates = [e for e in candidates if e.source == filters["source"]]
        return candidates[:top_k]

    def score(
        self,
        query_embedding: EmbeddingVector,
        entries: list[MemoryEntry],
    ) -> list[ScoredEntry]:
        self.score_calls += 1
        if self._raise_on_score:
            raise MemoryScoringError("mock score failure")
        # Use cosine similarity against a fixed entry embedding (same unit vec).
        entry_embedding = _vec(1.0, 0.0, 0.0)
        scored = []
        for e in entries:
            sim = query_embedding.cosine_similarity(entry_embedding)
            scored.append(ScoredEntry(entry=e, score=sim, rank=0))
        return scored

    def write(self, entry: MemoryEntry) -> None:
        if self._raise_on_write:
            raise MemoryEntryError("mock write failure")
        self.written.append(entry)

    def capabilities(self) -> Mapping[str, Any]:
        return {
            "supports_filters": True,
            "max_top_k": 100,
            "model_name": "mock-embed-v1",
            "supports_write": True,
        }


class PartialBackend:
    """Implements only embed() — not a conforming MemoryBackend."""

    def embed(self, text: str) -> EmbeddingVector:
        return _vec(1.0)


class EmptyObject:
    """No memory-backend methods at all."""


# ── Tests: Protocol conformance ───────────────────────────────────────────────


class TestMemoryBackendConformance(unittest.TestCase):
    def test_runtime_checkable(self) -> None:
        backend = MockMemoryBackend()
        self.assertIsInstance(backend, MemoryBackend)

    def test_partial_implementation_not_conforming(self) -> None:
        self.assertNotIsInstance(PartialBackend(), MemoryBackend)

    def test_empty_object_not_conforming(self) -> None:
        self.assertNotIsInstance(EmptyObject(), MemoryBackend)

    def test_none_not_conforming(self) -> None:
        self.assertNotIsInstance(None, MemoryBackend)

    def test_plain_class_with_all_methods_is_conforming(self) -> None:
        # Python structural typing: any class with the right method names conforms.
        class MinimalBackend:
            def embed(self, text): ...
            def retrieve(self, query, *, top_k=10, filters=None): ...
            def score(self, query_embedding, entries): ...
            def write(self, entry): ...
            def capabilities(self): ...

        self.assertIsInstance(MinimalBackend(), MemoryBackend)


class TestAssertBackendConformance(unittest.TestCase):
    def test_passes_for_conforming_backend(self) -> None:
        backend = MockMemoryBackend()
        # Must not raise.
        assert_backend_conformance(backend)

    def test_raises_for_non_conforming_object(self) -> None:
        with self.assertRaises(MemoryBackendConformanceError) as ctx:
            assert_backend_conformance(EmptyObject())
        self.assertIn("EmptyObject", str(ctx.exception))

    def test_raises_for_partial_implementation(self) -> None:
        with self.assertRaises(MemoryBackendConformanceError):
            assert_backend_conformance(PartialBackend())

    def test_raises_for_none(self) -> None:
        with self.assertRaises(MemoryBackendConformanceError):
            assert_backend_conformance(None)


# ── Tests: MemoryBackend method contracts ──────────────────────────────────────


class TestMemoryBackendEmbed(unittest.TestCase):
    def setUp(self) -> None:
        self.backend = MockMemoryBackend()

    def test_returns_embedding_vector(self) -> None:
        result = self.backend.embed("hello world")
        self.assertIsInstance(result, EmbeddingVector)

    def test_deterministic(self) -> None:
        v1 = self.backend.embed("same query")
        v2 = self.backend.embed("same query")
        self.assertEqual(v1, v2)

    def test_raises_memory_registry_error_on_failure(self) -> None:
        backend = MockMemoryBackend(raise_on_embed=True)
        with self.assertRaises(MemoryRegistryError):
            backend.embed("query")


class TestMemoryBackendRetrieve(unittest.TestCase):
    def _make_entries(self, n: int, source: str = "test") -> list[MemoryEntry]:
        return [_entry(f"e{i}", f"text {i}") for i in range(n)]

    def test_returns_list_of_memory_entries(self) -> None:
        entries = self._make_entries(3)
        backend = MockMemoryBackend(entries=entries)
        result = backend.retrieve("query", top_k=3)
        self.assertIsInstance(result, list)
        for e in result:
            self.assertIsInstance(e, MemoryEntry)

    def test_top_k_respected(self) -> None:
        entries = self._make_entries(10)
        backend = MockMemoryBackend(entries=entries)
        result = backend.retrieve("q", top_k=3)
        self.assertLessEqual(len(result), 3)

    def test_filters_applied(self) -> None:
        persona_entry = MemoryEntry(id="p1", text="hi", source="persona", timestamp=_utc())
        cluster_entry = MemoryEntry(id="c1", text="bye", source="cluster", timestamp=_utc())
        backend = MockMemoryBackend(entries=[persona_entry, cluster_entry])
        result = backend.retrieve("q", top_k=10, filters={"source": "persona"})
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].source, "persona")

    def test_returns_empty_when_no_entries(self) -> None:
        backend = MockMemoryBackend()
        result = backend.retrieve("q", top_k=5)
        self.assertEqual(result, [])

    def test_raises_memory_registry_error_on_failure(self) -> None:
        backend = MockMemoryBackend(raise_on_retrieve=True)
        with self.assertRaises(MemoryRegistryError):
            backend.retrieve("q")


class TestMemoryBackendScore(unittest.TestCase):
    def test_returns_scored_entries(self) -> None:
        entries = [_entry("e1"), _entry("e2")]
        backend = MockMemoryBackend(entries=entries)
        query_emb = _vec(1.0, 0.0, 0.0)
        scored = backend.score(query_emb, entries)
        self.assertEqual(len(scored), 2)
        for s in scored:
            self.assertIsInstance(s, ScoredEntry)

    def test_score_in_valid_range(self) -> None:
        backend = MockMemoryBackend()
        query_emb = _vec(0.6, 0.8, 0.0)
        entries = [_entry("e1")]
        scored = backend.score(query_emb, entries)
        self.assertGreaterEqual(scored[0].score, -1.0)
        self.assertLessEqual(scored[0].score, 1.0)

    def test_empty_entries_returns_empty(self) -> None:
        backend = MockMemoryBackend()
        scored = backend.score(_vec(1.0, 0.0, 0.0), [])
        self.assertEqual(scored, [])

    def test_raises_memory_registry_error_on_failure(self) -> None:
        backend = MockMemoryBackend(raise_on_score=True)
        with self.assertRaises(MemoryRegistryError):
            backend.score(_vec(1.0, 0.0, 0.0), [_entry("e1")])


class TestMemoryBackendWrite(unittest.TestCase):
    def test_records_written_entry(self) -> None:
        backend = MockMemoryBackend()
        e = _entry("w1")
        backend.write(e)
        self.assertIn(e, backend.written)

    def test_accepts_memory_entry(self) -> None:
        backend = MockMemoryBackend()
        e = MemoryEntry(
            id="typed",
            text="content",
            source="persona",
            timestamp=_utc(),
        )
        backend.write(e)  # Must not raise.

    def test_raises_memory_registry_error_on_failure(self) -> None:
        backend = MockMemoryBackend(raise_on_write=True)
        with self.assertRaises(MemoryRegistryError):
            backend.write(_entry("e1"))


class TestMemoryBackendCapabilities(unittest.TestCase):
    def test_returns_mapping(self) -> None:
        backend = MockMemoryBackend()
        caps = backend.capabilities()
        self.assertIsInstance(caps, Mapping)

    def test_does_not_raise(self) -> None:
        # capabilities() must never raise.
        MockMemoryBackend().capabilities()

    def test_contains_expected_keys(self) -> None:
        caps = MockMemoryBackend().capabilities()
        for key in ("supports_filters", "max_top_k", "supports_write"):
            with self.subTest(key=key):
                self.assertIn(key, caps)


# ── Tests: Error hierarchy ────────────────────────────────────────────────────


class TestMemoryBackendErrorHierarchy(unittest.TestCase):
    def test_conformance_error_is_memory_registry_error(self) -> None:
        self.assertTrue(issubclass(MemoryBackendConformanceError, MemoryRegistryError))

    def test_conformance_error_catch_as_registry_error(self) -> None:
        with self.assertRaises(MemoryRegistryError):
            raise MemoryBackendConformanceError("test")

    def test_embed_error_propagates_as_registry_error(self) -> None:
        backend = MockMemoryBackend(raise_on_embed=True)
        with self.assertRaises(MemoryRegistryError):
            backend.embed("q")

    def test_retrieve_error_propagates_as_registry_error(self) -> None:
        backend = MockMemoryBackend(raise_on_retrieve=True)
        with self.assertRaises(MemoryRegistryError):
            backend.retrieve("q")

    def test_score_error_propagates_as_registry_error(self) -> None:
        backend = MockMemoryBackend(raise_on_score=True)
        with self.assertRaises(MemoryRegistryError):
            backend.score(_vec(1.0, 0.0, 0.0), [_entry("e1")])

    def test_write_error_propagates_as_registry_error(self) -> None:
        backend = MockMemoryBackend(raise_on_write=True)
        with self.assertRaises(MemoryRegistryError):
            backend.write(_entry("e1"))


# ── Tests: Public surface ─────────────────────────────────────────────────────


class TestMemoryBackendPublicSurface(unittest.TestCase):
    def test_symbols_importable_from_chorais_memory(self) -> None:
        import chorais.memory as m

        for name in ("MemoryBackend", "MemoryBackendConformanceError", "assert_backend_conformance"):
            with self.subTest(symbol=name):
                self.assertTrue(hasattr(m, name))

    def test_symbols_in_all(self) -> None:
        import chorais.memory as m

        for name in ("MemoryBackend", "MemoryBackendConformanceError", "assert_backend_conformance"):
            with self.subTest(symbol=name):
                self.assertIn(name, m.__all__)


if __name__ == "__main__":
    unittest.main()
