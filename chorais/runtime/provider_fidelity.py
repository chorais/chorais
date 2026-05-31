from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True, slots=True)
class ProviderFidelityReport:
    total_variation_distance: float
    drift_within_threshold: bool
    threshold: float


def normalized_distribution(samples: Iterable[str]) -> dict[str, float]:
    counts = Counter(samples)
    total = sum(counts.values())
    if total == 0:
        return {}
    return {key: value / float(total) for key, value in sorted(counts.items())}


def distribution_total_variation_distance(
    baseline: dict[str, float],
    observed: dict[str, float],
) -> float:
    keys = set(baseline.keys()) | set(observed.keys())
    return 0.5 * sum(abs(baseline.get(key, 0.0) - observed.get(key, 0.0)) for key in keys)


def evaluate_provider_fidelity(
    *,
    baseline_samples: Iterable[str],
    observed_samples: Iterable[str],
    threshold: float = 0.15,
) -> ProviderFidelityReport:
    baseline = normalized_distribution(baseline_samples)
    observed = normalized_distribution(observed_samples)
    distance = distribution_total_variation_distance(baseline, observed)
    return ProviderFidelityReport(
        total_variation_distance=distance,
        drift_within_threshold=distance <= threshold,
        threshold=threshold,
    )
