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
class StructuredLogger:
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    safety: TelemetrySafetyPolicy = field(default_factory=TelemetrySafetyPolicy)
    verifier: TelemetryVerifier = field(default_factory=TelemetryVerifier)
    correlation: CorrelationRegistry = field(default_factory=CorrelationRegistry)
    export_governance: Any | None = None
    events: list[dict[str, Any]] = field(default_factory=list)

    def emit(
        self,
        *,
        level: str,
        message: str,
        subsystem: str,
        logical_time: int,
        metadata: dict[str, Any] | None = None,
        safety_metadata: dict[str, Any] | None = None,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        trace_id: str | None = None,
        span_id: str | None = None,
        lineage: dict[str, Any] | None = None,
        sync_message_id: str | None = None,
        operation: str = "event",
    ) -> dict[str, Any]:
        if not isinstance(message, str) or not message:
            raise TelemetryError(
                code="E-SUT-TEL-LOG-MALFORMED",
                message="message must be non-empty string",
            )

        derived = self.correlation.correlation_ids(
            subsystem=subsystem,
            operation=operation,
            logical_time=logical_time,
            execution_id=execution_id,
            envelope_id=envelope_id,
            sync_message_id=sync_message_id,
            lineage=lineage,
        )
        if trace_id:
            derived["trace_id"] = trace_id
        if span_id:
            derived["span_id"] = span_id

        event = {
            "timestamp": stable_timestamp_from_logical_time(logical_time),
            "logical_time": int(logical_time),
            "level": str(level).upper(),
            "message": message,
            "subsystem": subsystem,
            "correlation_ids": self.serializer.canonical_projection(derived),
            "metadata": self.serializer.canonical_projection(metadata or {}),
        }
        safe_event = self.safety.enforce_event_safety(
            event,
            metadata=metadata or {},
            safety_metadata=safety_metadata or {},
        )
        canonical = self.serializer.canonical_projection(safe_event)
        canonical["log_id"] = self.signer.canonical_hash(canonical, apply_redaction=False)[:24]
        self.verifier.verify_log_envelope(canonical)
        self.events.append(canonical)
        if self.export_governance is not None:
            export_record = self.serializer.canonical_projection(
                {
                    **canonical,
                    "metadata": {
                        **dict(canonical.get("metadata", {})),
                        "visibility": {
                            "mode": str((metadata or {}).get("visibility", {}).get("mode", "public")),
                            "exported": bool((metadata or {}).get("visibility", {}).get("exported", True)),
                        },
                    },
                    "safety_metadata": self.serializer.canonical_projection(safety_metadata or {"privacy_mode": "public"}),
                }
            )
            self.export_governance.route_and_export("logs", export_record)
        return canonical


__all__ = ["StructuredLogger"]
