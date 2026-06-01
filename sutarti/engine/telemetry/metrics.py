from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..communication.serializer import CanonicalSerializer
from .errors import TelemetryError
from .safety import TelemetrySafetyPolicy
from .verification import TelemetryVerifier


def _label_tuple(labels: dict[str, str]) -> tuple[tuple[str, str], ...]:
    return tuple((key, labels[key]) for key in sorted(labels.keys()))


@dataclass(slots=True)
class DeterministicMetrics:
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    verifier: TelemetryVerifier = field(default_factory=TelemetryVerifier)
    safety: TelemetrySafetyPolicy = field(default_factory=TelemetrySafetyPolicy)
    export_governance: Any | None = None
    counters: dict[str, dict[tuple[tuple[str, str], ...], float]] = field(default_factory=dict)
    gauges: dict[str, dict[tuple[tuple[str, str], ...], float]] = field(default_factory=dict)
    histograms: dict[str, dict[tuple[tuple[str, str], ...], list[float]]] = field(default_factory=dict)

    def increment_counter(self, name: str, value: float = 1.0, *, labels: dict[str, str] | None = None) -> float:
        if value < 0:
            raise TelemetryError(
                code="E-SUT-TEL-METRIC-MALFORMED",
                message="counter increments must be non-negative",
            )
        safe_labels = self._safe_labels(name, labels)
        key = _label_tuple(safe_labels)
        bucket = self.counters.setdefault(name, {})
        bucket[key] = float(bucket.get(key, 0.0)) + float(value)
        self._emit_export("counter", name, safe_labels, bucket[key])
        return bucket[key]

    def set_gauge(self, name: str, value: float, *, labels: dict[str, str] | None = None) -> float:
        safe_labels = self._safe_labels(name, labels)
        key = _label_tuple(safe_labels)
        bucket = self.gauges.setdefault(name, {})
        bucket[key] = float(value)
        self._emit_export("gauge", name, safe_labels, bucket[key])
        return bucket[key]

    def observe_histogram(self, name: str, value: float, *, labels: dict[str, str] | None = None) -> list[float]:
        safe_labels = self._safe_labels(name, labels)
        key = _label_tuple(safe_labels)
        bucket = self.histograms.setdefault(name, {})
        values = bucket.setdefault(key, [])
        values.append(float(value))
        values.sort()
        self._emit_export("histogram", name, safe_labels, list(values))
        return list(values)

    def snapshot(self) -> dict[str, Any]:
        return self.serializer.canonical_projection(
            {
                "counters": self._render_metric_mapping(self.counters),
                "gauges": self._render_metric_mapping(self.gauges),
                "histograms": self._render_metric_mapping(self.histograms),
            }
        )

    def _safe_labels(self, name: str, labels: dict[str, str] | None) -> dict[str, str]:
        raw_labels = labels or {}
        if any(key in {"timestamp", "nonce", "random", "uuid"} for key in raw_labels.keys()):
            raise TelemetryError(
                code="E-SUT-TEL-METRIC-MALFORMED",
                message="nondeterministic metric labels are not allowed",
                details={"labels": sorted(raw_labels.keys())},
            )
        safe_labels = self.safety.enforce_metric_labels(raw_labels)
        self.verifier.verify_metric_structure(name, safe_labels)
        return safe_labels

    def _render_metric_mapping(self, mapping: dict[str, dict[tuple[tuple[str, str], ...], Any]]) -> dict[str, list[dict[str, Any]]]:
        rendered: dict[str, list[dict[str, Any]]] = {}
        for name in sorted(mapping.keys()):
            rows: list[dict[str, Any]] = []
            for label_tuple, value in sorted(mapping[name].items(), key=lambda item: item[0]):
                rows.append(
                    {
                        "labels": {key: val for key, val in label_tuple},
                        "value": value,
                    }
                )
            rendered[name] = rows
        return rendered

    def _emit_export(self, family: str, name: str, labels: dict[str, str], value: Any) -> None:
        if self.export_governance is None:
            return
        self.export_governance.route_and_export(
            "metrics",
            self.serializer.canonical_projection(
                {
                    "family": family,
                    "name": name,
                    "labels": labels,
                    "value": value,
                    "metadata": {"visibility": {"mode": "public", "exported": True}},
                    "safety_metadata": {"privacy_mode": "public"},
                }
            ),
        )


__all__ = ["DeterministicMetrics"]
