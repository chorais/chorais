from __future__ import annotations

from collections import Counter
from typing import Iterable


def mean(values: Iterable[float]) -> float:
    items = [float(value) for value in values]
    if not items:
        return 0.0
    return sum(items) / len(items)


def variance(values: Iterable[float]) -> float:
    items = [float(value) for value in values]
    if len(items) < 2:
        return 0.0
    mu = mean(items)
    return sum((value - mu) ** 2 for value in items) / len(items)


def normalize_score(value: float, floor: float = 0.0, ceiling: float = 1.0) -> float:
    if value < floor:
        return floor
    if value > ceiling:
        return ceiling
    return value


def distribution(values: Iterable[float], bucket_size: float = 0.1) -> dict[str, int]:
    if bucket_size <= 0:
        raise ValueError("bucket_size must be > 0")

    counter: Counter[str] = Counter()
    for raw in values:
        value = normalize_score(float(raw))
        lower = int(value / bucket_size) * bucket_size
        upper = lower + bucket_size
        if upper > 1.0:
            upper = 1.0
        key = f"[{lower:.1f},{upper:.1f}]"
        counter[key] += 1

    return {key: counter[key] for key in sorted(counter.keys())}
