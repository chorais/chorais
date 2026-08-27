from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Any

from .correlation import CorrelationRegistry
from .exporters import (
    ExportGovernance,
    InProcessExporter,
    OTLPLogsExporter,
    OTLPMetricsExporter,
    OTLPTracesExporter,
    PrometheusOpenMetricsExporter,
)
from .governance import TelemetryGovernanceEnforcer, TelemetryGovernanceVerifier
from .logging import StructuredLogger
from .metrics import DeterministicMetrics
from .tracing import DeterministicTracer


@dataclass(slots=True)
class TelemetryRuntime:
    logger: StructuredLogger = field(default_factory=StructuredLogger)
    metrics: DeterministicMetrics = field(default_factory=DeterministicMetrics)
    tracer: DeterministicTracer = field(default_factory=DeterministicTracer)
    correlation: CorrelationRegistry = field(default_factory=CorrelationRegistry)
    enabled: bool = True
    level: str = "INFO"
    sampling_rate: float = 1.0
    internal_errors: list[dict[str, str]] = field(default_factory=list)
    inprocess_exporter: InProcessExporter = field(default_factory=InProcessExporter)
    otlp_logs_exporter: OTLPLogsExporter = field(default_factory=OTLPLogsExporter)
    otlp_metrics_exporter: OTLPMetricsExporter = field(default_factory=OTLPMetricsExporter)
    otlp_traces_exporter: OTLPTracesExporter = field(default_factory=OTLPTracesExporter)
    prometheus_exporter: PrometheusOpenMetricsExporter = field(default_factory=PrometheusOpenMetricsExporter)
    export_governance: ExportGovernance = field(default_factory=ExportGovernance)
    governance_enforcer: TelemetryGovernanceEnforcer = field(default_factory=TelemetryGovernanceEnforcer)
    governance_verifier: TelemetryGovernanceVerifier = field(default_factory=TelemetryGovernanceVerifier)

    def __post_init__(self) -> None:
        self._wire_exporters()

    def configure(self, metadata: dict[str, Any] | None = None) -> None:
        config = metadata or {}
        telemetry_cfg = config.get("telemetry", {}) if isinstance(config, dict) else {}
        if isinstance(telemetry_cfg, dict):
            self.enabled = bool(telemetry_cfg.get("enabled", self.enabled))
            self.level = str(telemetry_cfg.get("level", self.level)).upper()
            self.sampling_rate = float(telemetry_cfg.get("sampling_rate", self.sampling_rate))
            self.export_governance.sample_rate = self.sampling_rate
            self.prometheus_exporter.enable_distributed_exposure = bool(telemetry_cfg.get("allow_distributed_metrics", False))
            governance_cfg = telemetry_cfg.get("governance", {}) if isinstance(telemetry_cfg.get("governance", {}), dict) else {}
            sampling_mode = str(governance_cfg.get("sampling_mode", "always"))
            numerator = int(governance_cfg.get("sampling_rate_numerator", 1))
            denominator = int(governance_cfg.get("sampling_rate_denominator", 1))
            self.governance_enforcer.sampling.configure(
                mode=sampling_mode,  # type: ignore[arg-type]
                rate_numerator=numerator,
                rate_denominator=denominator,
            )
            if sampling_mode == "always":
                self.export_governance.sample_rate = 1.0
            elif sampling_mode == "never":
                self.export_governance.sample_rate = 0.0
            elif denominator > 0:
                self.export_governance.sample_rate = float(numerator) / float(denominator)

    def emit_log(
        self,
        *,
        level: str,
        message: str,
        subsystem: str,
        operation: str,
        logical_time: int,
        metadata: dict[str, Any] | None = None,
        safety_metadata: dict[str, Any] | None = None,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        lineage: dict[str, Any] | None = None,
        sync_message_id: str | None = None,
    ) -> dict[str, Any] | None:
        if not self.enabled:
            return None
        try:
            governed = self.governance_enforcer.enforce_log_event(
                level=level,
                message=message,
                subsystem=subsystem,
                operation=operation,
                logical_time=logical_time,
                metadata=metadata,
                safety_metadata=safety_metadata,
                execution_id=execution_id,
                envelope_id=envelope_id,
                lineage=lineage,
                sync_message_id=sync_message_id,
            )
            if governed is None:
                return None
            emitted = self.logger.emit(
                level=str(governed["level"]),
                message=str(governed["message"]),
                subsystem=str(governed["subsystem"]),
                operation=str(governed["operation"]),
                logical_time=int(governed["logical_time"]),
                metadata=governed.get("metadata") if isinstance(governed.get("metadata"), dict) else {},
                safety_metadata=governed.get("safety_metadata") if isinstance(governed.get("safety_metadata"), dict) else {},
                execution_id=str(governed["execution_id"]) if governed.get("execution_id") is not None else None,
                envelope_id=str(governed["envelope_id"]) if governed.get("envelope_id") is not None else None,
                lineage=governed.get("lineage") if isinstance(governed.get("lineage"), dict) else {},
                sync_message_id=str(governed["sync_message_id"]) if governed.get("sync_message_id") is not None else None,
            )
            self.governance_verifier.verify_log_governance(emitted)
            return emitted
        except Exception as exc:
            self.internal_errors.append({"operation": operation, "error": str(exc)})
            return None

    def start_span(
        self,
        *,
        name: str,
        subsystem: str,
        operation: str,
        logical_time: int,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        parent_span_id: str | None = None,
        attributes: dict[str, Any] | None = None,
        lineage: dict[str, Any] | None = None,
        sync_message_id: str | None = None,
    ) -> dict[str, Any] | None:
        if not self.enabled:
            return None
        try:
            governed = self.governance_enforcer.enforce_trace_event(
                name=name,
                subsystem=subsystem,
                operation=operation,
                logical_time=logical_time,
                execution_id=execution_id,
                envelope_id=envelope_id,
                attributes=attributes,
                lineage=lineage,
                sync_message_id=sync_message_id,
            )
            if governed is None:
                return None
            span = self.tracer.start_span(
                name=str(governed["name"]),
                subsystem=str(governed["subsystem"]),
                operation=str(governed["operation"]),
                logical_time=int(governed["logical_time"]),
                execution_id=str(governed["execution_id"]) if governed.get("execution_id") is not None else None,
                envelope_id=str(governed["envelope_id"]) if governed.get("envelope_id") is not None else None,
                parent_span_id=parent_span_id,
                attributes=governed.get("attributes") if isinstance(governed.get("attributes"), dict) else {},
                lineage=governed.get("lineage") if isinstance(governed.get("lineage"), dict) else {},
                sync_message_id=str(governed["sync_message_id"]) if governed.get("sync_message_id") is not None else None,
            )
            self.governance_verifier.verify_trace_governance(name=span["name"], attributes=span.get("attributes", {}))
            return span
        except Exception as exc:
            self.internal_errors.append({"operation": operation, "error": str(exc)})
            return None

    def end_span(self, *, span_id: str, logical_time: int, attributes: dict[str, Any] | None = None) -> dict[str, Any] | None:
        if not self.enabled:
            return None
        try:
            return self.tracer.end_span(span_id=span_id, logical_time=logical_time, attributes=attributes)
        except Exception as exc:
            self.internal_errors.append({"operation": "end_span", "error": str(exc)})
            return None

    def increment_counter(self, name: str, value: float = 1.0, *, labels: dict[str, str] | None = None) -> float | None:
        if not self.enabled:
            return None
        try:
            governed = self.governance_enforcer.enforce_metric_event(name=name, value=value, labels=labels)
            if governed is None:
                return None
            metric_name, metric_value, metric_labels = governed
            result = self.metrics.increment_counter(metric_name, metric_value, labels=metric_labels)
            self.governance_verifier.verify_metric_governance(name=metric_name, labels=metric_labels)
            return result
        except Exception as exc:
            self.internal_errors.append({"operation": f"metric:{name}", "error": str(exc)})
            return None

    def emit_scena_event(
        self,
        *,
        message: str,
        operation: str,
        logical_time: int,
        level: str = "INFO",
        metadata: dict[str, Any] | None = None,
        safety_metadata: dict[str, Any] | None = None,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        lineage: dict[str, Any] | None = None,
    ) -> dict[str, Any] | None:
        return self.emit_log(
            level=level,
            message=message,
            subsystem="execution",
            operation=operation,
            logical_time=int(logical_time),
            metadata=metadata or {"visibility": {"mode": "public", "exported": True}},
            safety_metadata=safety_metadata or {"privacy_mode": "public"},
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )

    def emit_ir_event(
        self,
        *,
        message: str,
        operation: str,
        logical_time: int,
        level: str = "INFO",
        metadata: dict[str, Any] | None = None,
        safety_metadata: dict[str, Any] | None = None,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        lineage: dict[str, Any] | None = None,
    ) -> dict[str, Any] | None:
        return self.emit_log(
            level=level,
            message=message,
            subsystem="execution",
            operation=operation,
            logical_time=int(logical_time),
            metadata=metadata or {"visibility": {"mode": "public", "exported": True}},
            safety_metadata=safety_metadata or {"privacy_mode": "public"},
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )

    def emit_persona_scena_event(
        self,
        *,
        message: str,
        operation: str,
        logical_time: int,
        level: str = "INFO",
        metadata: dict[str, Any] | None = None,
        safety_metadata: dict[str, Any] | None = None,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        lineage: dict[str, Any] | None = None,
    ) -> dict[str, Any] | None:
        return self.emit_log(
            level=level,
            message=message,
            subsystem="execution",
            operation=operation,
            logical_time=int(logical_time),
            metadata=metadata or {"visibility": {"mode": "public", "exported": True}},
            safety_metadata=safety_metadata or {"privacy_mode": "public"},
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )

    def emit_scena_ir_event(
        self,
        *,
        message: str,
        operation: str,
        logical_time: int,
        level: str = "INFO",
        metadata: dict[str, Any] | None = None,
        safety_metadata: dict[str, Any] | None = None,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        lineage: dict[str, Any] | None = None,
    ) -> dict[str, Any] | None:
        return self.emit_log(
            level=level,
            message=message,
            subsystem="execution",
            operation=operation,
            logical_time=int(logical_time),
            metadata=metadata or {"visibility": {"mode": "public", "exported": True}},
            safety_metadata=safety_metadata or {"privacy_mode": "public"},
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )

    def emit_cluster_event(
        self,
        *,
        message: str,
        operation: str,
        logical_time: int,
        level: str = "INFO",
        metadata: dict[str, Any] | None = None,
        safety_metadata: dict[str, Any] | None = None,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        lineage: dict[str, Any] | None = None,
    ) -> dict[str, Any] | None:
        return self.emit_log(
            level=level,
            message=message,
            subsystem="execution",
            operation=operation,
            logical_time=int(logical_time),
            metadata=metadata or {"visibility": {"mode": "public", "exported": True}},
            safety_metadata=safety_metadata or {"privacy_mode": "public"},
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )

    def emit_delegation_attempt(
        self,
        *,
        operation: str,
        logical_time: int,
        component: str,
        mode: str,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        lineage: dict[str, Any] | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any] | None:
        correlation_ids = self.correlation.correlation_ids(
            subsystem="delegation",
            operation=operation,
            logical_time=int(logical_time),
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )
        meta = {
            "component": component,
            "mode": mode,
            "event": "delegation.attempt",
            "correlation": correlation_ids,
            "visibility": {"mode": "public", "exported": True},
        }
        if isinstance(metadata, dict):
            meta.update(metadata)
        return self.emit_log(
            level="INFO",
            message="delegation attempt",
            subsystem="delegation",
            operation="delegation.attempt",
            logical_time=int(logical_time),
            metadata=meta,
            safety_metadata={"privacy_mode": "public"},
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )

    def emit_delegation_success(
        self,
        *,
        operation: str,
        logical_time: int,
        component: str,
        mode: str,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        lineage: dict[str, Any] | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any] | None:
        correlation_ids = self.correlation.correlation_ids(
            subsystem="delegation",
            operation=operation,
            logical_time=int(logical_time),
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )
        meta = {
            "component": component,
            "mode": mode,
            "event": "delegation.success",
            "correlation": correlation_ids,
            "visibility": {"mode": "public", "exported": True},
        }
        if isinstance(metadata, dict):
            meta.update(metadata)
        return self.emit_log(
            level="INFO",
            message="delegation success",
            subsystem="delegation",
            operation="delegation.success",
            logical_time=int(logical_time),
            metadata=meta,
            safety_metadata={"privacy_mode": "public"},
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )

    def emit_delegation_failure(
        self,
        *,
        operation: str,
        logical_time: int,
        component: str,
        mode: str,
        error: str,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        lineage: dict[str, Any] | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any] | None:
        correlation_ids = self.correlation.correlation_ids(
            subsystem="delegation",
            operation=operation,
            logical_time=int(logical_time),
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )
        meta = {
            "component": component,
            "mode": mode,
            "error": "redacted",
            "error_digest": hashlib.sha256(str(error).encode("utf-8")).hexdigest()[:16],
            "event": "delegation.failure",
            "correlation": correlation_ids,
            "visibility": {"mode": "public", "exported": True},
        }
        if isinstance(metadata, dict):
            meta.update(metadata)
        return self.emit_log(
            level="ERROR",
            message="delegation failure",
            subsystem="delegation",
            operation="delegation.failure",
            logical_time=int(logical_time),
            metadata=meta,
            safety_metadata={"privacy_mode": "public"},
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )

    def emit_governance_delegation_failure(self, *, logical_time: int, error: str, metadata: dict[str, Any] | None = None) -> dict[str, Any] | None:
        return self.emit_delegation_failure(
            operation="governance.delegation.failure",
            logical_time=int(logical_time),
            component="governance",
            mode="strict",
            error=error,
            metadata={**(metadata or {}), "event": "governance.delegation.failure"},
        )

    def emit_identity_delegation_failure(self, *, logical_time: int, error: str, metadata: dict[str, Any] | None = None) -> dict[str, Any] | None:
        return self.emit_delegation_failure(
            operation="identity.delegation.failure",
            logical_time=int(logical_time),
            component="identity",
            mode="strict",
            error=error,
            metadata={**(metadata or {}), "event": "identity.delegation.failure"},
        )

    def emit_replay_delegation_failure(self, *, logical_time: int, error: str, metadata: dict[str, Any] | None = None) -> dict[str, Any] | None:
        return self.emit_delegation_failure(
            operation="replay.delegation.failure",
            logical_time=int(logical_time),
            component="replay",
            mode="strict",
            error=error,
            metadata={**(metadata or {}), "event": "replay.delegation.failure"},
        )

    def _wire_exporters(self) -> None:
        self.export_governance.inprocess_exporter = self.inprocess_exporter
        self.export_governance.otlp_logs_exporter = self.otlp_logs_exporter
        self.export_governance.otlp_metrics_exporter = self.otlp_metrics_exporter
        self.export_governance.otlp_traces_exporter = self.otlp_traces_exporter
        self.logger.export_governance = self.export_governance
        self.metrics.export_governance = self.export_governance
        self.tracer.export_governance = self.export_governance


__all__ = ["TelemetryRuntime"]
