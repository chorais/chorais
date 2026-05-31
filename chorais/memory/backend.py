"""
MemoryBackend — the canonical runtime interface for memory storage backends.

This module defines the authoritative contract for all memory backend
implementations in the Chorus runtime.  All methods are context-free: the
execution context is resolved by the caller (typically
:class:`~chorais.memory.pipeline.MemoryRetrievalPipeline`) before invoking
the backend.

Design principles
-----------------
* **Pure** — no hidden global state, no thread-local side-effects.
* **Deterministic** — identical inputs must produce identical results (except
  ``write``, which is a side-effectful operation but must be idempotent with
  respect to the stored data).
* **Typed** — all return types use the canonical models from
  :mod:`chorais.memory.models`.
* **Governable** — every error path raises a :class:`MemoryRegistryError`
  subclass so governance wrappers can catch the whole memory surface with one
  except clause.

``MemoryBackend`` is a :pep:`544` :class:`~typing.Protocol` decorated with
``@runtime_checkable``.  Conformance can be verified at runtime with
``isinstance(obj, MemoryBackend)``.

Conformance requirement
-----------------------
No runtime code that uses the retrieval pipeline should call backend methods
outside the ``MemoryBackend`` interface — use
:func:`assert_backend_conformance` as a defence-in-depth check at wiring
time.
"""

from __future__ import annotations

from typing import Any, Mapping, runtime_checkable

from typing import Protocol

from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.models import EmbeddingVector, MemoryEntry, ScoredEntry


# ── Conformance error ────────────────────────────────────────────────────────


class MemoryBackendConformanceError(MemoryRegistryError):
    """
    Raised when an object does not conform to the :class:`MemoryBackend`
    protocol at wiring time (see :func:`assert_backend_conformance`).
    """


# ── MemoryBackend protocol ───────────────────────────────────────────────────


@runtime_checkable
class MemoryBackend(Protocol):
    """
    Canonical runtime interface for memory storage backends.

    All five methods must be implemented by every concrete backend.

    Methods
    -------
    embed(text)
        Compute an :class:`~chorais.memory.models.EmbeddingVector` for *text*.
        Must be deterministic: the same *text* with the same model weights must
        always produce the same vector.

    retrieve(query, *, top_k, filters)
        Return the top *top_k* candidate :class:`~chorais.memory.models.MemoryEntry`
        objects that match *query* after applying *filters*.  The returned
        entries are **unscored** — scoring is a separate step.  Must be
        deterministic for identical inputs.

    score(query_embedding, entries)
        Compute similarity scores between *query_embedding* and each entry.
        Returns a list of :class:`~chorais.memory.models.ScoredEntry` objects
        in **any** order (the pipeline sorts them).  Must be deterministic.

    write(entry)
        Persist *entry* to the backend.  Side-effectful but must not raise
        exceptions for subsequent identical writes (idempotent storage).

    capabilities()
        Return a mapping describing backend capabilities (e.g.
        ``supports_filters``, ``max_top_k``, ``model_name``).  The mapping
        content is backend-specific.  Must not raise.
    """

    def embed(self, text: str) -> EmbeddingVector:
        """Compute an embedding vector for *text*."""
        ...

    def retrieve(
        self,
        query: str,
        *,
        top_k: int = 10,
        filters: Mapping[str, Any] | None = None,
    ) -> list[MemoryEntry]:
        """
        Retrieve the top-*top_k* candidate entries relevant to *query*.

        Parameters
        ----------
        query:
            Natural-language retrieval query.
        top_k:
            Maximum number of candidates to return.
        filters:
            Optional key/value pairs the backend may use to pre-filter
            candidates (e.g. ``{"source": "persona"}``, ``{"tags": ["faq"]}``).

        Returns
        -------
        list[MemoryEntry]
            Unranked candidates.  May be fewer than *top_k* if the backend has
            fewer matching entries.

        Raises
        ------
        MemoryRegistryError
            On any backend-level retrieval failure.
        """
        ...

    def score(
        self,
        query_embedding: EmbeddingVector,
        entries: list[MemoryEntry],
    ) -> list[ScoredEntry]:
        """
        Compute similarity scores for *entries* relative to *query_embedding*.

        Parameters
        ----------
        query_embedding:
            The embedding of the retrieval query.
        entries:
            Candidate entries returned by :meth:`retrieve`.

        Returns
        -------
        list[ScoredEntry]
            One :class:`~chorais.memory.models.ScoredEntry` per input entry,
            with ``rank`` set to 0 (ranking is applied by the pipeline after
            sorting).  The order of the returned list is not specified.

        Raises
        ------
        MemoryRegistryError
            On any backend-level scoring failure.
        """
        ...

    def write(self, entry: MemoryEntry) -> None:
        """
        Persist *entry* to the backend storage.

        Raises
        ------
        MemoryRegistryError
            On any backend-level write failure.
        """
        ...

    def capabilities(self) -> Mapping[str, Any]:
        """
        Return a mapping describing what this backend supports.

        The returned mapping must not raise.  Common keys:

        * ``supports_filters`` (:class:`bool`) — whether *filters* in
          :meth:`retrieve` are honoured.
        * ``max_top_k`` (:class:`int` | ``None``) — upper bound on *top_k*,
          or ``None`` if unbounded.
        * ``model_name`` (:class:`str` | ``None``) — embedding model used.
        * ``supports_write`` (:class:`bool`) — whether :meth:`write` is
          implemented (some read-only backends may raise on write).
        """
        ...


# ── Defence-in-depth conformance assertion ───────────────────────────────────


def assert_backend_conformance(obj: object) -> None:
    """
    Assert that *obj* conforms to the :class:`MemoryBackend` protocol.

    This is a wiring-time check; use it when registering a backend to catch
    mis-configured backends early rather than at retrieval time.

    Raises
    ------
    MemoryBackendConformanceError
        If *obj* is not an instance of :class:`MemoryBackend`.
    """
    if not isinstance(obj, MemoryBackend):
        raise MemoryBackendConformanceError(
            f"{type(obj).__name__!r} does not conform to the MemoryBackend "
            "protocol.  Ensure the class implements embed(), retrieve(), "
            "score(), write(), and capabilities()."
        )


# ── Public surface ───────────────────────────────────────────────────────────

__all__ = [
    "MemoryBackend",
    "MemoryBackendConformanceError",
    "assert_backend_conformance",
]
