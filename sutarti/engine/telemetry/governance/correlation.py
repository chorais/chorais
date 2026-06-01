from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ...communication.signer import CanonicalSigner
from ..errors import TelemetryCorrelationError


@dataclass(slots=True)
class TelemetryCorrelationGovernance:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    execution_to_trace: dict[str, str] = field(default_factory=dict)
    envelope_to_span: dict[str, str] = field(default_factory=dict)
    sync_to_span: dict[str, str] = field(default_factory=dict)

    def map_execution_to_trace(self, execution_id: str, *, lineage: dict[str, Any] | None = None) -> str:
        if not execution_id:
            raise TelemetryCorrelationError(
                code="E-SUT-TEL-GOV-CORRELATION",
                message="execution_id is required for trace mapping",
            )
        trace_id = self.signer.canonical_hash(
            {
                "execution_id": execution_id,
                "lineage": lineage or {},
            },
            apply_redaction=False,
        )[:32]
        self._bind_unique(self.execution_to_trace, execution_id, trace_id, "execution_id")
        return trace_id

    def map_envelope_to_span(self, envelope_id: str) -> str:
        if not envelope_id:
            raise TelemetryCorrelationError(
                code="E-SUT-TEL-GOV-CORRELATION",
                message="envelope_id is required for span mapping",
            )
        span_id = self.signer.canonical_hash({"envelope_id": envelope_id}, apply_redaction=False)[:16]
        self._bind_unique(self.envelope_to_span, envelope_id, span_id, "envelope_id")
        return span_id

    def map_sync_to_span(self, sync_message_id: str) -> str:
        if not sync_message_id:
            raise TelemetryCorrelationError(
                code="E-SUT-TEL-GOV-CORRELATION",
                message="sync_message_id is required for span mapping",
            )
        span_id = self.signer.canonical_hash({"sync_message_id": sync_message_id}, apply_redaction=False)[:16]
        self._bind_unique(self.sync_to_span, sync_message_id, span_id, "sync_message_id")
        return span_id

    def validate_lineage(self, lineage: dict[str, Any] | None) -> dict[str, Any]:
        if lineage is None:
            return {}
        if not isinstance(lineage, dict):
            raise TelemetryCorrelationError(
                code="E-SUT-TEL-GOV-CORRELATION",
                message="lineage must be a mapping",
            )
        return {str(key): lineage[key] for key in sorted(lineage.keys())}

    def _bind_unique(self, table: dict[str, str], key: str, value: str, kind: str) -> None:
        existing = table.get(key)
        if existing is not None and existing != value:
            raise TelemetryCorrelationError(
                code="E-SUT-TEL-GOV-CORRELATION",
                message="ambiguous correlation mapping detected",
                details={"kind": kind, "key": key, "existing": existing, "incoming": value},
            )
        table[key] = value


__all__ = ["TelemetryCorrelationGovernance"]
