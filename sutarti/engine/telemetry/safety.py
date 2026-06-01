from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Any

from .errors import TelemetrySafetyError


def stable_timestamp_from_logical_time(logical_time: int) -> str:
    if not isinstance(logical_time, int) or logical_time < 0:
        raise TelemetrySafetyError(
            code="E-SUT-TEL-SAFETY-TIME",
            message="logical_time must be non-negative integer",
            details={"logical_time": logical_time},
        )
    epoch = datetime(2026, 1, 1, 0, 0, 0, tzinfo=timezone.utc)
    return (epoch + timedelta(seconds=logical_time)).isoformat().replace("+00:00", "Z")


@dataclass(slots=True)
class TelemetrySafetyPolicy:
    redacted_fields: frozenset[str] = frozenset(
        {
            "payload",
            "private",
            "secret",
            "token",
            "password",
            "signature",
            "claim_hash",
            "raw_endpoint",
            "socket_fd",
            "tcp_session_id",
            "hop_trace",
        }
    )
    blocked_substrings: tuple[str, ...] = (
        "private",
        "secret",
        "password",
        "token",
        "key",
    )
    allowed_visibility_modes: frozenset[str] = frozenset({"public", "explicit_export"})
    redaction_token: str = "[redacted]"
    dropped_events: list[dict[str, Any]] = field(default_factory=list)

    def enforce_event_safety(
        self,
        event: dict[str, Any],
        *,
        metadata: dict[str, Any] | None,
        safety_metadata: dict[str, Any] | None,
    ) -> dict[str, Any]:
        if not isinstance(event, dict):
            raise TelemetrySafetyError(
                code="E-SUT-TEL-SAFETY-METADATA",
                message="telemetry event must be a mapping",
            )
        visibility = self._resolve_visibility(metadata, safety_metadata)
        if visibility["mode"] not in self.allowed_visibility_modes or not visibility["exported"]:
            self._record_drop("E-SUT-TEL-SAFETY-PRIVACY", "unsafe private telemetry event dropped")
            raise TelemetrySafetyError(
                code="E-SUT-TEL-SAFETY-PRIVACY",
                message="telemetry event violates privacy/export policy",
                details=visibility,
            )
        return self._redact_mapping(event)

    def enforce_metric_labels(self, labels: dict[str, str]) -> dict[str, str]:
        if not isinstance(labels, dict):
            raise TelemetrySafetyError(
                code="E-SUT-TEL-SAFETY-METADATA",
                message="metric labels must be a mapping",
            )
        output: dict[str, str] = {}
        for key in sorted(labels.keys()):
            value = labels[key]
            if not isinstance(value, str):
                raise TelemetrySafetyError(
                    code="E-SUT-TEL-SAFETY-METADATA",
                    message="metric label values must be strings",
                    details={"label": key},
                )
            lowered_key = key.lower()
            if lowered_key in self.redacted_fields or any(fragment in lowered_key for fragment in self.blocked_substrings):
                output[str(key)] = self.redaction_token
                continue
            lowered_value = value.lower()
            if any(fragment in lowered_value for fragment in self.blocked_substrings):
                output[str(key)] = self.redaction_token
                continue
            output[str(key)] = value
        return output

    def enforce_span_attributes(self, attributes: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(attributes, dict):
            raise TelemetrySafetyError(
                code="E-SUT-TEL-SAFETY-METADATA",
                message="span attributes must be a mapping",
            )
        return self._redact_mapping(attributes)

    def _resolve_visibility(
        self,
        metadata: dict[str, Any] | None,
        safety_metadata: dict[str, Any] | None,
    ) -> dict[str, Any]:
        visibility = {}
        if isinstance(metadata, dict):
            raw = metadata.get("visibility", {})
            if isinstance(raw, dict):
                visibility.update(raw)
        if isinstance(safety_metadata, dict):
            mode = safety_metadata.get("privacy_mode")
            if mode is not None:
                visibility["mode"] = mode
        mode = str(visibility.get("mode", "private"))
        exported = bool(visibility.get("exported", mode in {"public", "explicit_export"}))
        return {
            "mode": mode,
            "exported": exported,
        }

    def _redact_mapping(self, value: dict[str, Any]) -> dict[str, Any]:
        output: dict[str, Any] = {}
        for key in sorted(value.keys()):
            item = value[key]
            lowered_key = str(key).lower()
            if lowered_key in self.redacted_fields or any(fragment in lowered_key for fragment in self.blocked_substrings):
                output[str(key)] = self.redaction_token
                continue
            if isinstance(item, dict):
                output[str(key)] = self._redact_mapping(item)
                continue
            if isinstance(item, list):
                output[str(key)] = [self._redact_value(entry) for entry in item]
                continue
            output[str(key)] = self._redact_value(item)
        return output

    def _redact_value(self, value: Any) -> Any:
        if isinstance(value, dict):
            return self._redact_mapping(value)
        if isinstance(value, list):
            return [self._redact_value(item) for item in value]
        if value is None or isinstance(value, (bool, int, float, str)):
            text = str(value).lower() if isinstance(value, str) else ""
            if text and any(fragment in text for fragment in self.blocked_substrings):
                return self.redaction_token
            return value
        return str(value)

    def _record_drop(self, code: str, message: str) -> None:
        self.dropped_events.append({"code": code, "message": message})


__all__ = ["TelemetrySafetyPolicy", "stable_timestamp_from_logical_time"]
