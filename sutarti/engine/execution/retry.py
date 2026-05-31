from __future__ import annotations

from dataclasses import dataclass

from .backoff import BackoffPolicy
from .errors import RetryDeterminismError


@dataclass(slots=True)
class RetryPolicy:
    attempts: int = 1
    retryable_errors: tuple[str, ...] = ()

    def should_retry(self, attempt: int, *, error_code: str | None = None) -> bool:
        if self.attempts < 1:
            raise RetryDeterminismError(
                code="E-SUT-EXEC-RETRY-LIMIT",
                message="retry attempts must be at least 1",
            )
        if error_code is not None and self.retryable_errors and error_code not in self.retryable_errors:
            return False
        return attempt < self.attempts

    def retry_envelope(
        self,
        *,
        attempt: int,
        error_code: str | None,
        backoff: BackoffPolicy,
    ) -> dict[str, object]:
        if attempt < 0:
            raise RetryDeterminismError(
                code="E-SUT-EXEC-RETRY-LIMIT",
                message="attempt index must be non-negative",
            )
        can_retry = self.should_retry(attempt, error_code=error_code)
        next_attempt = attempt + 1 if can_retry else attempt
        delay = backoff.delay_for(next_attempt) if can_retry else 0
        return {
            "attempt": attempt,
            "max_attempts": self.attempts,
            "error_code": error_code or "",
            "retryable_errors": list(self.retryable_errors),
            "can_retry": can_retry,
            "next_attempt": next_attempt,
            "backoff_delay_ms": delay,
        }


__all__ = ["RetryPolicy"]
