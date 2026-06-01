from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..errors import TelemetryError


@dataclass(slots=True)
class TelemetryPrivacyGovernance:
    exportable_fields: frozenset[str] = field(
        default_factory=lambda: frozenset(
            {
                "timestamp",
                "logical_time",
                "level",
                "message",
                "subsystem",
                "operation",
                "correlation_ids",
                "metadata",
                "attributes",
                "name",
                "trace_id",
                "span_id",
                "parent_span_id",
                "start_time",
                "end_time",
                "log_id",
                "family",
                "value",
                "labels",
            }
        )
    )
    private_fields: frozenset[str] = field(
        default_factory=lambda: frozenset(
            {
                "payload",
                "raw_payload",
                "token",
                "password",
                "secret",
                "signature",
                "claim_hash",
                "private",
            }
        )
    )
    redacted_fields: frozenset[str] = field(default_factory=lambda: frozenset({"message", "attributes", "metadata"}))
    dropped_fields: frozenset[str] = field(default_factory=lambda: frozenset({"raw_payload", "payload"}))
    redaction_token: str = "[redacted]"

    def enforce(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TelemetryError(
                code="E-SUT-TEL-GOV-PRIVACY",
                message="telemetry record must be a mapping",
            )
        self._validate_visibility(record.get("metadata", {}))
        sanitized: dict[str, Any] = {}
        for key in sorted(record.keys()):
            normalized = str(key)
            lowered = normalized.lower()
            if lowered in self.dropped_fields:
                continue
            if lowered in self.private_fields:
                raise TelemetryError(
                    code="E-SUT-TEL-GOV-PRIVACY",
                    message="private field cannot be exported",
                    details={"field": normalized},
                )
            if normalized not in self.exportable_fields:
                raise TelemetryError(
                    code="E-SUT-TEL-GOV-PRIVACY",
                    message="field is not exportable by governance policy",
                    details={"field": normalized},
                )
            value = record[key]
            if lowered in self.redacted_fields:
                sanitized[normalized] = self._redact_value(value)
            else:
                sanitized[normalized] = self._sanitize_value(value)
        return sanitized

    def sanitize_dashboard(self, template: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(template, dict):
            raise TelemetryError(
                code="E-SUT-TEL-GOV-PRIVACY",
                message="dashboard template must be a mapping",
            )
        self._scan_for_private_tokens(template)
        return {str(key): template[key] for key in sorted(template.keys())}

    def _validate_visibility(self, metadata: dict[str, Any]) -> None:
        source = metadata if isinstance(metadata, dict) else {}
        visibility = source.get("visibility", {}) if isinstance(source.get("visibility", {}), dict) else {}
        mode = str(visibility.get("mode", "public"))
        exported = bool(visibility.get("exported", True))
        if mode not in {"public", "explicit_export"} or not exported:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-PRIVACY",
                message="record violates privacy/export rules",
                details={"mode": mode, "exported": exported},
            )

    def _scan_for_private_tokens(self, value: Any) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                lowered_key = str(key).lower()
                if lowered_key in self.private_fields:
                    raise TelemetryError(
                        code="E-SUT-TEL-GOV-PRIVACY",
                        message="dashboard contains private field",
                        details={"field": key},
                    )
                self._scan_for_private_tokens(item)
            return
        if isinstance(value, list):
            for item in value:
                self._scan_for_private_tokens(item)
            return
        if isinstance(value, str):
            lowered = value.lower()
            if any(token in lowered for token in self.private_fields):
                raise TelemetryError(
                    code="E-SUT-TEL-GOV-PRIVACY",
                    message="dashboard contains private token",
                    details={"value": value},
                )

    def _sanitize_value(self, value: Any) -> Any:
        if isinstance(value, dict):
            return {str(key): self._sanitize_value(value[key]) for key in sorted(value.keys())}
        if isinstance(value, list):
            return [self._sanitize_value(item) for item in value]
        if isinstance(value, (bool, int, float, str)) or value is None:
            return value
        return str(value)

    def _redact_value(self, value: Any) -> Any:
        if isinstance(value, dict):
            output: dict[str, Any] = {}
            for key in sorted(value.keys()):
                normalized = str(key)
                lowered = normalized.lower()
                if lowered in self.private_fields:
                    output[normalized] = self.redaction_token
                    continue
                output[normalized] = self._redact_value(value[key])
            return output
        if isinstance(value, list):
            return [self._redact_value(item) for item in value]
        if isinstance(value, str):
            lowered = value.lower()
            if any(token in lowered for token in self.private_fields):
                return self.redaction_token
            return value
        if isinstance(value, (bool, int, float)) or value is None:
            return value
        return self.redaction_token


__all__ = ["TelemetryPrivacyGovernance"]
