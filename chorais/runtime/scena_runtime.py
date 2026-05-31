from __future__ import annotations

from dataclasses import dataclass, field

from .runtime_classes import (
    ExecutablePlan,
    PersonaRuntimeContext,
    RuntimeState,
    RuntimeTraceEvent,
    sort_runtime_trace_events,
    to_canonical_dict,
    to_canonical_json,
)


@dataclass(slots=True)
class ScenaRuntime:
    """Runtime data container for a single persona execution session."""

    context: PersonaRuntimeContext
    plan: ExecutablePlan
    state: RuntimeState
    trace: list[RuntimeTraceEvent] = field(default_factory=list)

    def sorted_trace(self) -> list[RuntimeTraceEvent]:
        return sort_runtime_trace_events(self.trace)

    def to_dict(self) -> dict[str, object]:
        return to_canonical_dict(
            {
                "context": self.context,
                "plan": self.plan,
                "state": self.state,
                "trace": self.sorted_trace(),
            }
        )

    def to_json(self) -> str:
        return to_canonical_json(self.to_dict())
