from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Protocol

from .runtime_classes import CanonicalError, PersonaRuntimeContext, RuntimeState, RuntimeTraceEvent, to_canonical_dict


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
    ) -> PolicyViolationOutcome:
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
        event = self._build_trace_event(
            stage_id=effective_stage_id,
            logical_time=int(state.logical_time) + 1,
            error=handled_error,
            terminate_run=terminate_run,
            termination_reason=termination_reason,
        )

        return PolicyViolationOutcome(
            canonical_error=handled_error,
            terminate_run=terminate_run,
            termination_reason=termination_reason,
            diagnostics={
                "action": action,
                "rule_source": rule_source,
                "trace_event": event,
                "deterministic": True,
            },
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
    ) -> RuntimeTraceEvent:
        metadata = {
            "stage_id": stage_id,
            "code": str(error["code"]),
            "origin": str(error["origin"]),
            "severity": str(error["severity"]),
            "terminate_run": bool(terminate_run),
            "termination_reason": str(termination_reason or ""),
        }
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
