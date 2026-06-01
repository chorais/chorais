from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from .errors import TelemetryVerificationError

_LOG_LEVELS = frozenset({"DEBUG", "INFO", "WARN", "ERROR"})
_SUBSYSTEMS = frozenset(
    {
        "registry",
        "communication",
        "sync",
        "substrate",
        "execution",
        "engine",
        "local-service",
        "distributed-service",
        "telemetry",
    }
)
_METRIC_NAME_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")
_LABEL_NAME_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")
_OTEL_ID_PATTERN = re.compile(r"^[0-9a-f]{16}$|^[0-9a-f]{32}$")


@dataclass(slots=True)
class TelemetryVerifier:
    def verify_log_envelope(self, event: dict[str, Any]) -> None:
        required = (
            "log_id",
            "timestamp",
            "logical_time",
            "level",
            "message",
            "subsystem",
            "correlation_ids",
            "metadata",
        )
        missing = [key for key in required if key not in event]
        if missing:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-LOG",
                message="log envelope is missing required fields",
                details={"missing": missing},
            )
        if str(event["level"]) not in _LOG_LEVELS:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-LOG",
                message="unsupported log level",
                details={"level": event["level"]},
            )
        if str(event["subsystem"]) not in _SUBSYSTEMS:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-LOG",
                message="unsupported telemetry subsystem",
                details={"subsystem": event["subsystem"]},
            )
        if not isinstance(event.get("logical_time"), int) or int(event["logical_time"]) < 0:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-LOG",
                message="logical_time must be non-negative integer",
            )
        self.verify_correlation_ids(event.get("correlation_ids", {}))

    def verify_metric_structure(self, name: str, labels: dict[str, str]) -> None:
        if not _METRIC_NAME_PATTERN.match(name):
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-METRIC",
                message="metric name is invalid",
                details={"name": name},
            )
        if not isinstance(labels, dict):
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-METRIC",
                message="metric labels must be a mapping",
            )
        for key, value in labels.items():
            if not _LABEL_NAME_PATTERN.match(str(key)):
                raise TelemetryVerificationError(
                    code="E-SUT-TEL-VERIFY-METRIC",
                    message="metric label name is invalid",
                    details={"label": key},
                )
            if not isinstance(value, str):
                raise TelemetryVerificationError(
                    code="E-SUT-TEL-VERIFY-METRIC",
                    message="metric label values must be strings",
                    details={"label": key},
                )

    def verify_span_structure(self, span: dict[str, Any]) -> None:
        required = (
            "trace_id",
            "span_id",
            "parent_span_id",
            "name",
            "subsystem",
            "start_time",
            "end_time",
            "logical_time",
            "attributes",
        )
        missing = [key for key in required if key not in span]
        if missing:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-TRACE",
                message="span structure is incomplete",
                details={"missing": missing},
            )
        self.verify_trace_id(str(span.get("trace_id", "")))
        self.verify_span_id(str(span.get("span_id", "")))
        parent_span_id = str(span.get("parent_span_id", ""))
        if parent_span_id and parent_span_id != "root":
            self.verify_span_id(parent_span_id)
        if not isinstance(span.get("attributes"), dict):
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-TRACE",
                message="span attributes must be a mapping",
            )

    def verify_trace_id(self, trace_id: str) -> None:
        if not _OTEL_ID_PATTERN.match(trace_id) or len(trace_id) != 32:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-TRACE",
                message="trace_id must be 32 hex chars",
                details={"trace_id": trace_id},
            )

    def verify_span_id(self, span_id: str) -> None:
        if not _OTEL_ID_PATTERN.match(span_id) or len(span_id) != 16:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-TRACE",
                message="span_id must be 16 hex chars",
                details={"span_id": span_id},
            )

    def verify_correlation_ids(self, correlation_ids: dict[str, Any]) -> None:
        if not isinstance(correlation_ids, dict):
            raise TelemetryVerificationError(
                code="E-SUT-TEL-VERIFY-CORRELATION",
                message="correlation_ids must be a mapping",
            )
        trace_id = correlation_ids.get("trace_id")
        if trace_id is not None and trace_id != "":
            self.verify_trace_id(str(trace_id))
        span_id = correlation_ids.get("span_id")
        if span_id is not None and span_id != "":
            self.verify_span_id(str(span_id))


__all__ = ["TelemetryVerifier"]
