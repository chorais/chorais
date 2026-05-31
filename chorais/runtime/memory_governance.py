from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Literal, Mapping, Protocol

from .runtime_classes import CanonicalError, PersonaRuntimeContext, RuntimeState, to_canonical_dict

MemoryOperation = Literal["read", "write", "search", "delete"]


@dataclass(frozen=True, slots=True)
class MemoryGovernanceDecision:
    allowed: bool
    canonical_errors: tuple[CanonicalError, ...] = ()
    normalized_payload: dict[str, Any] | None = None
    redaction_applied: dict[str, str] = field(default_factory=dict)
    diagnostics: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class MemoryGovernanceSanitizedResponse:
    output: dict[str, Any] | list[Any] | None
    redacted_fields: tuple[str, ...] = ()
    canonical_errors: tuple[CanonicalError, ...] = ()
    diagnostics: dict[str, Any] = field(default_factory=dict)


class MemoryGovernanceEnforcerProtocol(Protocol):
    def validate_request(
        self,
        operation: MemoryOperation,
        scope: str,
        payload: dict[str, Any] | None,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
    ) -> MemoryGovernanceDecision:
        ...

    def sanitize_response(
        self,
        operation: str,
        scope: str,
        response_payload: dict[str, Any] | list[Any] | None,
        *,
        context: PersonaRuntimeContext,
        stage_id: str,
    ) -> MemoryGovernanceSanitizedResponse:
        ...


@dataclass(slots=True)
class DefaultMemoryGovernanceEnforcer:
    redaction_mask: str = "***"
    debug_callback: Callable[[dict[str, Any]], None] | None = None

    def set_debug_callback(self, callback: Callable[[dict[str, Any]], None] | None) -> None:
        self.debug_callback = callback

    def validate_request(
        self,
        operation: MemoryOperation,
        scope: str,
        payload: dict[str, Any] | None,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
    ) -> MemoryGovernanceDecision:
        normalized = to_canonical_dict({"value": payload or {}})["value"]
        errors: list[CanonicalError] = []

        allowlist = [str(item) for item in context.governanceMetadata.get("memory_scope_permissions", [])]
        denylist = [str(item) for item in context.governanceMetadata.get("memory_scope_denylist", [])]
        if allowlist and scope not in allowlist:
            errors.append(self._error("runtime.policy.memory_scope_disallowed", operation, scope, stage_id, "scope not permitted"))
        if scope in denylist:
            errors.append(self._error("runtime.policy.memory_scope_disallowed", operation, scope, stage_id, "scope denied"))

        op_permissions = context.governanceMetadata.get("memory_operation_permissions", {})
        if isinstance(op_permissions, Mapping):
            allowed_ops = op_permissions.get(scope)
            if isinstance(allowed_ops, (list, tuple)) and operation not in [str(item) for item in allowed_ops]:
                errors.append(self._error("runtime.policy.memory_operation_disallowed", operation, scope, stage_id, "operation not permitted"))

        if operation in ("write", "search") and not isinstance(normalized, dict):
            errors.append(self._error("runtime.memory.invalid_arguments", operation, scope, stage_id, "payload must be object"))
        if operation == "delete" and not str((normalized or {}).get("key", "")):
            errors.append(self._error("runtime.memory.invalid_arguments", operation, scope, stage_id, "delete requires key"))

        sensitive_patterns = [str(item).lower() for item in context.governanceMetadata.get("memory_sensitive_patterns", [])]
        if self._contains_sensitive(normalized, sensitive_patterns):
            errors.append(self._error("runtime.policy.sensitive_data_blocked", operation, scope, stage_id, "sensitive content detected"))

        retention_require_scopes = [str(item) for item in context.governanceMetadata.get("memory_retention_requires_flag", [])]
        if operation == "write" and scope in retention_require_scopes and "retention" not in normalized:
            errors.append(self._error("runtime.policy.memory_retention_violation", operation, scope, stage_id, "retention flag required"))

        max_per_stage = context.governanceMetadata.get("memory_max_ops_per_stage")
        if max_per_stage is not None:
            stage_counters = state.stage_locals.get("__memory_ops__", {}) if isinstance(state.stage_locals, Mapping) else {}
            if isinstance(stage_counters, Mapping):
                current = int(stage_counters.get(scope, 0))
                if current >= int(max_per_stage):
                    errors.append(self._error("runtime.policy.memory_rate_limit_exceeded", operation, scope, stage_id, "memory op limit exceeded"))

        redaction_rules = context.governanceMetadata.get("memory_redaction_fields", {})
        redaction_applied = self._redaction_map(redaction_rules, normalized)
        normalized_payload = self._apply_redaction(normalized, redaction_applied)

        decision = MemoryGovernanceDecision(
            allowed=not errors,
            canonical_errors=tuple(errors),
            normalized_payload=normalized_payload,
            redaction_applied=redaction_applied,
            diagnostics={"operation": operation, "scope": scope},
        )
        self._emit_debug_decision(
            stage_id=stage_id,
            operation=operation,
            scope=scope,
            before=normalized,
            decision=decision,
            errors=errors,
        )
        return decision

    def sanitize_response(
        self,
        operation: str,
        scope: str,
        response_payload: dict[str, Any] | list[Any] | None,
        *,
        context: PersonaRuntimeContext,
        stage_id: str,
    ) -> MemoryGovernanceSanitizedResponse:
        if response_payload is None:
            return MemoryGovernanceSanitizedResponse(output=None)

        redaction_rules = context.governanceMetadata.get("memory_redaction_fields", {})
        if isinstance(response_payload, list):
            output = [self._apply_redaction(item, self._redaction_map(redaction_rules, item)) if isinstance(item, dict) else item for item in response_payload]
            redacted_fields = tuple(sorted({key for item in output if isinstance(item, dict) for key, value in item.items() if value == self.redaction_mask}))
            return MemoryGovernanceSanitizedResponse(output=output, redacted_fields=redacted_fields, diagnostics={"operation": operation, "scope": scope})

        redaction_applied = self._redaction_map(redaction_rules, response_payload)
        output = self._apply_redaction(response_payload, redaction_applied)
        return MemoryGovernanceSanitizedResponse(
            output=output,
            redacted_fields=tuple(sorted(redaction_applied.keys())),
            diagnostics={"operation": operation, "scope": scope},
        )

    def _contains_sensitive(self, value: Any, patterns: list[str]) -> bool:
        if not patterns:
            return False
        if isinstance(value, str):
            lowered = value.lower()
            return any(pattern in lowered for pattern in patterns)
        if isinstance(value, Mapping):
            return any(self._contains_sensitive(item, patterns) for item in value.values())
        if isinstance(value, list):
            return any(self._contains_sensitive(item, patterns) for item in value)
        return False

    def _redaction_map(self, rules: Any, payload: Mapping[str, Any]) -> dict[str, str]:
        if isinstance(rules, (list, tuple)):
            return {str(key): self.redaction_mask for key in rules if str(key) in payload}
        if isinstance(rules, Mapping):
            keys = [str(key) for key in rules.get("fields", [])] if isinstance(rules.get("fields"), list) else []
            return {key: self.redaction_mask for key in keys if key in payload}
        return {}

    def _apply_redaction(self, payload: Mapping[str, Any], redaction: Mapping[str, str]) -> dict[str, Any]:
        updated = dict(payload)
        for key, value in redaction.items():
            if key in updated:
                updated[key] = value
        return to_canonical_dict({"value": updated})["value"]

    def _error(self, code: str, operation: str, scope: str, stage_id: str, message: str) -> CanonicalError:
        return {
            "severity": "error",
            "code": code,
            "origin": "memory_governance",
            "message": message,
            "metadata": to_canonical_dict(
                {
                    "value": {
                        "stage_id": stage_id,
                        "scope": scope,
                        "operation": operation,
                    }
                }
            )["value"],
        }

    def _emit_debug_decision(
        self,
        *,
        stage_id: str,
        operation: str,
        scope: str,
        before: Mapping[str, Any],
        decision: MemoryGovernanceDecision,
        errors: list[CanonicalError],
    ) -> None:
        if self.debug_callback is None:
            return
        payload = {
            "stage_id": stage_id,
            "layer": "memory",
            "decision": {
                "allowed": bool(decision.allowed),
                "redaction_applied": dict(decision.redaction_applied),
                "diagnostics": dict(decision.diagnostics),
            },
            "canonical_errors": [dict(item) for item in errors],
            "memory_preview": {
                "operation": operation,
                "scope": scope,
                "before": to_canonical_dict({"value": dict(before)})["value"],
                "after": to_canonical_dict({"value": dict(decision.normalized_payload or {})})["value"],
            },
        }
        try:
            self.debug_callback(to_canonical_dict({"value": payload})["value"])
        except Exception:
            return


__all__ = [
    "DefaultMemoryGovernanceEnforcer",
    "MemoryGovernanceDecision",
    "MemoryGovernanceEnforcerProtocol",
    "MemoryGovernanceSanitizedResponse",
    "MemoryOperation",
]
