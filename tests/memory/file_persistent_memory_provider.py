"""
FilePersistentMemoryProvider — dedicated ECOS-E:11 test provider.

**Test-only.** This provider lives beneath ``tests/``, is deterministic,
small, human-inspectable, and is *not* registered as a production provider.
It exists specifically to support persistence, recovery, replay and identity
testing without requiring Redis, Qdrant, SQLite or any external
infrastructure (ECOS-E:11 commission, "Special Testing Requirement").

Design
------
Storage is a single JSON document per provider root directory:

.. code-block:: json

    {
      "format": "chorais.file-persistent-memory/1",
      "entries": {"<entry-id>": {"...MemoryEntry dict..."}},
      "kv": {"<namespace>": {"<key>": {"value": ..., "metadata": ...}}}
    }

The store is loaded at construction and saved atomically (write to a temp
file, then ``os.replace``) on every mutation, so a *newly constructed
provider instance pointed at the same directory* observes the persisted
state — this is what allows tests to simulate process termination and
recreation using only persisted state.

Capability declarations are kept **honest** (trust-audit discipline,
ADR-0114): everything declared here is exercised by
``tests/memory/test_memory_boundary_replay_survivability.py`` or is an
explicit, evidence-backed declaration of file-backed storage behaviour.
Declarations are Class C provider facts (L1 Declared); the tests demonstrate
them (L3); nothing here claims verification or operational status.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
from collections.abc import Mapping
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from chorais.memory.adapter import ensure_json_serializable
from chorais.memory.backend import MemoryBackend
from chorais.memory.models import EmbeddingVector, MemoryEntry, ScoredEntry

_STORE_FORMAT = "chorais.file-persistent-memory/1"


class FilePersistentMemoryProvider(MemoryBackend):
    """
    Deterministic file-backed memory provider for tests.

    Parameters
    ----------
    root_dir:
        Directory in which ``memory.json`` is stored.  Created if absent.
        Point two provider instances at the same directory to simulate
        persistence across a process boundary.
    source_name:
        ``source`` stamped on entries synthesised from JSON CRUD writes.
    """

    def __init__(self, root_dir: str | os.PathLike[str], *, source_name: str = "file_persistent") -> None:
        self._root = Path(root_dir)
        self._root.mkdir(parents=True, exist_ok=True)
        self._source = source_name
        self._path = self._root / "memory.json"
        self._entries: dict[str, MemoryEntry] = {}
        self._kv: dict[str, dict[str, dict[str, Any]]] = {}
        self._load()

    # ------------------------------------------------------------------
    # Persistence of the store itself
    # ------------------------------------------------------------------

    def _load(self) -> None:
        if not self._path.exists():
            return
        payload = json.loads(self._path.read_text(encoding="utf-8"))
        if payload.get("format") != _STORE_FORMAT:
            raise ValueError(
                f"Unrecognised store format {payload.get('format')!r} in {self._path}"
            )
        for entry_id, raw in payload.get("entries", {}).items():
            self._entries[entry_id] = self._entry_from_dict(raw)
        self._kv = payload.get("kv", {})

    def _save(self) -> None:
        payload = {
            "format": _STORE_FORMAT,
            "entries": {eid: self._entry_to_dict(e) for eid, e in self._entries.items()},
            "kv": self._kv,
        }
        tmp = self._path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
        os.replace(tmp, self._path)

    @staticmethod
    def _entry_to_dict(entry: MemoryEntry) -> dict[str, Any]:
        return {
            "id": entry.id,
            "text": entry.text,
            "source": entry.source,
            "timestamp": entry.timestamp.isoformat(),
            "embedding": entry.embedding.to_list() if entry.embedding is not None else None,
            "metadata": dict(entry.metadata),
        }

    @staticmethod
    def _entry_from_dict(raw: Mapping[str, Any]) -> MemoryEntry:
        embedding_raw = raw.get("embedding")
        return MemoryEntry(
            id=str(raw["id"]),
            text=str(raw["text"]),
            source=str(raw["source"]),
            timestamp=datetime.fromisoformat(str(raw["timestamp"])),
            embedding=EmbeddingVector.from_list(embedding_raw) if embedding_raw else None,
            metadata=dict(raw.get("metadata", {})),
        )

    # ------------------------------------------------------------------
    # MemoryBackend protocol
    # ------------------------------------------------------------------

    def embed(self, text: str) -> EmbeddingVector:
        digest = hashlib.sha256(str(text or "").encode("utf-8")).digest()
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
            items = [i for i in items if str(i.metadata.get("namespace", "")) == namespace_filter]
        if key_filter:
            items = [i for i in items if str(i.metadata.get("key", "")) == key_filter]
        if source_filter:
            items = [i for i in items if i.source == source_filter]

        items.sort(key=lambda i: (i.timestamp.isoformat(), i.id), reverse=True)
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
        self._save()

    def capabilities(self) -> Mapping[str, Any]:
        return {
            # Class A / B protocol facts — exercised by the E:11 test suite.
            "supports_write": True,
            "supports_filters": True,
            "supports_embedding": True,
            "supports_json_crud": True,
            "supports_vector_search": False,
            # ECOS-E:14 alignment (INV-E13-5): delete_json mechanics exist;
            # the capability declaration now matches (ADR-0114 Determination
            # 5 — delete is an optional capability-gated operation; deletion
            # meaning remains boundary-owned).
            "supports_delete": True,
            # Class C declarative facts — file-backed storage behaviour.
            "storage": "file",
            "continuity_class": "restart-survivable",
            "durability_conditions": (
                "state survives process termination and recreation within the "
                "same test root directory; no deployment durability is claimed"
            ),
            "continuity_evidence": (
                "demonstrated by tests/memory/test_memory_boundary_replay_survivability.py"
            ),
        }

    # ------------------------------------------------------------------
    # JSON CRUD surface (mirrors the reference in-memory provider)
    # ------------------------------------------------------------------

    def write_json(
        self,
        *,
        namespace: str,
        key: str,
        value: Any,
        metadata: Mapping[str, Any] | None = None,
    ) -> None:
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
            source=self._source,
            timestamp=datetime.now(timezone.utc),
            embedding=self.embed(text),
            metadata={"namespace": namespace, "key": key, **dict(metadata_payload)},
        )
        self._save()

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
        self._save()
        return existed

    # ------------------------------------------------------------------
    # Test-inspection helpers
    # ------------------------------------------------------------------

    def store_path(self) -> Path:
        """Path of the human-inspectable JSON store file."""
        return self._path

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
