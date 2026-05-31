"""
MemoryRuntime Orchestration Layer — X.4.3.5

The high-level orchestrator for all memory operations during Chorus execution.
Coordinates embedding, retrieval, scoring, ranking, write-policy enforcement,
and backend resolution through the RuntimeRegistryHub.

This layer operates on ExecutionContext directly, managing:
- Scena-level memory configuration and policy enforcement
- Deterministic backend resolution via the registry hub
- Embedding caching to avoid redundant model invocations
- Metadata attachment for audit and governance
- Typed error propagation with full contextual information

All backend-level operations are delegated to the lower-level memory_runtime
module in chorais.memory.memory_runtime, which handles:
- Memory retrieval pipeline (embedding → retrieval → scoring → ranking → filtering)
- Memory write pipeline (policy → capability → size → write)

This layer ensures:
- All memory operations are scena-aware and policy-governed
- Backend resolution is always through the registry hub
- Execution context is updated with operation metadata
- Embeddings are cached in the ExecutionContext for reuse
- All operations are deterministic and reproducible
"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING, Any, Mapping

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
from chorais.memory.pipeline import MemoryRetrievalConfig
from chorais.memory.write_pipeline import MemoryWriteConfig, MemoryWritePolicy

if TYPE_CHECKING:
    from chorais.runtime.context import ExecutionContext
    from chorais.memory.memory_runtime import MemoryRuntime as LowLevelMemoryRuntime


# ── Scena-level memory operation errors ────────────────────────────────────


class MemoryOrchestrationError(MemoryRegistryError):
    """
    Raised when MemoryRuntime orchestration fails at the scena level.

    Examples:
    * No active backend configured in MemoryContext
    * Write policy denies operation based on scena rules
    * Embedding cache miss or corruption
    """


class MemoryBackendResolutionError(MemoryRegistryError):
    """
    Raised when MemoryRuntime cannot resolve backend through the registry hub.
    """


# ── Orchestrator ──────────────────────────────────────────────────────────────


class MemoryRuntime:
    """
    High-level memory runtime orchestrator bound to an ExecutionContext.

    Coordinates all memory operations during Chorus execution, managing:
    - Scena-level configuration and policy
    - Backend resolution via RuntimeRegistryHub
    - Embedding caching in ExecutionContext
    - Metadata attachment for audit
    - Deterministic operation ordering

    This class operates directly on ExecutionContext and delegates
    backend-level pipeline work to the lower-level memory_runtime module.

    Typical usage:

    .. code-block:: python

        runtime = MemoryRuntime(context)

        # Retrieve memory relevant to a query
        result = runtime.retrieve(query="What is the capital of France?")

        # Write an interaction to memory
        entry = runtime.write(
            MemoryWriteEntry(
                text="The user asked about France.",
                source="interaction",
            )
        )

        # Embed text (cached automatically)
        vec = runtime.embed("hello world")

    Parameters
    ----------
    context:
        The ExecutionContext this runtime is bound to.  Must not be None
        and must be fully initialized with scena_context, memory_context,
        and registry_hub.

    Raises
    ------
    MemoryOrchestrationError
        If context is None or missing required sub-contexts.
    """

    __slots__ = ("_context",)

    def __init__(self, context: ExecutionContext) -> None:
        if context is None:
            raise MemoryOrchestrationError("ExecutionContext cannot be None")
        self._context = context
        self._validate_context_requirements()

    # ------------------------------------------------------------------
    # Public API: Retrieval
    # ------------------------------------------------------------------

    def retrieve(
        self,
        query: str,
        scena_top_k: int | None = None,
        scena_filters: Mapping[str, Any] | None = None,
    ) -> MemoryRetrievalResult:
        """
        Orchestrate deterministic memory retrieval with scena-level filtering.

        Pipeline:
        1. Resolve backend name from MemoryContext.active_backend_name
        2. Build MemoryRetrievalConfig from scena context + parameters
        3. Delegate to low-level memory_runtime.retrieve()
        4. Apply scena-level deny/allow pattern filters
        5. Update MemoryContext statistics
        6. Attach metadata to ExecutionContext

        Parameters
        ----------
        query:
            Natural-language retrieval query string.
        scena_top_k:
            Override for scena top_k limit (from resources IR if not set).
        scena_filters:
            Additional key/value filters passed to backend.retrieve().

        Returns
        -------
        MemoryRetrievalResult
            Ranked, filtered results with provenance metadata.

        Raises
        ------
        MemoryOrchestrationError
            If no active backend is configured.
        MemoryBackendResolutionError
            If active backend is not registered in the hub.
        MemoryRegistryError
            On any backend-level retrieval failure.
        """
        backend_name = self._resolve_active_backend()
        config = self._build_retrieval_config(
            backend_name=backend_name,
            scena_top_k=scena_top_k,
            scena_filters=scena_filters,
        )

        # Delegate to low-level orchestrator
        result = self._invoke_low_level_retrieve(backend_name, query, config)

        # Apply scena-level deny patterns if configured
        result = self._apply_scena_deny_patterns(result)

        # Update stats and metadata
        self._update_retrieval_metadata(result)

        return result

    # ------------------------------------------------------------------
    # Public API: Write
    # ------------------------------------------------------------------

    def write(self, write_entry: MemoryWriteEntry) -> MemoryEntry:
        """
        Orchestrate scena-governed memory write with entry conversion.

        Pipeline:
        1. Validate scena write policy
        2. Resolve backend name from MemoryContext.active_backend_name
        3. Convert MemoryWriteEntry to MemoryEntry
        4. Build MemoryWriteConfig from scena context
        5. Delegate to low-level memory_runtime.write()
        6. Update MemoryContext statistics
        7. Attach metadata to ExecutionContext

        Parameters
        ----------
        write_entry:
            A lightweight write request (before persistence) with text,
            source, and optional metadata.

        Returns
        -------
        MemoryEntry
            The final persisted entry (with id and timestamp assigned).

        Raises
        ------
        MemoryOrchestrationError
            If no active backend is configured or policy denies write.
        MemoryBackendResolutionError
            If active backend is not registered in the hub.
        MemoryEntryError
            If the entry is malformed.
        MemoryRegistryError
            On any backend-level write failure.
        """
        backend_name = self._resolve_active_backend()
        write_config = self._build_write_config(backend_name=backend_name)

        # Validate scena write policy
        self._validate_scena_write_policy(write_entry)

        # Convert lightweight request to persisted entry
        memory_entry = self._materialize_memory_entry(write_entry)

        # Delegate to low-level orchestrator
        self._invoke_low_level_write(backend_name, memory_entry, write_config)

        # Update stats and metadata
        self._update_write_metadata(memory_entry)

        return memory_entry

    # ------------------------------------------------------------------
    # Public API: Embedding (cached)
    # ------------------------------------------------------------------

    def embed(self, text: str) -> EmbeddingVector:
        """
        Embed *text* with automatic caching in ExecutionContext.

        Queries the embedding cache first; on miss, delegates to the
        low-level memory_runtime.embed() and caches the result in
        ExecutionContext.runtime_state for reuse.

        Parameters
        ----------
        text:
            Text to embed.

        Returns
        -------
        EmbeddingVector
            Deterministic embedding vector.

        Raises
        ------
        MemoryOrchestrationError
            If no active backend is configured.
        MemoryBackendResolutionError
            If active backend is not registered in the hub.
        EmbeddingError
            On any backend-level embedding failure.
        """
        backend_name = self._resolve_active_backend()

        # Check cache first
        cached = self._get_embedding_from_cache(text)
        if cached is not None:
            return cached

        # Cache miss: invoke backend
        vec = self._invoke_low_level_embed(backend_name, text)

        # Cache result for future calls
        self._cache_embedding(text, vec)

        return vec

    # ------------------------------------------------------------------
    # Public API: Scoring (delegated)
    # ------------------------------------------------------------------

    def score(
        self,
        query_embedding: EmbeddingVector,
        entries: list[MemoryEntry],
    ) -> list[ScoredEntry]:
        """
        Score candidate entries against a query embedding.

        Delegates directly to the low-level memory_runtime.score() without
        caching or metadata attachment (scoring is a pure deterministic
        operation).

        Parameters
        ----------
        query_embedding:
            Embedding of the original query.
        entries:
            Candidate entries to score.

        Returns
        -------
        list[ScoredEntry]
            Entries with scores and rank=0 (ranking happens in retrieval).

        Raises
        ------
        MemoryScoringError
            On any backend-level scoring failure.
        """
        backend_name = self._resolve_active_backend()
        return self._invoke_low_level_score(backend_name, query_embedding, entries)

    # ------------------------------------------------------------------
    # Internal helpers: Context validation and resolution
    # ------------------------------------------------------------------

    def _validate_context_requirements(self) -> None:
        """Ensure context has all required sub-contexts for memory operations."""
        if self._context.memory_context is None:
            raise MemoryOrchestrationError(
                "ExecutionContext.memory_context is None; cannot orchestrate memory operations"
            )
        if self._context.registry_hub is None:
            raise MemoryOrchestrationError(
                "ExecutionContext.registry_hub is None; cannot resolve memory backends"
            )

    def _resolve_active_backend(self) -> str:
        """Resolve the active backend name from MemoryContext."""
        backend_name = self._context.memory_context.active_backend_name
        if not backend_name:
            # Fallback to legacy memory_backend field if it's a string
            backend = self._context.memory_context.memory_backend
            if isinstance(backend, str):
                backend_name = backend
            else:
                raise MemoryOrchestrationError(
                    "No active backend configured in MemoryContext "
                    "(active_backend_name is None and memory_backend is not a string)"
                )
        return backend_name

    # ------------------------------------------------------------------
    # Internal helpers: Configuration builders
    # ------------------------------------------------------------------

    def _build_retrieval_config(
        self,
        backend_name: str,
        scena_top_k: int | None = None,
        scena_filters: Mapping[str, Any] | None = None,
    ) -> MemoryRetrievalConfig:
        """Build MemoryRetrievalConfig from scena context and parameters."""
        # Determine top_k from scena or parameter
        if scena_top_k is not None:
            top_k = scena_top_k
        else:
            # If no scena_top_k, use from retrieval_config or default
            top_k = (
                self._context.memory_context.retrieval_config.get("top_k", 10)
                if self._context.memory_context.retrieval_config
                else 10
            )

        # Merge filters
        filters = dict(scena_filters or {})
        if self._context.memory_context.retrieval_config:
            filters.update(
                self._context.memory_context.retrieval_config.get("filters", {})
            )

        # Determine deny_patterns and min_score from retrieval_config
        deny_patterns = (
            tuple(
                self._context.memory_context.retrieval_config.get("deny_patterns", [])
            )
            if self._context.memory_context.retrieval_config
            else ()
        )
        min_score = (
            self._context.memory_context.retrieval_config.get("min_score", 0.0)
            if self._context.memory_context.retrieval_config
            else 0.0
        )

        return MemoryRetrievalConfig(
            backend_name=backend_name,
            top_k=top_k,
            filters=filters,
            deny_patterns=deny_patterns,
            min_score=min_score,
        )

    def _build_write_config(self, backend_name: str) -> MemoryWriteConfig:
        """Build MemoryWriteConfig from scena context and MemoryContext policy."""
        # Resolve write policy from MemoryContext
        policy_str = self._context.memory_context.write_policy or "append"

        # Map legacy string policy to MemoryWritePolicy
        if policy_str == "deny":
            policy = MemoryWritePolicy.DENY_ALL
        elif policy_str == "conditional":
            policy = MemoryWritePolicy.CONDITIONAL
        else:
            # Default to ALLOW_ALL for "append" and unknown strings
            policy = MemoryWritePolicy.ALLOW_ALL

        return MemoryWriteConfig(
            policy=policy,
            backend_name=backend_name,
            allowed_sources=(),
            max_entry_size=None,
        )

    # ------------------------------------------------------------------
    # Internal helpers: Scena-level policy enforcement
    # ------------------------------------------------------------------

    def _validate_scena_write_policy(self, entry: MemoryWriteEntry) -> None:
        """Validate that scena write policy permits this write."""
        policy_str = self._context.memory_context.write_policy or "append"
        if policy_str == "deny":
            raise MemoryOrchestrationError(
                "Scena write policy forbids memory writes (policy='deny')"
            )

    def _apply_scena_deny_patterns(
        self, result: MemoryRetrievalResult
    ) -> MemoryRetrievalResult:
        """
        Filter result using scena-level deny patterns (regex).

        Deny patterns are case-insensitive regex patterns that exclude
        entries whose text matches any pattern.
        """
        if not result.results:
            return result

        deny_patterns = (
            tuple(
                self._context.memory_context.retrieval_config.get("deny_patterns", [])
            )
            if self._context.memory_context.retrieval_config
            else ()
        )

        if not deny_patterns:
            return result

        # Compile patterns
        compiled = [re.compile(pat, re.IGNORECASE) for pat in deny_patterns]

        # Filter results
        filtered = [
            entry
            for entry in result.results
            if not any(pat.search(entry.entry.text) for pat in compiled)
        ]

        # Return updated result with filters_applied metadata
        return MemoryRetrievalResult(
            query_embedding=result.query_embedding,
            results=filtered,
            backend_name=result.backend_name,
            filters_applied={
                "deny_patterns": list(deny_patterns),
                "prior_count": len(result.results),
                "filtered_count": len(filtered),
            },
        )

    # ------------------------------------------------------------------
    # Internal helpers: Entry materialization
    # ------------------------------------------------------------------

    def _materialize_memory_entry(self, write_entry: MemoryWriteEntry) -> MemoryEntry:
        """Convert MemoryWriteEntry to persisted MemoryEntry with id and timestamp."""
        import uuid
        from datetime import datetime, timezone

        # Source defaults to the persona_id or a fallback identifier
        source = (
            self._context.persona_id
            or self._context.cluster_id
            or "system"
        )

        return MemoryEntry(
            id=str(uuid.uuid4()),
            text=write_entry.text,
            source=source,
            timestamp=datetime.now(tz=timezone.utc),
            embedding=write_entry.embedding if hasattr(write_entry, 'embedding') else None,
            metadata=dict(write_entry.metadata) if write_entry.metadata else {},
        )

    # ------------------------------------------------------------------
    # Internal helpers: Caching
    # ------------------------------------------------------------------

    def _get_embedding_from_cache(self, text: str) -> EmbeddingVector | None:
        """Retrieve cached embedding if available."""
        cache_key = f"_memory_embedding_cache"
        cache = self._context.runtime_state.get(cache_key, {})
        if not isinstance(cache, dict):
            return None
        cached_data = cache.get(text)
        if cached_data is None:
            return None
        try:
            return EmbeddingVector.from_list(cached_data)
        except Exception:
            return None

    def _cache_embedding(self, text: str, vec: EmbeddingVector) -> None:
        """Cache embedding in ExecutionContext.runtime_state."""
        cache_key = "_memory_embedding_cache"
        current_state = dict(self._context.runtime_state)
        cache = dict(current_state.get(cache_key, {}))
        cache[text] = vec.to_list()
        current_state[cache_key] = cache
        # Update runtime_state (immutable, so we use shallow_update)
        from types import MappingProxyType

        self._context.runtime_state = MappingProxyType(current_state)

    # ------------------------------------------------------------------
    # Internal helpers: Metadata attachment
    # ------------------------------------------------------------------

    def _update_retrieval_metadata(self, result: MemoryRetrievalResult) -> None:
        """Attach retrieval operation metadata to ExecutionContext."""
        if not self._context.metadata:
            self._context.metadata = {}
        if "memory_operations" not in self._context.metadata:
            self._context.metadata["memory_operations"] = []
        self._context.metadata["memory_operations"].append(
            {
                "operation": "retrieve",
                "backend_name": result.backend_name,
                "result_count": len(result.results),
                "filters_applied": result.filters_applied,
            }
        )

        # Update MemoryContext stats
        if self._context.memory_context:
            self._context.memory_context.memory_stats["reads"] = (
                self._context.memory_context.memory_stats.get("reads", 0) + 1
            )

    def _update_write_metadata(self, entry: MemoryEntry) -> None:
        """Attach write operation metadata to ExecutionContext."""
        if not self._context.metadata:
            self._context.metadata = {}
        if "memory_operations" not in self._context.metadata:
            self._context.metadata["memory_operations"] = []
        self._context.metadata["memory_operations"].append(
            {
                "operation": "write",
                "entry_id": entry.id,
                "source": entry.source,
                "text_length": len(entry.text),
            }
        )

        # Update MemoryContext stats
        if self._context.memory_context:
            self._context.memory_context.memory_stats["writes"] = (
                self._context.memory_context.memory_stats.get("writes", 0) + 1
            )

    # ------------------------------------------------------------------
    # Internal helpers: Low-level runtime delegation
    # ------------------------------------------------------------------

    def _invoke_low_level_retrieve(
        self,
        backend_name: str,
        query: str,
        config: MemoryRetrievalConfig,
    ) -> MemoryRetrievalResult:
        """Delegate to low-level memory_runtime.retrieve()."""
        from chorais.memory.memory_runtime import MemoryRuntime as LowLevel

        runtime = LowLevel(self._context.registry_hub)
        return runtime.retrieve(backend_name, query, config=config)

    def _invoke_low_level_write(
        self,
        backend_name: str,
        entry: MemoryEntry,
        write_config: MemoryWriteConfig,
    ) -> None:
        """Delegate to low-level memory_runtime.write()."""
        from chorais.memory.memory_runtime import MemoryRuntime as LowLevel

        runtime = LowLevel(self._context.registry_hub)
        runtime.write(backend_name, entry, write_config=write_config)

    def _invoke_low_level_embed(self, backend_name: str, text: str) -> EmbeddingVector:
        """Delegate to low-level memory_runtime.embed()."""
        from chorais.memory.memory_runtime import MemoryRuntime as LowLevel

        runtime = LowLevel(self._context.registry_hub)
        return runtime.embed(backend_name, text)

    def _invoke_low_level_score(
        self,
        backend_name: str,
        query_embedding: EmbeddingVector,
        entries: list[MemoryEntry],
    ) -> list[ScoredEntry]:
        """Delegate to backend.score() via hub."""
        backend = self._context.registry_hub.get_memory_backend(backend_name)
        try:
            return backend.score(query_embedding, entries)
        except Exception as exc:
            if isinstance(exc, MemoryRegistryError):
                raise
            raise MemoryScoringError(str(exc)) from exc


__all__ = [
    "MemoryOrchestrationError",
    "MemoryBackendResolutionError",
    "MemoryRuntime",
]
