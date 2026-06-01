from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
from typing import Any

from ...communication.serializer import CanonicalSerializer
from ..errors import TelemetryExportError
from .safety import ExporterSafetyPolicy
from .verification import ExporterVerifier


@dataclass(slots=True)
class OTLPTracesExporter:
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    safety: ExporterSafetyPolicy = field(default_factory=ExporterSafetyPolicy)
    verifier: ExporterVerifier = field(default_factory=ExporterVerifier)
    transport: Callable[[dict[str, Any]], None] | None = None
    file_exporter: Any | None = None

    def export(self, spans: list[dict[str, Any]]) -> list[dict[str, Any]]:
        if self.transport is not None and not callable(self.transport):
            raise TelemetryExportError(
                code="E-SUT-TEL-EXPORT-OTEL",
                message="OTLP traces transport must be callable",
            )
        output: list[dict[str, Any]] = []
        for span in spans:
            safe = self.safety.sanitize_record(
                "traces",
                {
                    "metadata": {"visibility": {"mode": "public", "exported": True}},
                    "safety_metadata": {"privacy_mode": "public"},
                    **span,
                },
            )
            safe.pop("metadata", None)
            safe.pop("safety_metadata", None)
            payload = {
                "trace_id": str(safe.get("trace_id", "")),
                "span_id": str(safe.get("span_id", "")),
                "parent_span_id": str(safe.get("parent_span_id", "")),
                "name": str(safe.get("name", "")),
                "start_time_unix_nano": int(safe.get("logical_time", 0)) * 1_000_000_000,
                "end_time_unix_nano": (int(safe.get("logical_time", 0)) + 1) * 1_000_000_000,
                "attributes": dict(safe.get("attributes", {})),
            }
            canonical = self.serializer.canonical_projection(payload)
            self.verifier.verify_otlp_trace(canonical)
            if self.file_exporter is not None:
                self.file_exporter.export(
                    "traces",
                    {
                        "metadata": {"visibility": {"mode": "public", "exported": True}},
                        "safety_metadata": {"privacy_mode": "public"},
                        **safe,
                    },
                )
            if self.transport is not None:
                self.transport(canonical)
            output.append(canonical)
        return output


__all__ = ["OTLPTracesExporter"]
