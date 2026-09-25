from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any, Literal, Mapping

from .distributed_hooks_v2 import DistributedRuntimeHooksV2
from .errors_v2 import CanonicalErrorEnvelopeV2, build_error_envelope
from .invocation_executor_v2 import InvocationExecutionErrorV2, InvocationExecutorV2, ProviderInvokerV2
from .invocation_planner_v2 import InvocationPlanningErrorV2, InvocationPlannerV2
from .persona_gate_v2 import PersonaGateErrorV2, PersonaGateV2
from .recovery_v2 import RecoveryEngineV2
from .replay_validation import ReplayValidationPipeline
from .routing_v2 import RoutingErrorV2, RoutingV2
from .sealing_v2 import SealedRuntimeArtifactsV2, SealingEngineV2
from .state_transition_v2 import StateTransitionEngineV2


RuntimeLoopV2State = str
STATE_PREPARED: RuntimeLoopV2State = "PREPARED"
STATE_PERSONA_GATED: RuntimeLoopV2State = "PERSONA_GATED"
STATE_ROUTED: RuntimeLoopV2State = "ROUTED"
STATE_PLANNED: RuntimeLoopV2State = "PLANNED"
STATE_EXECUTING: RuntimeLoopV2State = "EXECUTING"
STATE_ACCUMULATING: RuntimeLoopV2State = "ACCUMULATING"
STATE_SEALED: RuntimeLoopV2State = "SEALED"
STATE_FAILED: RuntimeLoopV2State = "FAILED"


def _canonical(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonical(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))}
    if isinstance(value, list):
        return [_canonical(item) for item in value]
    return value


def _canonical_json(value: Any) -> str:
    return json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _hash(value: Any) -> str:
    return hashlib.sha256(_canonical_json(value).encode("utf-8")).hexdigest()


# Batch L (HITL-3): hybrid replay reference contract. A replay reference is
# "full-envelope" when it carries any non-empty pipeline envelope component;
# otherwise it is a digest-only reference. Only full-envelope references are
# routed through the Batch D ReplayValidationPipeline; digest-only references
# bypass pipeline validation and are enforced solely by digest comparison
# (_enforce_replay_mode) after sealing.
_REPLAY_FULL_ENVELOPE_COMPONENTS: tuple[str, ...] = (
    "scena",
    "governance",
    "persona",
    "registry",
    "effective_ir",
)


def _is_full_envelope_replay_reference(replay_reference: Mapping[str, Any]) -> bool:
    return any(
        isinstance(replay_reference.get(component), Mapping) and replay_reference.get(component)
        for component in _REPLAY_FULL_ENVELOPE_COMPONENTS
    )


@dataclass(frozen=True, slots=True)
class RuntimeLoopV2Error:
    code: str
    message: str
    phase: RuntimeLoopV2State
    metadata: Mapping[str, Any]


@dataclass(frozen=True, slots=True)
class RuntimeLoopV2Request:
    execution_intent: Mapping[str, Any]
    effective_ir: Mapping[str, Any]
    runtime_context: Mapping[str, Any]
    determinism_profile: Mapping[str, Any]
    persona_context: Mapping[str, Any]
    route_candidates: Mapping[str, Any]
    invocation_budget: int
    replay_mode: str
    replay_reference: Mapping[str, Any] | None = None


@dataclass(frozen=True, slots=True)
class RuntimeLoopV2Result:
    state: RuntimeLoopV2State
    run_id: str
    phase_timeline: tuple[RuntimeLoopV2State, ...]
    errors: tuple[RuntimeLoopV2Error, ...]
    result_envelope: Mapping[str, Any]
    replay_envelope: Mapping[str, Any]
    debug_envelope: Mapping[str, Any]


class RuntimeLoopV2:
    """Runtime Loop v2 deterministic implementation aligned to B1.1 semantics."""

    def __init__(
        self,
        *,
        persona_gate: PersonaGateV2 | None = None,
        routing: RoutingV2 | None = None,
        planner: InvocationPlannerV2 | None = None,
        executor: InvocationExecutorV2 | None = None,
        transition_engine: StateTransitionEngineV2 | None = None,
        sealing: SealingEngineV2 | None = None,
        distributed_hooks: DistributedRuntimeHooksV2 | None = None,
        recovery_engine: RecoveryEngineV2 | None = None,
    ) -> None:
        self._persona_gate = persona_gate or PersonaGateV2()
        self._routing = routing or RoutingV2()
        self._planner = planner or InvocationPlannerV2()
        self._executor = executor or InvocationExecutorV2()
        self._transition_engine = transition_engine or StateTransitionEngineV2()
        self._sealing = sealing or SealingEngineV2()
        self._distributed_hooks = distributed_hooks or DistributedRuntimeHooksV2()
        self._recovery_engine = recovery_engine or RecoveryEngineV2()

    def run(self, *, request: RuntimeLoopV2Request, provider_invoker: ProviderInvokerV2) -> RuntimeLoopV2Result:
        state = STATE_PREPARED
        timeline: list[RuntimeLoopV2State] = [state]
        propagated_errors: list[CanonicalErrorEnvelopeV2] = []

        normalized_request = self._normalize_request(request)
        determinism_profile_id = self._determinism_profile_id(normalized_request)
        run_id = self._bind_run_id(normalized_request)

        try:
            self._validate_intake_contract(normalized_request)
            
            # HITL-3 Batch D: Validate replay envelope before execution
            replay_reference = normalized_request.get("replay_reference") or {}
            if replay_reference:
                self._validate_replay_envelope(replay_reference)

            persona_decision = self._persona_gate.evaluate(normalized_request["persona_context"])
            effective_ir = self._apply_persona_recovery_policy(
                effective_ir=normalized_request["effective_ir"],
                persona_allows_recovery=persona_decision.allow_recovery,
                allowed_compensating_actions=persona_decision.allowed_compensating_actions,
            )
            state = STATE_PERSONA_GATED
            timeline.append(state)

            route_plan = self._routing.resolve(
                effective_ir=effective_ir,
                persona_decision=persona_decision,
                route_candidates=normalized_request["route_candidates"],
            )
            state = STATE_ROUTED
            timeline.append(state)

            invocation_plan = self._planner.build(
                effective_ir=effective_ir,
                route_plan=route_plan,
                persona_decision=persona_decision,
            )
            self._enforce_budget(invocation_plan_size=len(invocation_plan.entries), invocation_budget=request.invocation_budget)
            state = STATE_PLANNED
            timeline.append(state)

            execution_report = self._executor.execute(plan=invocation_plan, provider_invoker=provider_invoker)
            state = STATE_EXECUTING
            timeline.append(state)

            transition_snapshot = self._transition_engine.apply(
                prior_state={"run_id": run_id, "persona_id": persona_decision.persona_id, "outputs": {}},
                execution_report=execution_report,
            )
            state = STATE_ACCUMULATING
            timeline.append(state)

            distributed = self._distributed_hooks.run(
                run_id=run_id,
                persona_id=persona_decision.persona_id,
                route_signature=route_plan.signature,
                sequence_watermark=max((record.sequence_index for record in execution_report.records), default=-1),
                state_hash=_hash(transition_snapshot.state),
                invocation_events=execution_report.debug_events,
                error_chain=(),
            )
            distributed_events = (
                {"kind": "partition", **dict(distributed.partition)},
                {"kind": "lease", **dict(distributed.lease)},
                {"kind": "commit", **dict(distributed.commit)},
                {"kind": "reconcile", **dict(distributed.reconcile)},
                {"kind": "replay_collector", **dict(distributed.replay_collector)},
            )

            sealed: SealedRuntimeArtifactsV2 = self._sealing.seal(
                run_id=run_id,
                normalized_input=normalized_request,
                phase_timeline=tuple(timeline),
                route_plan=route_plan,
                execution_report=execution_report,
                transition_snapshot=transition_snapshot,
                distributed_events=distributed_events,
            )

            self._enforce_replay_mode(
                replay_mode=normalized_request["replay_mode"],
                replay_reference=normalized_request.get("replay_reference") or {},
                result_envelope=sealed.result_envelope,
                replay_envelope=sealed.replay_envelope,
                error_chain=(),
            )

            state = STATE_SEALED
            timeline.append(state)
            return RuntimeLoopV2Result(
                state=state,
                run_id=run_id,
                phase_timeline=tuple(timeline),
                errors=(),
                result_envelope=sealed.result_envelope,
                replay_envelope=sealed.replay_envelope,
                debug_envelope=sealed.debug_envelope,
            )
        except PersonaGateErrorV2 as exc:
            propagated_errors.append(
                self._error_from_exception(exc=exc, phase=state, determinism_profile_id=determinism_profile_id)
            )
        except RoutingErrorV2 as exc:
            propagated_errors.append(
                self._error_from_exception(exc=exc, phase=state, determinism_profile_id=determinism_profile_id)
            )
        except InvocationPlanningErrorV2 as exc:
            propagated_errors.append(
                self._error_from_exception(exc=exc, phase=state, determinism_profile_id=determinism_profile_id)
            )
        except InvocationExecutionErrorV2 as exc:
            propagated_errors.append(
                self._error_from_exception(exc=exc, phase=state, determinism_profile_id=determinism_profile_id)
            )
        except IntakeContractErrorV2 as exc:
            propagated_errors.append(
                self._error_from_exception(exc=exc, phase=state, determinism_profile_id=determinism_profile_id)
            )
        except ReplayModeErrorV2 as exc:
            propagated_errors.append(
                self._error_from_exception(exc=exc, phase=state, determinism_profile_id=determinism_profile_id)
            )
        except ValueError as exc:
            propagated_errors.append(
                build_error_envelope(
                    code="E-RUNTIME-VALIDATION",
                    message=str(exc),
                    origin_phase=state,
                    transition_id="",
                    route_id="",
                    determinism_profile_id=determinism_profile_id,
                    metadata={},
                )
            )
        except Exception as exc:  # pragma: no cover
            propagated_errors.append(
                build_error_envelope(
                    code="E-RUNTIME-UNEXPECTED",
                    message=str(exc),
                    origin_phase=state,
                    transition_id="",
                    route_id="",
                    determinism_profile_id=determinism_profile_id,
                    metadata={},
                )
            )

        ordered_error_chain = self._ordered_error_chain(propagated_errors)
        recovered_chain = self._apply_compensating_actions(
            error_chain=ordered_error_chain,
            normalized_request=normalized_request,
        )

        distributed = self._distributed_hooks.run(
            run_id=run_id,
            persona_id=str((normalized_request.get("persona_context") or {}).get("persona_id") or ""),
            route_signature="",
            sequence_watermark=-1,
            state_hash=_hash({"errors": [item.to_mapping() for item in recovered_chain]}),
            invocation_events=(),
            error_chain=tuple(item.to_mapping() for item in recovered_chain),
        )
        distributed_failure_events: list[Mapping[str, Any]] = []
        for envelope in recovered_chain:
            failure_envelope = self._distributed_hooks.distributed_failure_envelope(
                partition=distributed.partition,
                lease=distributed.lease,
                commit=distributed.commit,
                canonical_error_envelope=envelope.to_mapping(),
            )
            distributed_failure_events.append(failure_envelope)
        distributed_reconcile = self._distributed_hooks.reconcile_distributed_errors(
            failure_envelopes=tuple(distributed_failure_events),
        )

        distributed_events = (
            {"kind": "partition", **dict(distributed.partition)},
            {"kind": "lease", **dict(distributed.lease)},
            {"kind": "commit", **dict(distributed.commit)},
            {"kind": "reconcile", **dict(distributed.reconcile)},
            {"kind": "replay_collector", **dict(distributed.replay_collector)},
            {"kind": "distributed_error_reconcile", **dict(distributed_reconcile)},
        )

        state = STATE_FAILED
        timeline.append(state)
        sealed_failure = self._sealing.seal_failure(
            run_id=run_id,
            normalized_input=normalized_request,
            phase_timeline=tuple(timeline),
            error_chain=tuple(item.to_mapping() for item in recovered_chain),
            distributed_events=distributed_events,
        )

        try:
            self._enforce_replay_mode(
                replay_mode=normalized_request["replay_mode"],
                replay_reference=normalized_request.get("replay_reference") or {},
                result_envelope=sealed_failure.result_envelope,
                replay_envelope=sealed_failure.replay_envelope,
                error_chain=tuple(item.to_mapping() for item in recovered_chain),
            )
        except ReplayModeErrorV2 as exc:
            replay_error = self._error_from_exception(
                exc=exc,
                phase=state,
                determinism_profile_id=determinism_profile_id,
            )
            recovered_chain.append(replay_error)
            sealed_failure = self._sealing.seal_failure(
                run_id=run_id,
                normalized_input=normalized_request,
                phase_timeline=tuple(timeline),
                error_chain=tuple(item.to_mapping() for item in recovered_chain),
                distributed_events=distributed_events,
            )

        return RuntimeLoopV2Result(
            state=state,
            run_id=run_id,
            phase_timeline=tuple(timeline),
            errors=tuple(
                RuntimeLoopV2Error(
                    code=item.code,
                    message=item.message,
                    phase=item.origin_phase,
                    metadata=item.to_mapping(),
                )
                for item in recovered_chain
            ),
            result_envelope=sealed_failure.result_envelope,
            replay_envelope=sealed_failure.replay_envelope,
            debug_envelope=sealed_failure.debug_envelope,
        )

    # Phase 7: Operator Configuration Integration
    def apply_operator_config(self, operator_config: Any) -> RuntimeLoopV2:
        """
        Apply operator configuration to runtime loop.
        
        Integration points:
        - Determinism threshold applied to determinism gates
        - Governance posture affects persona decision enforcement
        - Registry consistency level affects routing resolution
        - Provenance strictness affects state transition validation
        
        Returns self for method chaining.
        """
        if operator_config is None:
            return self
        
        # Store operator config for use during execution
        self._operator_config = operator_config
        
        # Extract determinism config
        determinism_cfg = getattr(operator_config, "determinism", None)
        if determinism_cfg:
            self._determinism_confidence_threshold = getattr(determinism_cfg, "confidence_threshold", 0.95)
            self._determinism_drift_sensitivity = getattr(determinism_cfg, "drift_sensitivity", "strict")
            self._enable_drift_detection = getattr(determinism_cfg, "enable_drift_detection", True)
        
        # Extract governance config
        governance_cfg = getattr(operator_config, "governance", None)
        if governance_cfg:
            self._governance_posture = getattr(governance_cfg, "governance_posture", "strict")
            self._require_governance_consistency = getattr(governance_cfg, "require_governance_consistency", True)
        
        # Extract registry config
        registry_cfg = getattr(operator_config, "registry", None)
        if registry_cfg:
            self._registry_conflict_strategy = getattr(registry_cfg, "conflict_strategy", "consensus-required")
            self._registry_consistency_level = getattr(registry_cfg, "consistency_level", "strong")
        
        # Extract provenance config
        provenance_cfg = getattr(operator_config, "provenance", None)
        if provenance_cfg:
            self._provenance_strictness = getattr(provenance_cfg, "provenance_strictness", "strict")
            self._require_lineage_consistency = getattr(provenance_cfg, "require_lineage_consistency", True)
        
        # Extract envelope config
        envelope_cfg = getattr(operator_config, "envelope", None)
        if envelope_cfg:
            self._envelope_sealing_strictness = getattr(envelope_cfg, "envelope_sealing_strictness", "strict")
            self._require_governance_metadata = getattr(envelope_cfg, "require_governance_metadata", True)
            self._require_provenance_metadata = getattr(envelope_cfg, "require_provenance_metadata", True)
        
        return self
    
    def get_operator_config(self) -> Any | None:
        """Get currently applied operator configuration."""
        return getattr(self, "_operator_config", None)

    def _normalize_request(self, request: RuntimeLoopV2Request) -> Mapping[str, Any]:
        execution_intent = request.execution_intent
        effective_ir = request.effective_ir
        runtime_context = request.runtime_context
        determinism_profile = request.determinism_profile
        persona_context = request.persona_context
        route_candidates = request.route_candidates
        replay_reference = request.replay_reference
        return _canonical(
            {
                "execution_intent": execution_intent,
                "effective_ir": effective_ir,
                "runtime_context": runtime_context,
                "determinism_profile": determinism_profile,
                "persona_context": persona_context,
                "route_candidates": route_candidates,
                "invocation_budget": int(request.invocation_budget),
                "replay_mode": str(request.replay_mode or "STRICT_REPLAY"),
                "replay_reference": replay_reference or {},
            }
        )

    def _validate_intake_contract(self, normalized_request: Mapping[str, Any]) -> None:
        checks: tuple[tuple[str, bool, str], ...] = (
            ("execution_intent", isinstance(normalized_request.get("execution_intent"), Mapping), "must be a mapping"),
            ("persona_context", isinstance(normalized_request.get("persona_context"), Mapping), "must be a mapping"),
            ("determinism_profile", isinstance(normalized_request.get("determinism_profile"), Mapping), "must be a mapping"),
            ("route_candidates", isinstance(normalized_request.get("route_candidates"), Mapping), "must be a mapping"),
            ("invocation_budget", isinstance(normalized_request.get("invocation_budget"), int), "must be an integer"),
            (
                "replay_mode",
                str(normalized_request.get("replay_mode") or "") in {"STRICT_REPLAY", "VALIDATING_REPLAY"},
                "must be STRICT_REPLAY or VALIDATING_REPLAY",
            ),
        )
        failed = [field for field, ok, _ in checks if not ok]
        if failed:
            raise IntakeContractErrorV2(
                code="E-RUNTIME-INTAKE-INVALID",
                message="invalid evaluator-runtime intake envelope",
                metadata={"failed_fields": failed},
            )

        execution_intent = normalized_request.get("execution_intent")
        if isinstance(execution_intent, Mapping):
            intent_id = str(execution_intent.get("intent_id") or "").strip()
            if not intent_id:
                raise IntakeContractErrorV2(
                    code="E-RUNTIME-INTAKE-MISSING-INTENT",
                    message="execution_intent.intent_id is required",
                    metadata={"field": "execution_intent.intent_id"},
                )

        determinism_profile = normalized_request.get("determinism_profile")
        if isinstance(determinism_profile, Mapping):
            profile_id = str(determinism_profile.get("profile_id") or "").strip()
            if not profile_id:
                raise IntakeContractErrorV2(
                    code="E-RUNTIME-INTAKE-MISSING-DETERMINISM-PROFILE",
                    message="determinism_profile.profile_id is required",
                    metadata={"field": "determinism_profile.profile_id"},
                )

    def _validate_replay_envelope(self, replay_reference: Mapping[str, Any]) -> None:
        """
        HITL-3 Batch D: Validate replay envelope before execution.

        Batch L hybrid contract (L-R1): the full validation pipeline runs only
        for full-envelope replay references (scena/governance/persona/
        registry/effective_ir present). Digest-only references bypass pipeline
        validation; their integrity is enforced by digest comparison in
        _enforce_replay_mode after sealing.

        Full-envelope mode validates:
        - Scena validation
        - Governance validation
        - Persona/profile validation
        - Registry validation
        - EffectiveIR validation

        Raises ReplayModeErrorV2 if a full envelope contains invalid data.
        """
        if not _is_full_envelope_replay_reference(replay_reference):
            return

        pipeline = ReplayValidationPipeline()
        result = pipeline.validate(replay_reference)
        
        if not result.is_valid:
            # Convert validation errors to deterministic JSON
            error_details = {
                "validation_errors": [e.to_dict() for e in result.errors],
                "validation_warnings": [w.to_dict() for w in result.warnings],
            }
            raise ReplayModeErrorV2(
                code="E-REPLAY-VALIDATION-FAILED",
                message=f"replay envelope validation failed: {len(result.errors)} error(s)",
                metadata=error_details,
            )

    def _apply_persona_recovery_policy(
        self,
        *,
        effective_ir: Mapping[str, Any],
        persona_allows_recovery: bool,
        allowed_compensating_actions: tuple[str, ...],
    ) -> Mapping[str, Any]:
        invocations = effective_ir.get("invocations")
        if not isinstance(invocations, list):
            return effective_ir
        normalized_invocations: list[dict[str, Any]] = []
        for invocation in invocations:
            if not isinstance(invocation, Mapping):
                continue
            payload = invocation.get("input")
            if not isinstance(payload, Mapping):
                payload = {}
            compensating = payload.get("compensating_actions")
            if not isinstance(compensating, list):
                compensating = []
            filtered_compensating = [
                action
                for action in sorted({str(item).strip() for item in compensating if str(item).strip()})
                if action in set(allowed_compensating_actions)
            ]
            updated_payload = {
                **dict(payload),
                "persona_allows_recovery": bool(persona_allows_recovery),
                "compensating_actions": filtered_compensating,
            }
            normalized_invocations.append({**dict(invocation), "input": updated_payload})
        return {**dict(effective_ir), "invocations": normalized_invocations}

    def _bind_run_id(self, normalized_request: Mapping[str, Any]) -> str:
        runtime_context = normalized_request.get("runtime_context")
        seed = ""
        if isinstance(runtime_context, Mapping):
            seed = str(runtime_context.get("determinism_seed") or "")
        semantic_request = dict(normalized_request)
        semantic_request["replay_reference"] = {}
        payload_hash = _hash(semantic_request)
        return f"runv2-{hashlib.sha256(f'{seed}:{payload_hash}'.encode('utf-8')).hexdigest()[:16]}"

    def _determinism_profile_id(self, normalized_request: Mapping[str, Any]) -> str:
        determinism_profile = normalized_request.get("determinism_profile")
        if isinstance(determinism_profile, Mapping):
            return str(determinism_profile.get("profile_id") or "").strip()
        return ""

    def _enforce_budget(self, *, invocation_plan_size: int, invocation_budget: int) -> None:
        if invocation_budget < 1:
            raise ValueError("invocation_budget must be >= 1")
        if invocation_plan_size > invocation_budget:
            raise ValueError("invocation plan exceeds invocation budget")

    def _enforce_replay_mode(
        self,
        *,
        replay_mode: Literal["STRICT_REPLAY", "VALIDATING_REPLAY"] | str,
        replay_reference: Mapping[str, Any],
        result_envelope: Mapping[str, Any],
        replay_envelope: Mapping[str, Any],
        error_chain: tuple[Mapping[str, Any], ...],
    ) -> None:
        if not replay_reference:
            return

        expected_route_plan_digest = str(replay_reference.get("route_plan_digest") or "")
        expected_transition_chain = tuple(str(item) for item in replay_reference.get("transition_digest_chain") or ())
        expected_execution_order = tuple(str(item) for item in replay_reference.get("execution_order_vector") or ())
        expected_output_digest = str(replay_reference.get("output_digest") or "")
        expected_state_hash = str(replay_reference.get("final_state_hash") or "")
        expected_error_chain_digest = str(replay_reference.get("error_chain_digest") or "")
        expected_error_codes = tuple(str(item) for item in replay_reference.get("error_codes") or ())

        actual_route_plan_digest = str(replay_envelope.get("route_plan_digest") or "")
        actual_transition_chain = tuple(str(item) for item in replay_envelope.get("transition_digest_chain") or ())
        determinism_evidence = result_envelope.get("determinism_evidence")
        actual_execution_order: tuple[str, ...] = ()
        if isinstance(determinism_evidence, Mapping):
            actual_execution_order = tuple(str(item) for item in determinism_evidence.get("execution_order_vector") or ())
        actual_output_digest = str(replay_envelope.get("output_digest") or "")
        actual_state_hash = str(replay_envelope.get("final_state_hash") or "")
        actual_error_chain_digest = str(replay_envelope.get("error_chain_digest") or "")
        actual_error_codes = tuple(str(item.get("code") or "") for item in error_chain)

        mismatches: dict[str, Any] = {}
        if expected_route_plan_digest and expected_route_plan_digest != actual_route_plan_digest:
            mismatches["route_plan_digest"] = {
                "expected": expected_route_plan_digest,
                "actual": actual_route_plan_digest,
            }
        if expected_transition_chain and expected_transition_chain != actual_transition_chain:
            mismatches["transition_digest_chain"] = {
                "expected": list(expected_transition_chain),
                "actual": list(actual_transition_chain),
            }
        if expected_execution_order and expected_execution_order != actual_execution_order:
            mismatches["execution_order_vector"] = {
                "expected": list(expected_execution_order),
                "actual": list(actual_execution_order),
            }
        if expected_output_digest and expected_output_digest != actual_output_digest:
            mismatches["output_digest"] = {
                "expected": expected_output_digest,
                "actual": actual_output_digest,
            }
        if expected_state_hash and expected_state_hash != actual_state_hash:
            mismatches["final_state_hash"] = {
                "expected": expected_state_hash,
                "actual": actual_state_hash,
            }
        if expected_error_chain_digest and expected_error_chain_digest != actual_error_chain_digest:
            mismatches["error_chain_digest"] = {
                "expected": expected_error_chain_digest,
                "actual": actual_error_chain_digest,
            }
        if expected_error_codes and expected_error_codes != actual_error_codes:
            mismatches["error_codes"] = {
                "expected": list(expected_error_codes),
                "actual": list(actual_error_codes),
            }

        if not mismatches:
            return

        if str(replay_mode) == "STRICT_REPLAY":
            raise ReplayModeErrorV2(
                code="E-REPLAY-STRICT-MISMATCH",
                message="strict replay mismatch",
                metadata={"mismatches": mismatches},
            )

        if str(replay_mode) == "VALIDATING_REPLAY":
            raise ReplayModeErrorV2(
                code="E-REPLAY-VALIDATION-MISMATCH",
                message="validating replay mismatch",
                metadata={"mismatches": mismatches, "debug_fields_ignored": True},
            )

    def _error_metadata(
        self,
        *,
        phase: RuntimeLoopV2State,
        determinism_profile_id: str,
        transition_id: str = "",
        route_id: str = "",
    ) -> dict[str, Any]:
        return {
            "origin_phase": str(phase),
            "transition_id": str(transition_id),
            "route_id": str(route_id),
            "determinism_profile_id": str(determinism_profile_id),
        }

    def _error_from_exception(
        self,
        *,
        exc: Exception,
        phase: RuntimeLoopV2State,
        determinism_profile_id: str,
    ) -> CanonicalErrorEnvelopeV2:
        code = getattr(exc, "code", "E-RUNTIME-ERROR")
        message = getattr(exc, "message", str(exc))
        metadata = getattr(exc, "metadata", {})
        if not isinstance(metadata, Mapping):
            metadata = {}
        merged = dict(metadata)
        transition_id = str(merged.get("transition_id") or merged.get("invocation_id") or "")
        route_id = str(merged.get("route_id") or "")
        recovery_action = str(merged.get("recovery_action") or "")
        return build_error_envelope(
            code=str(code),
            message=str(message),
            origin_phase=phase,
            transition_id=transition_id,
            route_id=route_id,
            determinism_profile_id=determinism_profile_id,
            metadata=merged,
            recovery_action=recovery_action,
        )

    def _ordered_error_chain(
        self,
        propagated_errors: list[CanonicalErrorEnvelopeV2],
    ) -> list[CanonicalErrorEnvelopeV2]:
        return sorted(
            propagated_errors,
            key=lambda item: (
                str(item.origin_phase),
                str(item.transition_id),
                str(item.route_id),
                str(item.code),
            ),
        )

    def _apply_compensating_actions(
        self,
        *,
        error_chain: list[CanonicalErrorEnvelopeV2],
        normalized_request: Mapping[str, Any],
    ) -> list[CanonicalErrorEnvelopeV2]:
        execution_intent = normalized_request.get("execution_intent")
        if not isinstance(execution_intent, Mapping):
            return list(error_chain)
        compensation = execution_intent.get("compensating_actions")
        if not isinstance(compensation, list):
            return list(error_chain)
        persona_context = normalized_request.get("persona_context")
        allowed_actions: set[str] | None = None
        if isinstance(persona_context, Mapping):
            policy = persona_context.get("policy")
            if isinstance(policy, Mapping):
                raw_allowed = policy.get("allowed_compensating_actions")
                if isinstance(raw_allowed, list):
                    allowed_actions = {str(item).strip() for item in raw_allowed if str(item).strip()}

        ordered_actions = tuple(sorted({str(item).strip() for item in compensation if str(item).strip()}))
        if allowed_actions is not None:
            ordered_actions = tuple(action for action in ordered_actions if action in allowed_actions)
        if not ordered_actions:
            return list(error_chain)

        updated: list[CanonicalErrorEnvelopeV2] = []
        for envelope in error_chain:
            updated.append(
                build_error_envelope(
                    code=envelope.code,
                    message=envelope.message,
                    origin_phase=envelope.origin_phase,
                    transition_id=envelope.transition_id,
                    route_id=envelope.route_id,
                    determinism_profile_id=envelope.determinism_profile_id,
                    metadata={
                        **dict(envelope.metadata),
                        "compensating_actions": list(ordered_actions),
                    },
                    severity=envelope.severity,
                    recoverability_class=envelope.recoverability_class,
                    recovery_action="COMPENSATING_ACTIONS_EXECUTED",
                )
            )
        return updated


@dataclass(frozen=True, slots=True)
class IntakeContractErrorV2(Exception):
    code: str
    message: str
    metadata: Mapping[str, Any]

    def __str__(self) -> str:
        return f"{self.code}: {self.message}"


@dataclass(frozen=True, slots=True)
class ReplayModeErrorV2(Exception):
    code: str
    message: str
    metadata: Mapping[str, Any]

    def __str__(self) -> str:
        return f"{self.code}: {self.message}"
