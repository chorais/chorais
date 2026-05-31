from __future__ import annotations


def deterministic_embedding_fixture(text: str) -> list[float]:
    value = str(text or "")
    buckets = [0.0, 0.0, 0.0, 0.0]
    for idx, ch in enumerate(value):
        buckets[idx % 4] += float((ord(ch) % 43) + 1)
    base = float(len(value) or 1)
    return [round((bucket + base) / (base + 256.0), 6) for bucket in buckets]
