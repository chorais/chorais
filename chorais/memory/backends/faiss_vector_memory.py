from __future__ import annotations

from collections.abc import Callable, Mapping
from datetime import datetime, timezone
import json
import math
from typing import Any

from chorais.memory.adapter import ensure_json_serializable
from chorais.memory.backend import MemoryBackend
from chorais.memory.models import EmbeddingVector, MemoryEntry, ScoredEntry
from chorais.runtime.errors import TypedVectorIndexError


class FaissVectorMemoryBackend(MemoryBackend):
    """Deterministic FAISS-style vector backend with fixture embedder support."""

    def __init__(self, embedding_fn: Callable[[str], list[float]] | None = None) -> None:
        self._embedding_fn = embedding_fn or self._default_embedding
        self._entries: dict[str, MemoryEntry] = {}
        self._index: dict[str, dict[str, dict[str, Any]]] = {}
        self._corrupted_namespaces: set[str] = set()

    def embed(self, text: str) -> EmbeddingVector:
        vec = self._embedding_fn(str(text or ""))
        return EmbeddingVector(tuple(float(item) for item in vec))

    def retrieve(
        self,
        query: str,
        *,
        top_k: int = 10,
        filters: Mapping[str, Any] | None = None,
    ) -> list[MemoryEntry]:
        namespace = str((filters or {}).get("namespace", "default"))
        matches = self.search_json(namespace=namespace, query=query, top_k=top_k)
        entries: list[MemoryEntry] = []
        for item in matches:
            entry_id = f"{namespace}:{item['key']}"
            existing = self._entries.get(entry_id)
            if existing is not None:
                entries.append(existing)
                continue
            value = item.get("value")
            text = json.dumps(value, sort_keys=True, separators=(",", ":"))
            entries.append(
                MemoryEntry(
                    id=entry_id,
                    text=text,
                    source="faiss_vector",
                    timestamp=datetime.now(timezone.utc),
                    embedding=self.embed(text),
                    metadata={"namespace": namespace, "key": item["key"]},
                )
            )
        return entries

    def score(self, query_embedding: EmbeddingVector, entries: list[MemoryEntry]) -> list[ScoredEntry]:
        scored: list[ScoredEntry] = []
        for entry in entries:
            emb = entry.embedding or self.embed(entry.text)
            score = self._cosine(query_embedding.values, emb.values)
            scored.append(ScoredEntry(entry=entry, score=float(score), rank=0))
        return scored

    def write(self, entry: MemoryEntry) -> None:
        self._entries[entry.id] = entry
        namespace = str(entry.metadata.get("namespace", "default"))
        key = str(entry.metadata.get("key") or entry.id)
        value = self._decode_entry_value(entry.text)
        self.write_json(namespace=namespace, key=key, value=value, metadata=dict(entry.metadata))

    def capabilities(self) -> Mapping[str, Any]:
        # Trust-audit alignment (ECOS-E:14 / INV-9-6): the former
        # "index": "faiss-compatible" declaration was a misadvertisement —
        # no faiss import exists; this backend is a pure in-process
        # brute-force cosine index over dictionaries. The declaration now
        # states the implemented mechanics, and continuity_class states the
        # honest (ephemeral) continuity class per ADR-0114 Class C facts.
        return {
            "supports_write": True,
            "supports_filters": True,
            "supports_embedding": True,
            "supports_json_crud": True,
            "supports_vector_search": True,
            "supports_delete": True,
            "index": "in-process-brute-force-cosine",
            "continuity_class": "execution-only",
        }

    def write_json(self, *, namespace: str, key: str, value: Any, metadata: Mapping[str, Any] | None = None) -> None:
        if namespace in self._corrupted_namespaces:
            raise TypedVectorIndexError(
                f"Vector index for namespace '{namespace}' is corrupted",
                details={"namespace": namespace},
            )
        json_value = ensure_json_serializable(value, label="memory value")
        text = json.dumps(json_value, sort_keys=True, separators=(",", ":"))
        vec = self.embed(text)
        bucket = self._index.setdefault(namespace, {})
        bucket[key] = {
            "key": key,
            "value": json_value,
            "metadata": ensure_json_serializable(dict(metadata or {}), label="memory metadata"),
            "vector": tuple(vec.values),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        self._entries[f"{namespace}:{key}"] = MemoryEntry(
            id=f"{namespace}:{key}",
            text=text,
            source="faiss_vector",
            timestamp=datetime.now(timezone.utc),
            embedding=vec,
            metadata={"namespace": namespace, "key": key, **dict(metadata or {})},
        )

    def read_json(self, *, namespace: str, key: str) -> Any | None:
        self._ensure_namespace_healthy(namespace)
        row = self._index.get(namespace, {}).get(key)
        if row is None:
            return None
        return ensure_json_serializable(row.get("value"), label="memory read payload")

    def search_json(self, *, namespace: str, query: str, top_k: int = 3) -> list[dict[str, Any]]:
        self._ensure_namespace_healthy(namespace)
        q_vec = self.embed(query)
        scored: list[dict[str, Any]] = []
        for key, row in self._index.get(namespace, {}).items():
            score = self._cosine(q_vec.values, tuple(float(x) for x in row.get("vector", ())))
            scored.append(
                {
                    "key": key,
                    "value": ensure_json_serializable(row.get("value"), label="memory value"),
                    "score": float(round(score, 6)),
                }
            )
        scored.sort(key=lambda item: (-float(item["score"]), str(item["key"])))
        return scored[: max(1, int(top_k))]

    def delete_json(self, *, namespace: str, key: str) -> bool:
        self._ensure_namespace_healthy(namespace)
        bucket = self._index.get(namespace, {})
        existed = key in bucket
        if existed:
            del bucket[key]
        self._entries.pop(f"{namespace}:{key}", None)
        return existed

    def corrupt_index_for_test(self, namespace: str) -> None:
        self._corrupted_namespaces.add(namespace)

    def _ensure_namespace_healthy(self, namespace: str) -> None:
        if namespace in self._corrupted_namespaces:
            raise TypedVectorIndexError(
                f"Vector index for namespace '{namespace}' is corrupted",
                details={"namespace": namespace},
            )

    @staticmethod
    def _default_embedding(text: str) -> list[float]:
        val = str(text or "")
        buckets = [0.0, 0.0, 0.0, 0.0]
        for idx, ch in enumerate(val):
            buckets[idx % 4] += float((ord(ch) % 31) + 1)
        base = float(len(val) or 1)
        return [round((item + base) / (base + 128.0), 6) for item in buckets]

    @staticmethod
    def _cosine(a: tuple[float, ...], b: tuple[float, ...]) -> float:
        if not a or not b or len(a) != len(b):
            return 0.0
        dot = sum(x * y for x, y in zip(a, b))
        mag_a = math.sqrt(sum(x * x for x in a))
        mag_b = math.sqrt(sum(y * y for y in b))
        if mag_a == 0.0 or mag_b == 0.0:
            return 0.0
        return dot / (mag_a * mag_b)

    @staticmethod
    def _decode_entry_value(raw: str) -> Any:
        try:
            return json.loads(raw)
        except Exception:
            return raw
