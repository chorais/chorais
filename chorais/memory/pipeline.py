"""
Memory Retrieval Pipeline — X.4.3.2

Implements the deterministic runtime retrieval pipeline for the Chorus memory
subsystem.  The pipeline is the sole caller of :class:`MemoryBackend` methods
from runtime code.

Pipeline stages
---------------
1. **Embed** — call ``backend.embed(query)``, cache the result inside the
   pipeline instance so repeated calls with the same query avoid redundant
   model invocations.
2. **Retrieve** — call ``backend.retrieve(query, top_k=..., filters=...)``
   to get unscored candidate entries.
3. **Score** — call ``backend.score(query_embedding, entries)`` to assign
   cosine-similarity (or backend-specific) scores.
4. **Rank** — sort :class:`~chorais.memory.models.ScoredEntry` objects
   using :meth:`ScoredEntry.__lt__` (descending score, ascending id
   tie-break), then assign sequential 0-based ranks.
5. **Filter** — apply ``min_score`` threshold and ``deny_patterns`` (regex
   patterns matched against entry text).
6. **Return** — assemble a :class:`~chorais.memory.models.MemoryRetrievalResult`
   with provenance and applied-filter metadata.

Configuration
-------------
All scena-level constraints (``top_k``, ``filters``, ``deny_patterns``,
``min_score``) flow in through :class:`MemoryRetrievalConfig`.  The calling
layer (execution engine or context builder) is responsible for constructing
the config from the active :class:`~chorais.runtime.context.ScenaRuntimeContext`.

The pipeline itself is stateless except for the per-instance embedding cache,
which is intentionally bounded to a single execution context lifetime.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Mapping

from chorais.memory.backend import MemoryBackend, assert_backend_conformance
from chorais.memory.models import (
    EmbeddingError,
    EmbeddingVector,
    MemoryEntry,
    MemoryEntryError,
    MemoryRetrievalResult,
    MemoryScoringError,
    ScoredEntry,
)
from chorais.execution.registry_errors import MemoryRegistryError


# ── Pipeline configuration ───────────────────────────────────────────────────


@dataclass(frozen=True)
class MemoryRetrievalConfig:
    """
    Immutable configuration for a single retrieval pipeline run.

    Attributes
    ----------
    backend_name:
        Logical name of the backend (used for provenance in the result).
    top_k:
        Maximum number of candidate entries to retrieve.  Defaults to 10.
    filters:
        Optional key/value filters forwarded to the backend's ``retrieve()``
        method.  Backends that do not support filtering must silently ignore
        unknown keys.
    deny_patterns:
        Sequence of regex patterns.  Entries whose ``text`` field matches any
        pattern (case-insensitive) are removed from the ranked results.
    min_score:
        Optional lower-bound on the similarity score.  Entries scoring below
        this threshold are dropped after ranking.
    """

    backend_name: str = "default"
    top_k: int = 10
    filters: Mapping[str, Any] = field(default_factory=dict)
    deny_patterns: tuple[str, ...] = field(default_factory=tuple)
    min_score: float | None = None

    def __post_init__(self) -> None:
        if self.top_k < 1:
            raise MemoryEntryError(
                f"MemoryRetrievalConfig.top_k must be >= 1, got {self.top_k}"
            )
        if self.min_score is not None and not (0.0 <= self.min_score <= 1.0):
            raise MemoryEntryError(
                f"MemoryRetrievalConfig.min_score must be in [0, 1], "
                f"got {self.min_score}"
            )


# ── Retrieval pipeline errors ─────────────────────────────────────────────────


class MemoryPipelineError(MemoryRegistryError):
    """Raised when the retrieval pipeline encounters an unrecoverable error."""


# ── Retrieval pipeline ────────────────────────────────────────────────────────


class MemoryRetrievalPipeline:
    """
    Orchestrates the full memory retrieval pipeline.

    The pipeline depends **exclusively** on the :class:`MemoryBackend`
    protocol — it never calls backend methods outside that interface.

    Parameters
    ----------
    backend:
        A conforming :class:`MemoryBackend` implementation.
    config:
        Pipeline configuration.  If omitted, sensible defaults are used.

    Example
    -------
    .. code-block:: python

        pipeline = MemoryRetrievalPipeline(
            backend=my_backend,
            config=MemoryRetrievalConfig(
                backend_name="vector_store",
                top_k=5,
                deny_patterns=("confidential",),
                min_score=0.4,
            ),
        )
        result = pipeline.retrieve("What is the capital of France?")
    """

    def __init__(
        self,
        backend: MemoryBackend,
        config: MemoryRetrievalConfig | None = None,
    ) -> None:
        assert_backend_conformance(backend)
        self._backend = backend
        self._config = config or MemoryRetrievalConfig()
        # Per-instance embedding cache (bounded to this pipeline's lifetime).
        self._embedding_cache: dict[str, EmbeddingVector] = {}

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    @property
    def config(self) -> MemoryRetrievalConfig:
        """The current pipeline configuration (read-only)."""
        return self._config

    @property
    def embedding_cache(self) -> dict[str, EmbeddingVector]:
        """Snapshot of the current embedding cache (read-only view)."""
        return dict(self._embedding_cache)

    def retrieve(self, query: str) -> MemoryRetrievalResult:
        """
        Execute the full retrieval pipeline for *query*.

        Parameters
        ----------
        query:
            Natural-language retrieval query.  Must be non-empty.

        Returns
        -------
        MemoryRetrievalResult
            Ranked, filtered results with full provenance.

        Raises
        ------
        MemoryPipelineError
            If any pipeline stage fails unrecoverably.
        EmbeddingError
            If the backend's ``embed()`` call fails.
        MemoryScoringError
            If the backend's ``score()`` call fails.
        """
        if not query:
            raise MemoryPipelineError("retrieve() query must be non-empty")

        # Stage 1: Embed (with cache).
        query_embedding = self._embed_with_cache(query)

        # Stage 2: Retrieve candidates.
        candidates = self._retrieve_candidates(query)

        # Stage 3 & 4: Score + rank.
        ranked = self._score_and_rank(query_embedding, candidates)

        # Stage 5: Apply deny patterns and min_score filter.
        filtered = self._apply_filters(ranked)

        # Stage 6: Assemble result.
        return MemoryRetrievalResult(
            query_embedding=query_embedding,
            results=tuple(filtered),
            backend_name=self._config.backend_name,
            filters_applied=dict(self._config.filters),
        )

    # ------------------------------------------------------------------
    # Pipeline stages (private)
    # ------------------------------------------------------------------

    def _embed_with_cache(self, query: str) -> EmbeddingVector:
        """Stage 1 — Embed query, using cached result if available."""
        if query in self._embedding_cache:
            return self._embedding_cache[query]
        try:
            embedding = self._backend.embed(query)
        except MemoryRegistryError:
            raise
        except Exception as exc:
            raise EmbeddingError(
                f"Backend embed() raised an unexpected error: {exc}"
            ) from exc
        self._embedding_cache[query] = embedding
        return embedding

    def _retrieve_candidates(self, query: str) -> list[MemoryEntry]:
        """Stage 2 — Retrieve unscored candidates from the backend."""
        try:
            return self._backend.retrieve(
                query,
                top_k=self._config.top_k,
                filters=self._config.filters or None,
            )
        except MemoryRegistryError:
            raise
        except Exception as exc:
            raise MemoryPipelineError(
                f"Backend retrieve() raised an unexpected error: {exc}"
            ) from exc

    def _score_and_rank(
        self,
        query_embedding: EmbeddingVector,
        candidates: list[MemoryEntry],
    ) -> list[ScoredEntry]:
        """
        Stages 3 & 4 — Score candidates then sort and assign ranks.

        Returns a list sorted by descending score with stable tie-breaking
        by entry id.
        """
        if not candidates:
            return []

        try:
            scored = self._backend.score(query_embedding, candidates)
        except MemoryRegistryError:
            raise
        except Exception as exc:
            raise MemoryScoringError(
                f"Backend score() raised an unexpected error: {exc}"
            ) from exc

        # Sort (ScoredEntry.__lt__: higher score first, tie-break by id asc).
        sorted_entries = sorted(scored)

        # Reassign sequential ranks.
        return [
            ScoredEntry(entry=se.entry, score=se.score, rank=i)
            for i, se in enumerate(sorted_entries)
        ]

    def _apply_filters(self, ranked: list[ScoredEntry]) -> list[ScoredEntry]:
        """Stage 5 — Apply min_score threshold and deny_patterns."""
        result = ranked

        # Min-score filter.
        if self._config.min_score is not None:
            threshold = self._config.min_score
            result = [se for se in result if se.score >= threshold]

        # Deny-pattern filter.
        if self._config.deny_patterns:
            compiled = [
                re.compile(p, re.IGNORECASE)
                for p in self._config.deny_patterns
            ]
            result = [
                se for se in result
                if not any(rx.search(se.entry.text) for rx in compiled)
            ]

        return result


# ── Public surface ────────────────────────────────────────────────────────────

__all__ = [
    "MemoryPipelineError",
    "MemoryRetrievalConfig",
    "MemoryRetrievalPipeline",
]
