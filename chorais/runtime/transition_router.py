from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Protocol

from .accepted_output_journal import (
    ErrorTerminationRecord,
    error_termination_record,
    journals_for_execution_id,
    output_digest,
)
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
    canonical_error,
    canonical_payload,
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


def _ws7_record_router_evidence(
    *,
    context: PersonaRuntimeContext,
    stage_id: str,
    stage_result: StageResult,
    event_kind: str,
    handling_disposition: str,
    governance_disposition: str,
    termination_kind: str | None = None,
    termination_reason: str | None = None,
    transition_reference: str | None = None,
    effective_priority: int | None = None,
    selection_reason: str | None = None,
) -> None:
    """Record router error/termination evidence (WS-7 W7-M3, W7-M4)."""

    # W7-M4 §9 additive carriage: ``effective_priority`` and
    # ``selection_reason`` are optional transition-selected-only fields on the
    # accepted M3 ErrorTerminationRecord (payload-only; trace events and the
    # selected NextStep selection semantics are unchanged by this helper).
    # The record is written into the execution's existing accepted-output
    # journal (reached through the read-only ``journals_for_execution_id``
    # accessor; the router owns no journal and never creates one). When no
    # journal exists for the execution the record is skipped (explicit
    # absence — never a second journal, never a fabricated record).
    #
    # Fail-explicit on evidence-construction errors, mirroring the
    # W7-M1/W7-M3 journal-write precedents.

    execution_id = str(getattr(context, "trace_id", "") or "")
    journals = journals_for_execution_id(execution_id)
    if not journals:
        return
    errors = tuple(getattr(stage_result, "errors", ()) or ())
    if not errors:
        return
    first_error = dict(errors[0])
    canonical_code = str(first_error.get("code") or "").strip()
    if not canonical_code:
        return
    # Evidence must never alter execution outcomes (commission §2.2). Stage
    # errors may carry legacy diagnostic vocabularies (e.g. binding.*) that
    # have no runtime.* canonical classification; recording them is skipped
    # as explicit evidence absence — no canonical code is invented and no
    # execution behaviour changes. Unmapped-identity remediation is
    # Authority-reserved.
    if not canonical_code.startswith("runtime."):
        return
    error_metadata = (
        dict(first_error.get("metadata"))
        if isinstance(first_error.get("metadata"), Mapping)
        else {}
    )
    severity = str(first_error.get("severity") or "error").strip()
    origin_subsystem = (
        str(error_metadata.get("ws7_origin_subsystem") or "").strip() or "router"
    )
    original_code = str(error_metadata.get("ws7_original_code") or "").strip()
    causal_reference = str(error_metadata.get("ws7_causal_reference") or "").strip() or (
        f"error-origin:{origin_subsystem}:{canonical_code}:{stage_id}"
    )
    journal = journals[0]
    # Causal-chain derivation (commission §3.1): router downstream events
    # (termination / transition_selected) reference the originating
    # "error_raised" record for this stage when one exists, so the causal
    # chain is reconstructable from the journal alone. Caller/ws7 carriage
    # remains the fallback.
    prior = [
        record
        for record in journal.error_termination_records()
        if record.stage_id == stage_id and record.event_kind == "error_raised"
    ]
    if prior:
        raised = max(prior, key=lambda r: (r.invocation_index, r.event_sequence))
        derived = str(raised.payload.get("event_reference") or "").strip()
        if derived:
            causal_reference = derived
    # Router-scope events carry no invocation identity; invocation_index 0
    # denotes that absence. Event sequences never collide with stage_executor
    # records because the identity tuple includes event_kind (the router
    # writes only "termination" and "transition_selected" events).
    event_sequence = journal.error_termination_sequence(stage_id, 0, event_kind)
    payload = error_termination_record(
        execution_id=execution_id,
        stage_id=stage_id,
        invocation_index=0,
        event_kind=event_kind,
        event_sequence=event_sequence,
        canonical_error_code=canonical_code,
        severity=severity,
        origin_subsystem=origin_subsystem,
        origin_execution_scope="router",
        causal_chain_reference=causal_reference,
        original_error_code=original_code or None,
        original_code_absent_reason=(
            None if original_code else "no_original_code_available"
        ),
        handling_disposition=handling_disposition,
        governance_disposition=governance_disposition,
        termination_kind=termination_kind,
        termination_reason=termination_reason,
        transition_reference=transition_reference,
        effective_priority=effective_priority,
        selection_reason=selection_reason,
    )
    record = ErrorTerminationRecord(
        execution_id=execution_id,
        stage_id=stage_id,
        invocation_index=0,
        event_kind=event_kind,
        event_sequence=event_sequence,
        record_digest=output_digest(dict(payload)),
        payload=payload,
    )
    journal.record_error_termination(record)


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
            # WS-7 W7-M3 evidence-only: governance refusal termination is
            # attributed; selection behaviour is unchanged.
            _ws7_record_router_evidence(
                context=context,
                stage_id=stage_id,
                stage_result=stage_result,
                event_kind="termination",
                handling_disposition="refused",
                governance_disposition="refused",
                termination_kind="terminate_error",
                termination_reason="policy_violation",
            )
            return self._termination_next_step(
                stage_id=stage_id,
                reason="policy_violation",
                events=events,
                logical_time=logical_time,
                kind="terminate_error",
                metadata={"status": stage_result.status},
            )

        if stage_result.status == "error":
            error_transitions = tuple(
                transition for transition in outgoing if self._is_error_transition(transition)
            )

            # W7-M4 deterministic error routing (commission §6/§7). Precedence:
            # governance refusal (handled above), explicit priority (ascending —
            # the executable_plan bootstrap precedent at executable_plan.py:273
            # assigns priority = canonical authored index, and the run_chord.py
            # bootstrap orders error transitions ascending by the same tuple),
            # then authored source order. Same-priority ties fail explicitly
            # rather than being resolved incidentally (e.g. lexicographically).
            unsupported_priority_ids = sorted(
                transition.transition_id
                for transition in error_transitions
                if isinstance(transition.priority, bool)
                or not isinstance(transition.priority, int)
            )
            if unsupported_priority_ids:
                error = canonical_error(
                    origin="router",
                    code="runtime.router.termination_error",
                    message=(
                        f"Stage {stage_id!r} has error transitions with "
                        f"unsupported priority values"
                    ),
                    metadata={
                        "stage_id": stage_id,
                        "validation_kind": "unsupported_error_transition_priority",
                        "transition_ids": unsupported_priority_ids,
                    },
                )
                _ws7_record_router_evidence(
                    context=context,
                    stage_id=stage_id,
                    stage_result=stage_result,
                    event_kind="termination",
                    handling_disposition="unhandled",
                    governance_disposition="admitted",
                    termination_kind="terminate_error",
                    termination_reason="normal",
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

            transitions_by_id: dict[str, list[ExecutableTransition]] = {}
            for transition in error_transitions:
                transitions_by_id.setdefault(transition.transition_id, []).append(transition)
            duplicate_ids = sorted(
                transition_id
                for transition_id, group in transitions_by_id.items()
                if len(group) > 1
            )
            if duplicate_ids:
                error = canonical_error(
                    origin="router",
                    code="runtime.router.termination_error",
                    message=(
                        f"Stage {stage_id!r} has duplicate error transition IDs"
                    ),
                    metadata={
                        "stage_id": stage_id,
                        "validation_kind": "duplicate_error_transition_ids",
                        "transition_ids": duplicate_ids,
                    },
                )
                _ws7_record_router_evidence(
                    context=context,
                    stage_id=stage_id,
                    stage_result=stage_result,
                    event_kind="termination",
                    handling_disposition="unhandled",
                    governance_disposition="admitted",
                    termination_kind="terminate_error",
                    termination_reason="normal",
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

            # Authored-order precedence: priority carries the canonical authored
            # index (executable_plan.py), so (priority, transition_id) ascending
            # restores authored order; transition_id is the deterministic tie
            # key for equal priorities that ambiguity resolution then rejects.
            ordered = sorted(
                error_transitions,
                key=lambda transition: (transition.priority, transition.transition_id),
            )
            if len(ordered) > 1 and ordered[0].priority == ordered[1].priority:
                tied_ids = sorted(
                    transition.transition_id
                    for transition in ordered
                    if transition.priority == ordered[0].priority
                )
                error = canonical_error(
                    origin="router",
                    code="runtime.router.termination_error",
                    message=(
                        f"Stage {stage_id!r} has ambiguous error transitions "
                        f"sharing effective priority {ordered[0].priority}"
                    ),
                    metadata={
                        "stage_id": stage_id,
                        "validation_kind": "ambiguous_error_transition_priority",
                        "effective_priority": ordered[0].priority,
                        "transition_ids": tied_ids,
                    },
                )
                _ws7_record_router_evidence(
                    context=context,
                    stage_id=stage_id,
                    stage_result=stage_result,
                    event_kind="termination",
                    handling_disposition="unhandled",
                    governance_disposition="admitted",
                    termination_kind="terminate_error",
                    termination_reason="normal",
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

            if ordered:
                selected = ordered[0]
                # WS-7 W7-M4: error-transition selection under ratified
                # authored-order precedence. The M3 transition_selected record
                # now additionally carries effective_priority and the ratified
                # selection reason; the trace event is unchanged.
                _ws7_record_router_evidence(
                    context=context,
                    stage_id=stage_id,
                    stage_result=stage_result,
                    event_kind="transition_selected",
                    handling_disposition="unavailable",
                    governance_disposition="admitted",
                    transition_reference=selected.transition_id,
                    effective_priority=selected.priority,
                    selection_reason="authored_order_precedence",
                )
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
                    routing_metadata=canonical_payload(
                        {
                            "transition_id": selected.transition_id,
                            "route_kind": "error",
                            "effective_priority": selected.priority,
                            "selection_reason": "authored_order_precedence",
                            "trace_events": events,
                        }
                    ),
                )
            # WS-7 W7-M3 evidence-only: the unhandled-error termination is
            # attributed; no handler becomes eligible and no transition changes.
            _ws7_record_router_evidence(
                context=context,
                stage_id=stage_id,
                stage_result=stage_result,
                event_kind="termination",
                handling_disposition="unhandled",
                governance_disposition="admitted",
                termination_kind="terminate_error",
                termination_reason="unhandled_error",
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
                error = canonical_error(
                    origin="router",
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
            error = canonical_error(
                origin="router",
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
            routing_metadata=canonical_payload(routing_metadata),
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
            routing_metadata=canonical_payload(
                {
                    "trace_events": events,
                    "termination_reason": reason,
                    "logical_time": logical_time,
                }
            ),
            termination_payload=canonical_payload({"error": error}) if error is not None else None,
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
                "metadata": canonical_payload({"stage_id": stage_id, **dict(metadata)}),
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

    # W7-M4 AD-7 dormant-branch removal: the ``on_error`` attribute access was
    # proven unreachable — ``ExecutableTransition`` is a frozen slots dataclass
    # with no ``on_error`` field, so ``getattr`` could never return truthy, and
    # grep confirms no code sets ``on_error`` on transitions (only stage
    # ``error_handling["on_error"]`` and Scena ``continue_on_error``, which are
    # different namespaces). Removal changes no accepted selection (F15/F16).
    def _is_error_transition(self, transition: ExecutableTransition) -> bool:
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


__all__ = [
    "DefaultTransitionRouter",
    "PredicateEvaluatorProtocol",
    "TransitionRouter",
]
