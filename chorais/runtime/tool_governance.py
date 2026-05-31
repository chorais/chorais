from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Protocol

from .runtime_classes import CanonicalError, PersonaRuntimeContext, RuntimeState, ToolInvocationRequest, to_canonical_dict


@dataclass(frozen=True, slots=True)
class GovernanceDecision:
    allowed: bool
    canonical_errors: tuple[CanonicalError, ...] = ()
    normalized_arguments: Mapping[str, Any] = field(default_factory=dict)
    redaction_applied: Mapping[str, str] = field(default_factory=dict)
    diagnostics: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class SanitizedResponse:
    output: Mapping[str, Any]
    redacted_fields: tuple[str, ...] = ()
    canonical_errors: tuple[CanonicalError, ...] = ()
    diagnostics: Mapping[str, Any] = field(default_factory=dict)


class ToolGovernanceEnforcerProtocol(Protocol):
    def validate_request(
        self,
        *,
        request: ToolInvocationRequest,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_policy: Mapping[str, Any],
        tool_policy: Mapping[str, Any],
        provider_capabilities: Mapping[str, Any],
    ) -> GovernanceDecision:
        ...

    def sanitize_response(
        self,
        *,
        request: ToolInvocationRequest,
        response_payload: Mapping[str, Any],
        context: PersonaRuntimeContext,
        stage_policy: Mapping[str, Any],
        tool_policy: Mapping[str, Any],
    ) -> SanitizedResponse:
        ...


@dataclass(slots=True)
class DefaultToolGovernanceEnforcer:
    redaction_mask: str = "[REDACTED]"
    debug_callback: Callable[[dict[str, Any]], None] | None = None

    def set_debug_callback(self, callback: Callable[[dict[str, Any]], None] | None) -> None:
        self.debug_callback = callback

    def validate_request(
        self,
        *,
        request: ToolInvocationRequest,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_policy: Mapping[str, Any],
        tool_policy: Mapping[str, Any],
        provider_capabilities: Mapping[str, Any],
    ) -> GovernanceDecision:
        errors: list[CanonicalError] = []
        diagnostics: dict[str, Any] = {}

        allowlist = {str(item) for item in context.governanceMetadata.get("tool_allowlist", [])}
        denylist = {str(item) for item in context.governanceMetadata.get("tool_denylist", [])}
        if allowlist and request.tool_id not in allowlist:
            errors.append(self._policy_error("runtime.policy.tool_disallowed", request, message="Tool not in allowlist"))
        if request.tool_id in denylist:
            errors.append(self._policy_error("runtime.policy.tool_disallowed", request, message="Tool in denylist"))

        provider_allowlist = {str(item) for item in context.governanceMetadata.get("provider_allowlist", [])}
        if provider_allowlist and request.provider_id not in provider_allowlist:
            errors.append(self._provider_error("runtime.policy.provider_disallowed", request, message="Provider not allowed"))

        max_tool_calls = stage_policy.get("max_tool_calls") if isinstance(stage_policy, Mapping) else None
        if max_tool_calls is not None and request.invocation_index >= int(max_tool_calls):
            errors.append(
                self._policy_error(
                    "runtime.policy.max_tool_calls_exceeded",
                    request,
                    message="Per-stage tool budget exceeded",
                    extra={"max_tool_calls": int(max_tool_calls)},
                )
            )

        if isinstance(tool_policy, Mapping) and tool_policy.get("allowed") is False:
            errors.append(self._policy_error("runtime.policy.tool_disallowed", request, message="Tool policy denied"))

        normalized_arguments = to_canonical_dict({"value": dict(request.arguments)})["value"]

        schema_errors = self._validate_argument_schema(
            arguments=normalized_arguments,
            constraints=tool_policy.get("argument_constraints", {}) if isinstance(tool_policy, Mapping) else {},
            request=request,
        )
        errors.extend(schema_errors)

        sensitive_patterns = [
            str(item)
            for item in context.governanceMetadata.get("sensitive_patterns", [])
            if isinstance(item, str)
        ]
        if self._contains_sensitive_data(normalized_arguments, sensitive_patterns):
            errors.append(self._policy_error("runtime.policy.sensitive_data_blocked", request, message="Sensitive data detected"))

        redaction_applied = self._redaction_map(request.redaction_metadata)
        normalized_arguments = self._apply_redaction(normalized_arguments, redaction_applied)
        diagnostics["provider_capability_keys"] = sorted(str(k) for k in provider_capabilities.keys())

        decision = GovernanceDecision(
            allowed=not errors,
            canonical_errors=tuple(errors),
            normalized_arguments=normalized_arguments,
            redaction_applied=redaction_applied,
            diagnostics=to_canonical_dict({"value": diagnostics})["value"],
        )
        self._emit_debug_decision(request=request, decision=decision, errors=errors)
        return decision

    def sanitize_response(
        self,
        *,
        request: ToolInvocationRequest,
        response_payload: Mapping[str, Any],
        context: PersonaRuntimeContext,
        stage_policy: Mapping[str, Any],
        tool_policy: Mapping[str, Any],
    ) -> SanitizedResponse:
        payload = to_canonical_dict({"value": dict(response_payload)})["value"]
        redaction_applied = self._redaction_map(request.redaction_metadata)
        redacted = self._apply_redaction(payload, redaction_applied)
        redacted_fields = tuple(sorted(redaction_applied.keys()))
        return SanitizedResponse(
            output=redacted,
            redacted_fields=redacted_fields,
            canonical_errors=(),
            diagnostics={"redaction_count": len(redacted_fields)},
        )

    def _validate_argument_schema(
        self,
        *,
        arguments: Mapping[str, Any],
        constraints: Any,
        request: ToolInvocationRequest,
    ) -> list[CanonicalError]:
        if not isinstance(constraints, Mapping):
            return []

        errors: list[CanonicalError] = []
        required = constraints.get("required", [])
        if isinstance(required, list):
            for field in required:
                if str(field) not in arguments:
                    errors.append(
                        self._tool_error(
                            "runtime.tool.invalid_arguments",
                            request,
                            message=f"Missing required argument {field!r}",
                        )
                    )

        properties = constraints.get("properties", {})
        if isinstance(properties, Mapping):
            for field, type_name in properties.items():
                key = str(field)
                if key not in arguments:
                    continue
                if not self._type_matches(arguments[key], str(type_name)):
                    errors.append(
                        self._tool_error(
                            "runtime.tool.invalid_arguments",
                            request,
                            message=f"Argument {key!r} expected type {type_name!r}",
                        )
                    )
        return errors

    def _type_matches(self, value: Any, expected: str) -> bool:
        mapping = {
            "string": str,
            "int": int,
            "integer": int,
            "number": (int, float),
            "bool": bool,
            "boolean": bool,
            "object": Mapping,
            "array": list,
        }
        py_type = mapping.get(expected.lower())
        if py_type is None:
            return True
        if isinstance(py_type, tuple):
            return isinstance(value, py_type) and not isinstance(value, bool)
        return isinstance(value, py_type)

    def _contains_sensitive_data(self, value: Any, patterns: list[str]) -> bool:
        if not patterns:
            return False
        lowered = [pattern.lower() for pattern in patterns]
        if isinstance(value, str):
            v = value.lower()
            return any(pattern in v for pattern in lowered)
        if isinstance(value, Mapping):
            return any(self._contains_sensitive_data(item, patterns) for item in value.values())
        if isinstance(value, list):
            return any(self._contains_sensitive_data(item, patterns) for item in value)
        return False

    def _redaction_map(self, metadata: Mapping[str, Any] | None) -> dict[str, str]:
        if not isinstance(metadata, Mapping):
            return {}
        return {str(key): self.redaction_mask for key in sorted(metadata.keys(), key=str)}

    def _apply_redaction(self, payload: Mapping[str, Any], redaction_map: Mapping[str, str]) -> dict[str, Any]:
        updated = dict(payload)
        for key, replacement in redaction_map.items():
            if key in updated:
                updated[key] = replacement
        return to_canonical_dict({"value": updated})["value"]

    def _policy_error(
        self,
        code: str,
        request: ToolInvocationRequest,
        *,
        message: str,
        extra: Mapping[str, Any] | None = None,
    ) -> CanonicalError:
        metadata = {
            "stage_id": request.stage_id,
            "tool_id": request.tool_id,
            "provider_id": request.provider_id,
        }
        if extra:
            metadata.update(dict(extra))
        return {
            "severity": "error",
            "code": code,
            "origin": "tool_invoker",
            "message": message,
            "metadata": to_canonical_dict({"value": metadata})["value"],
        }

    def _provider_error(self, code: str, request: ToolInvocationRequest, *, message: str) -> CanonicalError:
        return {
            "severity": "error",
            "code": code,
            "origin": "provider_adapter",
            "message": message,
            "metadata": to_canonical_dict(
                {
                    "value": {
                        "stage_id": request.stage_id,
                        "tool_id": request.tool_id,
                        "provider_id": request.provider_id,
                    }
                }
            )["value"],
        }

    def _tool_error(self, code: str, request: ToolInvocationRequest, *, message: str) -> CanonicalError:
        return {
            "severity": "error",
            "code": code,
            "origin": "tool_invoker",
            "message": message,
            "metadata": to_canonical_dict(
                {
                    "value": {
                        "stage_id": request.stage_id,
                        "tool_id": request.tool_id,
                        "provider_id": request.provider_id,
                    }
                }
            )["value"],
        }

    def _emit_debug_decision(
        self,
        *,
        request: ToolInvocationRequest,
        decision: GovernanceDecision,
        errors: list[CanonicalError],
    ) -> None:
        if self.debug_callback is None:
            return
        payload = {
            "stage_id": str(request.stage_id),
            "layer": "tool",
            "decision": {
                "allowed": bool(decision.allowed),
                "redaction_applied": dict(decision.redaction_applied),
                "diagnostics": dict(decision.diagnostics),
            },
            "canonical_errors": [dict(item) for item in errors],
            "tool_preview": {
                "tool_id": str(request.tool_id),
                "provider_id": str(request.provider_id),
                "before": to_canonical_dict({"value": dict(request.arguments)})["value"],
                "after": to_canonical_dict({"value": dict(decision.normalized_arguments)})["value"],
            },
        }
        try:
            self.debug_callback(to_canonical_dict({"value": payload})["value"])
        except Exception:
            return


__all__ = [
    "DefaultToolGovernanceEnforcer",
    "GovernanceDecision",
    "SanitizedResponse",
    "ToolGovernanceEnforcerProtocol",
]
