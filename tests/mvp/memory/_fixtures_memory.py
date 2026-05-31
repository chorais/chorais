from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from chorais.memory.models import EmbeddingVector, MemoryEntry


def deterministic_now() -> datetime:
    return datetime(2026, 5, 30, 0, 0, 0, tzinfo=timezone.utc)


def deterministic_entry(
    *,
    entry_id: str,
    text: str,
    namespace: str,
    key: str,
    source: str = "fixture",
    embedding: list[float] | None = None,
    metadata: dict[str, Any] | None = None,
) -> MemoryEntry:
    payload_metadata = dict(metadata or {})
    payload_metadata["namespace"] = namespace
    payload_metadata["key"] = key
    return MemoryEntry(
        id=entry_id,
        text=text,
        source=source,
        timestamp=deterministic_now(),
        embedding=EmbeddingVector(tuple(embedding or (0.11, 0.22, 0.33, 0.44))),
        metadata=payload_metadata,
    )


def fixture_payload(topic: str) -> dict[str, Any]:
    return {
        "topic": str(topic),
        "value": f"note:{topic}",
        "weight": len(str(topic)),
    }
