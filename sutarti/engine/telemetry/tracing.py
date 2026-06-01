from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..communication.serializer import CanonicalSerializer
from ..communication.signer import CanonicalSigner
from .correlation import CorrelationRegistry
from .errors import TelemetryError
from .safety import TelemetrySafetyPolicy, stable_timestamp_from_logical_time
from .verification import TelemetryVerifier


@dataclass(slots=True)
class DeterministicTracer:
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    safety: TelemetrySafetyPolicy = field(default_factory=TelemetrySafetyPolicy)
    verifier: TelemetryVerifier = field(default_factory=TelemetryVerifier)
    correlation: CorrelationRegistry = field(default_factory=CorrelationRegistry)
    export_governance: Any | None = None
    active_spans: dict[str, dict[str, Any]] = field(default_factory=dict)
    completed_spans: list[dict[str, Any]] = field(default_factory=list)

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
    ) -> dict[str, Any]:
        if not isinstance(name, str) or not name:
            raise TelemetryError(
                code="E-SUT-TEL-TRACE-MALFORMED",
                message="span name must be non-empty string",
            )
        correlation_ids = self.correlation.correlation_ids(
            subsystem=subsystem,
            operation=operation,
            logical_time=logical_time,
            execution_id=execution_id,
            envelope_id=envelope_id,
            sync_message_id=sync_message_id,
            lineage=lineage,
        )
        safe_attrs = self.safety.enforce_span_attributes(attributes or {})
        span = {
            "trace_id": correlation_ids["trace_id"],
            "span_id": correlation_ids["span_id"],
            "parent_span_id": parent_span_id or "root",
            "name": name,
            "subsystem": subsystem,
            "operation": operation,
            "logical_time": int(logical_time),
            "start_time": stable_timestamp_from_logical_time(logical_time),
            "end_time": "",
            "attributes": self.serializer.canonical_projection(safe_attrs),
            "correlation_ids": self.serializer.canonical_projection(correlation_ids),
        }
        self.verifier.verify_span_structure(span)
        self.active_spans[span["span_id"]] = span
        return span

    def end_span(self, *, span_id: str, logical_time: int, attributes: dict[str, Any] | None = None) -> dict[str, Any]:
        if span_id not in self.active_spans:
            raise TelemetryError(
                code="E-SUT-TEL-TRACE-MALFORMED",
                message="unknown active span_id",
                details={"span_id": span_id},
            )
        span = dict(self.active_spans.pop(span_id))
        if int(logical_time) < int(span.get("logical_time", 0)):
            raise TelemetryError(
                code="E-SUT-TEL-TRACE-MALFORMED",
                message="span end logical_time must be >= start logical_time",
            )
        safe_attrs = self.safety.enforce_span_attributes(attributes or {})
        merged_attrs = dict(span.get("attributes", {}))
        merged_attrs.update(self.serializer.canonical_projection(safe_attrs))
        span["attributes"] = self.serializer.canonical_projection(merged_attrs)
        span["end_time"] = stable_timestamp_from_logical_time(int(logical_time))
        span["span_digest"] = self.signer.canonical_hash(
            self.serializer.canonical_projection(
                {
                    "trace_id": span["trace_id"],
                    "span_id": span["span_id"],
                    "parent_span_id": span["parent_span_id"],
                    "name": span["name"],
                    "subsystem": span["subsystem"],
                    "operation": span["operation"],
                    "start_time": span["start_time"],
                    "end_time": span["end_time"],
                    "attributes": span["attributes"],
                }
            ),
            apply_redaction=False,
        )
        self.verifier.verify_span_structure(span)
        self.completed_spans.append(span)
        if self.export_governance is not None:
            self.export_governance.route_and_export(
                "traces",
                self.serializer.canonical_projection(
                    {
                        **span,
                        "metadata": {"visibility": {"mode": "public", "exported": True}},
                        "safety_metadata": {"privacy_mode": "public"},
                    }
                ),
            )
        return span


__all__ = ["DeterministicTracer"]
