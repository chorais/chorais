from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ...communication.signer import CanonicalSigner
from ..errors import TelemetryExportError
from .inprocess import InProcessExporter
from .safety import ExporterSafetyPolicy


@dataclass(slots=True)
class ExportGovernance:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    safety: ExporterSafetyPolicy = field(default_factory=ExporterSafetyPolicy)
    inprocess_exporter: InProcessExporter | None = None
    file_exporter: Any | None = None
    otlp_logs_exporter: Any | None = None
    otlp_metrics_exporter: Any | None = None
    otlp_traces_exporter: Any | None = None
    sample_rate: float = 1.0
    level_allowlist: tuple[str, ...] = ("DEBUG", "INFO", "WARN", "ERROR")
    route_table: dict[str, tuple[str, ...]] = field(
        default_factory=lambda: {
            "logs": ("inprocess", "otlp_logs", "file"),
            "metrics": ("inprocess", "otlp_metrics", "file"),
            "traces": ("inprocess", "otlp_traces", "file"),
        }
    )

    def should_export(self, kind: str, record: dict[str, Any]) -> bool:
        if not (0.0 <= float(self.sample_rate) <= 1.0):
            raise TelemetryExportError(
                code="E-SUT-TEL-EXP-GOVERNANCE",
                message="sample_rate must be between 0 and 1",
            )
        if kind == "logs":
            level = str(record.get("level", "INFO"))
            if level not in self.level_allowlist:
                return False
        if self.sample_rate == 1.0:
            return True
        digest = self.signer.canonical_hash({"kind": kind, "record": record}, apply_redaction=False)
        threshold = int(self.sample_rate * 0xFFFFFFFF)
        value = int(digest[:8], 16)
        return value <= threshold

    def route_and_export(self, kind: str, record: dict[str, Any]) -> None:
        safe = self.safety.sanitize_record(kind, record)
        if not self.should_export(kind, safe):
            return
        targets = self.route_table.get(kind, ())
        for target in targets:
            if target == "inprocess" and self.inprocess_exporter is not None:
                self.inprocess_exporter.export(kind, safe)
            elif target == "file" and self.file_exporter is not None:
                self.file_exporter.export(kind, safe)
            elif target == "otlp_logs" and kind == "logs" and self.otlp_logs_exporter is not None:
                self.otlp_logs_exporter.export([safe])
            elif target == "otlp_metrics" and kind == "metrics" and self.otlp_metrics_exporter is not None:
                self.otlp_metrics_exporter.export(safe)
            elif target == "otlp_traces" and kind == "traces" and self.otlp_traces_exporter is not None:
                self.otlp_traces_exporter.export([safe])


__all__ = ["ExportGovernance"]
