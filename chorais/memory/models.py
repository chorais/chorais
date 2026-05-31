"""
Core runtime data models for the Memory subsystem.

All memory backends, pipelines, and runtime components share these canonical
structures.  No ad-hoc dicts or tuples are allowed in memory pipelines that
build on these types.

Model hierarchy
---------------
EmbeddingVector
    Immutable numeric vector.  Supports vector math, serialization, and
    dimensionality validation.

MemoryEntry
    An immutable stored memory item with an optional embedding.  Equality and
    hash are keyed on ``id`` to enable set-based deduplication.

ScoredEntry
    A MemoryEntry paired with a similarity score and an ordinal rank.  Fully
    sortable (descending score, then ascending entry.id for tie-breaking).

MemoryWriteEntry
    A lightweight write-request payload before it becomes a persisted MemoryEntry.

MemoryRetrievalResult
    The final output of a retrieval pipeline: query embedding, ranked results,
    backend provenance, and any filters that were applied.

Errors
------
EmbeddingError, MemoryEntryError, MemoryScoringError — all inherit from
MemoryRegistryError so callers can catch the whole memory error surface
with a single except clause.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import datetime
from functools import total_ordering
from types import MappingProxyType
from typing import Any, Mapping

from chorais.execution.registry_errors import MemoryRegistryError


# ── Typed errors ────────────────────────────────────────────────────────────


class EmbeddingError(MemoryRegistryError):
    """Raised for embedding validation or computation failures."""


class MemoryEntryError(MemoryRegistryError):
    """Raised for invalid or malformed MemoryEntry / MemoryWriteEntry data."""


class MemoryScoringError(MemoryRegistryError):
    """Raised for memory scoring or ranking failures."""


# ── EmbeddingVector ──────────────────────────────────────────────────────────


@dataclass(frozen=True)
class EmbeddingVector:
    """
    Immutable numeric embedding vector.

    ``values`` is stored internally as a ``tuple[float, ...]`` so the instance
    is fully hashable and can be stored inside other frozen dataclasses.

    Validation
    ----------
    * Must be non-empty.
    * All elements must be finite real numbers.
    * Numeric integers are accepted and coerced to float.

    Vector math
    -----------
    Both ``dot_product`` and ``cosine_similarity`` raise :exc:`EmbeddingError`
    when the two operands have different dimensions.
    """

    values: tuple[float, ...]

    def __post_init__(self) -> None:
        if not self.values:
            raise EmbeddingError("EmbeddingVector must be non-empty")
        for v in self.values:
            if not isinstance(v, (int, float)):
                raise EmbeddingError(
                    f"EmbeddingVector values must be numeric, got {type(v).__name__!r}"
                )
            if math.isnan(v) or math.isinf(v):
                raise EmbeddingError(
                    "EmbeddingVector values must be finite numbers"
                )
        # Normalise to tuple[float] regardless of input int/float mix.
        object.__setattr__(self, "values", tuple(float(v) for v in self.values))

    # ------------------------------------------------------------------
    # Sequence interface
    # ------------------------------------------------------------------

    def __len__(self) -> int:
        return len(self.values)

    # ------------------------------------------------------------------
    # Vector math
    # ------------------------------------------------------------------

    def _check_dimensions(self, other: EmbeddingVector) -> None:
        if len(self) != len(other):
            raise EmbeddingError(
                f"Dimension mismatch: {len(self)} vs {len(other)}"
            )

    def dot_product(self, other: EmbeddingVector) -> float:
        """Return the dot product of this vector with *other*."""
        self._check_dimensions(other)
        return sum(a * b for a, b in zip(self.values, other.values))

    def cosine_similarity(self, other: EmbeddingVector) -> float:
        """
        Return the cosine similarity in [-1, 1].

        Raises :exc:`EmbeddingError` if either vector is the zero vector.
        """
        self._check_dimensions(other)
        dot = self.dot_product(other)
        mag_self = math.sqrt(sum(v * v for v in self.values))
        mag_other = math.sqrt(sum(v * v for v in other.values))
        if mag_self == 0.0 or mag_other == 0.0:
            raise EmbeddingError(
                "Cannot compute cosine similarity for a zero vector"
            )
        return dot / (mag_self * mag_other)

    # ------------------------------------------------------------------
    # Serialisation
    # ------------------------------------------------------------------

    def to_list(self) -> list[float]:
        """Return a mutable copy of the values as a ``list[float]``."""
        return list(self.values)

    @classmethod
    def from_list(cls, values: list[float]) -> EmbeddingVector:
        """Construct an :class:`EmbeddingVector` from a plain list."""
        return cls(tuple(values))


# ── MemoryEntry ──────────────────────────────────────────────────────────────


@dataclass(frozen=True, eq=False)
class MemoryEntry:
    """
    Immutable stored memory item.

    Equality and hash are keyed solely on ``id`` so that the same logical
    memory item compares equal regardless of how its embedding or metadata
    was derived.

    ``metadata`` is wrapped in :class:`~types.MappingProxyType` on construction
    to prevent post-creation mutation.
    """

    id: str
    text: str
    source: str
    timestamp: datetime
    embedding: EmbeddingVector | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.id:
            raise MemoryEntryError("MemoryEntry.id must be non-empty")
        if not self.text:
            raise MemoryEntryError("MemoryEntry.text must be non-empty")
        if not self.source:
            raise MemoryEntryError("MemoryEntry.source must be non-empty")
        if not isinstance(self.timestamp, datetime):
            raise MemoryEntryError(
                "MemoryEntry.timestamp must be a datetime instance"
            )
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(self.metadata))

    # ------------------------------------------------------------------
    # Identity-based equality / hash (deduplication by id)
    # ------------------------------------------------------------------

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, MemoryEntry):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    # ------------------------------------------------------------------
    # Serialisation
    # ------------------------------------------------------------------

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serialisable snapshot of this entry for audit/logging."""
        return {
            "id": self.id,
            "text": self.text,
            "source": self.source,
            "timestamp": self.timestamp.isoformat(),
            "embedding": self.embedding.to_list() if self.embedding is not None else None,
            "metadata": dict(self.metadata),
        }


# ── ScoredEntry ──────────────────────────────────────────────────────────────


@total_ordering
@dataclass(frozen=True, eq=False)
class ScoredEntry:
    """
    A retrieved :class:`MemoryEntry` paired with a similarity score and rank.

    Ordering semantics
    ------------------
    * Higher ``score`` sorts first (descending score order).
    * Ties are broken by ``entry.id`` in ascending lexicographic order, making
      sort results fully deterministic regardless of backend traversal order.

    .. code-block:: python

        results.sort()  # highest-scoring entry first
    """

    entry: MemoryEntry
    score: float
    rank: int = 0

    def __post_init__(self) -> None:
        if not isinstance(self.score, (int, float)) or math.isnan(self.score):
            raise MemoryScoringError(
                f"ScoredEntry.score must be a finite float, got {self.score!r}"
            )
        if math.isinf(self.score):
            raise MemoryScoringError(
                "ScoredEntry.score must be a finite float, got infinite value"
            )
        if not isinstance(self.rank, int) or self.rank < 0:
            raise MemoryScoringError(
                f"ScoredEntry.rank must be a non-negative integer, got {self.rank!r}"
            )

    # ------------------------------------------------------------------
    # Equality and hash
    # ------------------------------------------------------------------

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ScoredEntry):
            return NotImplemented
        return (
            self.entry == other.entry
            and self.score == other.score
            and self.rank == other.rank
        )

    def __hash__(self) -> int:
        return hash((self.entry, self.score, self.rank))

    # ------------------------------------------------------------------
    # Ordering (descending score, tie-break by entry.id ascending)
    # ------------------------------------------------------------------

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, ScoredEntry):
            return NotImplemented
        if self.score != other.score:
            # Higher score → "less than" in sorted order → appears first.
            return self.score > other.score
        # Equal scores: deterministic tie-break by entry id (ascending).
        return self.entry.id < other.entry.id


# ── MemoryWriteEntry ─────────────────────────────────────────────────────────


@dataclass(frozen=True, eq=False)
class MemoryWriteEntry:
    """
    A write request representing a memory item before it is persisted.

    This is the input structure for memory write operations.  Once persisted
    the backend returns or constructs a full :class:`MemoryEntry`.

    ``metadata`` is wrapped in :class:`~types.MappingProxyType` on construction.
    """

    text: str
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.text:
            raise MemoryEntryError("MemoryWriteEntry.text must be non-empty")
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(self.metadata))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, MemoryWriteEntry):
            return NotImplemented
        return self.text == other.text and dict(self.metadata) == dict(other.metadata)

    def __hash__(self) -> int:
        # Write entries are ephemeral structures; identity hashing is correct.
        return id(self)


# ── MemoryRetrievalResult ────────────────────────────────────────────────────


@dataclass(frozen=True, eq=False)
class MemoryRetrievalResult:
    """
    The final output of a memory retrieval pipeline.

    ``results`` is always stored as a ``tuple[ScoredEntry, ...]`` regardless of
    whether a list was passed at construction time.

    ``filters_applied`` is wrapped in :class:`~types.MappingProxyType`.
    """

    query_embedding: EmbeddingVector
    results: tuple[ScoredEntry, ...]
    backend_name: str
    filters_applied: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.backend_name:
            raise MemoryEntryError(
                "MemoryRetrievalResult.backend_name must be non-empty"
            )
        if isinstance(self.results, list):
            object.__setattr__(self, "results", tuple(self.results))
        if isinstance(self.filters_applied, dict):
            object.__setattr__(
                self, "filters_applied", MappingProxyType(self.filters_applied)
            )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, MemoryRetrievalResult):
            return NotImplemented
        return (
            self.query_embedding == other.query_embedding
            and self.results == other.results
            and self.backend_name == other.backend_name
            and dict(self.filters_applied) == dict(other.filters_applied)
        )

    def __hash__(self) -> int:
        return hash((self.backend_name, len(self.results)))


# ── Public surface ───────────────────────────────────────────────────────────

__all__ = [
    # Errors
    "EmbeddingError",
    "MemoryEntryError",
    "MemoryScoringError",
    # Models
    "EmbeddingVector",
    "MemoryEntry",
    "MemoryRetrievalResult",
    "MemoryWriteEntry",
    "ScoredEntry",
]
