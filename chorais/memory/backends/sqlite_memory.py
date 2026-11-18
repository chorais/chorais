from __future__ import annotations

from collections.abc import Mapping
from datetime import datetime, timezone
import json
import math
import sqlite3
from typing import Any

from chorais.memory.adapter import ensure_json_serializable
from chorais.memory.backend import MemoryBackend
from chorais.memory.models import EmbeddingVector, MemoryEntry, ScoredEntry


class SQLiteMemoryBackend(MemoryBackend):
    """Deterministic durable JSON memory backend using SQLite."""

    def __init__(self, db_path: str) -> None:
        self._db_path = str(db_path)
        self._conn = sqlite3.connect(self._db_path)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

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
        where: list[str] = []
        params: list[Any] = []

        source_value = str((filters or {}).get("source", "")).strip()
        if source_value:
            where.append("source = ?")
            params.append(source_value)

        sql = "SELECT id, text, source, timestamp, embedding_json, metadata_json FROM memory_entries"
        if where:
            sql += " WHERE " + " AND ".join(where)
        sql += " ORDER BY timestamp DESC, id ASC LIMIT ?"
        params.append(max(1, int(top_k)))

        rows = self._conn.execute(sql, tuple(params)).fetchall()
        return [self._entry_from_row(row) for row in rows]

    def score(self, query_embedding: EmbeddingVector, entries: list[MemoryEntry]) -> list[ScoredEntry]:
        results: list[ScoredEntry] = []
        for entry in entries:
            emb = entry.embedding or self.embed(entry.text)
            score = self._cosine(query_embedding.values, emb.values)
            results.append(ScoredEntry(entry=entry, score=float(score), rank=0))
        return results

    def write(self, entry: MemoryEntry) -> None:
        self._conn.execute(
            """
            INSERT INTO memory_entries(id, text, source, timestamp, embedding_json, metadata_json)
            VALUES(?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
              text=excluded.text,
              source=excluded.source,
              timestamp=excluded.timestamp,
              embedding_json=excluded.embedding_json,
              metadata_json=excluded.metadata_json
            """,
            (
                entry.id,
                entry.text,
                entry.source,
                entry.timestamp.isoformat(),
                json.dumps((entry.embedding or self.embed(entry.text)).to_list(), sort_keys=True),
                json.dumps(dict(entry.metadata), sort_keys=True),
            ),
        )
        self._conn.commit()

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
            "storage": "sqlite",
        }

    def write_json(self, *, namespace: str, key: str, value: Any, metadata: Mapping[str, Any] | None = None) -> None:
        json_value = json.dumps(ensure_json_serializable(value, label="memory value"), sort_keys=True)
        json_meta = json.dumps(ensure_json_serializable(dict(metadata or {}), label="memory metadata"), sort_keys=True)
        now = datetime.now(timezone.utc).isoformat()
        self._conn.execute(
            """
            INSERT INTO memory_kv(namespace, key, value_json, metadata_json, updated_at)
            VALUES(?, ?, ?, ?, ?)
            ON CONFLICT(namespace, key) DO UPDATE SET
              value_json=excluded.value_json,
              metadata_json=excluded.metadata_json,
              updated_at=excluded.updated_at
            """,
            (namespace, key, json_value, json_meta, now),
        )
        self._conn.commit()

    def read_json(self, *, namespace: str, key: str) -> Any | None:
        row = self._conn.execute(
            "SELECT value_json FROM memory_kv WHERE namespace = ? AND key = ?",
            (namespace, key),
        ).fetchone()
        if row is None:
            return None
        return json.loads(str(row["value_json"]))

    def search_json(self, *, namespace: str, query: str, top_k: int = 3) -> list[dict[str, Any]]:
        q_vec = self.embed(query)
        rows = self._conn.execute(
            "SELECT key, value_json FROM memory_kv WHERE namespace = ?",
            (namespace,),
        ).fetchall()
        scored: list[dict[str, Any]] = []
        for row in rows:
            key = str(row["key"])
            value = json.loads(str(row["value_json"]))
            text = json.dumps(value, sort_keys=True, separators=(",", ":"))
            s_vec = self.embed(text)
            score = self._cosine(q_vec.values, s_vec.values)
            scored.append({"key": key, "value": value, "score": float(round(score, 6))})
        scored.sort(key=lambda item: (-float(item["score"]), str(item["key"])))
        return scored[: max(1, int(top_k))]

    def delete_json(self, *, namespace: str, key: str) -> bool:
        cursor = self._conn.execute(
            "DELETE FROM memory_kv WHERE namespace = ? AND key = ?",
            (namespace, key),
        )
        self._conn.commit()
        return bool(cursor.rowcount)

    def _init_schema(self) -> None:
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS memory_entries(
              id TEXT PRIMARY KEY,
              text TEXT NOT NULL,
              source TEXT NOT NULL,
              timestamp TEXT NOT NULL,
              embedding_json TEXT NOT NULL,
              metadata_json TEXT NOT NULL
            )
            """
        )
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS memory_kv(
              namespace TEXT NOT NULL,
              key TEXT NOT NULL,
              value_json TEXT NOT NULL,
              metadata_json TEXT NOT NULL,
              updated_at TEXT NOT NULL,
              PRIMARY KEY(namespace, key)
            )
            """
        )
        self._conn.commit()

    def _entry_from_row(self, row: sqlite3.Row) -> MemoryEntry:
        embedding = EmbeddingVector.from_list(json.loads(str(row["embedding_json"])))
        metadata = json.loads(str(row["metadata_json"]))
        return MemoryEntry(
            id=str(row["id"]),
            text=str(row["text"]),
            source=str(row["source"]),
            timestamp=datetime.fromisoformat(str(row["timestamp"])),
            embedding=embedding,
            metadata=metadata,
        )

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
