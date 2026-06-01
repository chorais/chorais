from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ...communication.serializer import CanonicalSerializer
from ..errors import TelemetryExportError
from .safety import ExporterSafetyPolicy
from .verification import ExporterVerifier


@dataclass(slots=True)
class PrometheusOpenMetricsExporter:
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    safety: ExporterSafetyPolicy = field(default_factory=ExporterSafetyPolicy)
    verifier: ExporterVerifier = field(default_factory=ExporterVerifier)
    enable_distributed_exposure: bool = False

    def render_text(self, metrics: dict[str, Any], *, mode: str = "prometheus") -> str:
        if mode not in {"prometheus", "openmetrics"}:
            raise TelemetryExportError(
                code="E-SUT-TEL-EXPORT-PROM",
                message="unsupported metrics exposition format",
                details={"mode": mode},
            )
        canonical = self.serializer.canonical_projection(metrics)
        lines: list[str] = []
        for family, metric_type in (("counters", "counter"), ("gauges", "gauge"), ("histograms", "histogram")):
            block = canonical.get(family, {})
            if not isinstance(block, dict):
                raise TelemetryExportError(
                    code="E-SUT-TEL-EXPORT-PROM",
                    message="metrics family block must be mapping",
                    details={"family": family},
                )
            for metric_name in sorted(block.keys()):
                points = block[metric_name]
                if not isinstance(points, list):
                    raise TelemetryExportError(
                        code="E-SUT-TEL-EXPORT-PROM",
                        message="metric points must be list",
                        details={"metric": metric_name},
                    )
                lines.append(f"# TYPE {metric_name} {metric_type}")
                for point in points:
                    labels = point.get("labels", {}) if isinstance(point, dict) else {}
                    if not isinstance(labels, dict):
                        raise TelemetryExportError(
                            code="E-SUT-TEL-EXPORT-PROM",
                            message="metric labels must be mapping",
                        )
                    if any(str(key) in {"timestamp", "nonce", "random", "uuid"} for key in labels.keys()):
                        raise TelemetryExportError(
                            code="E-SUT-TEL-EXPORT-PROM",
                            message="nondeterministic metric label sets are not allowed",
                            details={"metric": metric_name, "labels": sorted(str(key) for key in labels.keys())},
                        )
                    safe_labels = self.safety.sanitize_labels({str(k): str(v) for k, v in labels.items()})
                    label_text = self._format_labels(safe_labels)
                    value = point.get("value") if isinstance(point, dict) else 0
                    if family == "histograms" and isinstance(value, list):
                        cast = [float(v) for v in value]
                        lines.append(f"{metric_name}_sum{label_text} {float(sum(cast))}")
                        lines.append(f"{metric_name}_count{label_text} {len(cast)}")
                    else:
                        lines.append(f"{metric_name}{label_text} {float(value)}")
        if mode == "openmetrics":
            lines.append("# EOF")
        text = "\n".join(lines) + "\n"
        self.verifier.verify_prometheus_text(text)
        return text

    def _format_labels(self, labels: dict[str, str]) -> str:
        if not labels:
            return ""
        rendered = [f'{key}="{labels[key]}"' for key in sorted(labels.keys())]
        return "{" + ",".join(rendered) + "}"


__all__ = ["PrometheusOpenMetricsExporter"]
