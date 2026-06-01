from __future__ import annotations

import re
from dataclasses import dataclass, field

from ..errors import TelemetryError


@dataclass(slots=True)
class TelemetryNamingGovernance:
    log_event_type_pattern: re.Pattern[str] = re.compile(r"^[a-z][a-z0-9_]*$")
    metric_name_pattern: re.Pattern[str] = re.compile(r"^sutarti_[a-z0-9_]+$")
    metric_label_key_pattern: re.Pattern[str] = re.compile(r"^[a-z][a-z0-9_]*$")
    span_name_pattern: re.Pattern[str] = re.compile(r"^[a-z][a-z0-9_.-]*$")
    nondeterministic_tokens: tuple[str, ...] = (
        "{",
        "}",
        "${",
        "%",
        "*",
        "rand",
        "random",
        "now",
        "uuid",
    )
    forbidden_label_keys: frozenset[str] = field(default_factory=lambda: frozenset({"timestamp", "nonce", "random", "uuid"}))

    def validate_log_event_type(self, value: str) -> str:
        event_type = str(value)
        self._reject_nondeterministic_name(event_type, subject="log_event_type")
        if not self.log_event_type_pattern.match(event_type):
            raise TelemetryError(
                code="E-SUT-TEL-GOV-NAMING",
                message="log event type is invalid",
                details={"event_type": event_type},
            )
        return event_type

    def validate_metric_name(self, value: str) -> str:
        metric_name = str(value)
        self._reject_nondeterministic_name(metric_name, subject="metric_name")
        if not self.metric_name_pattern.match(metric_name):
            raise TelemetryError(
                code="E-SUT-TEL-GOV-NAMING",
                message="metric name must use canonical sutarti_ prefix",
                details={"metric_name": metric_name},
            )
        return metric_name

    def validate_span_name(self, value: str) -> str:
        span_name = str(value)
        self._reject_nondeterministic_name(span_name, subject="span_name")
        if not self.span_name_pattern.match(span_name):
            raise TelemetryError(
                code="E-SUT-TEL-GOV-NAMING",
                message="span name is invalid",
                details={"span_name": span_name},
            )
        return span_name

    def canonicalize_label_keys(self, labels: dict[str, str] | None) -> dict[str, str]:
        source = labels or {}
        canonical: dict[str, str] = {}
        for raw_key in sorted(source.keys()):
            key = str(raw_key)
            if not self.metric_label_key_pattern.match(key):
                raise TelemetryError(
                    code="E-SUT-TEL-GOV-NAMING",
                    message="metric label key is invalid",
                    details={"label_key": key},
                )
            lowered = key.lower()
            if lowered in self.forbidden_label_keys:
                raise TelemetryError(
                    code="E-SUT-TEL-GOV-NAMING",
                    message="nondeterministic metric label key is forbidden",
                    details={"label_key": key},
                )
            self._reject_nondeterministic_name(key, subject="metric_label_key")
            value = source[raw_key]
            if not isinstance(value, str):
                raise TelemetryError(
                    code="E-SUT-TEL-GOV-NAMING",
                    message="metric label value must be string",
                    details={"label_key": key},
                )
            canonical[key] = value
        return canonical

    def _reject_nondeterministic_name(self, value: str, *, subject: str) -> None:
        lowered = value.lower()
        if not lowered:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-NAMING",
                message="name must be non-empty",
                details={"subject": subject},
            )
        for token in self.nondeterministic_tokens:
            if token in lowered:
                raise TelemetryError(
                    code="E-SUT-TEL-GOV-NAMING",
                    message="name contains nondeterministic token",
                    details={"subject": subject, "token": token, "value": value},
                )


__all__ = ["TelemetryNamingGovernance"]
