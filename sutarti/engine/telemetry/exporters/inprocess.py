from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ...communication.serializer import CanonicalSerializer
from .safety import ExporterSafetyPolicy
from .verification import ExporterVerifier


@dataclass(slots=True)
class InProcessExporter:
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    safety: ExporterSafetyPolicy = field(default_factory=ExporterSafetyPolicy)
    verifier: ExporterVerifier = field(default_factory=ExporterVerifier)
    logs: list[dict[str, Any]] = field(default_factory=list)
    metrics: list[dict[str, Any]] = field(default_factory=list)
    traces: list[dict[str, Any]] = field(default_factory=list)

    def export(self, kind: str, record: dict[str, Any]) -> dict[str, Any]:
        safe = self.safety.sanitize_record(kind, record)
        canonical = self.serializer.canonical_projection(safe)
        self.verifier.verify_correlation_integrity(canonical)
        if kind == "logs":
            self.logs.append(canonical)
        elif kind == "metrics":
            self.metrics.append(canonical)
        elif kind == "traces":
            self.traces.append(canonical)
        else:
            raise ValueError(f"unknown kind: {kind}")
        return canonical

    def snapshot(self) -> dict[str, Any]:
        return self.serializer.canonical_projection(
            {
                "logs": list(self.logs),
                "metrics": list(self.metrics),
                "traces": list(self.traces),
            }
        )


__all__ = ["InProcessExporter"]
