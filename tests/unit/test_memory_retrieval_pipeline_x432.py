"""
Unit tests for X.4.3.2 — Memory Retrieval Pipeline.

Covers all pipeline stages using MockMemoryBackend:
    - Embedding stage: embed() is called, result cached.
    - Candidate retrieval stage: retrieve() called with correct top_k / filters.
    - Scoring stage: score() called with query embedding + candidates.
    - Ranking stage: results sorted descending by score, tie-break ascending id.
    - Deny-pattern filtering: regex applied case-insensitively.
    - Min-score filtering: entries below threshold dropped.
    - Scena-level top_k passes through config.
    - Scena-level filters pass through config.
    - Embedding cache: repeated identical queries call embed() only once.
    - Empty candidate set: returns empty MemoryRetrievalResult.
    - Pipeline wiring: assert_backend_conformance called at construction.
    - Config validation: top_k < 1 raises, min_score out of range raises.
    - Error propagation: backend errors bubble as MemoryRegistryError.
    - MemoryRetrievalResult shape: query_embedding, results, backend_name,
      filters_applied all correct.
    - Public surface accessible via chorais.memory.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from typing import Any, Mapping

from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.backend import MemoryBackend, MemoryBackendConformanceError
from chorais.memory.models import (
    EmbeddingError,
    EmbeddingVector,
    MemoryEntry,
    MemoryEntryError,
    MemoryRetrievalResult,
    MemoryScoringError,
    ScoredEntry,
)
from chorais.memory.pipeline import (
    MemoryPipelineError,
    MemoryRetrievalConfig,
    MemoryRetrievalPipeline,
)


# ── Helpers ──────────────────────────────────────────────────────────────────


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


def _vec(*vals: float) -> EmbeddingVector:
    return EmbeddingVector(tuple(vals))


def _entry(eid: str, text: str = "sample text", source: str = "test") -> MemoryEntry:
    return MemoryEntry(id=eid, text=text, source=source, timestamp=_utc())


# ── Controllable mock backend ─────────────────────────────────────────────────


class _ControlledBackend:
    """
    Backend that returns customisable entries and embeddings so pipeline
    stages can be tested precisely.

    * embed(text) — returns a deterministic vector based on index (so
      different queries get different embeddings).
    * retrieve(query, *, top_k, filters) — returns self.entries[:top_k],
      optionally filtered by 'source'.
    * score(query_emb, entries) — assigns score = 1.0 / (rank + 1) so that
      entries[0] gets score 1.0, entries[1] 0.5, etc.  This makes rank order
      predictable.
    * write(entry) — records to self.written.
    * capabilities() — static.
    """

    def __init__(self, entries: list[MemoryEntry] | None = None) -> None:
        self.entries: list[MemoryEntry] = list(entries or [])
        self.written: list[MemoryEntry] = []
        self.embed_calls: list[str] = []
        self.retrieve_calls: list[dict] = []
        self.score_calls: int = 0
        # Inject errors by name
        self.raise_on_embed: bool = False
        self.raise_on_retrieve: bool = False
        self.raise_on_score: bool = False
        self.raise_on_write: bool = False
        # Track what filters were seen
        self.last_filters: Mapping[str, Any] | None = None
        self.last_top_k: int | None = None

    def embed(self, text: str) -> EmbeddingVector:
        self.embed_calls.append(text)
        if self.raise_on_embed:
            raise EmbeddingError("controlled embed failure")
        # Deterministic vector by text length (simple but diverse enough).
        length = len(text)
        return _vec(float(length % 10 + 1), 0.5, 0.5)

    def retrieve(
        self,
        query: str,
        *,
        top_k: int = 10,
        filters: Mapping[str, Any] | None = None,
    ) -> list[MemoryEntry]:
        self.retrieve_calls.append({"query": query, "top_k": top_k, "filters": filters})
        self.last_filters = filters
        self.last_top_k = top_k
        if self.raise_on_retrieve:
            raise MemoryEntryError("controlled retrieve failure")
        candidates = list(self.entries)
        if filters and "source" in filters:
            candidates = [e for e in candidates if e.source == filters["source"]]
        return candidates[:top_k]

    def score(
        self,
        query_embedding: EmbeddingVector,
        entries: list[MemoryEntry],
    ) -> list[ScoredEntry]:
        self.score_calls += 1
        if self.raise_on_score:
            raise MemoryScoringError("controlled score failure")
        # Assign predictable descending scores: entries[0] = 1.0, [1] = 0.5 …
        scored = []
        for i, e in enumerate(entries):
            score = 1.0 / (i + 1)
            scored.append(ScoredEntry(entry=e, score=score, rank=0))
        return scored

    def write(self, entry: MemoryEntry) -> None:
        if self.raise_on_write:
            raise MemoryEntryError("controlled write failure")
        self.written.append(entry)

    def capabilities(self) -> Mapping[str, Any]:
        return {"supports_filters": True, "max_top_k": 50, "supports_write": True}


def _backend(*args, **kwargs) -> _ControlledBackend:
    return _ControlledBackend(*args, **kwargs)


def _pipeline(
    entries: list[MemoryEntry] | None = None,
    config: MemoryRetrievalConfig | None = None,
) -> tuple[_ControlledBackend, MemoryRetrievalPipeline]:
    b = _backend(entries)
    p = MemoryRetrievalPipeline(backend=b, config=config)
    return b, p


# ── MemoryRetrievalConfig tests ───────────────────────────────────────────────


class TestMemoryRetrievalConfig(unittest.TestCase):
    def test_defaults(self) -> None:
        cfg = MemoryRetrievalConfig()
        self.assertEqual(cfg.top_k, 10)
        self.assertEqual(cfg.backend_name, "default")
        self.assertIsNone(cfg.min_score)
        self.assertEqual(cfg.deny_patterns, ())

    def test_custom_values(self) -> None:
        cfg = MemoryRetrievalConfig(
            backend_name="vector_store",
            top_k=5,
            filters={"source": "persona"},
            deny_patterns=("secret",),
            min_score=0.5,
        )
        self.assertEqual(cfg.top_k, 5)
        self.assertEqual(cfg.backend_name, "vector_store")
        self.assertEqual(cfg.filters["source"], "persona")
        self.assertEqual(cfg.deny_patterns, ("secret",))
        self.assertEqual(cfg.min_score, 0.5)

    def test_frozen(self) -> None:
        cfg = MemoryRetrievalConfig()
        with self.assertRaises(Exception):
            cfg.top_k = 99  # type: ignore[misc]

    def test_rejects_top_k_less_than_one(self) -> None:
        with self.assertRaises(MemoryEntryError):
            MemoryRetrievalConfig(top_k=0)

    def test_rejects_top_k_zero_explicit(self) -> None:
        with self.assertRaises(MemoryEntryError):
            MemoryRetrievalConfig(top_k=-5)

    def test_rejects_min_score_above_one(self) -> None:
        with self.assertRaises(MemoryEntryError):
            MemoryRetrievalConfig(min_score=1.1)

    def test_rejects_min_score_below_zero(self) -> None:
        with self.assertRaises(MemoryEntryError):
            MemoryRetrievalConfig(min_score=-0.1)

    def test_min_score_zero_accepted(self) -> None:
        cfg = MemoryRetrievalConfig(min_score=0.0)
        self.assertEqual(cfg.min_score, 0.0)

    def test_min_score_one_accepted(self) -> None:
        cfg = MemoryRetrievalConfig(min_score=1.0)
        self.assertEqual(cfg.min_score, 1.0)


# ── Pipeline wiring tests ─────────────────────────────────────────────────────


class TestPipelineWiring(unittest.TestCase):
    def test_refusing_non_conforming_backend(self) -> None:
        with self.assertRaises(MemoryBackendConformanceError):
            MemoryRetrievalPipeline(backend=object())  # type: ignore[arg-type]

    def test_accepts_conforming_backend(self) -> None:
        b, p = _pipeline()
        self.assertIsNotNone(p)

    def test_default_config_used_when_none_supplied(self) -> None:
        b = _backend()
        p = MemoryRetrievalPipeline(backend=b)
        self.assertEqual(p.config.top_k, 10)

    def test_custom_config_stored(self) -> None:
        cfg = MemoryRetrievalConfig(top_k=3, backend_name="custom")
        b, p = _pipeline(config=cfg)
        self.assertEqual(p.config.top_k, 3)


# ── Stage 1: Embedding with cache ─────────────────────────────────────────────


class TestEmbeddingStage(unittest.TestCase):
    def test_embed_called_for_query(self) -> None:
        b, p = _pipeline()
        p.retrieve("test query")
        self.assertIn("test query", b.embed_calls)

    def test_embed_called_once_for_same_query(self) -> None:
        b, p = _pipeline()
        p.retrieve("repeated query")
        p.retrieve("repeated query")
        count = b.embed_calls.count("repeated query")
        self.assertEqual(count, 1)

    def test_different_queries_each_embedded(self) -> None:
        b, p = _pipeline()
        p.retrieve("query A")
        p.retrieve("query B")
        self.assertIn("query A", b.embed_calls)
        self.assertIn("query B", b.embed_calls)

    def test_embedding_cache_populated(self) -> None:
        b, p = _pipeline()
        p.retrieve("cached query")
        cache = p.embedding_cache
        self.assertIn("cached query", cache)
        self.assertIsInstance(cache["cached query"], EmbeddingVector)

    def test_cache_snapshot_is_independent_copy(self) -> None:
        b, p = _pipeline()
        p.retrieve("x")
        snapshot = p.embedding_cache
        snapshot["injected"] = _vec(1.0)
        # The pipeline's internal cache must be unchanged.
        self.assertNotIn("injected", p.embedding_cache)

    def test_empty_query_raises_pipeline_error(self) -> None:
        _, p = _pipeline()
        with self.assertRaises(MemoryPipelineError):
            p.retrieve("")


# ── Stage 2: Candidate retrieval ──────────────────────────────────────────────


class TestCandidateRetrievalStage(unittest.TestCase):
    def test_retrieve_called_with_correct_top_k(self) -> None:
        cfg = MemoryRetrievalConfig(top_k=7)
        b, p = _pipeline(config=cfg)
        p.retrieve("q")
        self.assertEqual(b.last_top_k, 7)

    def test_retrieve_called_with_filters(self) -> None:
        cfg = MemoryRetrievalConfig(filters={"source": "cluster"})
        b, p = _pipeline(config=cfg)
        p.retrieve("q")
        self.assertIsNotNone(b.last_filters)
        self.assertEqual(b.last_filters["source"], "cluster")

    def test_no_filters_means_none_passed(self) -> None:
        b, p = _pipeline()
        p.retrieve("q")
        self.assertIsNone(b.last_filters)

    def test_empty_entries_results_in_empty_result(self) -> None:
        b, p = _pipeline(entries=[])
        result = p.retrieve("q")
        self.assertEqual(len(result.results), 0)


# ── Stage 3 & 4: Scoring + ranking ────────────────────────────────────────────


class TestScoringAndRankingStage(unittest.TestCase):
    def _entries(self, n: int) -> list[MemoryEntry]:
        return [_entry(f"e{i}", f"text {i}") for i in range(n)]

    def test_score_called(self) -> None:
        b, p = _pipeline(entries=self._entries(3))
        p.retrieve("q")
        self.assertEqual(b.score_calls, 1)

    def test_score_not_called_when_no_candidates(self) -> None:
        b, p = _pipeline(entries=[])
        p.retrieve("q")
        self.assertEqual(b.score_calls, 0)

    def test_results_sorted_descending_by_score(self) -> None:
        # _ControlledBackend assigns score = 1/(i+1), so entries[0] → 1.0,
        # entries[1] → 0.5, entries[2] → 0.33.  Pipeline should sort desc.
        entries = self._entries(3)
        # Shuffle so backend returns in non-optimal order.
        shuffled = [entries[2], entries[0], entries[1]]
        b, p = _pipeline(entries=shuffled)
        result = p.retrieve("q")
        scores = [se.score for se in result.results]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_ranks_assigned_sequentially_from_zero(self) -> None:
        b, p = _pipeline(entries=self._entries(4))
        result = p.retrieve("q")
        ranks = [se.rank for se in result.results]
        self.assertEqual(ranks, list(range(len(ranks))))

    def test_tie_break_by_entry_id_ascending(self) -> None:
        # Use a backend that returns the same score for all entries.
        class TiedScoreBackend(_ControlledBackend):
            def score(self, query_emb, entries):
                return [ScoredEntry(entry=e, score=0.7, rank=0) for e in entries]

        entries = [
            _entry("zzz", "last alphabetically"),
            _entry("aaa", "first alphabetically"),
            _entry("mmm", "middle"),
        ]
        b = TiedScoreBackend(entries)
        p = MemoryRetrievalPipeline(backend=b)
        result = p.retrieve("q")
        ids = [se.entry.id for se in result.results]
        self.assertEqual(ids, ["aaa", "mmm", "zzz"])

    def test_result_query_embedding_present(self) -> None:
        b, p = _pipeline(entries=self._entries(2))
        result = p.retrieve("q")
        self.assertIsInstance(result.query_embedding, EmbeddingVector)


# ── Stage 5a: Min-score filter ────────────────────────────────────────────────


class TestMinScoreFilter(unittest.TestCase):
    def _entries(self, n: int) -> list[MemoryEntry]:
        return [_entry(f"e{i}", f"text {i}") for i in range(n)]

    def test_min_score_removes_low_scoring_entries(self) -> None:
        # Backend scores: e0=1.0, e1=0.5, e2=0.33.
        # min_score=0.4 → only e0 and e1 should pass.
        cfg = MemoryRetrievalConfig(min_score=0.4)
        b, p = _pipeline(entries=self._entries(3), config=cfg)
        result = p.retrieve("q")
        scores = [se.score for se in result.results]
        for s in scores:
            self.assertGreaterEqual(s, 0.4)

    def test_no_min_score_keeps_all_entries(self) -> None:
        b, p = _pipeline(entries=self._entries(3))
        result = p.retrieve("q")
        # All 3 entries should survive.
        self.assertEqual(len(result.results), 3)

    def test_min_score_zero_keeps_all(self) -> None:
        cfg = MemoryRetrievalConfig(min_score=0.0)
        b, p = _pipeline(entries=self._entries(3), config=cfg)
        result = p.retrieve("q")
        self.assertEqual(len(result.results), 3)

    def test_min_score_one_removes_non_perfect_entries(self) -> None:
        # Scores will all be < 1.0 except the first entry (which gets 1.0).
        cfg = MemoryRetrievalConfig(min_score=1.0)
        b, p = _pipeline(entries=self._entries(3), config=cfg)
        result = p.retrieve("q")
        for se in result.results:
            self.assertAlmostEqual(se.score, 1.0)


# ── Stage 5b: Deny-pattern filter ────────────────────────────────────────────


class TestDenyPatternFilter(unittest.TestCase):
    def test_deny_pattern_removes_matching_entry(self) -> None:
        entries = [
            _entry("e1", "public information"),
            _entry("e2", "strictly confidential data"),
            _entry("e3", "more public stuff"),
        ]
        cfg = MemoryRetrievalConfig(deny_patterns=("confidential",))
        b, p = _pipeline(entries=entries, config=cfg)
        result = p.retrieve("q")
        for se in result.results:
            self.assertNotIn("confidential", se.entry.text.lower())

    def test_deny_patterns_case_insensitive(self) -> None:
        entries = [
            _entry("e1", "CONFIDENTIAL REPORT"),
            _entry("e2", "Safe to show"),
        ]
        cfg = MemoryRetrievalConfig(deny_patterns=("confidential",))
        b, p = _pipeline(entries=entries, config=cfg)
        result = p.retrieve("q")
        ids = [se.entry.id for se in result.results]
        self.assertNotIn("e1", ids)
        self.assertIn("e2", ids)

    def test_multiple_deny_patterns(self) -> None:
        entries = [
            _entry("e1", "internal secret doc"),
            _entry("e2", "classified material"),
            _entry("e3", "open documentation"),
        ]
        cfg = MemoryRetrievalConfig(deny_patterns=("secret", "classified"))
        b, p = _pipeline(entries=entries, config=cfg)
        result = p.retrieve("q")
        ids = [se.entry.id for se in result.results]
        self.assertEqual(ids, ["e3"])

    def test_no_deny_patterns_keeps_all(self) -> None:
        entries = [_entry(f"e{i}", f"text {i}") for i in range(4)]
        b, p = _pipeline(entries=entries)
        result = p.retrieve("q")
        self.assertEqual(len(result.results), 4)

    def test_deny_and_min_score_combined(self) -> None:
        # Backend: e0→1.0, e1→0.5, e2→0.33 scores.
        entries = [
            _entry("e0", "public high score"),
            _entry("e1", "public medium score"),
            _entry("e2", "confidential low score"),
        ]
        cfg = MemoryRetrievalConfig(
            deny_patterns=("confidential",),
            min_score=0.4,
        )
        b, p = _pipeline(entries=entries, config=cfg)
        result = p.retrieve("q")
        ids = [se.entry.id for se in result.results]
        # e2 removed by deny pattern, e1 (0.5) passes min_score, e0 (1.0) passes.
        self.assertIn("e0", ids)
        self.assertIn("e1", ids)
        self.assertNotIn("e2", ids)


# ── Stage 6: MemoryRetrievalResult shape ─────────────────────────────────────


class TestRetrievalResultShape(unittest.TestCase):
    def test_result_is_memory_retrieval_result(self) -> None:
        _, p = _pipeline()
        result = p.retrieve("q")
        self.assertIsInstance(result, MemoryRetrievalResult)

    def test_backend_name_propagated(self) -> None:
        cfg = MemoryRetrievalConfig(backend_name="my_backend")
        b, p = _pipeline(config=cfg)
        result = p.retrieve("q")
        self.assertEqual(result.backend_name, "my_backend")

    def test_filters_applied_in_result(self) -> None:
        cfg = MemoryRetrievalConfig(filters={"source": "persona"})
        b, p = _pipeline(config=cfg)
        result = p.retrieve("q")
        self.assertEqual(result.filters_applied.get("source"), "persona")

    def test_results_is_tuple(self) -> None:
        entries = [_entry(f"e{i}") for i in range(3)]
        b, p = _pipeline(entries=entries)
        result = p.retrieve("q")
        self.assertIsInstance(result.results, tuple)

    def test_empty_result_has_zero_results(self) -> None:
        _, p = _pipeline(entries=[])
        result = p.retrieve("q")
        self.assertEqual(len(result.results), 0)

    def test_result_is_frozen(self) -> None:
        _, p = _pipeline()
        result = p.retrieve("q")
        with self.assertRaises(Exception):
            result.backend_name = "changed"  # type: ignore[misc]


# ── Error propagation ─────────────────────────────────────────────────────────


class TestPipelineErrorPropagation(unittest.TestCase):
    def test_embed_error_propagates_as_embedding_error(self) -> None:
        b, p = _pipeline()
        b.raise_on_embed = True
        with self.assertRaises(EmbeddingError):
            p.retrieve("q")

    def test_embed_error_is_memory_registry_error(self) -> None:
        b, p = _pipeline()
        b.raise_on_embed = True
        with self.assertRaises(MemoryRegistryError):
            p.retrieve("q")

    def test_retrieve_error_propagates_as_memory_registry_error(self) -> None:
        b, p = _pipeline()
        b.raise_on_retrieve = True
        with self.assertRaises(MemoryRegistryError):
            p.retrieve("q")

    def test_score_error_propagates_as_memory_registry_error(self) -> None:
        entries = [_entry("e1")]
        b, p = _pipeline(entries=entries)
        b.raise_on_score = True
        with self.assertRaises(MemoryRegistryError):
            p.retrieve("q")

    def test_unexpected_error_from_embed_wrapped_as_embedding_error(self) -> None:
        class BrokenEmbed(_ControlledBackend):
            def embed(self, text):
                raise ValueError("unexpected non-registry error")

        p = MemoryRetrievalPipeline(backend=BrokenEmbed())
        with self.assertRaises(EmbeddingError):
            p.retrieve("q")

    def test_unexpected_error_from_retrieve_wrapped_as_pipeline_error(self) -> None:
        class BrokenRetrieve(_ControlledBackend):
            def retrieve(self, query, *, top_k=10, filters=None):
                raise RuntimeError("unexpected")

        p = MemoryRetrievalPipeline(backend=BrokenRetrieve())
        with self.assertRaises(MemoryPipelineError):
            p.retrieve("q")

    def test_unexpected_error_from_score_wrapped_as_scoring_error(self) -> None:
        class BrokenScore(_ControlledBackend):
            def score(self, qe, entries):
                raise RuntimeError("unexpected")

        b = BrokenScore(entries=[_entry("e1")])
        p = MemoryRetrievalPipeline(backend=b)
        with self.assertRaises(MemoryScoringError):
            p.retrieve("q")


# ── Determinism tests ─────────────────────────────────────────────────────────


class TestPipelineDeterminism(unittest.TestCase):
    def test_same_query_same_results(self) -> None:
        entries = [_entry(f"e{i}", f"text {i}") for i in range(5)]
        b, p = _pipeline(entries=entries)
        r1 = p.retrieve("deterministic query")
        r2 = p.retrieve("deterministic query")
        self.assertEqual(
            [se.entry.id for se in r1.results],
            [se.entry.id for se in r2.results],
        )

    def test_different_queries_may_differ(self) -> None:
        # Embed produces different vectors for different text lengths.
        entries = [_entry("e1", "hello")]
        b, p = _pipeline(entries=entries)
        r1 = p.retrieve("a")
        r2 = p.retrieve("a longer query string")
        # Both should succeed without error regardless of embedding difference.
        self.assertIsInstance(r1, MemoryRetrievalResult)
        self.assertIsInstance(r2, MemoryRetrievalResult)


# ── Scena configuration pass-through ─────────────────────────────────────────


class TestScenaConfigPassThrough(unittest.TestCase):
    def test_scena_top_k_respected(self) -> None:
        entries = [_entry(f"e{i}") for i in range(10)]
        cfg = MemoryRetrievalConfig(top_k=3)
        b, p = _pipeline(entries=entries, config=cfg)
        p.retrieve("q")
        self.assertEqual(b.last_top_k, 3)

    def test_scena_filters_forwarded(self) -> None:
        cfg = MemoryRetrievalConfig(filters={"tenant": "acme", "tier": "gold"})
        b, p = _pipeline(config=cfg)
        p.retrieve("q")
        self.assertEqual(b.last_filters["tenant"], "acme")
        self.assertEqual(b.last_filters["tier"], "gold")


# ── Public surface ────────────────────────────────────────────────────────────


class TestPipelinePublicSurface(unittest.TestCase):
    def test_symbols_importable_from_chorais_memory(self) -> None:
        import chorais.memory as m

        for name in ("MemoryPipelineError", "MemoryRetrievalConfig", "MemoryRetrievalPipeline"):
            with self.subTest(symbol=name):
                self.assertTrue(hasattr(m, name))

    def test_symbols_in_all(self) -> None:
        import chorais.memory as m

        for name in ("MemoryPipelineError", "MemoryRetrievalConfig", "MemoryRetrievalPipeline"):
            with self.subTest(symbol=name):
                self.assertIn(name, m.__all__)

    def test_pipeline_error_is_memory_registry_error(self) -> None:
        self.assertTrue(issubclass(MemoryPipelineError, MemoryRegistryError))


if __name__ == "__main__":
    unittest.main()
