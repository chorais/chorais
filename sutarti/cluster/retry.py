from __future__ import annotations

from dataclasses import dataclass

from .errors import ClusterExecutionError


@dataclass(slots=True)
class ClusterRetryRules:
    strategy: str = "bounded_linear"
    max_attempts: int = 2

    def plan(self, *, strategy: str | None = None, max_attempts: int | None = None) -> dict[str, object]:
        resolved_strategy = str(strategy or self.strategy)
        attempts = int(max_attempts or self.max_attempts)
        if resolved_strategy not in {"bounded_linear", "none"}:
            raise ClusterExecutionError(
                code="E-SUT-CLUSTER-RETRY",
                message="retry strategy is not deterministic",
                details={"retry_strategy": resolved_strategy},
            )
        if attempts < 1 or attempts > 5:
            raise ClusterExecutionError(
                code="E-SUT-CLUSTER-RETRY",
                message="retry attempts are out of deterministic bounds",
                details={"max_attempts": attempts},
            )
        if resolved_strategy == "none":
            attempts = 1
        return {
            "retry_strategy": resolved_strategy,
            "max_attempts": attempts,
            "attempt_plan": [f"attempt_{idx}" for idx in range(1, attempts + 1)],
        }


__all__ = ["ClusterRetryRules"]
