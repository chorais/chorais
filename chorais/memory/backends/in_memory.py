from __future__ import annotations

from collections.abc import Mapping
from datetime import datetime, timezone
import hashlib
import json
import math
from typing import Any

from chorais.memory.adapter import ensure_json_serializable
from chorais.memory.backend import MemoryBackend
from chorais.memory.models import EmbeddingVector, MemoryEntry, ScoredEntry


class InMemoryMemoryBackend(MemoryBackend):
    """Deterministic in-process memory backend with persona namespace support."""

    def __init__(self) -> None:
        self._entries: dict[str, MemoryEntry] = {}
        self._kv: dict[str, dict[str, dict[str, Any]]] = {}

    def embed(self, text: str) -> EmbeddingVector:
        value = str(text or "")
        digest = hashlib.sha256(value.encode("utf-8")).digest()
        vec = [round((digest[i] / 255.0), 6) for i in range(8)]
        return EmbeddingVector(tuple(vec))

    def retrieve(
        self,
        query: str,
        *,
        top_k: int = 10,
        filters: Mapping[str, Any] | None = None,
    ) -> list[MemoryEntry]:
        del query
        namespace_filter = str((filters or {}).get("namespace", "")).strip()
        key_filter = str((filters or {}).get("key", "")).strip()
        source_filter = str((filters or {}).get("source", "")).strip()

        items = list(self._entries.values())
        if namespace_filter:
            items = [item for item in items if str(item.metadata.get("namespace", "")) == namespace_filter]
        if key_filter:
            items = [item for item in items if str(item.metadata.get("key", "")) == key_filter]
        if source_filter:
            items = [item for item in items if item.source == source_filter]

        items.sort(key=lambda item: (item.timestamp.isoformat(), item.id), reverse=True)
        return items[: max(1, int(top_k))]

    def score(
        self,
        query_embedding: EmbeddingVector,
        entries: list[MemoryEntry],
    ) -> list[ScoredEntry]:
        scored: list[ScoredEntry] = []
        for entry in entries:
            embedding = entry.embedding or self.embed(entry.text)
            score = self._cosine(query_embedding.values, embedding.values)
            scored.append(ScoredEntry(entry=entry, score=float(score), rank=0))
        return scored

    def write(self, entry: MemoryEntry) -> None:
        self._entries[entry.id] = entry
        namespace = str(entry.metadata.get("namespace", ""))
        key = str(entry.metadata.get("key", ""))
        if namespace and key:
            self.write_json(
                namespace=namespace,
                key=key,
                value=self._decode_entry_value(entry.text),
                metadata=dict(entry.metadata),
            )

    def capabilities(self) -> Mapping[str, Any]:
        return {
            "supports_write": True,
            "supports_filters": True,
            "supports_embedding": True,
            "supports_json_crud": True,
            "supports_vector_search": False,
            "supports_delete": True,
        }

    def write_json(self, *, namespace: str, key: str, value: Any, metadata: Mapping[str, Any] | None = None) -> None:
        value_payload = ensure_json_serializable(value, label="memory value")
        metadata_payload = ensure_json_serializable(dict(metadata or {}), label="memory metadata")
        ns = self._kv.setdefault(namespace, {})
        ns[key] = {
            "value": value_payload,
            "metadata": metadata_payload,
            "updated_at": datetime.now(timezone.utc).isoformat(),
        }

        text = json.dumps(value_payload, sort_keys=True, separators=(",", ":"))
        self._entries[f"{namespace}:{key}"] = MemoryEntry(
            id=f"{namespace}:{key}",
            text=text,
            source="in_memory",
            timestamp=datetime.now(timezone.utc),
            embedding=self.embed(text),
            metadata={"namespace": namespace, "key": key, **dict(metadata_payload)},
        )

    def read_json(self, *, namespace: str, key: str) -> Any | None:
        item = self._kv.get(namespace, {}).get(key)
        if item is None:
            return None
        return ensure_json_serializable(item.get("value"), label="memory read payload")

    def search_json(self, *, namespace: str, query: str, top_k: int = 3) -> list[dict[str, Any]]:
        query_vec = self.embed(query)
        results: list[dict[str, Any]] = []
        for key, item in self._kv.get(namespace, {}).items():
            text = json.dumps(item.get("value"), sort_keys=True, separators=(",", ":"))
            item_vec = self.embed(text)
            score = self._cosine(query_vec.values, item_vec.values)
            results.append({"key": key, "value": item.get("value"), "score": float(round(score, 6))})
        results.sort(key=lambda row: (-float(row["score"]), str(row["key"])))
        return results[: max(1, int(top_k))]

    def delete_json(self, *, namespace: str, key: str) -> bool:
        bucket = self._kv.get(namespace, {})
        existed = key in bucket
        if existed:
            del bucket[key]
        self._entries.pop(f"{namespace}:{key}", None)
        return existed

    @staticmethod
    def _decode_entry_value(raw: str) -> Any:
        try:
            return json.loads(raw)
        except Exception:
            return raw

    @staticmethod
    def _cosine(a: tuple[float, ...], b: tuple[float, ...]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        mag_a = math.sqrt(sum(x * x for x in a))
        mag_b = math.sqrt(sum(y * y for y in b))
        if mag_a == 0.0 or mag_b == 0.0:
            return 0.0
        return dot / (mag_a * mag_b)
