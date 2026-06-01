from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..errors import TelemetryVerificationError
from .enforcement import TelemetryGovernanceEnforcer
from .retention import TelemetryRetentionGovernance


@dataclass(slots=True)
class TelemetryGovernanceVerifier:
    enforcer: TelemetryGovernanceEnforcer = field(default_factory=TelemetryGovernanceEnforcer)
    retention: TelemetryRetentionGovernance = field(default_factory=TelemetryRetentionGovernance)

    def verify_log_governance(self, event: dict[str, Any]) -> None:
        try:
            self.enforcer.schema.validate_log_schema(event)
            self.enforcer.privacy.enforce(event)
        except Exception as exc:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-GOV-VERIFY",
                message="log governance verification failed",
                details={"error": str(exc)},
            ) from exc

    def verify_metric_governance(self, *, name: str, labels: dict[str, str]) -> None:
        try:
            self.enforcer.naming.validate_metric_name(name)
            canonical = self.enforcer.naming.canonicalize_label_keys(labels)
            self.enforcer.schema.validate_metric_labels(canonical)
        except Exception as exc:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-GOV-VERIFY",
                message="metric governance verification failed",
                details={"error": str(exc), "name": name},
            ) from exc

    def verify_trace_governance(self, *, name: str, attributes: dict[str, Any]) -> None:
        try:
            self.enforcer.naming.validate_span_name(name)
            self.enforcer.schema.validate_trace_attributes(attributes)
        except Exception as exc:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-GOV-VERIFY",
                message="trace governance verification failed",
                details={"error": str(exc), "name": name},
            ) from exc

    def verify_correlation_integrity(self) -> None:
        try:
            for execution_id, trace_id in self.enforcer.correlation.execution_to_trace.items():
                if len(trace_id) != 32:
                    raise ValueError(f"invalid trace_id for execution_id={execution_id}")
            for envelope_id, span_id in self.enforcer.correlation.envelope_to_span.items():
                if len(span_id) != 16:
                    raise ValueError(f"invalid span_id for envelope_id={envelope_id}")
            for sync_message_id, span_id in self.enforcer.correlation.sync_to_span.items():
                if len(span_id) != 16:
                    raise ValueError(f"invalid span_id for sync_message_id={sync_message_id}")
        except Exception as exc:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-GOV-VERIFY",
                message="correlation governance verification failed",
                details={"error": str(exc)},
            ) from exc

    def verify_retention_rules(self) -> None:
        try:
            self.retention.validate_config()
            _ = self.retention.rotation_filename(kind="logs", sequence=0)
            _ = self.retention.archive_name(kind="logs", generation=0)
        except Exception as exc:
            raise TelemetryVerificationError(
                code="E-SUT-TEL-GOV-VERIFY",
                message="retention governance verification failed",
                details={"error": str(exc)},
            ) from exc


__all__ = ["TelemetryGovernanceVerifier"]
