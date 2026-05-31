from __future__ import annotations

from dataclasses import dataclass

from .errors import RetryDeterminismError


@dataclass(slots=True)
class BackoffPolicy:
    base_delay_ms: int = 0
    curve: str = "linear"
    factor: int = 2
    max_delay_ms: int = 60000
    jitter: bool = False

    def delay_for(self, attempt: int) -> int:
        if self.jitter:
            raise RetryDeterminismError(
                code="E-SUT-EXEC-RETRY-BACKOFF-NONDETERMINISTIC",
                message="jitter is not allowed in deterministic backoff",
            )
        if attempt <= 0:
            return 0
        if self.curve == "none":
            return 0
        if self.curve == "linear":
            delay = self.base_delay_ms * attempt
        elif self.curve == "exponential":
            delay = self.base_delay_ms * (self.factor ** (attempt - 1))
        else:
            raise RetryDeterminismError(
                code="E-SUT-EXEC-RETRY-BACKOFF-NONDETERMINISTIC",
                message="unsupported backoff curve",
                details={"curve": self.curve},
            )
        return min(int(delay), int(self.max_delay_ms))

    def metadata_for(self, max_attempts: int) -> dict[str, object]:
        if max_attempts < 1:
            raise RetryDeterminismError(
                code="E-SUT-EXEC-RETRY-LIMIT",
                message="max_attempts must be at least 1",
            )
        delays = [self.delay_for(attempt) for attempt in range(1, max_attempts + 1)]
        return {
            "curve": self.curve,
            "base_delay_ms": self.base_delay_ms,
            "max_delay_ms": self.max_delay_ms,
            "delays_ms": delays,
            "jitter": self.jitter,
        }


__all__ = ["BackoffPolicy"]
