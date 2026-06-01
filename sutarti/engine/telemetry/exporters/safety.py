from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..errors import TelemetrySafetyError
from ..safety import TelemetrySafetyPolicy


@dataclass(slots=True)
class ExporterSafetyPolicy:
    telemetry_safety: TelemetrySafetyPolicy = field(default_factory=TelemetrySafetyPolicy)

    def sanitize_record(self, kind: str, record: dict[str, Any]) -> dict[str, Any]:
        if kind not in {"logs", "metrics", "traces"}:
            raise TelemetrySafetyError(
                code="E-SUT-TEL-EXP-SAFETY-METADATA",
                message="unsupported exporter record kind",
                details={"kind": kind},
            )
        if not isinstance(record, dict):
            raise TelemetrySafetyError(
                code="E-SUT-TEL-EXP-SAFETY-METADATA",
                message="exporter record must be a mapping",
            )
        metadata = record.get("metadata", {}) if isinstance(record.get("metadata", {}), dict) else {}
        safety_metadata = record.get("safety_metadata", {}) if isinstance(record.get("safety_metadata", {}), dict) else {}
        visibility = metadata.get("visibility", {}) if isinstance(metadata, dict) else {}
        if not isinstance(visibility, dict):
            raise TelemetrySafetyError(
                code="E-SUT-TEL-EXP-SAFETY-METADATA",
                message="visibility metadata must be a mapping",
            )
        mode = str(visibility.get("mode", safety_metadata.get("privacy_mode", "private")))
        exported = bool(visibility.get("exported", mode in {"public", "explicit_export"}))
        if mode not in {"public", "explicit_export"} or not exported:
            raise TelemetrySafetyError(
                code="E-SUT-TEL-EXP-SAFETY-PRIVACY",
                message="unsafe telemetry export attempt blocked",
                details={"mode": mode, "exported": exported},
            )
        return self.telemetry_safety._redact_mapping(record)

    def sanitize_labels(self, labels: dict[str, str]) -> dict[str, str]:
        return self.telemetry_safety.enforce_metric_labels(labels)


__all__ = ["ExporterSafetyPolicy"]
