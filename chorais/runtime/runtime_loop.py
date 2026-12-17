from __future__ import annotations

"""X.8.18 Runtime Loop Specification (Deterministic Execution Contract).

This module contains the runtime loop implementation and its governance-facing
deterministic execution contract documentation.

X.8.18 scope in this file is specification-only:
- documents canonical sequencing and metadata propagation contracts
- adds structural specification placeholders for X.9.x enforcement consumers
- keeps existing inline safety checks behind explicit hook controls

X.8.18 non-goals in this file:
- no new enforcement semantics
- no evaluator logic
- no provider/pipe implementation logic
- no persona/cluster transition execution changes
- no replay/audit semantics changes
- no async semantics

WS6-A note (AUTHORITY-CHORAIS-MVP-ER-01-WS6A-CLUSTER-EXECUTION-AND-PAUSE-
ADJUDICATION-01 §5.2, bounded descriptive correction): authored Chord cluster
STAGES now dispatch through the canonical stage executor (DefaultStageExecutor.
_execute_cluster_stage) under the narrow pause #1/#2 exceptions — persona
member execution, deterministic first_non_empty arbitration and WS-3 result
publication only. This module's loop-level contract is unchanged: persona/
cluster TRANSITION routing remains declarative here and no loop sequencing,
governance or replay semantics changed for WS6-A.
"""

from dataclasses import dataclass, field
from typing import Any, Literal, Mapping, Protocol

from .executable_plan import StagePolicy
from .parallel_coordinator import (
    STATUS_FAILED,
    STATUS_REFUSED,
    STATUS_SUCCEEDED,
    Participant,
    ParticipantOutcome,
    ParallelCoordinator,
    StrategyError,
    assert_quorum_attainable,
    merge_participant_events,
    parse_strategy,
    resolve_join_deadlines,
)
from .runtime_classes import (
    CanonicalError,
    ExecutablePlan,
    NextStep,
    PersonaRuntimeContext,
    RuntimeStep,
    RuntimeState,
    RuntimeTraceEvent,
    StageResult,
    canonical_error,
    canonical_payload,
    sort_runtime_trace_events,
)
from .runtime_loop_observability import (
    DefaultRuntimeLoopObserver,
    RuntimeLoopObserverProtocol,
    RuntimeObservabilityReport,
)
from .runtime_loop_debug import RuntimeLoopDebugCollector, RuntimeLoopDebugSnapshot
from .stage_executor import (
    WS3B_PLAN_STAGE_PREFIX,
    StageExecutor,
)
from .state_transition import StateTransitionEngine, StateTransitionSnapshot
from .transition_router import TransitionRouter


# ---------------------------------------------------------------------------
# X.8.18 Governance-Only Runtime Loop Contract Surfaces
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class StepExecutionSpec:
    """X.8.18 structural step contract for deterministic runtime sequencing.

    Governance-only semantics (X.9.x consumption target):
    - steps execute in canonical input order
    - no implicit reordering
    - no implicit parallelism
    - no implicit provider/pipe substitution
    - no implicit persona/cluster transitions
    """

    canonicalStepIds: tuple[str, ...] = ()
    sequencingMode: Literal["ordered"] = "ordered"
    allowsImplicitReordering: bool = False
    allowsImplicitParallelism: bool = False


@dataclass(frozen=True, slots=True)
class RuntimeErrorPropagationSpec:
    """X.8.18 structural error propagation contract.

    Governance-only semantics (X.9.x consumption target):
    - deterministic propagation to caller
    - no retry semantics
    - no fallback semantics
    - no masking/transformation semantics
    """

    deterministicPropagation: bool = True
    allowsRetry: bool = False
    allowsFallback: bool = False
    allowsMasking: bool = False
    allowsTransformation: bool = False


@dataclass(frozen=True, slots=True)
class RuntimeExecutionContract:
    """X.8.18 canonical runtime loop contract (governance-only).

    This structure formalizes runtime loop expectations without adding behavior.
    X.9.x enforcement layers consume this as specification metadata.
    """

    executionSpec: StepExecutionSpec = field(default_factory=StepExecutionSpec)
    errorSpec: RuntimeErrorPropagationSpec = field(default_factory=RuntimeErrorPropagationSpec)
    entrypointRequiresCanonicalRuntimeSteps: bool = True
    personaClusterTransitionsDeclarativeOnly: bool = True
    providerPipeRefsOpaqueExecutionEdges: bool = True
    enforcementDeferredToAdmission: bool = True


class RuntimeExecutionContractProtocol(Protocol):
    """X.8.18 protocol placeholder for future admission contract consumers."""

    executionSpec: StepExecutionSpec
    errorSpec: RuntimeErrorPropagationSpec
    entrypointRequiresCanonicalRuntimeSteps: bool


@dataclass(frozen=True, slots=True)
class RuntimeResult:
    status: Literal["success", "error", "terminated"]
    final_stage_id: str | None
    termination_reason: str | None
    accumulated_outputs: dict[str, Any]
    memory_deltas: dict[str, list[dict[str, Any]]]
    trace: list[RuntimeTraceEvent]
    canonical_errors: list[CanonicalError]
    observability_report: RuntimeObservabilityReport
    debug_snapshots: list[RuntimeLoopDebugSnapshot] = field(default_factory=list)
    # ECOS-A WU-6 (A5/D5): canonical digest-chain state advance over the
    # executed transitions (chorais/runtime/state_transition.py). The loop's
    # mutable RuntimeState remains adapter-internal and never appears in the
    # chain — the fold binds the loop-entry state snapshot plus lossless
    # transition records (predicate kind/expression/raw + priority).
    state_transition_snapshot: StateTransitionSnapshot | None = None


@dataclass(frozen=True, slots=True)
class RuntimeLoopConfig:
    debug_mode: bool = False
    # X.8.18R: explicit hook mode for policy/stage-limit checks.
    # Default preserves current inline behavior.
    enforcement_mode: Literal["inline", "deferred"] = "inline"
    enforce_policy_termination: bool = True
    enforce_max_stage_limit: bool = True


class RuntimeLoopProtocol(Protocol):
    """Runtime loop interface with X.8.18 canonical runtime step entrypoint.

    X.8.18 contract notes:
        - G-C1 runtime_steps contract remediation: ``runtime_steps`` must contain
            canonical RuntimeStep entries for executable plans.
    - runtime loop sequencing remains deterministic and explicit.
    - governance enforcement is deferred to X.9.x.
    """

    def run(
        self,
        *,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        runtime_steps: tuple[RuntimeStep, ...] = (),
    ) -> RuntimeResult:
        ...


@dataclass(slots=True)
class DefaultRuntimeLoop:
    """Deterministic runtime loop implementation with X.8.18 contract docs.

    X.8.18 specification notes (documentation-only):
    - deterministic stage progression via explicit transition routing
    - metadata propagation is explicit through context/plan/state/trace payloads
    - persona/cluster references in canonical runtime steps are declarative only
        (WS6-A bounded exception: authored cluster STAGE dispatch is executed
            by the stage executor under narrow pause #1/#2 exceptions;
            loop-level transition routing stays declarative)
    - provider/pipe refs are treated as opaque execution edges here
        - G-C1 runtime_steps contract remediation: runtime_steps is the canonical
            trace of the plan; sequencing source-of-truth remains plan+router in X.8
    - existing inline safety checks are retained and exposed through explicit hooks
    - X.9.x layers can switch hook mode without changing loop sequencing semantics
    """

    stage_executor: StageExecutor
    transition_router: TransitionRouter
    observer: RuntimeLoopObserverProtocol = field(default_factory=DefaultRuntimeLoopObserver)
    config: RuntimeLoopConfig = field(default_factory=RuntimeLoopConfig)

    def run(
        self,
        *,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        runtime_steps: tuple[RuntimeStep, ...] = (),
    ) -> RuntimeResult:
        """Execute runtime loop with deterministic sequencing.

        X.8.18 specification-only contract:
                - G-C1 runtime_steps contract remediation: canonical runtime steps are
                    required for executable plans and consumed as-is for observability
        - plan entrypoint + router decisions are sequencing source-of-truth
        - no implicit reordering/parallelism/substitution of runtime steps
        - no implicit persona or cluster transition execution semantics
              (WS6-A: cluster stage execution is explicit in the stage
                  executor; no implicit transition semantics are added here)
        - no provider/pipe governance decisions at this layer
        - errors propagate deterministically from loop outcomes
        - G-C1 runtime_steps contract remediation: canonical runtime steps are
          required for executable plans and consumed as-is for observability
        """

        trace: list[RuntimeTraceEvent] = []
        canonical_errors: list[CanonicalError] = []
        debug_collector = RuntimeLoopDebugCollector(enabled=self._debug_enabled(context))
        self._install_debug_hooks(debug_collector)

        entry_stage_id = str(plan.entry_stage_id or "")
        if not entry_stage_id or entry_stage_id not in plan.stages_by_id:
            error = canonical_error(
                origin="runtime",
                code="runtime.plan.invalid_entrypoint",
                message=f"Plan entrypoint {entry_stage_id!r} does not exist",
                metadata={"entry_stage_id": entry_stage_id},
            )
            canonical_errors.append(error)
            self._emit_event(
                state,
                trace,
                event_kind="runtime_loop_start",
                stage_id="runtime_loop",
                metadata={"entry_stage_id": entry_stage_id},
            )
            self.observer.on_loop_start(context, plan, state)
            self._emit_event(
                state,
                trace,
                event_kind="runtime_loop_observability_start",
                stage_id="runtime_loop",
                metadata={"entry_stage_id": entry_stage_id},
            )
            self.observer.on_loop_termination("runtime.plan.invalid_entrypoint", state)
            self._emit_event(
                state,
                trace,
                event_kind="runtime_loop_observability_end",
                stage_id="runtime_loop",
                metadata={"termination_reason": "runtime.plan.invalid_entrypoint"},
            )
            self._emit_event(
                state,
                trace,
                event_kind="runtime_loop_terminated",
                stage_id="runtime_loop",
                metadata={"termination_reason": "runtime.plan.invalid_entrypoint", "status": "error"},
            )
            return self._result(
                status="error",
                final_stage_id=None,
                termination_reason="runtime.plan.invalid_entrypoint",
                state=state,
                trace=trace,
                canonical_errors=canonical_errors,
                debug_snapshots=debug_collector.snapshots(),
            )

        state.current_stage_id = entry_stage_id
        state.stage_counter = 0
        state.logical_time = 0
        state.terminated = False
        runtime_steps = self._require_canonical_runtime_steps(plan=plan, runtime_steps=runtime_steps)

        # ECOS-A WU-6 (A5/D5) canonical state-advance wiring: the digest chain
        # binds the loop-entry state snapshot (mutable accumulation stays
        # adapter-internal and never enters hashes) plus the lossless record
        # of every executed transition.
        state_transition_entry_state = self._snapshot_runtime_state(state)
        state_transition_records: list[Any] = []

        # WS-4 L-FANOUT-S: Level-S deferred parallel stages (D2 §3) buffer
        # between authoring and their join flush locus. The buffer drains at
        # the first non-deferred stage and must never silently cross loop
        # termination (D2 §3 boundary rule).
        deferred_stage_ids: list[str] = []

        self._emit_event(
            state,
            trace,
            event_kind="runtime_loop_start",
            stage_id="runtime_loop",
            metadata={
                "entry_stage_id": entry_stage_id,
                # G-C1 runtime_steps contract remediation:
                # runtime_steps is canonical trace metadata; plan+router remains
                # sequencing source-of-truth in X.8.
                "canonical_runtime_step_ids": [step.step_id for step in runtime_steps],
            },
        )
        self.observer.on_loop_start(context, plan, state)
        self._emit_event(
            state,
            trace,
            event_kind="runtime_loop_observability_start",
            stage_id="runtime_loop",
            metadata={"entry_stage_id": entry_stage_id},
        )

        while True:
            current_stage_id = state.current_stage_id
            if current_stage_id not in plan.stages_by_id:
                error = canonical_error(
                    origin="runtime",
                    code="runtime.plan.invalid_transition",
                    message=f"Current stage {current_stage_id!r} does not exist in plan",
                    metadata={"stage_id": current_stage_id},
                )
                canonical_errors.append(error)
                self.observer.on_loop_termination("runtime.plan.invalid_transition", state)
                self._emit_event(
                    state,
                    trace,
                    event_kind="runtime_loop_observability_end",
                    stage_id=current_stage_id,
                    metadata={"termination_reason": "runtime.plan.invalid_transition"},
                )
                self._emit_event(
                    state,
                    trace,
                    event_kind="runtime_loop_terminated",
                    stage_id=current_stage_id,
                    metadata={"termination_reason": "runtime.plan.invalid_transition", "status": "error"},
                )
                return self._result(
                    status="error",
                    final_stage_id=current_stage_id,
                    termination_reason="runtime.plan.invalid_transition",
                    state=state,
                    trace=trace,
                    canonical_errors=canonical_errors,
                    debug_snapshots=debug_collector.snapshots(),
                    state_transition_entry_state=state_transition_entry_state,
                    state_transition_records=state_transition_records,
                )

            # WS-4 L-FANOUT-S posture detection (D2 §3, D3 §6): a Level-S
            # parallel marker stage buffers as a deferred participant; a join
            # locus flushes the buffer before its own body executes. A stage
            # declaring both postures is a loud materialisation ambiguity, not
            # a silently-picked interpretation.
            executing_stage = plan.stages_by_id[current_stage_id]
            stage_config = executing_stage.config
            has_block_invocations = (
                isinstance(stage_config.get("parallel_invocations"), (list, tuple))
                and bool(stage_config.get("parallel_invocations"))
            )
            level_s_marker = bool(stage_config.get("execution_parallel")) and not has_block_invocations
            join_locus = bool(stage_config.get("wait_for")) or bool(stage_config.get("aggregate_mode"))

            stage_deferred = False
            flush_evidence: dict[str, Any] | None = None
            flush_outputs: dict[str, Any] = {}
            flush_errors: list[CanonicalError] = []
            join_failed = False
            precomputed_result: StageResult | None = None
            if level_s_marker and join_locus:
                # D3 §6 composition rules: a stage cannot be both a Level-S
                # parallel participant and its own join flush locus.
                precomputed_result = StageResult(
                    status="error",
                    errors=[
                        canonical_error(
                            origin="runtime",
                            code="scena.materialisation.ambiguous_join_composition",
                            message=(
                                f"Stage {current_stage_id!r} declares both the "
                                "parallel execution marker and join semantics "
                                "(wait_for/aggregate_mode); a stage cannot be a "
                                "Level-S parallel participant and its own join "
                                "flush locus (D3 §6 composition rules)"
                            ),
                            metadata={"stage_id": current_stage_id},
                        )
                    ],
                )
            elif level_s_marker:
                deferred_stage_ids.append(current_stage_id)
                stage_deferred = True
            else:
                if deferred_stage_ids:
                    flush_outputs, flush_errors, flush_evidence, join_failed = self._flush_deferred_participants(
                        context=context,
                        plan=plan,
                        state=state,
                        join_stage_id=current_stage_id,
                        deferred_stage_ids=deferred_stage_ids,
                        trace=trace,
                    )
                    deferred_stage_ids = []
                elif bool(stage_config.get("wait_for")):
                    # RC-WS4-2 (Addendum WS4-B): a wait join locus reached with
                    # an empty deferral buffer is evaluated against the actual
                    # coordination scope. An authored wait never silently
                    # succeeds merely because the buffer is empty; success is
                    # permitted only where every named dependency was previously
                    # executed and its completion evidence remains available.
                    flush_outputs, flush_errors, flush_evidence, join_failed = self._validate_empty_scope_wait(
                        plan=plan,
                        state=state,
                        trace=trace,
                        join_stage_id=current_stage_id,
                    )
                elif bool(stage_config.get("aggregate_mode")):
                    # RC-FCP-1 (§7.1): an aggregate join locus reached with an
                    # empty deferral buffer is an authored coordination
                    # operation with no coordination scope. The aggregate body
                    # never executes on silent success — the refusal is
                    # attributable (stage, authored strategy, scope, reason).
                    flush_outputs, flush_errors, flush_evidence, join_failed = self._refuse_empty_scope_aggregate(
                        plan=plan,
                        state=state,
                        trace=trace,
                        join_stage_id=current_stage_id,
                    )
                if flush_errors and join_failed:
                    # D2 §3: a failed flush terminates the join stage's body —
                    # the buffered coordination semantics were not realised and
                    # are never silently discarded. RC-WS4-3: a successful join
                    # decision with warning-severity markers (D3 §7 ``timeout
                    # partial``) is NOT a failed flush; the body executes below
                    # and the markers ride in canonical_errors.
                    precomputed_result = StageResult(
                        status="error",
                        outputs=dict(flush_outputs),
                        errors=flush_errors,
                        events=[],
                    )

            debug_collector.start_stage(current_stage_id, state.logical_time, state)

            self._emit_event(
                state,
                trace,
                event_kind="stage_execution_start",
                stage_id=current_stage_id,
                metadata={"stage_id": current_stage_id},
            )
            self.observer.on_stage_start(current_stage_id, state)
            self._emit_event(
                state,
                trace,
                event_kind="stage_observability_start",
                stage_id=current_stage_id,
                metadata={"stage_id": current_stage_id},
            )

            # WS-4 L-FANOUT-S: the stage body executes exactly once, at the
            # canonical ceremony locus. Deferred markers, composition
            # ambiguities and failed flushes substitute a precomputed result
            # instead of executing the body; a successful flush merges its
            # outputs ahead of the body's own outputs.
            if stage_deferred:
                stage_result = StageResult(status="success", outputs={}, events=[])
            elif precomputed_result is not None:
                stage_result = precomputed_result
            else:
                stage_result = self.stage_executor.execute(
                    context=context,
                    plan=plan,
                    state=state,
                    stage_id=current_stage_id,
                )
                if flush_outputs:
                    stage_result.outputs = {**flush_outputs, **stage_result.outputs}
                if flush_errors and not join_failed:
                    # RC-WS4-3 (Addendum WS4-C §2 PARTIAL): a coordinator-success
                    # join carrying warning-severity timeout markers completes
                    # the stage normally; the markers stay attributable in
                    # canonical_errors, mirroring the Level-I flush locus.
                    stage_result.errors = [
                        *stage_result.errors,
                        *(dict(error) for error in flush_errors),
                    ]
            trace.extend(stage_result.events)
            canonical_errors.extend(dict(error) for error in stage_result.errors)

            stage_execution_end_metadata: dict[str, Any] = {
                "stage_id": current_stage_id,
                # WS-4 L-FANOUT-S: deferred Level-S markers report their
                # buffering posture, not the synthetic routing result.
                "status": "deferred" if stage_deferred else stage_result.status,
            }
            if flush_evidence is not None:
                # WS-4 L-FANOUT-S: Level-S join evidence rides in existing
                # stage ceremony metadata; no new trace event kind.
                stage_execution_end_metadata["join_flush"] = flush_evidence
            self._emit_event(
                state,
                trace,
                event_kind="stage_execution_end",
                stage_id=current_stage_id,
                metadata=stage_execution_end_metadata,
            )
            self.observer.on_stage_end(current_stage_id, stage_result, state)
            self._emit_event(
                state,
                trace,
                event_kind="stage_observability_end",
                stage_id=current_stage_id,
                metadata={
                    "stage_id": current_stage_id,
                    "status": stage_result.status,
                    "tool_invocations": self._count_stage_tool_invocations(stage_result.events),
                    "memory_operations": self._count_stage_memory_operations(stage_result.events),
                    "policy_violations": self._count_stage_policy_violations(stage_result.events),
                },
            )

            current_stage = plan.stages_by_id.get(current_stage_id)
            is_ingress_stage = (
                current_stage is not None
                and str(current_stage.stage_type).strip().lower() == "ingress"
            )
            if (
                self._policy_termination_checks_enabled()
                and not is_ingress_stage
                and self._contains_critical_policy_error(stage_result.errors)
            ):
                # WS-4 L-FANOUT-S: buffered Level-S participants never cross a
                # policy termination without their join flush (D2 §3 boundary
                # rule); the crossing is loud, never silent.
                if deferred_stage_ids:
                    return self._deferral_boundary_result(
                        deferred_stage_ids=deferred_stage_ids,
                        state=state,
                        trace=trace,
                        canonical_errors=canonical_errors,
                        debug_collector=debug_collector,
                        stage_id=current_stage_id,
                        state_transition_entry_state=state_transition_entry_state,
                        state_transition_records=state_transition_records,
                        finish_stage=True,
                    )
                # P0‑Prime ingress+gating remediation: ingress cannot be terminal
                # for policy denials that belong to governor/safety/evaluator.
                debug_collector.finish_stage(current_stage_id)
                self.observer.on_loop_termination("policy_violation", state)
                self._emit_event(
                    state,
                    trace,
                    event_kind="runtime_loop_observability_end",
                    stage_id=current_stage_id,
                    metadata={"termination_reason": "policy_violation"},
                )
                self._emit_event(
                    state,
                    trace,
                    event_kind="runtime_loop_terminated",
                    stage_id=current_stage_id,
                    metadata={"termination_reason": "policy_violation", "status": "error"},
                )
                return self._result(
                    status="error",
                    final_stage_id=current_stage_id,
                    termination_reason="policy_violation",
                    state=state,
                    trace=trace,
                    canonical_errors=canonical_errors,
                    debug_snapshots=debug_collector.snapshots(),
                    state_transition_entry_state=state_transition_entry_state,
                    state_transition_records=state_transition_records,
                )

            next_step = self.transition_router.route(
                context=context,
                plan=plan,
                state=state,
                stage_result=stage_result,
            )
            router_trace = self._router_trace_events(next_step)
            if router_trace:
                trace.extend(router_trace)
                state.logical_time = max(state.logical_time, max(event["logical_time"] for event in router_trace))
            self.observer.on_routing_decision(current_stage_id, next_step, state)
            self._emit_event(
                state,
                trace,
                event_kind="routing_observability",
                stage_id=current_stage_id,
                metadata={
                    "next_stage_id": str(next_step.next_stage_id or ""),
                    "termination_reason": str(next_step.termination_reason or ""),
                    "next_step_kind": next_step.kind,
                },
            )

            debug_collector.set_routing_decision(
                current_stage_id,
                {
                    "next_stage_id": str(next_step.next_stage_id or ""),
                    "termination_reason": str(next_step.termination_reason or ""),
                    "next_step_kind": str(next_step.kind),
                },
            )

            if next_step.kind != "next_stage":
                # WS-4 L-FANOUT-S: a router termination directly after a
                # deferred Level-S marker is the real deferral-crossing
                # scenario (D2 §3 boundary rule) — buffered participants never
                # reached a join flush; the crossing is loud.
                if deferred_stage_ids:
                    return self._deferral_boundary_result(
                        deferred_stage_ids=deferred_stage_ids,
                        state=state,
                        trace=trace,
                        canonical_errors=canonical_errors,
                        debug_collector=debug_collector,
                        stage_id=current_stage_id,
                        state_transition_entry_state=state_transition_entry_state,
                        state_transition_records=state_transition_records,
                        finish_stage=True,
                    )
                debug_collector.finish_stage(current_stage_id)
                termination_error = self._termination_error(next_step)
                if termination_error is not None:
                    canonical_errors.append(termination_error)
                status = "error" if next_step.kind == "terminate_error" else "terminated"
                reason = str(next_step.termination_reason or "terminated")
                self.observer.on_loop_termination(reason, state)
                self._emit_event(
                    state,
                    trace,
                    event_kind="runtime_loop_observability_end",
                    stage_id=current_stage_id,
                    metadata={"termination_reason": reason},
                )
                self._emit_event(
                    state,
                    trace,
                    event_kind="runtime_loop_terminated",
                    stage_id=current_stage_id,
                    metadata={"termination_reason": reason, "status": status},
                )
                return self._result(
                    status=status,
                    final_stage_id=current_stage_id,
                    termination_reason=reason,
                    state=state,
                    trace=trace,
                    canonical_errors=canonical_errors,
                    debug_snapshots=debug_collector.snapshots(),
                    state_transition_entry_state=state_transition_entry_state,
                    state_transition_records=state_transition_records,
                )

            next_stage_id = str(next_step.next_stage_id or "")
            if next_stage_id not in plan.stages_by_id:
                # WS-4 L-FANOUT-S: buffered Level-S participants never cross an
                # invalid-transition termination without their join flush (D2 §3
                # boundary rule); the crossing is loud, never silent.
                if deferred_stage_ids:
                    return self._deferral_boundary_result(
                        deferred_stage_ids=deferred_stage_ids,
                        state=state,
                        trace=trace,
                        canonical_errors=canonical_errors,
                        debug_collector=debug_collector,
                        stage_id=current_stage_id,
                        state_transition_entry_state=state_transition_entry_state,
                        state_transition_records=state_transition_records,
                        finish_stage=True,
                    )
                debug_collector.finish_stage(current_stage_id)
                error = canonical_error(
                    origin="runtime",
                    code="runtime.plan.invalid_transition",
                    message=f"Router selected unknown stage {next_stage_id!r}",
                    metadata={"stage_id": current_stage_id, "next_stage_id": next_stage_id},
                )
                canonical_errors.append(error)
                self.observer.on_loop_termination("runtime.plan.invalid_transition", state)
                self._emit_event(
                    state,
                    trace,
                    event_kind="runtime_loop_observability_end",
                    stage_id=current_stage_id,
                    metadata={"termination_reason": "runtime.plan.invalid_transition"},
                )
                self._emit_event(
                    state,
                    trace,
                    event_kind="runtime_loop_terminated",
                    stage_id=current_stage_id,
                    metadata={"termination_reason": "runtime.plan.invalid_transition", "status": "error"},
                )
                return self._result(
                    status="error",
                    final_stage_id=current_stage_id,
                    termination_reason="runtime.plan.invalid_transition",
                    state=state,
                    trace=trace,
                    canonical_errors=canonical_errors,
                    debug_snapshots=debug_collector.snapshots(),
                    state_transition_entry_state=state_transition_entry_state,
                    state_transition_records=state_transition_records,
                )

            debug_collector.finish_stage(current_stage_id)
            state.current_stage_id = next_stage_id
            self._record_state_transition(
                plan=plan,
                from_stage_id=current_stage_id,
                next_step=next_step,
                records=state_transition_records,
            )

            governance_metadata = self._effective_governance_metadata(context)
            max_stages = int(governance_metadata.get("max_stages_executed", 100))
            if self._max_stage_limit_checks_enabled() and state.stage_counter > max_stages:
                # WS-4 L-FANOUT-S: buffered Level-S participants never cross a
                # max-stage-limit termination without their join flush (D2 §3
                # boundary rule). This site's stage is already finished, so no
                # finish_stage is issued here.
                if deferred_stage_ids:
                    return self._deferral_boundary_result(
                        deferred_stage_ids=deferred_stage_ids,
                        state=state,
                        trace=trace,
                        canonical_errors=canonical_errors,
                        debug_collector=debug_collector,
                        stage_id=next_stage_id,
                        state_transition_entry_state=state_transition_entry_state,
                        state_transition_records=state_transition_records,
                        finish_stage=False,
                    )
                error = canonical_error(
                    origin="runtime",
                    code="runtime.policy.max_stage_limit_exceeded",
                    message=f"Runtime loop exceeded max_stages_executed={max_stages}",
                    metadata={
                        "max_stages_executed": max_stages,
                        "stage_counter": state.stage_counter,
                        "next_stage_id": next_stage_id,
                    },
                )
                canonical_errors.append(error)
                self.observer.on_loop_termination("max_stage_limit_exceeded", state)
                self._emit_event(
                    state,
                    trace,
                    event_kind="runtime_loop_observability_end",
                    stage_id=next_stage_id,
                    metadata={"termination_reason": "max_stage_limit_exceeded"},
                )
                self._emit_event(
                    state,
                    trace,
                    event_kind="runtime_loop_terminated",
                    stage_id=next_stage_id,
                    metadata={"termination_reason": "max_stage_limit_exceeded", "status": "error"},
                )
                return self._result(
                    status="error",
                    final_stage_id=next_stage_id,
                    termination_reason="max_stage_limit_exceeded",
                    state=state,
                    trace=trace,
                    canonical_errors=canonical_errors,
                    debug_snapshots=debug_collector.snapshots(),
                    state_transition_entry_state=state_transition_entry_state,
                    state_transition_records=state_transition_records,
                )

    def _deferral_boundary_result(
        self,
        *,
        deferred_stage_ids: list[str],
        state: RuntimeState,
        trace: list[RuntimeTraceEvent],
        canonical_errors: list[CanonicalError],
        debug_collector: RuntimeLoopDebugCollector,
        stage_id: str,
        state_transition_entry_state: RuntimeState,
        state_transition_records: tuple[Any, ...] | list[Any],
        finish_stage: bool,
    ) -> RuntimeResult:
        """WS-4 L-FANOUT-S (D2 §3 boundary rule): loud loop termination when
        buffered Level-S parallel participants cross a termination boundary
        without ever reaching a join flush."""
        code = "runtime.join.deferral_crossed_termination"
        if finish_stage:
            debug_collector.finish_stage(stage_id)
        canonical_errors.append(
            canonical_error(
                origin="runtime",
                code=code,
                message=(
                    f"Runtime loop terminated with {len(deferred_stage_ids)} deferred "
                    f"parallel stage(s) ({', '.join(deferred_stage_ids)}) that never "
                    "reached a join flush; authored coordination semantics were not "
                    "silently discarded"
                ),
                metadata={
                    "stage_id": stage_id,
                    "deferred_stage_ids": list(deferred_stage_ids),
                },
            )
        )
        self.observer.on_loop_termination(code, state)
        self._emit_event(
            state,
            trace,
            event_kind="runtime_loop_observability_end",
            stage_id=stage_id,
            metadata={"termination_reason": code},
        )
        self._emit_event(
            state,
            trace,
            event_kind="runtime_loop_terminated",
            stage_id=stage_id,
            metadata={"termination_reason": code, "status": "error"},
        )
        return self._result(
            status="error",
            final_stage_id=stage_id,
            termination_reason=code,
            state=state,
            trace=trace,
            canonical_errors=canonical_errors,
            debug_snapshots=debug_collector.snapshots(),
            state_transition_entry_state=state_transition_entry_state,
            state_transition_records=state_transition_records,
        )

    def _flush_deferred_participants(
        self,
        *,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        join_stage_id: str,
        deferred_stage_ids: list[str],
        trace: list[RuntimeTraceEvent],
    ) -> tuple[dict[str, Any], list[CanonicalError], dict[str, Any], bool]:
        """WS-4 L-FANOUT-S (D2 §3, D3 §6): drain buffered Level-S parallel
        stages into the join stage's fan-out, then aggregate per its authored
        strategy/timeout/determinism configuration.

        Returns ``(outputs, errors, evidence, join_failed)``. ``join_failed``
        distinguishes a coordinator-level failure (the join stage's body must
        not execute, D2 §3) from a successful join decision that carries
        warning-severity markers (e.g. the D3 §7 ``timeout partial``
        completion outcome, RC-WS4-3): the body executes normally and the
        markers ride in ``canonical_errors`` without failing the stage.
        """
        base_evidence: dict[str, Any] = {
            "stage_id": join_stage_id,
            "deferred_participants": list(deferred_stage_ids),
        }
        join_stage = plan.stages_by_id.get(join_stage_id)
        join_cfg: dict[str, Any] = dict(join_stage.config) if join_stage is not None else {}

        # Named semantics (D3 §4): wait_for names the required participants;
        # every named target must be a deferred Level-S participant.
        wait_raw = join_cfg.get("wait_for")
        wait_names = [str(name) for name in wait_raw] if isinstance(wait_raw, (list, tuple)) else []
        required_keys = [f"stage:{name}" for name in wait_names]
        deferred_keys = {f"stage:{sid}" for sid in deferred_stage_ids}

        required_set: frozenset[str] = frozenset()
        strategy = "all"
        quorum_n: int | None = None
        if wait_names:
            missing = [key for key in required_keys if key not in deferred_keys]
            if missing:
                return (
                    {},
                    [
                        canonical_error(
                            origin="runtime",
                            code="scena.materialisation.wait_target_not_parallel",
                            message=(
                                f"stage {join_stage_id!r} waits for parallel "
                                f"participant(s) {missing} that were never deferred "
                                "as Level-S parallel stages"
                            ),
                            metadata={"stage_id": join_stage_id, "missing_wait_targets": missing},
                        )
                    ],
                    base_evidence,
                    True,
                )
            strategy = "named"
            required_set = frozenset(required_keys)
            strategy_raw: Any = join_cfg.get("parallel_strategy")
            if strategy_raw is not None and strategy_raw != "named":
                return (
                    {},
                    [
                        canonical_error(
                            origin="runtime",
                            code="scena.materialisation.ambiguous_join_composition",
                            message=(
                                f"stage {join_stage_id!r} declares both wait_for named "
                                f"participants and a parallel_strategy {strategy_raw!r}; "
                                "the join semantics are ambiguous"
                            ),
                            metadata={"stage_id": join_stage_id, "parallel_strategy": str(strategy_raw)},
                        )
                    ],
                    base_evidence,
                    True,
                )
        else:
            strategy_raw = join_cfg.get("parallel_strategy")
            if strategy_raw is None:
                strategy = "all"
            else:
                try:
                    strategy, quorum_n = parse_strategy(strategy_raw)
                except StrategyError as exc:
                    return (
                        {},
                        [
                            canonical_error(
                                origin="runtime",
                                code=exc.code,
                                message=str(exc),
                                metadata={"stage_id": join_stage_id, **exc.metadata},
                            )
                        ],
                        base_evidence,
                        True,
                    )
                # C-7a (AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-
                # CORRECTION-01 §2.2): an aggregate declaring ``strategy named``
                # has no authored required-participant set — the aggregate
                # language provides no contract that names one. Reaching the
                # coordinator's NAMED decider with an empty required set would
                # interpret the join as silently satisfied. The invalid
                # combination is therefore refused loudly here, before any
                # participant execution or timeout resolution, with no
                # synthetic required set and no fallback to ALL. The wait
                # branch above legitimately derives strategy="named" from
                # wait_for and never reaches this refusal (D3 §4 guard already
                # rejects any authored strategy beside wait_for).
                if strategy == "named":
                    return (
                        {},
                        [
                            canonical_error(
                                origin="runtime",
                                code="runtime.join.aggregate_named_strategy_unsupported",
                                message=(
                                    f"stage {join_stage_id!r} declares > aggregate "
                                    f"strategy {strategy_raw!r}, but the aggregate "
                                    "language provides no authored required-participant "
                                    "set; an aggregate join cannot execute under NAMED "
                                    "semantics without one, so the composition is "
                                    "refused before any participant executes (C-7a)"
                                ),
                                metadata={
                                    "stage_id": join_stage_id,
                                    "parallel_strategy": str(strategy_raw),
                                    "available_deferred_participants": list(deferred_stage_ids),
                                    "reason": (
                                        "named strategy requires an authored "
                                        "required-participant set; no accepted contract "
                                        "provides one for > aggregate"
                                    ),
                                },
                            )
                        ],
                        base_evidence,
                        True,
                    )
        if quorum_n is not None:
            try:
                assert_quorum_attainable(quorum_n, len(deferred_stage_ids), stage_id=join_stage_id)
            except StrategyError as exc:
                return (
                    {},
                    [
                        canonical_error(
                            origin="runtime",
                            code=exc.code,
                            message=str(exc),
                            metadata={"stage_id": join_stage_id, **exc.metadata},
                        )
                    ],
                    base_evidence,
                    True,
                )

        # Timeout mapping (D2 §7): same reconciliation as the Level-B locus —
        # authored timeout defaults to ``continue``; a tighter host stage
        # policy clamps the authored deadline and can never be loosened.
        stage_policy = plan.stage_policies.get(join_stage_id)
        host_ms = (
            int(stage_policy.timeout_ms)
            if isinstance(stage_policy, StagePolicy) and stage_policy.timeout_ms is not None
            else None
        )
        try:
            timeout_mode, participant_deadline_s, scope_deadline_s = resolve_join_deadlines(
                join_cfg,
                stage_id=join_stage_id,
                host_timeout_ms=host_ms,
            )
        except StrategyError as exc:
            return (
                {},
                [
                    canonical_error(
                        origin="runtime",
                        code=exc.code,
                        message=str(exc),
                        metadata={"stage_id": join_stage_id, **exc.metadata},
                    )
                ],
                base_evidence,
                True,
            )
        deterministic = bool(join_cfg.get("deterministic"))

        # Fan-out: each deferred stage executes against its own forked state
        # (context isolation, D2 §6). Forks never advance the parent's
        # stage_counter; the parent advances its tool_invocation_counter once,
        # past the whole deferred population, in authored order.
        base_counter = int(state.tool_invocation_counter)
        participants: list[Participant] = []
        for index, deferred_stage_id in enumerate(deferred_stage_ids):
            fork = RuntimeState(
                current_stage_id=deferred_stage_id,
                logical_time=state.logical_time,
                stage_counter=state.stage_counter,
                tool_invocation_counter=base_counter + index,
                recursion_depth=state.recursion_depth,
                accumulated_outputs=dict(state.accumulated_outputs),
                memory_deltas={key: list(value) for key, value in state.memory_deltas.items()},
                stage_locals={},
            )

            def work(fork=fork, deferred_stage_id=deferred_stage_id) -> ParticipantOutcome:
                result = self.stage_executor.execute(
                    context=context,
                    plan=plan,
                    state=fork,
                    stage_id=deferred_stage_id,
                )
                if result.status == "success":
                    participant_status = STATUS_SUCCEEDED
                elif any(
                    str(error.get("code", "")).startswith("runtime.policy.")
                    # WS5-B P3 (disposition §4.2/§4.3): a persona admission
                    # refusal surfaces as ``runtime.stage.persona_execution_failed``
                    # carrying ``metadata.admission_code`` (X9.E002); the
                    # coordinator's FAILURE_STATUSES already excludes ``refused``
                    # participants from every strategy's selected population.
                    or (
                        isinstance(error.get("metadata"), Mapping)
                        and bool(error["metadata"].get("admission_code"))
                    )
                    for error in result.errors
                ):
                    participant_status = STATUS_REFUSED
                else:
                    participant_status = STATUS_FAILED
                return ParticipantOutcome(
                    status=participant_status,
                    outputs={f"stage:{deferred_stage_id}": canonical_payload(result.outputs)},
                    errors=tuple(dict(error) for error in result.errors),
                    events=tuple(dict(event) for event in result.events),
                    native_result=result,
                    metadata={"stage_id": deferred_stage_id, "stage_status": result.status},
                )

            participants.append(
                Participant(
                    key=f"stage:{deferred_stage_id}",
                    authored_order=index,
                    work=work,
                )
            )

        base_logical_time = int(state.logical_time)
        try:
            join_result = ParallelCoordinator().join(
                participants,
                strategy=strategy,
                quorum_n=quorum_n,
                required_set=required_set,
                timeout_mode=timeout_mode,
                scope_deadline_s=scope_deadline_s,
                participant_deadline_s=participant_deadline_s,
                deterministic=deterministic,
            )
        except StrategyError as exc:
            return (
                {},
                [
                    canonical_error(
                        origin="parallel_coordinator",
                        code=exc.code,
                        message=str(exc),
                        metadata={"stage_id": join_stage_id, **exc.metadata},
                    )
                ],
                base_evidence,
                True,
            )

        state.tool_invocation_counter = base_counter + len(deferred_stage_ids)
        evidence_keys = [record.key for record in join_result.records if record.outcome is not None]
        merged_events, next_logical_time = merge_participant_events(
            join_result.records,
            base_logical_time=base_logical_time + 1,
            aggregated_keys=evidence_keys,
        )
        state.logical_time = next_logical_time - 1
        trace.extend(merged_events)

        # Outputs follow join semantics on both success and failure: whatever
        # the coordinator aggregated is what the plan's accumulation records.
        merged_outputs = dict(join_result.merged_outputs)
        for key, payload in merged_outputs.items():
            state.accumulated_outputs[key] = payload

        # WS5-B (certified-surface disposition §3.2, surface 3): record the
        # eligible join-result population at the Level-S flush locus through
        # the SAME existing WS3-B recording contract used by the Level-B
        # parallel-block path — no second join-result store, resolver or
        # eligibility algorithm. Eligibility derives exclusively from the
        # coordinator's join evidence (``merge_order`` / ``decision.winner``),
        # so failed, refused, abandoned, cancelled and late participants stay
        # evidence-only and never become successful result values. Recording
        # is unconditional after the join (Level-B parity): a failed join
        # yields an empty eligible population, never a synthetic one. The
        # record is written to the PARENT state (the participant forks are
        # per-participant copies that are discarded here).
        #
        # Participant keys at this locus are ``stage:<deferred sid>`` (the
        # flush work callables emit their outputs under that key); the
        # author-facing participant ids follow the RC-WS3A-1 plan-prefix
        # convention used by the WS3-B recorder itself: a canonical plan sid
        # ``stage_<AuthoredName>`` maps to its authored stage name, while
        # non-plan sids pass through unchanged.
        pid_by_participant_key = {
            f"stage:{sid}": (
                sid[len(WS3B_PLAN_STAGE_PREFIX):]
                if sid.startswith(WS3B_PLAN_STAGE_PREFIX)
                else sid
            )
            for sid in deferred_stage_ids
        }
        if join_stage is not None:
            # The execution seam does NOT guarantee a concrete
            # DefaultStageExecutor: the canonical bootstrap wires a governed
            # wrapper (run_chord.py, protected) and accepted WS-4 test
            # harnesses use minimal execution doubles at this seam. Evidence
            # falsified the earlier cast-to-concrete design (15 accepted WS-4
            # tests failed with AttributeError on the wrapper/stubs), so the
            # recorder is resolved delegation-aware, mirroring the accepted
            # Level-B semantics where only DefaultStageExecutor-backed seams
            # record: follow ONLY the documented ``stage_executor``
            # delegation attribute (used by the governed bootstrap wrapper);
            # no arbitrary attribute walk and no second resolver or store.
            # Absence of a reachable recorder is NOT a silent governance
            # no-op: a downstream ``joins.`` reference against a missing
            # record fails loudly (binding.reference.unknown_join, existing
            # C-8a loudness posture), and canonical WS5-B execution evidence
            # (PP-16, E2E-B1..B6) demonstrates that recording actually occurs
            # (SF-2 consumer-level-evidence doctrine).
            recorder = getattr(self.stage_executor, "_ws3b_record_join_results", None)
            if recorder is None:
                delegate = getattr(self.stage_executor, "stage_executor", None)
                if delegate is not None:
                    recorder = getattr(delegate, "_ws3b_record_join_results", None)
            if recorder is not None:
                recorder(
                    context,
                    state,
                    stage=join_stage,
                    result=join_result,
                    pid_by_participant_key=pid_by_participant_key,
                )
        return (
            merged_outputs,
            [dict(error) for error in join_result.errors],
            {**dict(join_result.join_evidence), **base_evidence},
            join_result.status != "success",
        )

    def _validate_empty_scope_wait(
        self,
        *,
        plan: ExecutablePlan,
        state: RuntimeState,
        trace: list[RuntimeTraceEvent],
        join_stage_id: str,
    ) -> tuple[dict[str, Any], list[CanonicalError], dict[str, Any], bool]:
        """RC-WS4-2 (Addendum WS4-B): evaluate a ``> wait`` join locus against
        the actual coordination scope when no Level-S participants were
        deferred.

        WS4-B §2 taxonomy: valid pending participants (buffer non-empty and
        containing the names — handled by ``_flush_deferred_participants``);
        already-completed participants (success permitted only with valid
        completion evidence from an authorised record); invalid or unavailable
        participants; empty coordination scope (no silent success).

        WS4-B §3 mandatory rule: an authored wait SHALL NOT silently succeed
        merely because the deferred-participant buffer is empty. Where the
        named dependencies were previously executed and their completion
        evidence remains available through an authorised coordination record
        (accumulated stage outputs, join-flush outputs, or this run's own
        ``stage_execution_end`` success trace), successful completion MAY be
        permitted; otherwise the wait fails explicitly.

        Returns ``(outputs, errors, evidence, join_failed)``; non-empty
        ``errors`` means the wait is unsatisfied and the join stage's body must
        not execute (D2 §3). Every error returned here is a genuine failure of
        the authored coordination scope, so ``join_failed`` mirrors them.
        No synthetic participant completion is fabricated.
        """
        join_stage = plan.stages_by_id.get(join_stage_id)
        join_cfg: dict[str, Any] = dict(join_stage.config) if join_stage is not None else {}
        wait_raw = join_cfg.get("wait_for")
        wait_names = [str(name) for name in wait_raw] if isinstance(wait_raw, (list, tuple)) else []
        evidence: dict[str, Any] = {
            "stage_id": join_stage_id,
            "coordination_scope": "empty_deferral_buffer",
            "deferred_participants": [],
            "required_wait_targets": list(wait_names),
        }
        if not wait_names:
            return ({}, [], evidence, False)

        # D3 §4 composition guard preserved at the empty-scope locus (AI-4):
        # an authored strategy beside named wait participants is ambiguous and
        # stays loud here exactly as it is at the populated flush locus.
        strategy_raw: Any = join_cfg.get("parallel_strategy")
        if strategy_raw is not None and strategy_raw != "named":
            return (
                {},
                [
                    canonical_error(
                        origin="runtime",
                        code="scena.materialisation.ambiguous_join_composition",
                        message=(
                            f"stage {join_stage_id!r} declares both wait_for named "
                            f"participants and a parallel_strategy {strategy_raw!r}; "
                            "the join semantics are ambiguous"
                        ),
                        metadata={"stage_id": join_stage_id, "parallel_strategy": str(strategy_raw)},
                    )
                ],
                evidence,
                True,
            )

        completion_evidence: dict[str, Any] = {}
        unresolved: list[str] = []
        for name in wait_names:
            known = name in plan.stages_by_id
            record_kind: str | None = None
            if state.accumulated_outputs.get(name) is not None:
                record_kind = "accumulated_stage_outputs"
            elif state.accumulated_outputs.get(f"stage:{name}") is not None:
                record_kind = "join_flush_outputs"
            elif any(
                event.get("event_kind") == "stage_execution_end"
                and str((event.get("metadata") or {}).get("stage_id")) == name
                and str((event.get("metadata") or {}).get("status")) == "success"
                for event in trace
            ):
                record_kind = "stage_execution_trace"
            if not known:
                target_state = "unknown_participant"
                unresolved.append(name)
            elif record_kind is None:
                target_state = "no_pending_no_completion_evidence"
                unresolved.append(name)
            else:
                target_state = "completed_with_evidence"
            completion_evidence[name] = {
                "in_plan": known,
                "state": target_state,
                "evidence_record": record_kind,
            }
        evidence["completion_evidence"] = completion_evidence

        if unresolved:
            reason = (
                "empty coordination scope: no Level-S parallel participants were "
                "deferred and no valid completion evidence exists for the named "
                "dependency(ies)"
            )
            return (
                {},
                [
                    canonical_error(
                        origin="runtime",
                        code="runtime.join.wait_without_participants",
                        message=(
                            f"stage {join_stage_id!r} declares > wait for "
                            f"{wait_names!r} but the wait cannot be satisfied: {reason}; "
                            f"unresolved target(s): {unresolved!r}"
                        ),
                        metadata={
                            "stage_id": join_stage_id,
                            "required_wait_targets": list(wait_names),
                            "available_deferred_participants": [],
                            "completion_evidence": completion_evidence,
                            "unresolved_targets": list(unresolved),
                            "reason": reason,
                        },
                    )
                ],
                evidence,
                True,
            )

        evidence["wait_scope_resolution"] = "completed_dependencies_evidenced"
        return ({}, [], evidence, False)

    def _refuse_empty_scope_aggregate(
        self,
        *,
        plan: ExecutablePlan,
        state: RuntimeState,
        trace: list[RuntimeTraceEvent],
        join_stage_id: str,
    ) -> tuple[dict[str, Any], list[CanonicalError], dict[str, Any], bool]:
        """RC-FCP-1 (§7.1): refuse an aggregate join locus with an empty
        deferral buffer.

        An ``> aggregate`` stage authors a coordination operation over the
        ambient deferred-participant set. Reaching the locus with nothing
        deferred means the authored coordination never obtained a scope, so
        executing the body would silently discard the join semantics — the
        exact posture RC-WS4-2 eliminated for ``> wait``. The refusal happens
        before any body execution (D2 §3) and is fully attributable.

        Unlike the empty-scope wait (which may succeed against evidenced
        completion of its *named* targets), an aggregate names no targets and
        therefore has no completion-evidence path: an empty ambient scope is
        always a loud failure.

        Returns ``(outputs, errors, evidence, join_failed)``; non-empty
        ``errors`` means the aggregate stage's body must not execute.
        """
        join_stage = plan.stages_by_id.get(join_stage_id)
        join_cfg: dict[str, Any] = dict(join_stage.config) if join_stage is not None else {}
        strategy_raw: Any = join_cfg.get("parallel_strategy")
        timeout_raw: Any = join_cfg.get("timeout_mode")
        evidence: dict[str, Any] = {
            "stage_id": join_stage_id,
            "coordination_scope": "empty_deferral_buffer",
            "deferred_participants": [],
            "authored_strategy": str(strategy_raw) if strategy_raw is not None else None,
            "authored_timeout_mode": str(timeout_raw) if timeout_raw is not None else None,
            "available_deferred_participant_count": 0,
        }
        reason = (
            "empty coordination scope: the aggregate join locus was reached "
            "with no Level-S parallel participants deferred"
        )
        return (
            {},
            [
                canonical_error(
                    origin="runtime",
                    code="runtime.join.aggregate_without_participants",
                    message=(
                        f"stage {join_stage_id!r} declares > aggregate"
                        + (f" strategy {strategy_raw!r}" if strategy_raw is not None else "")
                        + " but the aggregate cannot execute: "
                        + reason
                        + "; authored coordination semantics are never "
                        "silently discarded"
                    ),
                    metadata={
                        "stage_id": join_stage_id,
                        "authored_strategy": str(strategy_raw) if strategy_raw is not None else None,
                        "available_deferred_participants": [],
                        "reason": reason,
                    },
                )
            ],
            evidence,
            True,
        )

    def _require_canonical_runtime_steps(
        self,
        *,
        plan: ExecutablePlan,
        runtime_steps: tuple[RuntimeStep, ...],
    ) -> tuple[RuntimeStep, ...]:
        """Validate runtime_steps contract at runtime loop entry.

        G-C1 runtime_steps contract remediation:
        - executable plans must provide non-empty canonical runtime_steps
        - each RuntimeStep must contain non-empty step_id and stage_id
        - each RuntimeStep.stage_id must map to an existing plan stage
        """

        canonical_steps = tuple(runtime_steps)
        if plan.stages_by_id and len(canonical_steps) == 0:
            raise ValueError(
                "Missing or invalid runtime_steps at runtime loop entry: "
                "executable plans require canonical runtime_steps"
            )

        known_stage_ids = set(plan.stages_by_id.keys())
        for index, step in enumerate(canonical_steps):
            if not isinstance(step, RuntimeStep):
                raise TypeError(f"runtime_steps[{index}] must be RuntimeStep")
            if not step.step_id.strip():
                raise ValueError(f"runtime_steps[{index}].step_id must be non-empty")
            if not step.stage_id.strip():
                raise ValueError(f"runtime_steps[{index}].stage_id must be non-empty")
            if step.stage_id not in known_stage_ids:
                raise ValueError(
                    f"runtime_steps[{index}].stage_id '{step.stage_id}' is not present in executable plan"
                )
        return canonical_steps

    def _debug_enabled(self, context: PersonaRuntimeContext) -> bool:
        if bool(self.config.debug_mode):
            return True
        debug_cfg = self._effective_governance_metadata(context).get("debug")
        if isinstance(debug_cfg, Mapping):
            return bool(debug_cfg.get("runtime_loop_debug", False))
        return False

    def _effective_governance_metadata(self, context: PersonaRuntimeContext) -> Mapping[str, Any]:
        # G3-R1 runtime context compatibility: runtime loop checks accept
        # ungoverned contexts and consult default posture when explicit
        # governance metadata is absent.
        explicit = dict(context.governanceMetadata)
        if explicit:
            return explicit
        return dict(context.default_governanceMetadata)

    def _policy_termination_checks_enabled(self) -> bool:
        return bool(self.config.enforce_policy_termination) and self.config.enforcement_mode == "inline"

    def _max_stage_limit_checks_enabled(self) -> bool:
        return bool(self.config.enforce_max_stage_limit) and self.config.enforcement_mode == "inline"

    def _install_debug_hooks(self, collector: RuntimeLoopDebugCollector) -> None:
        callback = collector.on_predicate_evaluated if collector.enabled else None
        governance_callback = collector.on_governance_decision if collector.enabled else None

        predicate_evaluator = getattr(self.transition_router, "predicate_evaluator", None)
        if predicate_evaluator is not None and hasattr(predicate_evaluator, "set_debug_callback"):
            try:
                predicate_evaluator.set_debug_callback(callback)
            except Exception:
                pass

        stage_predicate_evaluator = getattr(self.stage_executor, "predicate_evaluator", None)
        if stage_predicate_evaluator is not None and hasattr(stage_predicate_evaluator, "set_debug_callback"):
            try:
                stage_predicate_evaluator.set_debug_callback(callback)
            except Exception:
                pass

        tool_invoker = getattr(self.stage_executor, "tool_invoker", None)
        tool_governance = getattr(tool_invoker, "governance_enforcer", None)
        if tool_governance is not None and hasattr(tool_governance, "set_debug_callback"):
            try:
                tool_governance.set_debug_callback(governance_callback)
            except Exception:
                pass

        memory_governance = getattr(self.stage_executor, "memory_governance", None)
        if memory_governance is not None and hasattr(memory_governance, "set_debug_callback"):
            try:
                memory_governance.set_debug_callback(governance_callback)
            except Exception:
                pass

        memory_adapter = getattr(self.stage_executor, "memory_adapter", None)
        adapter_governance = getattr(memory_adapter, "governance_enforcer", None)
        if adapter_governance is not None and hasattr(adapter_governance, "set_debug_callback"):
            try:
                adapter_governance.set_debug_callback(governance_callback)
            except Exception:
                pass

    def _emit_event(
        self,
        state: RuntimeState,
        trace: list[RuntimeTraceEvent],
        *,
        event_kind: str,
        stage_id: str,
        metadata: Mapping[str, Any],
    ) -> None:
        state.logical_time += 1
        trace.append(
            {
                "event_id": f"{stage_id}:{state.logical_time:08d}:{event_kind}",
                "event_kind": event_kind,
                "source": "runtime_loop",
                "logical_time": state.logical_time,
                "metadata": canonical_payload({"stage_id": stage_id, **dict(metadata)}),
            }
        )

    def _router_trace_events(self, next_step: NextStep) -> list[RuntimeTraceEvent]:
        trace_events = next_step.routing_metadata.get("trace_events")
        if isinstance(trace_events, list):
            return [dict(event) for event in trace_events]
        return []

    def _termination_error(self, next_step: NextStep) -> CanonicalError | None:
        payload = next_step.termination_payload
        if not isinstance(payload, Mapping):
            return None
        error = payload.get("error")
        if not isinstance(error, Mapping):
            return None
        return {
            "severity": str(error.get("severity") or "error"),
            "code": str(error.get("code") or "runtime.router.termination_error"),
            "message": str(error.get("message") or "Router terminated with an error"),
            "origin": str(error.get("origin") or "router"),
            "metadata": canonical_payload(error.get("metadata") if isinstance(error.get("metadata"), Mapping) else {}),
        }

    def _contains_critical_policy_error(self, errors: list[CanonicalError]) -> bool:
        for error in errors:
            code = str(error.get("code", ""))
            severity = str(error.get("severity", ""))
            if code.startswith("runtime.policy.") and severity == "critical":
                return True
        return False

    def _result(
        self,
        *,
        status: Literal["success", "error", "terminated"],
        final_stage_id: str | None,
        termination_reason: str | None,
        state: RuntimeState,
        trace: list[RuntimeTraceEvent],
        canonical_errors: list[CanonicalError],
        debug_snapshots: list[RuntimeLoopDebugSnapshot],
        state_transition_entry_state: RuntimeState | None = None,
        state_transition_records: tuple[Any, ...] | list[Any] = (),
    ) -> RuntimeResult:
        state_transition_snapshot: StateTransitionSnapshot | None = None
        if state_transition_entry_state is not None:
            state_transition_snapshot = StateTransitionEngine().apply(
                prior_state=state_transition_entry_state,
                transitions=tuple(state_transition_records),
            )
        return RuntimeResult(
            status=status,
            final_stage_id=final_stage_id,
            termination_reason=termination_reason,
            accumulated_outputs=canonical_payload(state.accumulated_outputs),
            memory_deltas=self._canonical_memory_deltas(state.memory_deltas),
            trace=sort_runtime_trace_events(trace),
            canonical_errors=[dict(error) for error in canonical_errors],
            observability_report=self.observer.build_report(state),
            debug_snapshots=list(debug_snapshots),
            state_transition_snapshot=state_transition_snapshot,
        )

    @staticmethod
    def _snapshot_runtime_state(state: RuntimeState) -> RuntimeState:
        """Loop-entry state snapshot for the canonical digest chain (A5/D5).

        The snapshot freezes the state as of loop entry so the fold binds
        pre-execution content only; mutable accumulation during execution
        never enters hashes or replay surfaces.
        """
        return RuntimeState(
            current_stage_id=state.current_stage_id,
            logical_time=state.logical_time,
            stage_counter=state.stage_counter,
            tool_invocation_counter=state.tool_invocation_counter,
            recursion_depth=state.recursion_depth,
            accumulated_outputs=dict(state.accumulated_outputs),
            memory_deltas={key: list(value) for key, value in state.memory_deltas.items()},
            stage_locals=dict(state.stage_locals),
            terminated=state.terminated,
        )

    @staticmethod
    def _record_state_transition(
        *,
        plan: ExecutablePlan,
        from_stage_id: str,
        next_step: NextStep,
        records: list[Any],
    ) -> None:
        """Record the executed transition (lossless carriers) for the chain.

        The selected transition is recovered from the plan graph by the
        router-attributed ``transition_id`` so the record carries the full
        predicate IR and priority. A custom router that does not attribute a
        resolvable transition id contributes no record (the chain covers what
        the loop can attribute losslessly).
        """
        transition_id = str((next_step.routing_metadata or {}).get("transition_id", ""))
        if not transition_id:
            return
        for transition in plan.transition_graph.get(from_stage_id, ()):
            if transition.transition_id != transition_id:
                continue
            # Only complete lossless carriers enter the chain: a transition
            # without the full predicate-IR + priority carrier set (e.g.
            # duck-typed plan entries) contributes no record.
            if not hasattr(transition, "predicate_ir") or not hasattr(transition, "priority"):
                return
            records.append(transition)
            return

    def _count_stage_tool_invocations(self, events: list[RuntimeTraceEvent]) -> int:
        return sum(1 for event in events if event.get("event_kind") == "tool_invocation")

    def _count_stage_memory_operations(self, events: list[RuntimeTraceEvent]) -> int:
        modern = sum(1 for event in events if event.get("event_kind") == "memory_operation_end")
        if modern > 0:
            return modern
        legacy_kinds = {"memory_read", "memory_write", "memory_search", "memory_delete"}
        return sum(1 for event in events if event.get("event_kind") in legacy_kinds)

    def _count_stage_policy_violations(self, events: list[RuntimeTraceEvent]) -> int:
        return sum(1 for event in events if event.get("event_kind") == "policy_violation")

    def _canonical_memory_deltas(self, payload: Mapping[str, Any]) -> dict[str, list[dict[str, Any]]]:
        canonical = canonical_payload(payload)
        return {
            str(stage_id): [dict(item) for item in deltas]
            for stage_id, deltas in canonical.items()
            if isinstance(deltas, list)
        }


__all__ = [
    "DefaultRuntimeLoop",
    "RuntimeErrorPropagationSpec",
    "RuntimeExecutionContract",
    "RuntimeExecutionContractProtocol",
    "RuntimeLoopConfig",
    "RuntimeLoopProtocol",
    "RuntimeResult",
    "StepExecutionSpec",
]
