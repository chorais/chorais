"""Truthful tool-invocation observability for the chord run path.

The ratified per-attempt tool-invocation ordinal (``state.tool_invocation_counter``,
HITL-3 Batch M S4/S6) increments at both the stage-executor layer
(``stage_executor._invoke_tool``) and the tool-invoker layer (``tool_invoker.invoke``),
so a counter-delta derived metric over-reports a single governed invocation as two.

The authoritative record of what actually executed is the trace itself: one
``tool_invocation`` event is emitted per invocation attempt by the stage executor.
This wrapper derives ``total_tool_invocations`` from those trace events and records
the correction transparently in the report diagnostics.

This wrapper does not modify the ratified counter, the pinned default observer's
semantics, or any execution behaviour. It is scoped to the chord run bootstrap
path (``run_chord.py``), which injects it into ``DefaultRuntimeLoop``.
"""

from __future__ import annotations

from dataclasses import replace
from typing import Any, Mapping

from chorais.runtime.runtime_classes import (
    NextStep,
    PersonaRuntimeContext,
    RuntimeState,
    StageResult,
)
from chorais.runtime.runtime_loop_observability import (
    DefaultRuntimeLoopObserver,
    RuntimeObservabilityReport,
)


class TraceEventCountingToolObserver:
    """``DefaultRuntimeLoopObserver`` delegate whose tool count derives from trace events.

    Delegates every hook to an inner default observer so all ratified semantics
    are preserved, then corrects ``total_tool_invocations`` in ``build_report``
    to the number of ``tool_invocation`` events actually recorded in stage
    traces. When the counts agree the inner report is passed through unchanged.
    """

    def __init__(self, inner: DefaultRuntimeLoopObserver | None = None) -> None:
        self._inner = inner if inner is not None else DefaultRuntimeLoopObserver()
        self._tool_invocation_events = 0

    def on_loop_start(self, context: PersonaRuntimeContext, plan: Any, state: RuntimeState) -> None:
        self._tool_invocation_events = 0
        self._inner.on_loop_start(context, plan, state)

    def on_stage_start(self, stage_id: str, state: RuntimeState) -> None:
        self._inner.on_stage_start(stage_id, state)

    def on_stage_end(self, stage_id: str, stage_result: StageResult, state: RuntimeState) -> None:
        events = list(getattr(stage_result, "events", []) or [])
        self._tool_invocation_events += sum(
            1
            for event in events
            if isinstance(event, Mapping) and event.get("event_kind") == "tool_invocation"
        )
        self._inner.on_stage_end(stage_id, stage_result, state)

    def on_routing_decision(self, stage_id: str, next_step: NextStep, state: RuntimeState) -> None:
        self._inner.on_routing_decision(stage_id, next_step, state)

    def on_loop_termination(self, termination_reason: str | None, state: RuntimeState) -> None:
        self._inner.on_loop_termination(termination_reason, state)

    def build_report(self, state: RuntimeState) -> RuntimeObservabilityReport:
        report = self._inner.build_report(state)
        event_count = self._tool_invocation_events
        counter_count = int(report.total_tool_invocations)
        if event_count == counter_count:
            return report
        diagnostics = dict(report.diagnostics)
        diagnostics["tool_invocation_metric"] = {
            "value": event_count,
            "source": "trace_events:tool_invocation",
            "counter_derived": counter_count,
            "note": (
                "Ratified per-attempt ordinal counter (HITL-3 Batch M S4/S6) increments at "
                "stage-executor and tool-invoker layers; this metric counts actual "
                "tool_invocation trace events."
            ),
        }
        return replace(report, total_tool_invocations=event_count, diagnostics=diagnostics)


__all__ = ["TraceEventCountingToolObserver"]
