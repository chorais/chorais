from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..errors import TelemetryError


@dataclass(slots=True)
class TelemetrySchemaGovernance:
    allowed_log_attributes: frozenset[str] = field(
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
                "log_id",
            }
        )
    )
    allowed_metric_label_keys: frozenset[str] = field(
        default_factory=lambda: frozenset(
            {
                "subsystem",
                "operation",
                "route_name",
                "status",
                "mode",
                "kind",
                "family",
                "remote_instance_id",
            }
        )
    )
    allowed_trace_attributes: frozenset[str] = field(
        default_factory=lambda: frozenset(
            {
                "execution_id",
                "envelope_id",
                "sync_message_id",
                "route_name",
                "remote_instance_id",
                "lineage_depth",
                "lineage_parent",
                "outcome",
                "subsystem",
                "operation",
            }
        )
    )
    correlation_attribute_keys: frozenset[str] = field(
        default_factory=lambda: frozenset(
            {
                "execution_id",
                "envelope_id",
                "trace_id",
                "span_id",
                "sync_message_id",
            }
        )
    )
    allowed_visibility_modes: frozenset[str] = field(default_factory=lambda: frozenset({"public", "explicit_export"}))

    def validate_log_schema(self, event: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(event, dict):
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SCHEMA",
                message="log event must be a mapping",
            )
        unknown = sorted(set(event.keys()) - set(self.allowed_log_attributes))
        if unknown:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SCHEMA",
                message="log event contains unsupported attributes",
                details={"attributes": unknown},
            )
        logical_time = event.get("logical_time")
        if not isinstance(logical_time, int) or logical_time < 0:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SCHEMA",
                message="logical_time must be non-negative integer",
            )
        correlation_ids = event.get("correlation_ids", {})
        self.validate_correlation_attributes(correlation_ids)
        self.validate_visibility(event.get("metadata", {}))
        return {str(key): event[key] for key in sorted(event.keys())}

    def validate_metric_labels(self, labels: dict[str, str]) -> dict[str, str]:
        if not isinstance(labels, dict):
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SCHEMA",
                message="metric labels must be a mapping",
            )
        unknown = sorted(set(labels.keys()) - set(self.allowed_metric_label_keys))
        if unknown:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SCHEMA",
                message="metric labels contain unsupported keys",
                details={"labels": unknown},
            )
        canonical: dict[str, str] = {}
        for key in sorted(labels.keys()):
            value = labels[key]
            if not isinstance(value, str):
                raise TelemetryError(
                    code="E-SUT-TEL-GOV-SCHEMA",
                    message="metric label values must be strings",
                    details={"label": key},
                )
            canonical[str(key)] = value
        return canonical

    def validate_trace_attributes(self, attributes: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(attributes, dict):
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SCHEMA",
                message="trace attributes must be a mapping",
            )
        unknown = sorted(set(attributes.keys()) - set(self.allowed_trace_attributes))
        if unknown:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SCHEMA",
                message="trace attributes contain unsupported keys",
                details={"attributes": unknown},
            )
        return {str(key): attributes[key] for key in sorted(attributes.keys())}

    def validate_correlation_attributes(self, correlation_ids: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(correlation_ids, dict):
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SCHEMA",
                message="correlation_ids must be a mapping",
            )
        unknown = sorted(set(correlation_ids.keys()) - set(self.correlation_attribute_keys))
        if unknown:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SCHEMA",
                message="correlation_ids contain unsupported keys",
                details={"attributes": unknown},
            )
        return {str(key): correlation_ids[key] for key in sorted(correlation_ids.keys())}

    def validate_visibility(self, metadata: dict[str, Any]) -> dict[str, Any]:
        raw = metadata if isinstance(metadata, dict) else {}
        visibility = raw.get("visibility", {}) if isinstance(raw.get("visibility", {}), dict) else {}
        mode = str(visibility.get("mode", "public"))
        exported = bool(visibility.get("exported", True))
        if mode not in self.allowed_visibility_modes or not exported:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SCHEMA",
                message="visibility violates export policy",
                details={"mode": mode, "exported": exported},
            )
        return {"mode": mode, "exported": exported}


__all__ = ["TelemetrySchemaGovernance"]
