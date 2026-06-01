from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..safety import stable_timestamp_from_logical_time
from .correlation import TelemetryCorrelationGovernance
from .naming import TelemetryNamingGovernance
from .privacy import TelemetryPrivacyGovernance
from .sampling import TelemetrySamplingGovernance
from .schema import TelemetrySchemaGovernance


@dataclass(slots=True)
class TelemetryGovernanceEnforcer:
    naming: TelemetryNamingGovernance = field(default_factory=TelemetryNamingGovernance)
    schema: TelemetrySchemaGovernance = field(default_factory=TelemetrySchemaGovernance)
    sampling: TelemetrySamplingGovernance = field(default_factory=TelemetrySamplingGovernance)
    privacy: TelemetryPrivacyGovernance = field(default_factory=TelemetryPrivacyGovernance)
    correlation: TelemetryCorrelationGovernance = field(default_factory=TelemetryCorrelationGovernance)

    def enforce_log_event(
        self,
        *,
        level: str,
        message: str,
        subsystem: str,
        operation: str,
        logical_time: int,
        metadata: dict[str, Any] | None,
        safety_metadata: dict[str, Any] | None,
        execution_id: str | None,
        envelope_id: str | None,
        lineage: dict[str, Any] | None,
        sync_message_id: str | None,
    ) -> dict[str, Any] | None:
        event_type = self.naming.validate_log_event_type(operation)
        lineage_data = self.correlation.validate_lineage(lineage)
        if execution_id:
            self.correlation.map_execution_to_trace(execution_id, lineage=lineage_data)
        if envelope_id:
            self.correlation.map_envelope_to_span(envelope_id)
        if sync_message_id:
            self.correlation.map_sync_to_span(sync_message_id)

        canonical_metadata = metadata if isinstance(metadata, dict) else {}
        self.schema.validate_visibility(canonical_metadata)

        sample_record = {
            "event_type": event_type,
            "subsystem": subsystem,
            "level": str(level).upper(),
            "logical_time": int(logical_time),
            "metadata": canonical_metadata,
        }
        if not self.sampling.should_sample(kind="logs", record=sample_record):
            return None

        candidate = {
            "timestamp": stable_timestamp_from_logical_time(int(logical_time)),
            "logical_time": int(logical_time),
            "level": str(level).upper(),
            "message": str(message),
            "subsystem": str(subsystem),
            "operation": event_type,
            "correlation_ids": {
                "execution_id": execution_id or "",
                "envelope_id": envelope_id or "",
                "sync_message_id": sync_message_id or "",
            },
            "metadata": canonical_metadata,
        }
        self.schema.validate_log_schema(candidate)
        self.privacy.enforce(
            {
                "timestamp": candidate["timestamp"],
                "logical_time": candidate["logical_time"],
                "level": candidate["level"],
                "message": candidate["message"],
                "subsystem": candidate["subsystem"],
                "operation": candidate["operation"],
                "correlation_ids": candidate["correlation_ids"],
                "metadata": {
                    "visibility": {
                        "mode": str(canonical_metadata.get("visibility", {}).get("mode", "public")),
                        "exported": bool(canonical_metadata.get("visibility", {}).get("exported", True)),
                    }
                },
            }
        )
        return {
            "level": candidate["level"],
            "message": candidate["message"],
            "subsystem": candidate["subsystem"],
            "operation": candidate["operation"],
            "logical_time": candidate["logical_time"],
            "metadata": canonical_metadata,
            "safety_metadata": safety_metadata if isinstance(safety_metadata, dict) else {"privacy_mode": "public"},
            "execution_id": execution_id,
            "envelope_id": envelope_id,
            "lineage": lineage_data,
            "sync_message_id": sync_message_id,
        }

    def enforce_metric_event(self, *, name: str, value: float, labels: dict[str, str] | None) -> tuple[str, float, dict[str, str]] | None:
        metric_name = self.naming.validate_metric_name(name)
        canonical_labels = self.naming.canonicalize_label_keys(labels)
        canonical_labels = self.schema.validate_metric_labels(canonical_labels)
        sample_record = {
            "name": metric_name,
            "value": float(value),
            "labels": canonical_labels,
            "metadata": {"visibility": {"mode": "public", "exported": True}},
        }
        if not self.sampling.should_sample(kind="metrics", record=sample_record):
            return None
        self.privacy.enforce(
            {
                "name": metric_name,
                "value": float(value),
                "labels": canonical_labels,
                "metadata": {"visibility": {"mode": "public", "exported": True}},
            }
        )
        return metric_name, float(value), canonical_labels

    def enforce_trace_event(
        self,
        *,
        name: str,
        subsystem: str,
        operation: str,
        logical_time: int,
        execution_id: str | None,
        envelope_id: str | None,
        attributes: dict[str, Any] | None,
        lineage: dict[str, Any] | None,
        sync_message_id: str | None,
    ) -> dict[str, Any] | None:
        span_name = self.naming.validate_span_name(name)
        event_type = self.naming.validate_log_event_type(operation)
        lineage_data = self.correlation.validate_lineage(lineage)
        if execution_id:
            self.correlation.map_execution_to_trace(execution_id, lineage=lineage_data)
        if envelope_id:
            self.correlation.map_envelope_to_span(envelope_id)
        if sync_message_id:
            self.correlation.map_sync_to_span(sync_message_id)

        canonical_attrs = self.schema.validate_trace_attributes(attributes or {})
        sample_record = {
            "name": span_name,
            "operation": event_type,
            "subsystem": subsystem,
            "logical_time": int(logical_time),
            "attributes": canonical_attrs,
            "metadata": {"visibility": {"mode": "public", "exported": True}},
        }
        if not self.sampling.should_sample(kind="traces", record=sample_record):
            return None
        self.privacy.enforce(
            {
                "name": span_name,
                "subsystem": subsystem,
                "operation": event_type,
                "logical_time": int(logical_time),
                "attributes": canonical_attrs,
                "metadata": {"visibility": {"mode": "public", "exported": True}},
            }
        )
        return {
            "name": span_name,
            "subsystem": str(subsystem),
            "operation": event_type,
            "logical_time": int(logical_time),
            "execution_id": execution_id,
            "envelope_id": envelope_id,
            "attributes": canonical_attrs,
            "lineage": lineage_data,
            "sync_message_id": sync_message_id,
        }


__all__ = ["TelemetryGovernanceEnforcer"]
