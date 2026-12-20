from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Protocol

from .accepted_output_journal import output_digest
from .runtime_classes import (
    CanonicalError,
    GOVERNANCE_ENFORCEMENT_POINTS,
    PersonaRuntimeContext,
    RuntimeState,
    RuntimeTraceEvent,
    governance_evidence_record,
    governance_policy_attribution,
    to_canonical_dict,
)


@dataclass(frozen=True, slots=True)
class PolicyViolationOutcome:
    canonical_error: CanonicalError
    terminate_run: bool
    termination_reason: str | None
    diagnostics: dict[str, Any]


class PolicyViolationHandlerProtocol(Protocol):
    def handle(
        self,
        *,
        violation: CanonicalError,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str | None,
        enforcement_point: str = "authoring_validation",
    ) -> PolicyViolationOutcome:
        ...


@dataclass(slots=True)
class DefaultPolicyViolationHandler:
    default_action: str = "fatal"

    def handle(
        self,
        *,
        violation: CanonicalError,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str | None,
        enforcement_point: str = "authoring_validation",
    ) -> PolicyViolationOutcome:
        # WS-7 M1 (DP-4, commission §9 surface grant): additive refusal
        # attribution only. Action resolution, event_id format and the
        # enforcement outcome are unchanged; unknown enforcement points fail
        # typed validation (commission §4).
        if enforcement_point not in GOVERNANCE_ENFORCEMENT_POINTS:
            raise ValueError(
                f"unknown governance enforcement point: {enforcement_point!r}"
            )
        canonical_violation = self._canonicalize_violation(violation)

        policy = self._as_mapping(context.governanceMetadata).get("policy_violation_policies")
        policy_map = self._as_mapping(policy)

        action, rule_source = self._resolve_action(canonical_violation, policy_map)
        handled_error = self._apply_action(canonical_violation, action, policy_map)

        terminate_run = action == "fatal" or (
            action == "escalate" and bool(policy_map.get("escalate_terminate", True))
        )
        termination_reason = "policy_violation_fatal" if terminate_run else None

        effective_stage_id = stage_id or state.current_stage_id or "runtime"
        governance_attribution = self._ws7_policy_attribution(context)
        event = self._build_trace_event(
            stage_id=effective_stage_id,
            logical_time=int(state.logical_time) + 1,
            error=handled_error,
            terminate_run=terminate_run,
            termination_reason=termination_reason,
            governance_attribution=governance_attribution,
            enforcement_point=enforcement_point,
        )
        # WS-7 M1 (DP-4): governance-evidence carriage. The handler is a
        # wrapper surface with no journal, so the evidence record is exposed
        # through diagnostics; it is only constructed when an execution
        # identity exists (the evidence contract requires a non-empty
        # execution_id) — absence is explicit, never fabricated.
        governance_evidence: dict[str, Any] | None = None
        governance_evidence_digest: str | None = None
        trace_id = str(getattr(context, "trace_id", "") or "")
        if trace_id:
            payload = governance_evidence_record(
                decision_id=(
                    f"governance:{trace_id}:{effective_stage_id}::"
                    f"{enforcement_point}"
                ),
                execution_id=trace_id,
                enforcement_point=enforcement_point,
                decision="refused",
                execution_disposition=(
                    "run_terminated" if terminate_run else "violation_warned"
                ),
                policy=governance_attribution,
                stage_id=effective_stage_id or None,
                subject_id=str(getattr(context, "persona_id", "") or "") or None,
            )
            governance_evidence = payload
            governance_evidence_digest = output_digest(dict(payload))

        return PolicyViolationOutcome(
            canonical_error=handled_error,
            terminate_run=terminate_run,
            termination_reason=termination_reason,
            diagnostics={
                "action": action,
                "rule_source": rule_source,
                "trace_event": event,
                "deterministic": True,
                "enforcement_point": enforcement_point,
                "governance_attribution": governance_attribution,
                "governance_evidence": governance_evidence,
                "governance_evidence_digest": governance_evidence_digest,
            },
        )

    def _ws7_policy_attribution(self, context: PersonaRuntimeContext) -> dict[str, Any]:
        """WS-7 M1 (DP-4): policy attribution from runtime context surfaces.

        Identity precedence: ``governanceMetadata['governanceId']`` then the
        required ``governance_profile_id``. Version precedence:
        ``governanceMetadata['governance_schema_version']`` then the G3-H2
        runtime default. Absence is classified explicitly, never fabricated.
        """
        governance_metadata = self._as_mapping(getattr(context, "governanceMetadata", {}))
        identity = str(governance_metadata.get("governanceId") or "").strip() or None
        version = (
            str(governance_metadata.get("governance_schema_version") or "").strip() or None
        )
        from_metadata = identity is not None or version is not None
        if identity is None:
            identity = str(getattr(context, "governance_profile_id", "") or "").strip() or None
        if version is None:
            version = (
                str(getattr(context, "default_governance_schema_version", "") or "").strip()
                or None
            )
        if identity is None and version is None:
            absence_reason = "no_governance_metadata_available"
        elif identity is None:
            absence_reason = "no_policy_identity_available"
        elif version is None:
            absence_reason = "no_policy_version_available"
        else:
            absence_reason = None
        return governance_policy_attribution(
            identity=identity,
            version=version,
            absence_reason=absence_reason,
            evidence_source=(
                "runtime_governance_metadata" if from_metadata else "runtime_context_default"
            ),
        )

    def _canonicalize_violation(self, violation: Any) -> CanonicalError:
        if not isinstance(violation, Mapping):
            return self._invalid_violation(violation)

        severity = str(violation.get("severity", "error"))
        code = str(violation.get("code", ""))
        message = str(violation.get("message", ""))
        origin = str(violation.get("origin", ""))
        metadata = violation.get("metadata", {})

        if not code or not message or not origin or not isinstance(metadata, Mapping):
            return self._invalid_violation(violation)

        if severity not in {"info", "warning", "error", "critical"}:
            severity = "error"

        return {
            "severity": severity,
            "code": code,
            "message": message,
            "origin": origin,
            "metadata": to_canonical_dict({"value": dict(metadata)})["value"],
        }

    def _resolve_action(
        self,
        violation: CanonicalError,
        policy_map: Mapping[str, Any],
    ) -> tuple[str, str]:
        per_code = self._as_mapping(policy_map.get("per_code"))
        per_origin = self._as_mapping(policy_map.get("per_origin"))

        code = str(violation.get("code", ""))
        origin = str(violation.get("origin", ""))

        if code in per_code:
            action = str(per_code[code])
            source = "per_code"
        elif origin in per_origin:
            action = str(per_origin[origin])
            source = "per_origin"
        else:
            action = str(policy_map.get("default", self.default_action))
            source = "default"

        normalized = action.lower().strip()
        if normalized not in {"fatal", "warn", "escalate"}:
            normalized = self.default_action
            source = "fallback_default"

        return normalized, source

    def _apply_action(
        self,
        violation: CanonicalError,
        action: str,
        policy_map: Mapping[str, Any],
    ) -> CanonicalError:
        if action != "escalate":
            return violation

        escalation_map = self._as_mapping(policy_map.get("escalation_code_map"))
        original_code = str(violation["code"])
        escalated_code = str(
            escalation_map.get(original_code, "runtime.governance.escalated_violation")
        )

        metadata = dict(violation.get("metadata") or {})
        metadata["original_code"] = original_code
        metadata["escalated"] = True

        return {
            "severity": "critical",
            "code": escalated_code,
            "message": f"Escalated policy violation: {violation['message']}",
            "origin": "policy_violation_handler",
            "metadata": to_canonical_dict({"value": metadata})["value"],
        }

    def _build_trace_event(
        self,
        *,
        stage_id: str,
        logical_time: int,
        error: CanonicalError,
        terminate_run: bool,
        termination_reason: str | None,
        governance_attribution: Mapping[str, Any] | None = None,
        enforcement_point: str = "authoring_validation",
    ) -> RuntimeTraceEvent:
        metadata = {
            "stage_id": stage_id,
            "code": str(error["code"]),
            "origin": str(error["origin"]),
            "severity": str(error["severity"]),
            "terminate_run": bool(terminate_run),
            "termination_reason": str(termination_reason or ""),
        }
        # WS-7 M1 (DP-4): additive policy-attribution metadata keys. Existing
        # keys, their values and the event_id format are unchanged.
        metadata["enforcement_point"] = enforcement_point
        if governance_attribution is not None:
            if governance_attribution.get("identity_present") is True:
                metadata["policy_identity_present"] = True
                metadata["policy_identity"] = str(governance_attribution.get("identity") or "")
            else:
                metadata["policy_identity_present"] = False
                metadata["policy_identity_absence_reason"] = str(
                    governance_attribution.get("absence_reason") or ""
                )
            if governance_attribution.get("version_present") is True:
                metadata["policy_version_present"] = True
                metadata["policy_version"] = str(governance_attribution.get("version") or "")
            else:
                metadata["policy_version_present"] = False
        return {
            "event_id": f"{stage_id}:{logical_time:08d}:policy_violation",
            "event_kind": "policy_violation",
            "source": "policy_violation_handler",
            "logical_time": logical_time,
            "metadata": to_canonical_dict({"value": metadata})["value"],
        }

    def _invalid_violation(self, violation: Any) -> CanonicalError:
        return {
            "severity": "error",
            "code": "runtime.governance.invalid_violation_payload",
            "message": "Policy violation payload is missing required canonical error fields",
            "origin": "policy_violation_handler",
            "metadata": to_canonical_dict({"value": {"original_payload": violation}})["value"],
        }

    def _as_mapping(self, value: Any) -> dict[str, Any]:
        if isinstance(value, Mapping):
            return dict(value)
        return {}


__all__ = [
    "DefaultPolicyViolationHandler",
    "PolicyViolationHandlerProtocol",
    "PolicyViolationOutcome",
]
