from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ...communication.serializer import CanonicalSerializer
from ..errors import TelemetryExportError
from ..governance.retention import TelemetryRetentionGovernance
from .safety import ExporterSafetyPolicy
from .verification import ExporterVerifier


@dataclass(slots=True)
class FileTelemetryExporter:
    base_dir: str
    file_format: str = "jsonl"
    rotate_every: int = 1000
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    safety: ExporterSafetyPolicy = field(default_factory=ExporterSafetyPolicy)
    verifier: ExporterVerifier = field(default_factory=ExporterVerifier)
    retention: TelemetryRetentionGovernance = field(default_factory=TelemetryRetentionGovernance)
    line_counts: dict[str, int] = field(default_factory=lambda: {"logs": 0, "metrics": 0, "traces": 0})

    def __post_init__(self) -> None:
        if self.file_format not in {"jsonl", "ndjson"}:
            raise TelemetryExportError(
                code="E-SUT-TEL-EXP-FILE-CONFIG",
                message="unsupported file exporter format",
                details={"file_format": self.file_format},
            )
        self.retention.rotate_every = int(self.rotate_every)
        self.retention.validate_config()
        Path(self.base_dir).mkdir(parents=True, exist_ok=True)

    def export(self, kind: str, record: dict[str, Any]) -> str:
        safe = self.safety.sanitize_record(kind, record)
        canonical = self.serializer.canonical_projection(safe)
        line = json.dumps(canonical, sort_keys=True, separators=(",", ":"))
        self.verifier.verify_file_line(line)
        file_path = self._current_path(kind)
        try:
            with file_path.open("a", encoding="utf-8") as handle:
                handle.write(line + "\n")
        except Exception as exc:
            raise TelemetryExportError(
                code="E-SUT-TEL-EXP-FILE-WRITE",
                message="failed writing telemetry export line",
                details={"path": str(file_path)},
            ) from exc
        self.line_counts[kind] = int(self.line_counts.get(kind, 0)) + 1
        return str(file_path)

    def _current_path(self, kind: str) -> Path:
        if kind not in {"logs", "metrics", "traces"}:
            raise TelemetryExportError(
                code="E-SUT-TEL-EXP-FILE-CONFIG",
                message="unsupported export stream kind",
                details={"kind": kind},
            )
        sequence = int(self.line_counts.get(kind, 0)) // int(self.retention.rotate_every)
        filename = self.retention.rotation_filename(kind=kind, sequence=sequence, file_format=self.file_format)
        return Path(self.base_dir) / filename


__all__ = ["FileTelemetryExporter"]
