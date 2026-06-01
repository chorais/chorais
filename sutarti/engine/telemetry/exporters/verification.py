from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from ..errors import TelemetryVerificationError
from ..verification import TelemetryVerifier


@dataclass(slots=True)
class ExporterVerifier:
    telemetry_verifier: TelemetryVerifier = field(default_factory=TelemetryVerifier)

    def verify_otlp_log(self, payload: dict[str, Any]) -> None:
        required = ("time_unix_nano", "severity_text", "body", "trace_id", "span_id", "log_id")
        missing = [key for key in required if key not in payload]
        if missing:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-EXP-VERIFY-OTLP",
                message="OTLP log payload missing fields",
                details={"missing": missing},
            )

    def verify_otlp_metrics(self, payload: dict[str, Any]) -> None:
        if not isinstance(payload, dict):
            raise TelemetryVerificationError(
                code="E-SUT-TEL-EXP-VERIFY-OTLP",
                message="OTLP metrics payload must be mapping",
            )
        for family in ("counters", "gauges", "histograms"):
            if family not in payload:
                raise TelemetryVerificationError(
                    code="E-SUT-TEL-EXP-VERIFY-OTLP",
                    message="OTLP metrics family missing",
                    details={"family": family},
                )

    def verify_otlp_trace(self, payload: dict[str, Any]) -> None:
        required = ("trace_id", "span_id", "name", "start_time_unix_nano", "end_time_unix_nano")
        missing = [key for key in required if key not in payload]
        if missing:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-EXP-VERIFY-OTLP",
                message="OTLP trace payload missing fields",
                details={"missing": missing},
            )
        try:
            self.telemetry_verifier.verify_trace_id(str(payload.get("trace_id", "")))
            self.telemetry_verifier.verify_span_id(str(payload.get("span_id", "")))
        except TelemetryVerificationError as exc:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-EXP-VERIFY-OTLP",
                message="OTLP trace payload failed id verification",
                details={"error": str(exc)},
            ) from exc

    def verify_prometheus_text(self, text: str) -> None:
        if not isinstance(text, str) or not text.strip():
            raise TelemetryVerificationError(
                code="E-SUT-TEL-EXP-VERIFY-PROM",
                message="Prometheus/OpenMetrics output must be non-empty",
            )
        if "# TYPE" not in text:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-EXP-VERIFY-PROM",
                message="Prometheus/OpenMetrics output missing TYPE lines",
            )

    def verify_file_line(self, line: str) -> None:
        try:
            payload = json.loads(line)
        except Exception as exc:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-EXP-VERIFY-FILE",
                message="file exporter line is not valid JSON",
            ) from exc
        if not isinstance(payload, dict):
            raise TelemetryVerificationError(
                code="E-SUT-TEL-EXP-VERIFY-FILE",
                message="file exporter JSON line must be a mapping",
            )

    def verify_correlation_integrity(self, record: dict[str, Any]) -> None:
        correlation = record.get("correlation_ids", {})
        if isinstance(correlation, dict):
            self.telemetry_verifier.verify_correlation_ids(correlation)


__all__ = ["ExporterVerifier"]
