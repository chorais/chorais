from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
from typing import Any

from ...communication.serializer import CanonicalSerializer
from ..errors import TelemetryExportError
from .otel_logs import OTLPLogsExporter
from .otel_metrics import OTLPMetricsExporter
from .otel_traces import OTLPTracesExporter


@dataclass(slots=True)
class OTELExporter:
    serializer: CanonicalSerializer = CanonicalSerializer()
    transport: Callable[[dict[str, Any]], None] | None = None
    logs_exporter: OTLPLogsExporter = field(default_factory=OTLPLogsExporter)
    metrics_exporter: OTLPMetricsExporter = field(default_factory=OTLPMetricsExporter)
    traces_exporter: OTLPTracesExporter = field(default_factory=OTLPTracesExporter)

    def export(
        self,
        *,
        logs: list[dict[str, Any]],
        metrics: dict[str, Any],
        spans: list[dict[str, Any]],
    ) -> dict[str, Any]:
        if self.transport is not None and not callable(self.transport):
            raise TelemetryExportError(
                code="E-SUT-TEL-EXPORT-OTEL",
                message="OTEL exporter transport must be callable",
            )
        payload = self.serializer.canonical_projection(
            {
                "resource": {
                    "service.name": "sutarti.engine",
                    "service.version": "1.0",
                },
                "logs": self.logs_exporter.export(logs),
                "metrics": self.metrics_exporter.export(metrics),
                "spans": self.traces_exporter.export(spans),
            }
        )
        if self.transport is not None:
            self.transport(payload)
        return payload


__all__ = ["OTELExporter"]
