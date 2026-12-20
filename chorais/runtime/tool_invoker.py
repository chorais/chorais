from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Any, ClassVar, Mapping, Protocol
from uuid import NAMESPACE_URL, uuid5

from .errors import attach_error_origin
from .provider_adapter import ProviderAdapterProtocol
from .provider_binding_v1 import capability_for_tool_id
from .tool_governance import ToolGovernanceEnforcerProtocol
from .runtime_classes import (
    CanonicalError,
    canonical_error,
    PersonaRuntimeContext,
    RuntimeState,
    RuntimeTraceEvent,
    ToolInvocationRequest,
    ToolInvocationResult,
    to_canonical_dict,
)


class WorkspaceToolingProtocol(Protocol):
    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Mapping[str, Any],
        context: PersonaRuntimeContext,
        request: ToolInvocationRequest,
    ) -> Any:
        ...


class ToolInvokerProtocol(Protocol):
    def invoke(
        self,
        request: ToolInvocationRequest,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
    ) -> ToolInvocationResult:
        ...

    def invoke_envelope(
        self,
        envelope: Mapping[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
    ) -> ToolInvocationResult:
        ...


@dataclass(slots=True)
class DefaultToolInvoker:
    provider_adapter: ProviderAdapterProtocol
    governance_enforcer: ToolGovernanceEnforcerProtocol
    enforce_tool_replay_metadata: bool = False

    _SCHEMA_BY_TOOL: ClassVar[dict[str, dict[str, Any]]] = {
        "file_read": {
            "required": {"path": str},
            "optional": {"mode": str, "encoding": str},
        },
        "llm_generate": {
            "required": {"prompt": str},
            "optional": {"model": str, "temperature": (int, float), "max_tokens": int},
        },
    }

    def invoke_envelope(
        self,
        envelope: Mapping[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
    ) -> ToolInvocationResult:
        request_or_error = self._request_from_envelope(envelope, context=context, state=state)
        if isinstance(request_or_error, ToolInvocationRequest):
            return self.invoke(request_or_error, context=context, state=state)

        error = request_or_error
        stage_id = str(envelope.get("stage_id") or state.current_stage_id)
        events: list[RuntimeTraceEvent] = []
        self._emit_event(
            state,
            events,
            stage_id=stage_id,
            event_kind="tool_invocation_start",
            metadata={"tool_id": "", "provider_id": "", "invocation_index": 0, "call_kind": "tool"},
        )
        self._emit_error_event(state, events, stage_id, error)
        self._emit_event(
            state,
            events,
            stage_id=stage_id,
            event_kind="tool_invocation_end",
            metadata={"success": False, "error_count": 1},
        )
        return ToolInvocationResult(
            tool_id="__invalid__",
            status="error",
            payload={},
            error=error,
            raw_response=None,
            events=tuple(events),
        )

    def invoke(
        self,
        request: ToolInvocationRequest,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
    ) -> ToolInvocationResult:
        stage_id = request.stage_id or state.current_stage_id
        events: list[RuntimeTraceEvent] = []

        self._emit_event(
            state,
            events,
            stage_id=stage_id,
            event_kind="tool_invocation_start",
            metadata={
                "tool_id": request.tool_id,
                "provider_id": request.provider_id,
                "invocation_index": request.invocation_index,
                "call_kind": request.call_kind,
            },
        )

        stage_policy = self._as_mapping(request.policies.get("stage"))
        tool_policy = self._as_mapping(request.policies.get("tool"))

        self._emit_event(
            state,
            events,
            stage_id=stage_id,
            event_kind="tool_invocation_governance_preflight",
            metadata={"tool_id": request.tool_id, "provider_id": request.provider_id},
        )

        invocation_metadata = self._build_invocation_metadata(request)

        schema_error = self._validate_request_schema(request, context=context)
        if schema_error is not None:
            self._emit_error_event(state, events, stage_id, schema_error)
            return self._error_result(request, events, schema_error, state=state)

        try:
            capabilities = self.provider_adapter.resolve_capabilities(request.provider_id, context=context)
        except Exception as exc:
            error = self._decorate_error(
                        canonical_error(
                            code="runtime.tool.unknown_provider",
                            message=str(exc) or exc.__class__.__name__,
                            origin="provider_adapter",
                            metadata={"stage_id": stage_id, "provider_id": request.provider_id},
                        ),
                        error_type="provider_error",
                    )
            self._emit_error_event(state, events, stage_id, error)
            return self._error_result(request, events, error, state=state)

        decision = self.governance_enforcer.validate_request(
            request=request,
            context=context,
            state=state,
            stage_policy=stage_policy,
            tool_policy=tool_policy,
            provider_capabilities=to_canonical_dict({"value": capabilities})["value"],
        )
        if not decision.allowed:
            first_error = decision.canonical_errors[0]
            typed_error = self._decorate_error(first_error, error_type="schema_error")
            self._emit_error_event(state, events, stage_id, typed_error)
            return self._error_result(request, events, typed_error, state=state)

        self._emit_event(
            state,
            events,
            stage_id=stage_id,
            event_kind="tool_invocation_provider_binding",
            metadata={"tool_id": request.tool_id, "provider_id": request.provider_id},
        )
        try:
            target = self.provider_adapter.bind_target(
                provider_id=request.provider_id,
                tool_id=request.tool_id,
                call_kind=request.call_kind,
                context=context,
                request_metadata={
                    "stage_id": stage_id,
                    "invocation_index": request.invocation_index,
                },
            )
        except Exception as exc:
            # WS-7 W7-M3 evidence-only carriage: the swallowed conversion
            # failure keeps its accepted swallow semantics unchanged; only
            # its exception TYPE name is carried as evidence on the eventual
            # generic error's metadata (commission §9.1 tool_invoker grant).
            conversion_failure: str | None = None
            if hasattr(exc, "to_canonical_error"):
                try:
                    canonical = exc.to_canonical_error(provider_id=request.provider_id)  # type: ignore[attr-defined]
                    typed_error = self._decorate_error(canonical, error_type="binding_error")
                    self._emit_error_event(state, events, stage_id, typed_error)
                    return self._error_result(request, events, typed_error, state=state)
                except Exception as conv_exc:
                    conversion_failure = conv_exc.__class__.__name__
            error = self._decorate_error(
                        attach_error_origin(
                            canonical_error(
                                code="runtime.tool.unsupported_capability",
                                message=str(exc) or exc.__class__.__name__,
                                origin="provider_adapter",
                                metadata={
                                    "stage_id": stage_id,
                                    "tool_id": request.tool_id,
                                    "provider_id": request.provider_id,
                                },
                            ),
                            origin_subsystem="provider",
                            original_error_code=exc.__class__.__name__,
                            causal_reference=(
                                f"error-origin:provider:{exc.__class__.__name__}:"
                                f"{request.tool_id}"
                            ),
                            conversion_failure=conversion_failure,
                        ),
                        error_type="provider_error",
                    )
            self._emit_error_event(state, events, stage_id, error)
            return self._error_result(request, events, error, state=state)

        self._emit_event(
            state,
            events,
            stage_id=stage_id,
            event_kind="tool_invocation_provider_call",
            metadata={"backend_route": target.backend_route, "provider_id": target.provider_id},
        )
        state.tool_invocation_counter += 1
        envelope = self.provider_adapter.invoke(
            target=target,
            arguments=decision.normalized_arguments,
            context=context,
        )
        if not envelope.success:
            # WS-7 W7-M3: the provider envelope's canonical error (already
            # carrying additive ws7 origin carriage from the provider adapter)
            # rides through unchanged; the missing-envelope fallback carries
            # the same additive origin carriage. Existing metadata keys are
            # never clobbered (additive only-when-absent).
            error = envelope.canonical_errors[0] if envelope.canonical_errors else self._decorate_error(
                                                                                       attach_error_origin(
                                                                                           canonical_error(
                                                                                               code="runtime.tool.invocation_failed",
                                                                                               message="Provider invocation failed",
                                                                                               origin="provider_adapter",
                                                                                               metadata={"stage_id": stage_id, "provider_id": request.provider_id},
                                                                                           ),
                                                                                           origin_subsystem="provider",
                                                                                           causal_reference=(
                                                                                               "error-origin:provider:unknown:"
                                                                                               f"{request.tool_id}"
                                                                                           ),
                                                                                       ),
                                                                                       error_type="execution_error",
                                                                                   )
            typed_error = self._decorate_error(error, error_type=self._error_type_for(error))
            self._emit_error_event(state, events, stage_id, typed_error)
            return self._error_result(request, events, typed_error, state=state, raw_response=envelope.raw_response)

        normalized_output = self._normalize_output(envelope.normalized_output or {})
        provider_validation_error = self._validate_provider_output(
            output=normalized_output,
            request=request,
        )
        if provider_validation_error is not None:
            self._emit_error_event(state, events, stage_id, provider_validation_error)
            return self._error_result(
                request,
                events,
                provider_validation_error,
                state=state,
                raw_response=envelope.raw_response,
            )

        self._emit_event(
            state,
            events,
            stage_id=stage_id,
            event_kind="tool_invocation_governance_postflight",
            metadata={"tool_id": request.tool_id, "provider_id": request.provider_id},
        )
        sanitized = self.governance_enforcer.sanitize_response(
            request=request,
            response_payload=normalized_output,
            context=context,
            stage_policy=stage_policy,
            tool_policy=tool_policy,
        )
        if sanitized.canonical_errors:
            error = sanitized.canonical_errors[0]
            typed_error = self._decorate_error(error, error_type="schema_error")
            self._emit_error_event(state, events, stage_id, typed_error)
            return self._error_result(request, events, typed_error, state=state, raw_response=envelope.raw_response)

        normalized_sanitized_output = self._normalize_output(sanitized.output)
        with_metadata = self._inject_metadata(normalized_sanitized_output, invocation_metadata)
        with_replay = self._ensure_replay_metadata(
            with_metadata,
            request=request,
            raw_response=envelope.raw_response,
        )
        replay_schema_error = self._validate_replay_metadata(
            output=normalized_sanitized_output,
            request=request,
            strict=self.enforce_tool_replay_metadata,
        )
        if replay_schema_error is not None:
            self._emit_error_event(state, events, stage_id, replay_schema_error)
            return self._error_result(request, events, replay_schema_error, state=state, raw_response=envelope.raw_response)

        if self.enforce_tool_replay_metadata and "replay_metadata" not in normalized_sanitized_output:
            error = self._decorate_error(
                        canonical_error(
                            code="runtime.tool.replay_metadata_missing",
                            message="Tool output must include replay_metadata",
                            origin="tool_invoker",
                            metadata={"tool_id": request.tool_id, "provider_id": request.provider_id},
                        ),
                        error_type="execution_error",
                    )
            self._emit_error_event(state, events, stage_id, error)
            return self._error_result(request, events, error, state=state, raw_response=envelope.raw_response)

        self._emit_event(
            state,
            events,
            stage_id=stage_id,
            event_kind="tool_invocation_end",
            metadata={"success": True, "error_count": 0},
        )
        return ToolInvocationResult(
            tool_id=request.tool_id,
            status="success",
            payload=with_replay,
            error=None,
            raw_response=self._normalize_raw(envelope.raw_response),
            events=tuple(events),
        )

    def _error_result(
        self,
        request: ToolInvocationRequest,
        events: list[RuntimeTraceEvent],
        error: CanonicalError,
        *,
        state: RuntimeState,
        raw_response: Mapping[str, Any] | None = None,
    ) -> ToolInvocationResult:
        self._emit_event(
            state=state,
            events=events,
            stage_id=request.stage_id,
            event_kind="tool_invocation_end",
            metadata={"success": False, "error_count": 1},
        )
        return ToolInvocationResult(
            tool_id=request.tool_id,
            status="error",
            payload={},
            error=error,
            raw_response=raw_response,
            events=tuple(events),
        )

    def _emit_error_event(
        self,
        state: RuntimeState,
        events: list[RuntimeTraceEvent],
        stage_id: str,
        error: CanonicalError,
    ) -> None:
        self._emit_event(
            state,
            events,
            stage_id=stage_id,
            event_kind="tool_invocation_error",
            metadata={
                "code": error["code"],
                "origin": error["origin"],
                "severity": error["severity"],
            },
        )

    def _emit_event(
        self,
        state: RuntimeState,
        events: list[RuntimeTraceEvent],
        *,
        stage_id: str,
        event_kind: str,
        metadata: Mapping[str, Any],
    ) -> None:
        state.logical_time += 1
        events.append(
            {
                "event_id": f"{stage_id}:{state.logical_time:08d}:{event_kind}",
                "event_kind": event_kind,
                "source": "tool_invoker",
                "logical_time": state.logical_time,
                "metadata": to_canonical_dict({"value": {"stage_id": stage_id, **dict(metadata)}})["value"],
            }
        )

    def _normalize_output(self, raw_response: Any) -> dict[str, Any]:
        if isinstance(raw_response, Mapping):
            return to_canonical_dict({"value": dict(raw_response)})["value"]
        return {"value": raw_response}

    def _normalize_raw(self, raw_response: Any) -> dict[str, Any]:
        if isinstance(raw_response, Mapping):
            return to_canonical_dict({"value": dict(raw_response)})["value"]
        return {"value": raw_response}


    def _as_mapping(self, value: Any) -> dict[str, Any]:
        if isinstance(value, Mapping):
            return dict(value)
        return {}

    def _request_from_envelope(
        self,
        envelope: Mapping[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
    ) -> ToolInvocationRequest | CanonicalError:
        tool_name = envelope.get("tool_name")
        if not isinstance(tool_name, str) or not tool_name:
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.schema_error",
                           message="missing tool_name",
                           origin="tool_invoker",
                           metadata={"field": "tool_name", "stage_id": state.current_stage_id},
                       ),
                       error_type="schema_error",
                   )

        provider_id = envelope.get("provider_id")
        if not isinstance(provider_id, str) or not provider_id:
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.schema_error",
                           message="missing provider_id",
                           origin="tool_invoker",
                           metadata={"field": "provider_id", "stage_id": state.current_stage_id},
                       ),
                       error_type="schema_error",
                   )

        arguments = envelope.get("tool_input", {})
        if not isinstance(arguments, Mapping):
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.schema_error",
                           message="tool_input must be an object",
                           origin="tool_invoker",
                           metadata={"field": "tool_input", "stage_id": state.current_stage_id},
                       ),
                       error_type="schema_error",
                   )

        policies = envelope.get("policies") if isinstance(envelope.get("policies"), Mapping) else {"stage": {}, "tool": {"allowed": True}}
        try:
            return ToolInvocationRequest(
                tool_id=tool_name,
                provider_id=provider_id,
                arguments=dict(arguments),
                stage_id=str(envelope.get("stage_id") or state.current_stage_id),
                invocation_index=int(envelope.get("invocation_index") or 0),
                call_kind="tool",
                persona_id=str(envelope.get("persona_id") or context.persona_id),
                policies=policies,
                redaction_metadata=envelope.get("redaction_metadata") if isinstance(envelope.get("redaction_metadata"), Mapping) else None,
            )
        except Exception as exc:
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.schema_error",
                           message=str(exc) or "invalid tool invocation envelope",
                           origin="tool_invoker",
                           metadata={"field": "envelope", "stage_id": state.current_stage_id},
                       ),
                       error_type="schema_error",
                   )

    def _validate_request_schema(self, request: ToolInvocationRequest, *, context: PersonaRuntimeContext) -> CanonicalError | None:
        if context.capability_profile.tools and request.tool_id not in context.capability_profile.tools:
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.schema_error",
                           message=f"Unknown tool {request.tool_id!r}",
                           origin="tool_invoker",
                           metadata={"tool_id": request.tool_id, "field": "tool_name"},
                       ),
                       error_type="schema_error",
                   )

        schema = self._SCHEMA_BY_TOOL.get(request.tool_id)
        if schema is None:
            return None

        arguments = dict(request.arguments)
        required: dict[str, Any] = dict(schema.get("required", {}))
        optional: dict[str, Any] = dict(schema.get("optional", {}))
        missing = sorted(field for field in required.keys() if field not in arguments)
        if missing:
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.invalid_arguments",
                           message=f"Missing required arguments: {', '.join(missing)}",
                           origin="tool_invoker",
                           metadata={"tool_id": request.tool_id, "missing": missing},
                       ),
                       error_type="schema_error",
                   )

        allowed = set(required.keys()) | set(optional.keys())
        undeclared = sorted(set(arguments.keys()) - allowed)
        if undeclared:
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.invalid_arguments",
                           message=f"Undeclared arguments: {', '.join(undeclared)}",
                           origin="tool_invoker",
                           metadata={"tool_id": request.tool_id, "undeclared": undeclared},
                       ),
                       error_type="schema_error",
                   )

        issues: list[str] = []
        for field, expected in {**required, **optional}.items():
            if field not in arguments:
                continue
            value = arguments[field]
            if isinstance(expected, tuple):
                is_ok = isinstance(value, expected) and not isinstance(value, bool)
            else:
                is_ok = isinstance(value, expected)
            if not is_ok:
                type_name = expected.__name__ if hasattr(expected, "__name__") else "number"
                issues.append(f"{field} must be {type_name}")
        if issues:
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.invalid_arguments",
                           message="; ".join(issues),
                           origin="tool_invoker",
                           metadata={"tool_id": request.tool_id, "type_errors": issues},
                       ),
                       error_type="schema_error",
                   )
        return None

    def _build_invocation_metadata(self, request: ToolInvocationRequest) -> dict[str, Any]:
        canonical_seed = to_canonical_dict(
            {
                "value": {
                    "tool_id": request.tool_id,
                    "provider_id": request.provider_id,
                    "invocation_index": request.invocation_index,
                    "call_kind": request.call_kind,
                    "stage_id": request.stage_id,
                }
            }
        )
        invocation_id = str(uuid5(NAMESPACE_URL, str(canonical_seed)))
        invocation_timestamp = (
            datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(seconds=request.invocation_index)
        ).isoformat().replace("+00:00", "Z")
        return {
            "tool_name": request.tool_id,
            "tool_version": "1.0",
            "invocation_id": invocation_id,
            "invocation_timestamp": invocation_timestamp,
        }

    def _inject_metadata(self, output: Mapping[str, Any], invocation_metadata: Mapping[str, Any]) -> dict[str, Any]:
        merged = dict(output)
        base_metadata = merged.get("output_metadata")
        metadata = dict(base_metadata) if isinstance(base_metadata, Mapping) else {}
        metadata.update(dict(invocation_metadata))
        merged["output_metadata"] = to_canonical_dict({"value": metadata})["value"]
        return to_canonical_dict({"value": merged})["value"]

    def _ensure_replay_metadata(
        self,
        output: Mapping[str, Any],
        *,
        request: ToolInvocationRequest,
        raw_response: Mapping[str, Any] | None,
    ) -> dict[str, Any]:
        merged = dict(output)
        provider_name = None
        provider_version = None
        binding = merged.get("provider_binding")
        if isinstance(binding, Mapping):
            provider_name = binding.get("provider_name")
            provider_version = binding.get("provider_version")

        replay = merged.get("replay_metadata")
        if not isinstance(replay, Mapping):
            replay = {
                "tool_name": request.tool_id,
                "provider_name": provider_name,
                "provider_version": provider_version,
                "tool_input": to_canonical_dict({"value": dict(request.arguments)})["value"],
                "tool_output": merged.get("output_payload", merged),
                "tool_error": None,
            }
        else:
            replay = {
                "tool_name": replay.get("tool_name", request.tool_id),
                "provider_name": replay.get("provider_name", provider_name),
                "provider_version": replay.get("provider_version", provider_version),
                "tool_input": replay.get("tool_input", to_canonical_dict({"value": dict(request.arguments)})["value"]),
                "tool_output": replay.get("tool_output", merged.get("output_payload", merged)),
                "tool_error": replay.get("tool_error", None),
            }

        merged["replay_metadata"] = to_canonical_dict({"value": replay})["value"]
        merged["replay_sealing_contract"] = merged["replay_metadata"]
        if raw_response is not None and isinstance(raw_response, Mapping):
            merged["provider_raw"] = to_canonical_dict({"value": dict(raw_response)})["value"]
        return to_canonical_dict({"value": merged})["value"]

    def _decorate_error(self, error: Mapping[str, Any], *, error_type: str) -> CanonicalError:
        # WS-7 W7-M3: provider-origin carriage (``ws7_origin_subsystem`` and
        # sibling keys attached by ``attach_error_origin``) rides through this
        # decorator unchanged — the metadata merge below only sets the
        # error_code/error_message/error_type keys and never clobbers additive
        # origin keys (additive only-when-absent; legacy constructions without
        # the keys remain byte-identical).
        code = str(error.get("code") or "runtime.tool.invocation_failed")
        message = str(error.get("message") or "Tool invocation failed")
        origin = str(error.get("origin") or "tool_invoker")
        metadata = dict(error.get("metadata") or {}) if isinstance(error.get("metadata"), Mapping) else {}
        metadata.update({"error_code": code, "error_message": message, "error_type": error_type})
        return {
            "severity": str(error.get("severity") or "error"),
            "code": code,
            "message": message,
            "origin": origin,
            "error_code": code,
            "error_message": message,
            "error_type": error_type,
            "metadata": to_canonical_dict({"value": metadata})["value"],
        }

    def _error_type_for(self, error: Mapping[str, Any]) -> str:
        code = str(error.get("code") or "")
        if code.startswith("runtime.binding."):
            return "binding_error"
        if code.startswith("runtime.schema."):
            return "schema_error"
        if code.startswith("runtime.provider."):
            return "provider_error"
        if code.startswith("runtime.replay."):
            return "execution_error"
        if code.startswith("runtime.execution."):
            return "execution_error"
        if code.startswith("runtime.tool.provider") or code in {
            "runtime.tool.unknown_provider",
            "runtime.tool.capability_mismatch",
            "runtime.tool.provider_disabled",
            "runtime.tool.unsupported_capability",
        }:
            return "provider_error"
        if code in {"runtime.tool.schema_error", "runtime.tool.invalid_arguments"}:
            return "schema_error"
        return "execution_error"

    def _validate_provider_output(
        self,
        *,
        output: Mapping[str, Any],
        request: ToolInvocationRequest,
    ) -> CanonicalError | None:
        if request.provider_id.startswith("intrinsic"):
            return None
        try:
            capability_for_tool_id(request.tool_id)
        except KeyError:
            return None
        if "execution_status" not in output:
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.malformed_provider_output",
                           message="Provider output missing execution_status",
                           origin="provider_adapter",
                           metadata={"tool_id": request.tool_id, "provider_id": request.provider_id},
                       ),
                       error_type="provider_error",
                   )
        return None

    def _validate_replay_metadata(
        self,
        *,
        output: Mapping[str, Any],
        request: ToolInvocationRequest,
        strict: bool,
    ) -> CanonicalError | None:
        if not strict:
            return None
        replay = output.get("replay_metadata")
        if replay is None:
            return None
        if not isinstance(replay, Mapping):
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.schema_error",
                           message="replay_metadata must be an object",
                           origin="tool_invoker",
                           metadata={"tool_id": request.tool_id, "provider_id": request.provider_id, "field": "replay_metadata"},
                       ),
                       error_type="schema_error",
                   )
        required_fields = ("tool_input", "tool_output", "tool_error")
        missing = [field for field in required_fields if field not in replay]
        if missing:
            return self._decorate_error(
                       canonical_error(
                           code="runtime.tool.schema_error",
                           message=f"Malformed replay_metadata: missing {', '.join(missing)}",
                           origin="tool_invoker",
                           metadata={"tool_id": request.tool_id, "provider_id": request.provider_id, "missing": missing},
                       ),
                       error_type="schema_error",
                   )
        return None


__all__ = [
    "DefaultToolInvoker",
    "ToolInvokerProtocol",
    "WorkspaceToolingProtocol",
]
