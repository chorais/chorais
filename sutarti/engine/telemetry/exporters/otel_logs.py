from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
from typing import Any

from ...communication.serializer import CanonicalSerializer
from ..errors import TelemetryExportError
from .safety import ExporterSafetyPolicy
from .verification import ExporterVerifier


@dataclass(slots=True)
class OTLPLogsExporter:
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    safety: ExporterSafetyPolicy = field(default_factory=ExporterSafetyPolicy)
    verifier: ExporterVerifier = field(default_factory=ExporterVerifier)
    transport: Callable[[dict[str, Any]], None] | None = None
    file_exporter: Any | None = None

    def export(self, records: list[dict[str, Any]]) -> list[dict[str, Any]]:
        if self.transport is not None and not callable(self.transport):
            raise TelemetryExportError(
                code="E-SUT-TEL-EXPORT-OTEL",
                message="OTLP logs transport must be callable",
            )
        output: list[dict[str, Any]] = []
        for record in records:
            safe = self.safety.sanitize_record("logs", record)
            payload = {
                "time_unix_nano": int(safe.get("logical_time", 0)) * 1_000_000_000,
                "severity_text": str(safe.get("level", "INFO")),
                "body": str(safe.get("message", "")),
                "attributes": dict(safe.get("metadata", {})),
                "trace_id": str(safe.get("correlation_ids", {}).get("trace_id", "")),
                "span_id": str(safe.get("correlation_ids", {}).get("span_id", "")),
                "log_id": str(safe.get("log_id", "")),
                "timestamp": str(safe.get("timestamp", "")),
            }
            canonical = self.serializer.canonical_projection(payload)
            self.verifier.verify_otlp_log(canonical)
            self.verifier.verify_correlation_integrity(safe)
            if self.file_exporter is not None:
                self.file_exporter.export("logs", safe)
            if self.transport is not None:
                self.transport(canonical)
            output.append(canonical)
        return output


__all__ = ["OTLPLogsExporter"]
