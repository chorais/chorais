"""
Memory adapter interface for the Chorus runtime.

Defines the abstract contract that all memory backend adapters must implement,
along with the error hierarchy used by the memory registry and runtime.

The MemoryRegistry does NOT know:
- how a memory backend stores data
- how embeddings are computed
- what storage engine is used underneath

It only knows:
```python
adapter = registry.get(backend_name)
results = adapter.retrieve(query, context)
```
"""

from __future__ import annotations

import json
from abc import ABC, abstractmethod
from typing import Any

from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryWriteEntry, ScoredEntry


class MemoryAdapterError(RuntimeError):
    """Base error for memory adapter failures."""


class MemoryBackendNotFoundError(MemoryAdapterError, MemoryRegistryError, KeyError):
    """Raised when a memory backend adapter cannot be found in the registry."""

    def __init__(self, backend: str) -> None:
        self.backend = backend
        super().__init__(f"Memory backend '{backend}' is not registered")


class MemoryAdapterInvocationError(MemoryAdapterError):
    """Raised when a memory adapter operation fails."""

    def __init__(self, backend: str, operation: str, reason: str) -> None:
        self.backend = backend
        self.operation = operation
        super().__init__(
            f"Memory backend '{backend}' failed during '{operation}': {reason}"
        )


class MemoryAdapter(ABC):
    """
    Abstract base class for memory backend adapters.

    A MemoryAdapter is responsible for retrieve, embed, and write operations
    against a specific memory storage backend (e.g., in-process, vector store,
    external service).

    The MemoryRegistry does NOT know how the adapter works. It only calls:
    ```python
    results = adapter.retrieve(query, context)
    vector  = adapter.embed(text, context)
    adapter.write(entry, context)
    ```

    Concrete implementations may wrap vector databases, in-memory stores,
    external APIs, or any other storage mechanism.
    """

    @abstractmethod
    def retrieve(self, query: str, context: Any) -> list[ScoredEntry]:
        """
        Retrieve relevant memory entries for a query.

        Args:
            query: The retrieval query string.
            context: Current execution context.

        Returns:
            Ordered list of :class:`~chorais.memory.models.ScoredEntry` objects.

        Raises:
            MemoryAdapterInvocationError: If retrieval fails.
        """
        ...

    @abstractmethod
    def embed(self, text: str, context: Any) -> EmbeddingVector:
        """
        Compute an embedding vector for a text string.

        Args:
            text: Text to embed.
            context: Current execution context.

        Returns:
            :class:`~chorais.memory.models.EmbeddingVector` for the input text.

        Raises:
            MemoryAdapterInvocationError: If embedding fails.
        """
        ...

    @abstractmethod
    def write(self, entry: MemoryEntry | MemoryWriteEntry, context: Any) -> None:
        """
        Write a memory entry to the backend.

        Args:
            entry: A :class:`~chorais.memory.models.MemoryEntry` or
                   :class:`~chorais.memory.models.MemoryWriteEntry` to persist.
            context: Current execution context.

        Raises:
            MemoryAdapterInvocationError: If the write fails.
        """
        ...


def build_persona_namespace(persona_id: str, scope: str = "default") -> str:
    """Build a stable persona-scoped namespace identifier."""
    persona = str(persona_id or "").strip()
    if not persona:
        raise ValueError("persona_id must be non-empty")
    scoped = str(scope or "default").strip() or "default"
    return f"persona:{persona}:{scoped}"


def ensure_json_serializable(value: Any, *, label: str = "payload") -> Any:
    """Return a canonical JSON-safe value or raise ValueError."""
    try:
        return json.loads(json.dumps(value, sort_keys=True, separators=(",", ":")))
    except Exception as exc:
        raise ValueError(f"{label} must be JSON-serializable") from exc


__all__ = [
    "MemoryAdapter",
    "MemoryAdapterError",
    "MemoryAdapterInvocationError",
    "MemoryBackendNotFoundError",
    "build_persona_namespace",
    "ensure_json_serializable",
]
