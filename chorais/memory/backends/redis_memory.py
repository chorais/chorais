"""RedisMemoryBackend — reference network-backed memory provider (ECOS-E:8A).

Conforms to the :class:`~chorais.memory.backend.MemoryBackend` protocol,
mirroring :class:`~chorais.memory.backends.sqlite_memory.SQLiteMemoryBackend`
behaviour so provider families remain behaviourally consistent:

* deterministic hash-based embedding (identical algorithm across the
  reference family so scores are comparable cross-backend),
* ``retrieve`` ordering timestamp DESC, id ASC, capped at ``top_k``,
* ``filters.source`` honoured,
* ``write`` is an idempotent upsert (re-writing an id is a mutation).

Storage layout (all keys namespaced by ``prefix``):

* ``{prefix}:entry:{id}`` — JSON snapshot of one :class:`MemoryEntry`
* ``{prefix}:index``     — zset of entry ids scored by timestamp epoch

Client connections are lazy: constructing and registering the backend
(and therefore admission validation) requires no live Redis server.

Persistence semantics are deliberately NOT assessed here — lifecycle and
persistence behaviour belong to ECOS-E:8D. Connection-restart durability
is demonstrated by the E:8A suite; server-restart durability depends on
Redis configuration and is documented as Configurable in the provider
blueprint and comparison matrix.
"""

from __future__ import annotations

import json
import math
from collections.abc import Mapping
from datetime import datetime
from typing import Any

from chorais.memory.backend import MemoryBackend
from chorais.memory.models import EmbeddingVector, MemoryEntry, ScoredEntry


class RedisMemoryBackend:
    """Deterministic JSON memory backend backed by Redis."""

    def __init__(
        self,
        host: str,
        port: int = 6379,
        prefix: str = "chorais-memory",
        socket_timeout: float = 5.0,
    ) -> None:
        self._host = str(host)
        self._port = int(port)
        self._prefix = str(prefix)
        self._socket_timeout = float(socket_timeout)
        self._redis: Any = None

    # -- lazy client -------------------------------------------------------

    def _client(self) -> Any:
        if self._redis is None:
            import redis

            self._redis = redis.Redis(
                host=self._host,
                port=self._port,
                socket_timeout=self._socket_timeout,
                decode_responses=True,
            )
        return self._redis

    # -- MemoryBackend protocol --------------------------------------------

    def embed(self, text: str) -> EmbeddingVector:
        value = str(text or "")
        base = float(len(value) or 1)
        buckets = [0.0, 0.0, 0.0, 0.0]
        for idx, ch in enumerate(value):
            buckets[idx % 4] += (ord(ch) % 97) / 97.0
        vec = [round((bucket + base) / (base + 100.0), 6) for bucket in buckets]
        return EmbeddingVector(tuple(vec))

    def retrieve(
        self,
        query: str,
        *,
        top_k: int = 10,
        filters: Mapping[str, Any] | None = None,
    ) -> list[MemoryEntry]:
        del query
        client = self._client()

        source_value = str((filters or {}).get("source", "")).strip()
        entry_ids = client.zrevrange(self._index_key(), 0, -1)

        entries: list[MemoryEntry] = []
        for entry_id in entry_ids:
            entry = self._load_entry(str(entry_id))
            if entry is None:
                continue
            if source_value and entry.source != source_value:
                continue
            entries.append(entry)

        # Two stable sorts yield timestamp DESC with id ASC tie-break.
        entries.sort(key=lambda e: e.id)
        entries.sort(key=lambda e: e.timestamp, reverse=True)
        return entries[: max(1, int(top_k))]

    def score(self, query_embedding: EmbeddingVector, entries: list[MemoryEntry]) -> list[ScoredEntry]:
        results: list[ScoredEntry] = []
        for entry in entries:
            emb = entry.embedding or self.embed(entry.text)
            score = self._cosine(query_embedding.values, emb.values)
            results.append(ScoredEntry(entry=entry, score=float(score), rank=0))
        return results

    def write(self, entry: MemoryEntry) -> None:
        client = self._client()
        record = dict(entry.to_dict())
        record["embedding"] = (entry.embedding or self.embed(entry.text)).to_list()
        client.set(self._entry_key(entry.id), json.dumps(record, sort_keys=True))
        client.zadd(self._index_key(), {entry.id: entry.timestamp.timestamp()})

    def capabilities(self) -> Mapping[str, Any]:
        return {
            "supports_write": True,
            "supports_filters": True,
            "supports_embedding": True,
            "supports_vector_search": False,
            "storage": "redis",
            "network": True,
            "persistence": "configurable",
        }

    # -- internals -----------------------------------------------------------

    def _entry_key(self, entry_id: str) -> str:
        return f"{self._prefix}:entry:{entry_id}"

    def _index_key(self) -> str:
        return f"{self._prefix}:index"

    def _load_entry(self, entry_id: str) -> MemoryEntry | None:
        raw = self._client().get(self._entry_key(entry_id))
        if raw is None:
            return None
        record = json.loads(raw)
        embedding = record.get("embedding")
        return MemoryEntry(
            id=str(record["id"]),
            text=str(record["text"]),
            source=str(record["source"]),
            timestamp=datetime.fromisoformat(str(record["timestamp"])),
            embedding=EmbeddingVector.from_list(embedding) if embedding else None,
            metadata=dict(record.get("metadata") or {}),
        )

    @staticmethod
    def _cosine(a: tuple[float, ...], b: tuple[float, ...]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        mag_a = math.sqrt(sum(x * x for x in a))
        mag_b = math.sqrt(sum(y * y for y in b))
        if mag_a == 0.0 or mag_b == 0.0:
            return 0.0
        return dot / (mag_a * mag_b)
