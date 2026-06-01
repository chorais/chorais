from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..communication.signer import CanonicalSigner
from .errors import TelemetryCorrelationError
from .verification import TelemetryVerifier


@dataclass(slots=True)
class CorrelationRegistry:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    verifier: TelemetryVerifier = field(default_factory=TelemetryVerifier)
    execution_to_trace: dict[str, str] = field(default_factory=dict)
    envelope_to_span: dict[str, str] = field(default_factory=dict)
    sync_to_span: dict[str, str] = field(default_factory=dict)
    operation_to_span: dict[str, str] = field(default_factory=dict)

    def correlation_ids(
        self,
        *,
        subsystem: str,
        operation: str,
        logical_time: int,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        sync_message_id: str | None = None,
        lineage: dict[str, Any] | None = None,
    ) -> dict[str, str]:
        if not isinstance(logical_time, int) or logical_time < 0:
            raise TelemetryCorrelationError(
                code="E-SUT-TEL-CORR-CONFLICT",
                message="logical_time must be non-negative integer",
                details={"logical_time": logical_time},
            )

        trace_id = self._derive_trace_id(
            subsystem=subsystem,
            operation=operation,
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )
        span_id = self._derive_span_id(
            subsystem=subsystem,
            operation=operation,
            envelope_id=envelope_id,
            sync_message_id=sync_message_id,
            logical_time=logical_time,
        )

        if execution_id:
            self._bind_unique(self.execution_to_trace, execution_id, trace_id, "execution_id")
        if envelope_id:
            self._bind_unique(self.envelope_to_span, envelope_id, span_id, "envelope_id")
        if sync_message_id:
            self._bind_unique(self.sync_to_span, sync_message_id, span_id, "sync_message_id")

        op_key = f"{subsystem}:{operation}:{logical_time}"
        self._bind_unique(self.operation_to_span, op_key, span_id, "operation")

        ids = {
            "execution_id": execution_id or "",
            "envelope_id": envelope_id or "",
            "trace_id": trace_id,
            "span_id": span_id,
            "sync_message_id": sync_message_id or "",
        }
        self.verifier.verify_correlation_ids(ids)
        return ids

    def _derive_trace_id(
        self,
        *,
        subsystem: str,
        operation: str,
        execution_id: str | None,
        envelope_id: str | None,
        lineage: dict[str, Any] | None,
    ) -> str:
        if execution_id:
            material = {"execution_id": execution_id}
        elif envelope_id:
            material = {"envelope_id": envelope_id}
        elif isinstance(lineage, dict) and lineage:
            material = {"lineage": lineage}
        else:
            material = {"subsystem": subsystem, "operation": operation}
        return self.signer.canonical_hash(material, apply_redaction=False)[:32]

    def _derive_span_id(
        self,
        *,
        subsystem: str,
        operation: str,
        envelope_id: str | None,
        sync_message_id: str | None,
        logical_time: int,
    ) -> str:
        if envelope_id:
            return self.signer.canonical_hash({"envelope_id": envelope_id}, apply_redaction=False)[:16]
        if sync_message_id:
            return self.signer.canonical_hash({"sync_message_id": sync_message_id}, apply_redaction=False)[:16]
        material = {
            "subsystem": subsystem,
            "operation": operation,
            "logical_time": logical_time,
        }
        return self.signer.canonical_hash(material, apply_redaction=False)[:16]

    def _bind_unique(self, table: dict[str, str], key: str, value: str, kind: str) -> None:
        if key in table and table[key] != value:
            raise TelemetryCorrelationError(
                code="E-SUT-TEL-CORR-CONFLICT",
                message="conflicting correlation mapping detected",
                details={"kind": kind, "key": key, "existing": table[key], "incoming": value},
            )
        table[key] = value


__all__ = ["CorrelationRegistry"]
