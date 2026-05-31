from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Protocol

from .executable_plan import ExecutableTransition, PredicateIR
from .predicate_evaluator import PredicateEvaluatorProtocol
from .runtime_classes import (
    CanonicalError,
    ExecutablePlan,
    NextStep,
    PersonaRuntimeContext,
    RuntimeState,
    RuntimeTraceEvent,
    StageResult,
    to_canonical_dict,
)


class TransitionRouter(Protocol):
    def route(
        self,
        *,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage_result: StageResult,
    ) -> NextStep:
        ...


@dataclass(slots=True)
class DefaultTransitionRouter:
    predicate_evaluator: PredicateEvaluatorProtocol

    def route(
        self,
        *,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage_result: StageResult,
    ) -> NextStep:
        stage_id = state.current_stage_id
        outgoing = tuple(plan.transition_graph.get(stage_id, ()))
        events: list[RuntimeTraceEvent] = []
        logical_time = state.logical_time

        logical_time = self._emit_event(
            events,
            stage_id=stage_id,
            logical_time=logical_time,
            event_kind="routing_start",
            metadata={"outgoing_transition_count": len(outgoing)},
        )

        if self._contains_policy_violation(plan=plan, stage_id=stage_id, stage_result=stage_result):
            return self._termination_next_step(
                stage_id=stage_id,
                reason="policy_violation",
                events=events,
                logical_time=logical_time,
                kind="terminate_error",
                metadata={"status": stage_result.status},
            )

        if stage_result.status == "error":
            error_transitions = sorted(
                (transition for transition in outgoing if self._is_error_transition(transition)),
                key=lambda transition: transition.transition_id,
            )
            if error_transitions:
                selected = error_transitions[0]
                logical_time = self._emit_event(
                    events,
                    stage_id=stage_id,
                    logical_time=logical_time,
                    event_kind="routing_selected",
                    metadata={
                        "next_stage_id": selected.to_stage_id,
                        "transition_id": selected.transition_id,
                        "route_kind": "error",
                    },
                )
                return NextStep(
                    kind="next_stage",
                    next_stage_id=selected.to_stage_id,
                    routing_metadata=self._canonical_payload(
                        {
                            "transition_id": selected.transition_id,
                            "route_kind": "error",
                            "trace_events": events,
                        }
                    ),
                )
            return self._termination_next_step(
                stage_id=stage_id,
                reason="unhandled_error",
                events=events,
                logical_time=logical_time,
                kind="terminate_error",
                metadata={"status": stage_result.status},
            )

        decision_transitions = tuple(
            transition for transition in outgoing if self._is_decision_transition(stage_id, plan, transition)
        )
        predicate_transitions = tuple(
            transition
            for transition in outgoing
            if self._is_predicate_transition(stage_id, plan, transition)
        )
        unconditional_transitions = tuple(
            transition for transition in outgoing if self._is_unconditional_transition(transition)
        )

        predicate_matches: list[ExecutableTransition] = []
        for transition in sorted(predicate_transitions, key=lambda item: item.transition_id):
            result = self.predicate_evaluator.evaluate(
                transition.predicate_ir,
                context=context,
                state=state,
                stage_id=stage_id,
            )
            if isinstance(result.get("error"), Mapping):
                error = dict(result["error"])
                return self._termination_next_step(
                    stage_id=stage_id,
                    reason="normal",
                    events=events,
                    logical_time=logical_time,
                    kind="terminate_error",
                    metadata={"error": error},
                    error=error,
                )
            value = bool(result.get("value", False))
            logical_time = self._emit_event(
                events,
                stage_id=stage_id,
                logical_time=logical_time,
                event_kind="predicate_evaluated",
                metadata={
                    "transition_id": transition.transition_id,
                    "predicate_value": value,
                },
            )
            if value:
                predicate_matches.append(transition)

        if predicate_matches:
            selected = sorted(predicate_matches, key=lambda transition: transition.transition_id)[0]
            logical_time = self._emit_event(
                events,
                stage_id=stage_id,
                logical_time=logical_time,
                event_kind="routing_selected",
                metadata={
                    "next_stage_id": selected.to_stage_id,
                    "transition_id": selected.transition_id,
                    "route_kind": "predicate",
                },
            )
            return self._selected_next_step(
                context=context,
                plan=plan,
                stage_id=stage_id,
                next_stage_id=selected.to_stage_id,
                transition_id=selected.transition_id,
                route_kind="predicate",
                events=events,
                logical_time=logical_time,
            )

        if decision_transitions:
            output_key = self._decision_output_key(plan, stage_id)
            decision_value = self._resolve_decision_value(stage_result.outputs.get(output_key))
            matched = sorted(
                (
                    transition
                    for transition in decision_transitions
                    if self._decision_transition_value(transition) == decision_value
                ),
                key=lambda transition: transition.transition_id,
            )
            matched_transition_id = matched[0].transition_id if matched else None
            logical_time = self._emit_event(
                events,
                stage_id=stage_id,
                logical_time=logical_time,
                event_kind="decision_evaluated",
                metadata={
                    "decision_value": decision_value,
                    "matched_transition_id": matched_transition_id,
                },
            )
            if not matched:
                error = self._canonical_error(
                    code="runtime.router.no_matching_decision_branch",
                    message=(
                        f"No decision transition matched value {decision_value!r} "
                        f"for stage {stage_id!r}"
                    ),
                    metadata={"stage_id": stage_id, "decision_value": decision_value},
                )
                return self._termination_next_step(
                    stage_id=stage_id,
                    reason="normal",
                    events=events,
                    logical_time=logical_time,
                    kind="terminate_error",
                    metadata={"error": error},
                    error=error,
                )

            selected = matched[0]
            logical_time = self._emit_event(
                events,
                stage_id=stage_id,
                logical_time=logical_time,
                event_kind="routing_selected",
                metadata={
                    "next_stage_id": selected.to_stage_id,
                    "transition_id": selected.transition_id,
                    "route_kind": "decision",
                },
            )
            return self._selected_next_step(
                context=context,
                plan=plan,
                stage_id=stage_id,
                next_stage_id=selected.to_stage_id,
                transition_id=selected.transition_id,
                route_kind="decision",
                events=events,
                logical_time=logical_time,
            )

        if len(unconditional_transitions) > 1:
            error = self._canonical_error(
                code="runtime.router.ambiguous_unconditional_transitions",
                message=f"Stage {stage_id!r} has more than one unconditional transition",
                metadata={
                    "stage_id": stage_id,
                    "transition_ids": sorted(
                        transition.transition_id for transition in unconditional_transitions
                    ),
                },
            )
            return self._termination_next_step(
                stage_id=stage_id,
                reason="normal",
                events=events,
                logical_time=logical_time,
                kind="terminate_error",
                metadata={"error": error},
                error=error,
            )

        if len(unconditional_transitions) == 1:
            selected = unconditional_transitions[0]
            logical_time = self._emit_event(
                events,
                stage_id=stage_id,
                logical_time=logical_time,
                event_kind="routing_selected",
                metadata={
                    "next_stage_id": selected.to_stage_id,
                    "transition_id": selected.transition_id,
                    "route_kind": "unconditional",
                },
            )
            return self._selected_next_step(
                context=context,
                plan=plan,
                stage_id=stage_id,
                next_stage_id=selected.to_stage_id,
                transition_id=selected.transition_id,
                route_kind="unconditional",
                events=events,
                logical_time=logical_time,
            )

        return self._termination_next_step(
            stage_id=stage_id,
            reason="no_outgoing_transitions",
            events=events,
            logical_time=logical_time,
            kind="terminate_success",
            metadata={"status": stage_result.status},
        )

    def _selected_next_step(
        self,
        *,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        stage_id: str,
        next_stage_id: str,
        transition_id: str,
        route_kind: str,
        events: list[RuntimeTraceEvent],
        logical_time: int,
    ) -> NextStep:
        stage = plan.stages_by_id.get(next_stage_id)
        if stage is not None and stage.stage_type == "terminal":
            return self._termination_next_step(
                stage_id=stage_id,
                reason="terminal_stage_reached",
                events=events,
                logical_time=logical_time,
                kind="terminate_success",
                metadata={
                    "next_stage_id": next_stage_id,
                    "transition_id": transition_id,
                    "route_kind": route_kind,
                },
            )

        routing_metadata: dict[str, Any] = {
            "transition_id": transition_id,
            "route_kind": route_kind,
            "trace_events": events,
        }
        if dict(context.governanceMetadata):
            # G3-R1 runtime context compatibility: routing metadata only carries
            # governance metadata when explicitly present on the runtime context.
            routing_metadata["governanceMetadata"] = dict(context.governanceMetadata)

        return NextStep(
            kind="next_stage",
            next_stage_id=next_stage_id,
            routing_metadata=self._canonical_payload(routing_metadata),
        )

    def _termination_next_step(
        self,
        *,
        stage_id: str,
        reason: str,
        events: list[RuntimeTraceEvent],
        logical_time: int,
        kind: str,
        metadata: Mapping[str, Any],
        error: CanonicalError | None = None,
    ) -> NextStep:
        logical_time = self._emit_event(
            events,
            stage_id=stage_id,
            logical_time=logical_time,
            event_kind="routing_terminated",
            metadata={"termination_reason": reason, **dict(metadata)},
        )
        return NextStep(
            kind=kind,
            termination_reason=reason,
            routing_metadata=self._canonical_payload(
                {
                    "trace_events": events,
                    "termination_reason": reason,
                    "logical_time": logical_time,
                }
            ),
            termination_payload=self._canonical_payload({"error": error}) if error is not None else None,
        )

    def _emit_event(
        self,
        events: list[RuntimeTraceEvent],
        *,
        stage_id: str,
        logical_time: int,
        event_kind: str,
        metadata: Mapping[str, Any],
    ) -> int:
        next_time = logical_time + 1
        events.append(
            {
                "event_id": f"{stage_id}:{next_time:08d}:{event_kind}",
                "event_kind": event_kind,
                "source": "router",
                "logical_time": next_time,
                "metadata": self._canonical_payload({"stage_id": stage_id, **dict(metadata)}),
            }
        )
        return next_time

    def _contains_policy_violation(
        self,
        *,
        plan: ExecutablePlan,
        stage_id: str,
        stage_result: StageResult,
    ) -> bool:
        stage = plan.stages_by_id.get(stage_id)
        if stage is not None and str(stage.stage_type).strip().lower() == "ingress":
            # P0‑Prime ingress+gating remediation: ingress cannot terminate on
            # policy signals that belong to governor/safety/evaluator phases.
            return False
        return any(
            str(error.get("code", "")).startswith("runtime.policy.")
            for error in stage_result.errors
        )

    def _is_error_transition(self, transition: ExecutableTransition) -> bool:
        on_error = getattr(transition, "on_error", False)
        if bool(on_error):
            return True
        return transition.predicate_ir.kind == "error"

    def _is_predicate_transition(
        self,
        stage_id: str,
        plan: ExecutablePlan,
        transition: ExecutableTransition,
    ) -> bool:
        if transition.predicate_ir.kind != "conditional":
            return False
        return not self._is_decision_transition(stage_id, plan, transition)

    def _is_decision_transition(
        self,
        stage_id: str,
        plan: ExecutablePlan,
        transition: ExecutableTransition,
    ) -> bool:
        if hasattr(transition, "decision_value"):
            return True
        stage = plan.stages_by_id.get(stage_id)
        return stage is not None and stage.stage_type == "decision" and transition.predicate_ir.kind == "conditional"

    def _decision_transition_value(self, transition: ExecutableTransition) -> str:
        explicit = getattr(transition, "decision_value", None)
        if explicit is not None:
            return str(explicit)
        expression = transition.predicate_ir.expression or transition.predicate_ir.raw or ""
        return str(expression)

    def _decision_output_key(self, plan: ExecutablePlan, stage_id: str) -> str:
        stage = plan.stages_by_id.get(stage_id)
        if stage is None:
            return "decision"
        output_key = stage.config.get("output_key")
        if not output_key:
            return "decision"
        return str(output_key)

    def _resolve_decision_value(self, value: Any) -> str:
        if isinstance(value, Mapping):
            if "decision" in value:
                return str(value["decision"])
            if "value" in value:
                return str(value["value"])
        return str(value)

    def _is_unconditional_transition(self, transition: ExecutableTransition) -> bool:
        return transition.predicate_ir.kind == "always"

    def _canonical_error(
        self,
        *,
        code: str,
        message: str,
        metadata: Mapping[str, Any],
    ) -> CanonicalError:
        return {
            "severity": "error",
            "code": code,
            "message": message,
            "origin": "router",
            "metadata": self._canonical_payload(metadata),
        }

    def _canonical_payload(self, payload: Any) -> dict[str, Any]:
        if isinstance(payload, Mapping):
            return to_canonical_dict({"value": payload})["value"]
        return {"value": payload}


__all__ = [
    "DefaultTransitionRouter",
    "PredicateEvaluatorProtocol",
    "TransitionRouter",
]
