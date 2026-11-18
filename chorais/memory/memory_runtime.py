"""
MemoryRuntime — hub-wired memory orchestrator (X.4.3.4)

Provides a single façade that wires together the :class:`RuntimeRegistryHub`
with the :class:`~chorais.memory.pipeline.MemoryRetrievalPipeline` and
:class:`~chorais.memory.write_pipeline.MemoryWritePipeline`.

All backend resolution goes through the hub — ``MemoryRuntime`` never holds
direct backend references and never imports concrete backend classes.

Typical entry-point use:

.. code-block:: python

    runtime = MemoryRuntime(hub)

    # Embed
    vec = runtime.embed("vector_store", "What is the capital of France?")

    # Retrieve
    result = runtime.retrieve(
        "vector_store",
        "What is the capital of France?",
        config=MemoryRetrievalConfig(backend_name="vector_store", top_k=5),
    )

    # Write
    runtime.write(
        "vector_store",
        entry,
        write_config=MemoryWriteConfig(
            backend_name="vector_store",
            policy=MemoryWritePolicy.ALLOW_ALL,
        ),
    )

Design principles
-----------------
* **Hub-only resolution** — backends are always fetched from the hub; no
  direct imports of concrete adapters.
* **Pipeline delegation** — all retrieval work is delegated to
  :class:`~chorais.memory.pipeline.MemoryRetrievalPipeline`; all write work
  is delegated to :class:`~chorais.memory.write_pipeline.MemoryWritePipeline`.
* **Conformance-first** — :func:`~chorais.memory.backend.assert_backend_conformance`
  is called inside each pipeline constructor, not redundantly here.
* **No shared mutable state** — a new pipeline instance is created per call,
  so the per-instance embedding cache in
  :class:`~chorais.memory.pipeline.MemoryRetrievalPipeline` remains bounded
  to a single retrieval invocation.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import json
from typing import TYPE_CHECKING, Any

from chorais.memory.adapter import build_persona_namespace, ensure_json_serializable
from chorais.memory.backend import assert_backend_conformance
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryRetrievalResult
from chorais.memory.pipeline import MemoryRetrievalConfig, MemoryRetrievalPipeline
from chorais.runtime.errors import (
    TypedMemoryMissingKeyError,
    TypedMemoryReadError,
    TypedMemoryWriteError,
    TypedVectorIndexError,
)
from chorais.memory.write_pipeline import (
    MemoryWriteConfig,
    MemoryWritePolicy,
    MemoryWritePipeline,
)

if TYPE_CHECKING:
    from chorais.execution.hub import RuntimeRegistryHub


@dataclass(frozen=True)
class MemoryOperationResult:
    operation: str
    backend_name: str
    namespace: str
    key: str
    payload: Any
    provenance: dict[str, Any]


class MemoryRuntime:
    """
    Hub-wired memory runtime.

    All memory operations — embedding, retrieval, and writes — are routed
    through this class.  Backend resolution is delegated entirely to the
    :class:`~chorais.execution.hub.RuntimeRegistryHub`.

    Parameters
    ----------
    hub:
        The active :class:`~chorais.execution.hub.RuntimeRegistryHub`.
        Must not be ``None``.
    """

    __slots__ = ("_hub",)

    def __init__(self, hub: RuntimeRegistryHub) -> None:
        if hub is None:
            raise ValueError("MemoryRuntime requires a non-None RuntimeRegistryHub")
        self._hub = hub

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def embed(self, backend_name: str, text: str) -> EmbeddingVector:
        """
        Compute an embedding vector for *text* using the named backend.

        Parameters
        ----------
        backend_name:
            Key used to look up the backend in the hub's memory registry.
        text:
            The text to embed.

        Returns
        -------
        EmbeddingVector
            The computed embedding.

        Raises
        ------
        MemoryBackendNotFoundError
            If *backend_name* is not registered in the hub.
        MemoryBackendConformanceError
            If the resolved backend does not conform to the
            :class:`~chorais.memory.backend.MemoryBackend` protocol.
        """
        backend = self._resolve(backend_name)
        return backend.embed(text)

    def retrieve(
        self,
        backend_name: str,
        query: str,
        config: MemoryRetrievalConfig | None = None,
    ) -> MemoryRetrievalResult:
        """
        Run the full retrieval pipeline and return a
        :class:`~chorais.memory.models.MemoryRetrievalResult`.

        A new :class:`~chorais.memory.pipeline.MemoryRetrievalPipeline`
        instance is created per call so the per-instance embedding cache
        remains bounded.

        Parameters
        ----------
        backend_name:
            Key used to look up the backend in the hub's memory registry.
        query:
            The retrieval query string.
        config:
            Optional retrieval configuration.  If ``None`` a default config
            bound to *backend_name* is created automatically.

        Returns
        -------
        MemoryRetrievalResult
        """
        backend = self._resolve(backend_name)
        effective_config = config or MemoryRetrievalConfig(backend_name=backend_name)
        pipeline = MemoryRetrievalPipeline(backend=backend, config=effective_config)
        return pipeline.retrieve(query)

    def write(
        self,
        backend_name: str,
        entry: MemoryEntry,
        write_config: MemoryWriteConfig | None = None,
    ) -> None:
        """
        Run the full write pipeline for *entry*.

        A new :class:`~chorais.memory.write_pipeline.MemoryWritePipeline`
        instance is created per call.

        Parameters
        ----------
        backend_name:
            Key used to look up the backend in the hub's memory registry.
        entry:
            The memory entry to persist.
        write_config:
            Optional write configuration.  If ``None`` a default config
            bound to *backend_name* with ``ALLOW_ALL`` policy is created.

        Raises
        ------
        MemoryWritePolicyError
            If the write config policy denies the write.
        MemoryWriteCapabilityError
            If the backend does not advertise write support.
        """
        backend = self._resolve(backend_name)
        effective_config = write_config or MemoryWriteConfig(backend_name=backend_name)
        pipeline = MemoryWritePipeline(backend=backend, config=effective_config)
        pipeline.write(entry)

    def write_json(
        self,
        backend_name: str,
        *,
        persona_id: str,
        key: str,
        value: Any,
        scope: str = "default",
        metadata: dict[str, Any] | None = None,
    ) -> MemoryOperationResult:
        backend = self._resolve(backend_name)
        namespace = build_persona_namespace(persona_id, scope)
        key_name = self._normalize_key(key)
        json_value = ensure_json_serializable(value, label="memory value")
        json_metadata = ensure_json_serializable(metadata or {}, label="memory metadata")
        try:
            writer = getattr(backend, "write_json", None)
            if callable(writer):
                writer(namespace=namespace, key=key_name, value=json_value, metadata=json_metadata)
            else:
                entry = self._to_entry_for_write(
                    key=key_name,
                    value=json_value,
                    namespace=namespace,
                    metadata=json_metadata,
                )
                self.write(backend_name, entry, write_config=MemoryWriteConfig(backend_name=backend_name, policy=MemoryWritePolicy.ALLOW_ALL))
        except Exception as exc:
            raise TypedMemoryWriteError(
                f"Memory write failed for backend '{backend_name}'",
                details={"backend": backend_name, "namespace": namespace, "key": key_name},
                underlying=exc,
            ) from exc

        return MemoryOperationResult(
            operation="write",
            backend_name=backend_name,
            namespace=namespace,
            key=key_name,
            payload=json_value,
            provenance=self._provenance(backend_name=backend_name, namespace=namespace, key=key_name, operation="write"),
        )

    def read_json(
        self,
        backend_name: str,
        *,
        persona_id: str,
        key: str,
        scope: str = "default",
        required: bool = False,
    ) -> MemoryOperationResult:
        backend = self._resolve(backend_name)
        namespace = build_persona_namespace(persona_id, scope)
        key_name = self._normalize_key(key)
        try:
            reader = getattr(backend, "read_json", None)
            if callable(reader):
                value = reader(namespace=namespace, key=key_name)
            else:
                result = self.retrieve(
                    backend_name,
                    key_name,
                    config=MemoryRetrievalConfig(
                        backend_name=backend_name,
                        top_k=1,
                        filters={"namespace": namespace, "key": key_name},
                    ),
                )
                value = None
                if result.results:
                    # INV-9-8 remediation (ECOS-E:14): backends without
                    # read_json may ignore the namespace/key filters, so the
                    # top-1 candidate is not necessarily the requested key.
                    # Only use the candidate when its identity matches the
                    # requested namespace/key; otherwise the key is not
                    # addressable on this backend and the read is "not
                    # found" — never another key's value.
                    entry = result.results[0].entry
                    entry_namespace = str(entry.metadata.get("namespace", ""))
                    entry_key = str(entry.metadata.get("key", ""))
                    identity_matches = (
                        entry_namespace == namespace and entry_key == key_name
                    ) or entry.id == f"{namespace}:{key_name}"
                    if identity_matches:
                        raw = entry.text
                        try:
                            value = json.loads(raw)
                        except Exception:
                            value = raw
        except Exception as exc:
            raise TypedMemoryReadError(
                f"Memory read failed for backend '{backend_name}'",
                details={"backend": backend_name, "namespace": namespace, "key": key_name},
                underlying=exc,
            ) from exc

        if value is None and required:
            raise TypedMemoryMissingKeyError(
                f"Memory key not found for backend '{backend_name}'",
                details={"backend": backend_name, "namespace": namespace, "key": key_name},
            )

        return MemoryOperationResult(
            operation="read",
            backend_name=backend_name,
            namespace=namespace,
            key=key_name,
            payload=ensure_json_serializable(value, label="memory read payload") if value is not None else None,
            provenance=self._provenance(backend_name=backend_name, namespace=namespace, key=key_name, operation="read"),
        )

    def search_json(
        self,
        backend_name: str,
        *,
        persona_id: str,
        query: str,
        scope: str = "default",
        top_k: int = 3,
    ) -> MemoryOperationResult:
        backend = self._resolve(backend_name)
        namespace = build_persona_namespace(persona_id, scope)
        query_text = str(query or "").strip()
        if not query_text:
            raise TypedMemoryReadError(
                "Memory search query must be non-empty",
                details={"backend": backend_name, "namespace": namespace},
            )
        key_name = "*"

        try:
            searcher = getattr(backend, "search_json", None)
            if callable(searcher):
                payload = searcher(namespace=namespace, query=query_text, top_k=max(1, int(top_k)))
            else:
                result = self.retrieve(
                    backend_name,
                    query_text,
                    config=MemoryRetrievalConfig(
                        backend_name=backend_name,
                        top_k=max(1, int(top_k)),
                        filters={"namespace": namespace},
                    ),
                )
                payload = [
                    {
                        "id": item.entry.id,
                        "score": float(item.score),
                        "value": item.entry.to_dict(),
                    }
                    for item in result.results
                ]
        except TypedVectorIndexError:
            raise
        except Exception as exc:
            raise TypedMemoryReadError(
                f"Memory search failed for backend '{backend_name}'",
                details={"backend": backend_name, "namespace": namespace, "query": query_text},
                underlying=exc,
            ) from exc

        return MemoryOperationResult(
            operation="search",
            backend_name=backend_name,
            namespace=namespace,
            key=key_name,
            payload=ensure_json_serializable(payload, label="memory search payload"),
            provenance=self._provenance(backend_name=backend_name, namespace=namespace, key=key_name, operation="search"),
        )

    def delete_json(
        self,
        backend_name: str,
        *,
        persona_id: str,
        key: str,
        scope: str = "default",
        required: bool = False,
    ) -> MemoryOperationResult:
        backend = self._resolve(backend_name)
        namespace = build_persona_namespace(persona_id, scope)
        key_name = self._normalize_key(key)
        try:
            deleter = getattr(backend, "delete_json", None)
            if callable(deleter):
                deleted = bool(deleter(namespace=namespace, key=key_name))
            else:
                deleted = False
        except Exception as exc:
            raise TypedMemoryWriteError(
                f"Memory delete failed for backend '{backend_name}'",
                details={"backend": backend_name, "namespace": namespace, "key": key_name},
                underlying=exc,
            ) from exc

        if required and not deleted:
            raise TypedMemoryMissingKeyError(
                f"Memory key not found for delete in backend '{backend_name}'",
                details={"backend": backend_name, "namespace": namespace, "key": key_name},
            )

        return MemoryOperationResult(
            operation="delete",
            backend_name=backend_name,
            namespace=namespace,
            key=key_name,
            payload={"deleted": deleted},
            provenance=self._provenance(backend_name=backend_name, namespace=namespace, key=key_name, operation="delete"),
        )

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _resolve(self, backend_name: str) -> Any:
        """Resolve and return a conformant backend from the hub."""
        # G3-R1 runtime context compatibility: memory resolution runs for both
        # governed and ungoverned runtime contexts via hub-level compatibility.
        backend = self._hub.get_memory_backend(backend_name)
        assert_backend_conformance(backend)
        return backend

    @staticmethod
    def _normalize_key(key: str) -> str:
        value = str(key or "").strip()
        if not value:
            raise TypedMemoryWriteError("Memory key must be non-empty")
        return value

    @staticmethod
    def _to_entry_for_write(
        *,
        key: str,
        value: Any,
        namespace: str,
        metadata: dict[str, Any],
    ) -> MemoryEntry:
        payload_text = json.dumps(value, sort_keys=True, separators=(",", ":"))
        merged_metadata = dict(metadata)
        merged_metadata["namespace"] = namespace
        merged_metadata["key"] = key
        return MemoryEntry(
            id=f"{namespace}:{key}",
            text=payload_text,
            source="memory_runtime",
            timestamp=datetime.now(timezone.utc),
            metadata=merged_metadata,
        )

    @staticmethod
    def _provenance(*, backend_name: str, namespace: str, key: str, operation: str) -> dict[str, Any]:
        return {
            "memory_backend_id": str(backend_name),
            "namespace": str(namespace),
            "key": str(key),
            "operation": str(operation),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }


__all__ = [
    "MemoryOperationResult",
    "MemoryRuntime",
]
