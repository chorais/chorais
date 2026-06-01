from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

from ...communication.signer import CanonicalSigner
from ..errors import TelemetryError

SamplingMode = Literal["always", "never", "rate"]


@dataclass(slots=True)
class TelemetrySamplingGovernance:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    mode: SamplingMode = "always"
    rate_numerator: int = 1
    rate_denominator: int = 1
    forbidden_nondeterministic_tokens: tuple[str, ...] = (
        "random",
        "rand",
        "random_seed",
        "nonce",
        "timestamp",
        "sample_at",
    )

    def configure(self, *, mode: SamplingMode, rate_numerator: int = 1, rate_denominator: int = 1) -> None:
        if mode not in {"always", "never", "rate"}:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SAMPLING",
                message="unsupported sampling mode",
                details={"mode": mode},
            )
        if mode == "rate":
            if rate_denominator <= 0 or rate_numerator < 0 or rate_numerator > rate_denominator:
                raise TelemetryError(
                    code="E-SUT-TEL-GOV-SAMPLING",
                    message="rate sampling parameters are invalid",
                    details={"rate_numerator": rate_numerator, "rate_denominator": rate_denominator},
                )
        self.mode = mode
        self.rate_numerator = int(rate_numerator)
        self.rate_denominator = int(rate_denominator)

    def should_sample(self, *, kind: str, record: dict[str, Any]) -> bool:
        if kind not in {"logs", "metrics", "traces"}:
            raise TelemetryError(
                code="E-SUT-TEL-GOV-SAMPLING",
                message="unsupported telemetry kind for sampling",
                details={"kind": kind},
            )
        self._reject_nondeterministic_hints(record)
        if self.mode == "always":
            return True
        if self.mode == "never":
            return False
        digest = self.signer.canonical_hash(
            {
                "kind": kind,
                "record": record,
                "rule": {
                    "mode": self.mode,
                    "numerator": self.rate_numerator,
                    "denominator": self.rate_denominator,
                },
            },
            apply_redaction=False,
        )
        value = int(digest[:16], 16)
        return value % int(self.rate_denominator) < int(self.rate_numerator)

    def _reject_nondeterministic_hints(self, value: Any) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                lowered = str(key).lower()
                if lowered in self.forbidden_nondeterministic_tokens:
                    raise TelemetryError(
                        code="E-SUT-TEL-GOV-SAMPLING",
                        message="sampling input contains nondeterministic key",
                        details={"key": key},
                    )
                self._reject_nondeterministic_hints(item)
            return
        if isinstance(value, list):
            for item in value:
                self._reject_nondeterministic_hints(item)


__all__ = ["TelemetrySamplingGovernance", "SamplingMode"]
