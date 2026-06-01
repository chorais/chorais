from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ...communication.serializer import CanonicalSerializer
from .prometheus import PrometheusOpenMetricsExporter


@dataclass(slots=True)
class PrometheusExporter:
    serializer: CanonicalSerializer = CanonicalSerializer()
    enable_distributed_exposure: bool = False
    delegate: PrometheusOpenMetricsExporter | None = None

    def render_text(self, metrics: dict[str, Any], *, mode: str = "prometheus") -> str:
        exporter = self.delegate or PrometheusOpenMetricsExporter(enable_distributed_exposure=self.enable_distributed_exposure)
        return exporter.render_text(metrics, mode=mode)


__all__ = ["PrometheusExporter"]
