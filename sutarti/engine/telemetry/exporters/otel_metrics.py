from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
from typing import Any

from ...communication.serializer import CanonicalSerializer
from ..errors import TelemetryExportError
from .safety import ExporterSafetyPolicy
from .verification import ExporterVerifier


@dataclass(slots=True)
class OTLPMetricsExporter:
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    safety: ExporterSafetyPolicy = field(default_factory=ExporterSafetyPolicy)
    verifier: ExporterVerifier = field(default_factory=ExporterVerifier)
    transport: Callable[[dict[str, Any]], None] | None = None
    file_exporter: Any | None = None

    def export(self, snapshot: dict[str, Any]) -> dict[str, Any]:
        if self.transport is not None and not callable(self.transport):
            raise TelemetryExportError(
                code="E-SUT-TEL-EXPORT-OTEL",
                message="OTLP metrics transport must be callable",
            )
        if not isinstance(snapshot, dict):
            raise TelemetryExportError(
                code="E-SUT-TEL-EXPORT-OTEL",
                message="OTLP metrics snapshot must be mapping",
            )
        safe = self.safety.sanitize_record(
            "metrics",
            {
                "metadata": {"visibility": {"mode": "public", "exported": True}},
                "safety_metadata": {"privacy_mode": "public"},
                **snapshot,
            },
        )
        safe.pop("metadata", None)
        safe.pop("safety_metadata", None)
        if "family" in safe and "name" in safe and "value" in safe:
            family = str(safe.get("family", "counter"))
            metric_name = str(safe.get("name", "metric"))
            point = {
                "labels": dict(safe.get("labels", {})) if isinstance(safe.get("labels", {}), dict) else {},
                "value": safe.get("value"),
            }
            family_bucket = {
                "counter": "counters",
                "gauge": "gauges",
                "histogram": "histograms",
            }.get(family, "counters")
            safe = {
                "counters": {},
                "gauges": {},
                "histograms": {},
            }
            safe[family_bucket] = {metric_name: [point]}
        canonical = self.serializer.canonical_projection(safe)
        self.verifier.verify_otlp_metrics(canonical)
        if self.file_exporter is not None:
            self.file_exporter.export(
                "metrics",
                {
                    "metadata": {"visibility": {"mode": "public", "exported": True}},
                    "safety_metadata": {"privacy_mode": "public"},
                    **canonical,
                },
            )
        if self.transport is not None:
            self.transport(canonical)
        return canonical


__all__ = ["OTLPMetricsExporter"]
