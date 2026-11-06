"""QdrantMemoryBackend — reference vector memory provider (ECOS-E:8A).

Conforms to the :class:`~chorais.memory.backend.MemoryBackend` protocol.
As a similarity-oriented provider it deviates from the SQLite/Redis
reference behaviour in one deliberate way: ``retrieve`` performs a real
vector search against the configured collection (cosine distance) rather
than recency-ordered listing. Scoring, embedding, and write semantics
mirror the reference family so cross-provider comparison remains valid.

Storage layout (Qdrant collection ``collection``):

* point id    — ``uuid5`` of the entry id (Qdrant requires UUID/uint ids)
* vector      — deterministic hash embedding (4-dim by default)
* payload     — entry_id, text, source, timestamp (ISO), embedding, metadata

``filters.source`` is consumed as a Qdrant payload filter at the server.
``write`` is an idempotent upsert (re-writing an id is a mutation); the
collection is created on first write if absent.

Client connections are lazy: constructing and registering the backend
(and therefore admission validation) requires no live Qdrant server.
Retrieval fidelity conditions (AE-7) are NOT resolved here — fidelity
behaviour remains an open pressure consumed by later E:8 stages.
"""

from __future__ import annotations

import math
import uuid
from collections.abc import Mapping
from datetime import datetime
from typing import Any

from chorais.memory.backend import MemoryBackend
from chorais.memory.models import EmbeddingVector, MemoryEntry, ScoredEntry


class QdrantMemoryBackend:
    """Vector memory backend backed by a Qdrant collection."""

    def __init__(self, endpoint: str, collection: str, vector_size: int = 4) -> None:
        self._endpoint = str(endpoint)
        self._collection = str(collection)
        self._vector_size = int(vector_size)
        self._client: Any = None

    # -- lazy client -------------------------------------------------------

    def _qdrant(self) -> Any:
        if self._client is None:
            from qdrant_client import QdrantClient

            self._client = QdrantClient(url=self._endpoint, timeout=10)
        return self._client

    # -- MemoryBackend protocol --------------------------------------------

    def embed(self, text: str) -> EmbeddingVector:
        value = str(text or "")
        base = float(len(value) or 1)
        buckets = [0.0, 0.0, 0.0, 0.0]
        for idx, ch in enumerate(value):
            buckets[idx % 4] += (ord(ch) % 97) / 97.0
        vec = [round((bucket + base) / (base + 100.0), 6) for bucket in buckets]
        return EmbeddingVector(tuple(vec[: self._vector_size]))

    def retrieve(
        self,
        query: str,
        *,
        top_k: int = 10,
        filters: Mapping[str, Any] | None = None,
    ) -> list[MemoryEntry]:
        client = self._qdrant()
        query_vector = self.embed(query).to_list()

        query_filter = None
        source_value = str((filters or {}).get("source", "")).strip()
        if source_value:
            from qdrant_client.models import FieldCondition, Filter, MatchValue

            query_filter = Filter(
                must=[FieldCondition(key="source", match=MatchValue(value=source_value))]
            )

        if not client.collection_exists(self._collection):
            return []

        result = client.query_points(
            self._collection,
            query=query_vector,
            limit=max(1, int(top_k)),
            query_filter=query_filter,
            with_payload=True,
        )
        entries: list[MemoryEntry] = []
        for point in result.points:
            payload = dict(point.payload or {})
            embedding = payload.get("embedding")
            entries.append(
                MemoryEntry(
                    id=str(payload["entry_id"]),
                    text=str(payload["text"]),
                    source=str(payload["source"]),
                    timestamp=datetime.fromisoformat(str(payload["timestamp"])),
                    embedding=EmbeddingVector.from_list(embedding) if embedding else None,
                    metadata=dict(payload.get("metadata") or {}),
                )
            )
        return entries

    def score(self, query_embedding: EmbeddingVector, entries: list[MemoryEntry]) -> list[ScoredEntry]:
        results: list[ScoredEntry] = []
        for entry in entries:
            emb = entry.embedding or self.embed(entry.text)
            score = self._cosine(query_embedding.values, emb.values)
            results.append(ScoredEntry(entry=entry, score=float(score), rank=0))
        return results

    def write(self, entry: MemoryEntry) -> None:
        from qdrant_client.models import Distance, PointStruct, VectorParams

        client = self._qdrant()
        if not client.collection_exists(self._collection):
            client.create_collection(
                self._collection,
                vectors_config=VectorParams(size=self._vector_size, distance=Distance.COSINE),
            )

        embedding = (entry.embedding or self.embed(entry.text)).to_list()
        point_id = str(uuid.uuid5(uuid.NAMESPACE_URL, f"chorais-memory:{entry.id}"))
        client.upsert(
            self._collection,
            points=[
                PointStruct(
                    id=point_id,
                    vector=embedding,
                    payload={
                        "entry_id": entry.id,
                        "text": entry.text,
                        "source": entry.source,
                        "timestamp": entry.timestamp.isoformat(),
                        "embedding": embedding,
                        "metadata": dict(entry.metadata),
                    },
                )
            ],
            wait=True,
        )

    def capabilities(self) -> Mapping[str, Any]:
        return {
            "supports_write": True,
            "supports_filters": True,
            "supports_embedding": True,
            "supports_vector_search": True,
            "storage": "qdrant",
            "network": True,
            "similarity": "cosine",
            "persistence": "durable",
        }

    @staticmethod
    def _cosine(a: tuple[float, ...], b: tuple[float, ...]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        mag_a = math.sqrt(sum(x * x for x in a))
        mag_b = math.sqrt(sum(y * y for y in b))
        if mag_a == 0.0 or mag_b == 0.0:
            return 0.0
        return dot / (mag_a * mag_b)
