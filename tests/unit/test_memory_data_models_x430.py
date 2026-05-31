"""
Unit tests for X.4.3.0 — Memory Runtime Data Models.

Covers:
    - EmbeddingVector: construction, length, dot product, cosine similarity,
      serialisation, validation errors, dimension mismatch errors.
    - MemoryEntry: construction, identity-based equality/hash, to_dict,
      metadata immutability, validation errors.
    - ScoredEntry: construction, sorting determinism (desc score + asc id
      tie-break), equality/hash, validation errors.
    - MemoryWriteEntry: construction, immutability, equality, validation.
    - MemoryRetrievalResult: construction, list-to-tuple coercion, equality,
      filter immutability, validation.
    - Error hierarchy: all new errors inherit from MemoryRegistryError.
    - Public surface: all symbols accessible via chorais.memory.
"""

from __future__ import annotations

import math
import unittest
from datetime import datetime, timezone
from types import MappingProxyType

from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.models import (
    EmbeddingError,
    EmbeddingVector,
    MemoryEntry,
    MemoryEntryError,
    MemoryRetrievalResult,
    MemoryScoringError,
    MemoryWriteEntry,
    ScoredEntry,
)


# ── helpers ──────────────────────────────────────────────────────────────────


def _utc(year: int = 2026, month: int = 1, day: int = 1) -> datetime:
    return datetime(year, month, day, tzinfo=timezone.utc)


def _vec(*values: float) -> EmbeddingVector:
    return EmbeddingVector(tuple(values))


def _entry(
    id: str = "e1",
    text: str = "hello",
    source: str = "persona",
    ts: datetime | None = None,
    embedding: EmbeddingVector | None = None,
    metadata: dict | None = None,
) -> MemoryEntry:
    return MemoryEntry(
        id=id,
        text=text,
        source=source,
        timestamp=ts or _utc(),
        embedding=embedding,
        metadata=metadata or {},
    )


def _scored(entry: MemoryEntry, score: float, rank: int = 0) -> ScoredEntry:
    return ScoredEntry(entry=entry, score=score, rank=rank)


# ── EmbeddingVector ──────────────────────────────────────────────────────────


class TestEmbeddingVectorConstruction(unittest.TestCase):
    def test_creates_from_tuple_of_floats(self) -> None:
        v = EmbeddingVector((1.0, 2.0, 3.0))
        self.assertEqual(v.values, (1.0, 2.0, 3.0))

    def test_coerces_ints_to_floats(self) -> None:
        v = EmbeddingVector((1, 2, 3))
        self.assertIsInstance(v.values[0], float)

    def test_length(self) -> None:
        v = _vec(0.1, 0.2, 0.3, 0.4)
        self.assertEqual(len(v), 4)

    def test_is_hashable(self) -> None:
        v = _vec(1.0, 0.0)
        self.assertIsInstance(hash(v), int)

    def test_equality(self) -> None:
        self.assertEqual(_vec(1.0, 2.0), _vec(1.0, 2.0))
        self.assertNotEqual(_vec(1.0, 2.0), _vec(1.0, 3.0))

    def test_frozen_prevents_reassignment(self) -> None:
        v = _vec(1.0, 2.0)
        with self.assertRaises(Exception):
            v.values = (9.9,)  # type: ignore[misc]

    def test_from_list_roundtrip(self) -> None:
        original = [0.5, 0.75, 1.0]
        v = EmbeddingVector.from_list(original)
        self.assertEqual(v.to_list(), original)


class TestEmbeddingVectorValidation(unittest.TestCase):
    def test_rejects_empty(self) -> None:
        with self.assertRaises(EmbeddingError):
            EmbeddingVector(())

    def test_rejects_non_numeric(self) -> None:
        with self.assertRaises(EmbeddingError):
            EmbeddingVector(("a", "b"))  # type: ignore[arg-type]

    def test_rejects_nan(self) -> None:
        with self.assertRaises(EmbeddingError):
            EmbeddingVector((float("nan"), 1.0))

    def test_rejects_inf(self) -> None:
        with self.assertRaises(EmbeddingError):
            EmbeddingVector((float("inf"), 1.0))

    def test_rejects_negative_inf(self) -> None:
        with self.assertRaises(EmbeddingError):
            EmbeddingVector((float("-inf"), 1.0))


class TestEmbeddingVectorMath(unittest.TestCase):
    def test_dot_product(self) -> None:
        a = _vec(1.0, 2.0, 3.0)
        b = _vec(4.0, 5.0, 6.0)
        # 1*4 + 2*5 + 3*6 = 4 + 10 + 18 = 32
        self.assertAlmostEqual(a.dot_product(b), 32.0)

    def test_dot_product_commutative(self) -> None:
        a = _vec(1.0, 2.0)
        b = _vec(3.0, 4.0)
        self.assertAlmostEqual(a.dot_product(b), b.dot_product(a))

    def test_cosine_similarity_identical_vectors(self) -> None:
        v = _vec(1.0, 0.0)
        self.assertAlmostEqual(v.cosine_similarity(v), 1.0)

    def test_cosine_similarity_orthogonal_vectors(self) -> None:
        a = _vec(1.0, 0.0)
        b = _vec(0.0, 1.0)
        self.assertAlmostEqual(a.cosine_similarity(b), 0.0)

    def test_cosine_similarity_opposite_vectors(self) -> None:
        a = _vec(1.0, 0.0)
        b = _vec(-1.0, 0.0)
        self.assertAlmostEqual(a.cosine_similarity(b), -1.0)

    def test_cosine_similarity_general(self) -> None:
        a = _vec(3.0, 4.0)
        b = _vec(3.0, 4.0)
        self.assertAlmostEqual(a.cosine_similarity(b), 1.0)

    def test_cosine_similarity_result_in_range(self) -> None:
        a = _vec(0.2, 0.9, 0.4)
        b = _vec(0.7, 0.1, 0.5)
        sim = a.cosine_similarity(b)
        self.assertGreaterEqual(sim, -1.0)
        self.assertLessEqual(sim, 1.0)

    def test_dimension_mismatch_dot_product(self) -> None:
        a = _vec(1.0, 2.0)
        b = _vec(1.0, 2.0, 3.0)
        with self.assertRaises(EmbeddingError):
            a.dot_product(b)

    def test_dimension_mismatch_cosine(self) -> None:
        a = _vec(1.0, 2.0)
        b = _vec(1.0, 2.0, 3.0)
        with self.assertRaises(EmbeddingError):
            a.cosine_similarity(b)

    def test_zero_vector_cosine_raises(self) -> None:
        zero = _vec(0.0, 0.0)
        unit = _vec(1.0, 0.0)
        with self.assertRaises(EmbeddingError):
            zero.cosine_similarity(unit)


class TestEmbeddingVectorSerialisation(unittest.TestCase):
    def test_to_list_returns_floats(self) -> None:
        v = _vec(1.0, 2.0, 3.0)
        result = v.to_list()
        self.assertIsInstance(result, list)
        self.assertEqual(result, [1.0, 2.0, 3.0])

    def test_to_list_is_mutable_copy(self) -> None:
        v = _vec(1.0, 2.0)
        lst = v.to_list()
        lst.append(99.0)
        self.assertEqual(len(v), 2)  # original unchanged


# ── MemoryEntry ──────────────────────────────────────────────────────────────


class TestMemoryEntryConstruction(unittest.TestCase):
    def test_basic_construction(self) -> None:
        ts = _utc()
        e = MemoryEntry(id="abc", text="hello", source="persona", timestamp=ts)
        self.assertEqual(e.id, "abc")
        self.assertEqual(e.text, "hello")
        self.assertEqual(e.source, "persona")
        self.assertEqual(e.timestamp, ts)
        self.assertIsNone(e.embedding)

    def test_with_embedding(self) -> None:
        v = _vec(0.1, 0.2)
        e = _entry(embedding=v)
        self.assertEqual(e.embedding, v)

    def test_metadata_converted_to_proxy(self) -> None:
        e = _entry(metadata={"key": "value"})
        self.assertIsInstance(e.metadata, MappingProxyType)
        self.assertEqual(e.metadata["key"], "value")

    def test_metadata_proxy_already_accepted(self) -> None:
        proxy = MappingProxyType({"k": 1})
        e = _entry(metadata=proxy)
        self.assertIsInstance(e.metadata, MappingProxyType)

    def test_frozen_prevents_field_reassignment(self) -> None:
        e = _entry()
        with self.assertRaises(Exception):
            e.text = "modified"  # type: ignore[misc]


class TestMemoryEntryValidation(unittest.TestCase):
    def test_rejects_empty_id(self) -> None:
        with self.assertRaises(MemoryEntryError):
            MemoryEntry(id="", text="hello", source="persona", timestamp=_utc())

    def test_rejects_empty_text(self) -> None:
        with self.assertRaises(MemoryEntryError):
            MemoryEntry(id="x", text="", source="persona", timestamp=_utc())

    def test_rejects_empty_source(self) -> None:
        with self.assertRaises(MemoryEntryError):
            MemoryEntry(id="x", text="hello", source="", timestamp=_utc())

    def test_rejects_non_datetime_timestamp(self) -> None:
        with self.assertRaises(MemoryEntryError):
            MemoryEntry(id="x", text="hello", source="persona", timestamp="2026-01-01")  # type: ignore[arg-type]


class TestMemoryEntryEqualityAndHash(unittest.TestCase):
    def test_equal_by_id(self) -> None:
        ts1 = _utc(2026, 1, 1)
        ts2 = _utc(2026, 6, 1)
        e1 = MemoryEntry(id="same", text="a", source="persona", timestamp=ts1)
        e2 = MemoryEntry(id="same", text="b", source="cluster", timestamp=ts2)
        self.assertEqual(e1, e2)

    def test_not_equal_different_id(self) -> None:
        e1 = _entry(id="a")
        e2 = _entry(id="b")
        self.assertNotEqual(e1, e2)

    def test_hash_equal_for_same_id(self) -> None:
        e1 = _entry(id="x", text="foo")
        e2 = _entry(id="x", text="bar")
        self.assertEqual(hash(e1), hash(e2))

    def test_usable_in_set(self) -> None:
        e1 = _entry(id="dup")
        e2 = _entry(id="dup", text="different text")
        e3 = _entry(id="unique")
        result = {e1, e2, e3}
        self.assertEqual(len(result), 2)

    def test_usable_as_dict_key(self) -> None:
        e = _entry(id="k")
        d = {e: "value"}
        self.assertEqual(d[e], "value")

    def test_not_equal_to_non_entry(self) -> None:
        e = _entry()
        self.assertNotEqual(e, "not an entry")


class TestMemoryEntrySerialisation(unittest.TestCase):
    def test_to_dict_fields(self) -> None:
        ts = _utc()
        v = _vec(0.1, 0.2)
        e = MemoryEntry(
            id="e1",
            text="sample",
            source="cluster",
            timestamp=ts,
            embedding=v,
            metadata={"priority": 1},
        )
        d = e.to_dict()
        self.assertEqual(d["id"], "e1")
        self.assertEqual(d["text"], "sample")
        self.assertEqual(d["source"], "cluster")
        self.assertEqual(d["timestamp"], ts.isoformat())
        self.assertEqual(d["embedding"], [0.1, 0.2])
        self.assertEqual(d["metadata"], {"priority": 1})

    def test_to_dict_no_embedding(self) -> None:
        e = _entry()
        self.assertIsNone(e.to_dict()["embedding"])

    def test_to_dict_metadata_is_plain_dict(self) -> None:
        e = _entry(metadata={"k": "v"})
        result = e.to_dict()["metadata"]
        self.assertIsInstance(result, dict)


# ── ScoredEntry ──────────────────────────────────────────────────────────────


class TestScoredEntryConstruction(unittest.TestCase):
    def test_basic_construction(self) -> None:
        e = _entry()
        s = ScoredEntry(entry=e, score=0.85, rank=0)
        self.assertEqual(s.score, 0.85)
        self.assertEqual(s.rank, 0)

    def test_default_rank_is_zero(self) -> None:
        s = _scored(_entry(), 0.5)
        self.assertEqual(s.rank, 0)

    def test_is_hashable(self) -> None:
        s = _scored(_entry(id="h"), 0.9, 1)
        self.assertIsInstance(hash(s), int)

    def test_frozen_prevents_reassignment(self) -> None:
        s = _scored(_entry(), 0.5)
        with self.assertRaises(Exception):
            s.score = 0.9  # type: ignore[misc]


class TestScoredEntryValidation(unittest.TestCase):
    def test_rejects_nan_score(self) -> None:
        with self.assertRaises(MemoryScoringError):
            ScoredEntry(entry=_entry(), score=float("nan"), rank=0)

    def test_rejects_inf_score(self) -> None:
        with self.assertRaises(MemoryScoringError):
            ScoredEntry(entry=_entry(), score=float("inf"), rank=0)

    def test_rejects_negative_rank(self) -> None:
        with self.assertRaises(MemoryScoringError):
            ScoredEntry(entry=_entry(), score=0.5, rank=-1)

    def test_rejects_float_rank(self) -> None:
        with self.assertRaises(MemoryScoringError):
            ScoredEntry(entry=_entry(), score=0.5, rank=1.5)  # type: ignore[arg-type]


class TestScoredEntrySorting(unittest.TestCase):
    def test_higher_score_sorts_first(self) -> None:
        low = _scored(_entry(id="a"), 0.3)
        high = _scored(_entry(id="b"), 0.9)
        self.assertLess(high, low)
        self.assertGreater(low, high)

    def test_sorted_descending_by_score(self) -> None:
        entries = [
            _scored(_entry(id="a"), 0.5),
            _scored(_entry(id="b"), 0.9),
            _scored(_entry(id="c"), 0.1),
        ]
        result = sorted(entries)
        self.assertEqual(result[0].score, 0.9)
        self.assertEqual(result[1].score, 0.5)
        self.assertEqual(result[2].score, 0.1)

    def test_tie_broken_by_entry_id_ascending(self) -> None:
        # Same score — should sort by id ascending
        s_b = _scored(_entry(id="b"), 0.7)
        s_a = _scored(_entry(id="a"), 0.7)
        s_c = _scored(_entry(id="c"), 0.7)
        result = sorted([s_b, s_c, s_a])
        self.assertEqual([s.entry.id for s in result], ["a", "b", "c"])

    def test_sort_is_deterministic_across_runs(self) -> None:
        entries = [_scored(_entry(id=str(i)), float(i % 3) * 0.1) for i in range(9)]
        r1 = sorted(entries)
        r2 = sorted(entries)
        self.assertEqual([s.entry.id for s in r1], [s.entry.id for s in r2])

    def test_equal_scored_entries(self) -> None:
        e = _entry(id="same")
        s1 = ScoredEntry(entry=e, score=0.5, rank=0)
        s2 = ScoredEntry(entry=e, score=0.5, rank=0)
        self.assertEqual(s1, s2)

    def test_not_equal_different_score(self) -> None:
        e = _entry()
        self.assertNotEqual(_scored(e, 0.3), _scored(e, 0.7))


# ── MemoryWriteEntry ─────────────────────────────────────────────────────────


class TestMemoryWriteEntry(unittest.TestCase):
    def test_basic_construction(self) -> None:
        w = MemoryWriteEntry(text="write this")
        self.assertEqual(w.text, "write this")
        self.assertIsInstance(w.metadata, MappingProxyType)

    def test_metadata_converted_to_proxy(self) -> None:
        w = MemoryWriteEntry(text="t", metadata={"tag": "x"})
        self.assertIsInstance(w.metadata, MappingProxyType)
        self.assertEqual(w.metadata["tag"], "x")

    def test_frozen_prevents_reassignment(self) -> None:
        w = MemoryWriteEntry(text="t")
        with self.assertRaises(Exception):
            w.text = "other"  # type: ignore[misc]

    def test_rejects_empty_text(self) -> None:
        with self.assertRaises(MemoryEntryError):
            MemoryWriteEntry(text="")

    def test_equality_by_content(self) -> None:
        w1 = MemoryWriteEntry(text="hello", metadata={"k": 1})
        w2 = MemoryWriteEntry(text="hello", metadata={"k": 1})
        self.assertEqual(w1, w2)

    def test_not_equal_different_text(self) -> None:
        w1 = MemoryWriteEntry(text="a")
        w2 = MemoryWriteEntry(text="b")
        self.assertNotEqual(w1, w2)

    def test_not_equal_different_metadata(self) -> None:
        w1 = MemoryWriteEntry(text="same", metadata={"k": 1})
        w2 = MemoryWriteEntry(text="same", metadata={"k": 2})
        self.assertNotEqual(w1, w2)


# ── MemoryRetrievalResult ────────────────────────────────────────────────────


class TestMemoryRetrievalResult(unittest.TestCase):
    def _make_result(self, n: int = 2) -> MemoryRetrievalResult:
        qe = _vec(0.5, 0.5)
        results = [
            _scored(_entry(id=f"e{i}"), float(n - i) / n, i) for i in range(n)
        ]
        return MemoryRetrievalResult(
            query_embedding=qe,
            results=results,  # type: ignore[arg-type]  # list → coerced to tuple
            backend_name="mock",
            filters_applied={"top_k": n},
        )

    def test_basic_construction(self) -> None:
        r = self._make_result()
        self.assertEqual(r.backend_name, "mock")
        self.assertEqual(len(r.results), 2)

    def test_list_results_coerced_to_tuple(self) -> None:
        r = self._make_result()
        self.assertIsInstance(r.results, tuple)

    def test_filters_converted_to_proxy(self) -> None:
        r = self._make_result()
        self.assertIsInstance(r.filters_applied, MappingProxyType)
        self.assertEqual(r.filters_applied["top_k"], 2)

    def test_accepts_tuple_results_directly(self) -> None:
        qe = _vec(1.0)
        scored = (_scored(_entry(), 0.9),)
        r = MemoryRetrievalResult(
            query_embedding=qe,
            results=scored,
            backend_name="direct",
        )
        self.assertIsInstance(r.results, tuple)
        self.assertEqual(r.results[0].score, 0.9)

    def test_frozen_prevents_reassignment(self) -> None:
        r = self._make_result()
        with self.assertRaises(Exception):
            r.backend_name = "other"  # type: ignore[misc]

    def test_rejects_empty_backend_name(self) -> None:
        with self.assertRaises(MemoryEntryError):
            MemoryRetrievalResult(
                query_embedding=_vec(1.0),
                results=(),
                backend_name="",
            )

    def test_equality(self) -> None:
        r1 = self._make_result()
        r2 = self._make_result()
        self.assertEqual(r1, r2)

    def test_not_equal_different_backend(self) -> None:
        qe = _vec(0.1, 0.2)
        r1 = MemoryRetrievalResult(
            query_embedding=qe, results=(), backend_name="a"
        )
        r2 = MemoryRetrievalResult(
            query_embedding=qe, results=(), backend_name="b"
        )
        self.assertNotEqual(r1, r2)


# ── Error hierarchy ──────────────────────────────────────────────────────────


class TestErrorHierarchy(unittest.TestCase):
    def test_embedding_error_is_memory_registry_error(self) -> None:
        self.assertTrue(issubclass(EmbeddingError, MemoryRegistryError))

    def test_memory_entry_error_is_memory_registry_error(self) -> None:
        self.assertTrue(issubclass(MemoryEntryError, MemoryRegistryError))

    def test_memory_scoring_error_is_memory_registry_error(self) -> None:
        self.assertTrue(issubclass(MemoryScoringError, MemoryRegistryError))

    def test_catch_as_memory_registry_error(self) -> None:
        with self.assertRaises(MemoryRegistryError):
            raise EmbeddingError("test")

    def test_catch_as_memory_registry_error_entry(self) -> None:
        with self.assertRaises(MemoryRegistryError):
            raise MemoryEntryError("test")

    def test_catch_as_memory_registry_error_scoring(self) -> None:
        with self.assertRaises(MemoryRegistryError):
            raise MemoryScoringError("test")

    def test_all_inherit_from_runtime_error(self) -> None:
        for cls in (EmbeddingError, MemoryEntryError, MemoryScoringError):
            with self.subTest(cls=cls):
                self.assertTrue(issubclass(cls, RuntimeError))


# ── Public surface via chorais.memory ────────────────────────────────────────


class TestPublicSurface(unittest.TestCase):
    def test_all_models_importable_from_chorais_memory(self) -> None:
        import chorais.memory as m

        for name in (
            "EmbeddingVector",
            "MemoryEntry",
            "MemoryRetrievalResult",
            "MemoryWriteEntry",
            "ScoredEntry",
            "EmbeddingError",
            "MemoryEntryError",
            "MemoryScoringError",
        ):
            with self.subTest(symbol=name):
                self.assertTrue(hasattr(m, name), f"chorais.memory missing {name!r}")

    def test_symbols_in_all(self) -> None:
        import chorais.memory as m

        for name in (
            "EmbeddingVector",
            "MemoryEntry",
            "MemoryRetrievalResult",
            "MemoryWriteEntry",
            "ScoredEntry",
            "EmbeddingError",
            "MemoryEntryError",
            "MemoryScoringError",
        ):
            with self.subTest(symbol=name):
                self.assertIn(name, m.__all__)


if __name__ == "__main__":
    unittest.main()
