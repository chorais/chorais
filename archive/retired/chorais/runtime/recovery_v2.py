from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from .admissibility import (
    RECOVERY_ACTION_COMPENSATING_ACTIONS_ONLY,
    RECOVERY_ACTION_DETERMINISTIC_FALLBACK_ROUTE,
    RECOVERY_ACTION_DETERMINISTIC_RETRY,
    RECOVERY_ACTION_FAIL_STOP,
)


@dataclass(frozen=True, slots=True)
class RecoveryPlanV2:
    action: str
    fallback_provider_id: str
    retry_attempt_ids: tuple[str, ...]
    compensating_actions: tuple[str, ...]
    metadata: Mapping[str, Any]


class RecoveryEngineV2:
    """Deterministic recovery planning for fallback/retry/compensation semantics."""

    def build_provider_recovery_plan(
        self,
        *,
        input_payload: Mapping[str, Any],
        persona_allows_recovery: bool,
    ) -> RecoveryPlanV2:
        fallback_candidates = input_payload.get("recovery_fallback_providers")
        if not isinstance(fallback_candidates, list):
            fallback_candidates = []
        fallback_providers = sorted({str(item).strip() for item in fallback_candidates if str(item).strip()})

        retry_candidates = input_payload.get("retry_attempt_ids")
        if not isinstance(retry_candidates, list):
            retry_candidates = ["retry-1", "retry-2"]
        retry_attempt_ids = tuple(sorted({str(item).strip() for item in retry_candidates if str(item).strip()}))

        compensation_candidates = input_payload.get("compensating_actions")
        if not isinstance(compensation_candidates, list):
            compensation_candidates = []
        compensating_actions = tuple(sorted({str(item).strip() for item in compensation_candidates if str(item).strip()}))

        if not persona_allows_recovery:
            return RecoveryPlanV2(
                action=RECOVERY_ACTION_FAIL_STOP,
                fallback_provider_id="",
                retry_attempt_ids=(),
                compensating_actions=(),
                metadata={"reason": "persona_recovery_disallowed"},
            )

        if fallback_providers:
            return RecoveryPlanV2(
                action=RECOVERY_ACTION_DETERMINISTIC_FALLBACK_ROUTE,
                fallback_provider_id=fallback_providers[0],
                retry_attempt_ids=(),
                compensating_actions=compensating_actions,
                metadata={"fallback_candidates": fallback_providers},
            )

        if retry_attempt_ids:
            return RecoveryPlanV2(
                action=RECOVERY_ACTION_DETERMINISTIC_RETRY,
                fallback_provider_id="",
                retry_attempt_ids=retry_attempt_ids,
                compensating_actions=compensating_actions,
                metadata={"retry_attempt_ids": list(retry_attempt_ids)},
            )

        if compensating_actions:
            return RecoveryPlanV2(
                action=RECOVERY_ACTION_COMPENSATING_ACTIONS_ONLY,
                fallback_provider_id="",
                retry_attempt_ids=(),
                compensating_actions=compensating_actions,
                metadata={"compensating_actions": list(compensating_actions)},
            )

        return RecoveryPlanV2(
            action=RECOVERY_ACTION_FAIL_STOP,
            fallback_provider_id="",
            retry_attempt_ids=(),
            compensating_actions=(),
            metadata={"reason": "no_recovery_path"},
        )
