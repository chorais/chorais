from __future__ import annotations

from dataclasses import dataclass

from ..errors import TelemetryError


@dataclass(slots=True)
class TelemetryRetentionGovernance:
    rotate_every: int = 1000
    retain_generations: int = 10
    archive_prefix: str = "archive"

    def validate_config(self) -> None:
        if self.rotate_every <= 0:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-RETENTION",
                message="rotate_every must be positive",
                details={"rotate_every": self.rotate_every},
            )
        if self.retain_generations <= 0:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-RETENTION",
                message="retain_generations must be positive",
                details={"retain_generations": self.retain_generations},
            )
        if any(token in self.archive_prefix.lower() for token in ("time", "date", "now", "rand")):
            raise TelemetryError(
                code="E-SUT-TEL-GOV-RETENTION",
                message="archive_prefix must be deterministic",
                details={"archive_prefix": self.archive_prefix},
            )

    def rotation_filename(self, *, kind: str, sequence: int, file_format: str = "jsonl") -> str:
        self._validate_kind(kind)
        if sequence < 0:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-RETENTION",
                message="sequence must be non-negative",
                details={"sequence": sequence},
            )
        if file_format not in {"jsonl", "ndjson"}:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-RETENTION",
                message="unsupported telemetry rotation format",
                details={"file_format": file_format},
            )
        return f"{kind}-{sequence:04d}.{file_format}"

    def archive_name(self, *, kind: str, generation: int) -> str:
        self._validate_kind(kind)
        if generation < 0:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-RETENTION",
                message="generation must be non-negative",
                details={"generation": generation},
            )
        return f"{self.archive_prefix}/{kind}-g{generation:04d}.tar"

    def should_retain_generation(self, generation: int) -> bool:
        if generation < 0:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-RETENTION",
                message="generation must be non-negative",
                details={"generation": generation},
            )
        return generation < self.retain_generations

    def _validate_kind(self, kind: str) -> None:
        if kind not in {"logs", "metrics", "traces"}:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-RETENTION",
                message="unsupported telemetry kind",
                details={"kind": kind},
            )


__all__ = ["TelemetryRetentionGovernance"]
