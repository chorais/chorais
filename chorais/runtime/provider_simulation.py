from __future__ import annotations

from dataclasses import dataclass, field

from chorais.runtime.replay_contract import ProviderSimulationEvent, ProviderSimulationPlan


class ProviderSimulationPolicyError(ValueError):
    """Raised when provider simulation plan semantics are violated."""


class ProviderSimulationMissingAttemptError(KeyError):
    """Raised when a requested attempt has no deterministic mapping."""


@dataclass(slots=True)
class ProviderSimulator:
    """Deterministic provider simulator driven only by ProviderSimulationPlan.

    Strict policy:
    - Duplicate at_attempt mappings are rejected during initialization.
    - Any call to next_outcome for a missing attempt raises
      ProviderSimulationMissingAttemptError.
    """

    plan: ProviderSimulationPlan
    _mapping: dict[int, ProviderSimulationEvent] = field(default_factory=dict, init=False)

    def __post_init__(self) -> None:
        mapping: dict[int, ProviderSimulationEvent] = {}
        for event in self.plan.events:
            if event.at_attempt <= 0:
                raise ProviderSimulationPolicyError("Provider simulation at_attempt must be >= 1")
            if event.at_attempt in mapping:
                raise ProviderSimulationPolicyError(
                    f"Conflicting provider simulation event for attempt {event.at_attempt}"
                )
            mapping[event.at_attempt] = event
        self._mapping = mapping

    def next_outcome(self, attempt: int) -> ProviderSimulationEvent:
        if attempt <= 0:
            raise ProviderSimulationPolicyError("Provider simulation attempt must be >= 1")
        if attempt not in self._mapping:
            raise ProviderSimulationMissingAttemptError(
                f"Missing provider simulation event for attempt {attempt}"
            )
        return self._mapping[attempt]
