from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Protocol

from chorais.execution.compat import coerce_runtime_registry_hub
from chorais.execution.hub import RuntimeRegistryHub
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    construct_registry_entry,
    validate_registry_entry,
)
from chorais.compatibility_gate import (
    evaluate_compatibility_for_resolution,
    record_compatibility_diagnostics,
)
from chorais.provider.backend.interface import invoke_provider_backend
from chorais.memory.runtime import (
    MemoryRetrievalError,
    MemoryWritebackError,
    memory_retrieve,
    memory_writeback,
)
from chorais.providers.adapter import (
    ProviderError,
    ProviderNormalizationError,
    ProviderRequest,
    ProviderResponse,
)
from chorais.providers.models import ProviderSignal
from chorais.execution.x9_enforcement_runtime import run_x9_gate_with_session_log
from chorais.runtime.errors import (
    PersonaExecutionError,
    PersonaMemoryError,
    PersonaProviderError,
    PersonaSafetyError,
    context_snapshot_from_context,
)
from chorais.safety.runtime import SafetyViolationError, safety_post_check, safety_pre_check
from chord.ir.types import (
    BooleanIR,
    HeredocIR,
    InterpolatedStringIR,
    ListIR,
    MapIR,
    NullIR,
    NumberIR,
    PersonaEffectiveIR,
    PersonaIR,
    ReferenceIR,
    StringIR,
    ValueIR,
)


@dataclass(slots=True)
class PersonaResult:
    output: str
    memory_written: list
    safety_violations: list
    provider_metadata: dict
    logs: list[str]


class SafetyRuntimeHook(Protocol):
    def pre_execute(self, persona_ir: PersonaIR | PersonaEffectiveIR, input_data: Any, context: Any) -> list[str]:
        ...

    def post_execute(self, persona_ir: PersonaIR | PersonaEffectiveIR, output: str, context: Any) -> list[str]:
        ...


class MemoryRuntimeHook(Protocol):
    def retrieve(self, persona_ir: PersonaIR | PersonaEffectiveIR, input_data: Any, context: Any) -> list[Any]:
        ...

    def writeback(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        output: str,
        context: Any,
    ) -> list[Any]:
        ...


class PersonaExecutor:
    """Backend-agnostic persona execution contract implementation."""

    def __init__(
        self,
        registry_hub: RuntimeRegistryHub | Any,
        *,
        safety_hook: SafetyRuntimeHook | None = None,
        memory_hook: MemoryRuntimeHook | None = None,
    ) -> None:
        self._registry_hub = coerce_runtime_registry_hub(registry_hub)
        self._safety_hook = safety_hook
        self._memory_hook = memory_hook
        self.compatibility_diagnostics: list[dict[str, Any]] = []

    @property
    def registry_hub(self) -> RuntimeRegistryHub:
        return self._registry_hub

    def execute(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        context: Any,
    ) -> PersonaResult:
        logs: list[str] = []
        safety_violations: list[str] = []

        provider_name, model_name = self._initialize_context(persona_ir, context, logs)

        self._emit_log(context, logs, "persona.pre_safety.start")
        pre_violations = self._run_pre_safety(persona_ir, input_data, context)
        if pre_violations:
            safety_violations.extend(pre_violations)
            self._emit_log(context, logs, "persona.pre_safety.rejected")
            raise PersonaSafetyError(
                stage="pre_execution",
                violations=pre_violations,
                context_snapshot=context_snapshot_from_context(context),
            )
        self._emit_log(context, logs, "persona.pre_safety.ok")

        self._emit_log(context, logs, "persona.memory.retrieve.start")
        memory_entries = self._retrieve_memory(persona_ir, input_data, context)
        self._emit_log(context, logs, f"persona.memory.retrieve.ok count={len(memory_entries)}")

        request_payload = self._normalize_request(persona_ir, input_data, memory_entries, context)
        self._emit_log(context, logs, "persona.provider.invoke.start")
        response = self._invoke_provider(provider_name, model_name, request_payload, context)
        output_text = response.output
        provider_metadata = {
            "provider": provider_name,
            "model": model_name,
            **dict(response.metadata),
        }
        self._emit_log(context, logs, "persona.provider.invoke.ok")

        self._emit_log(context, logs, "persona.post_safety.start")
        post_violations = self._run_post_safety(persona_ir, output_text, context)
        if post_violations:
            safety_violations.extend(post_violations)
            self._emit_log(context, logs, "persona.post_safety.rejected")
            raise PersonaSafetyError(
                stage="post_execution",
                violations=post_violations,
                context_snapshot=context_snapshot_from_context(context),
            )
        self._emit_log(context, logs, "persona.post_safety.ok")

        self._emit_log(context, logs, "persona.memory.writeback.start")
        memory_written = self._write_memory(persona_ir, input_data, output_text, context)
        self._emit_log(context, logs, f"persona.memory.writeback.ok count={len(memory_written)}")

        return PersonaResult(
            output=output_text,
            memory_written=memory_written,
            safety_violations=safety_violations,
            provider_metadata=provider_metadata,
            logs=logs,
        )

    def _initialize_context(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        context: Any,
        logs: list[str],
    ) -> tuple[str, str]:
        provider_name = self._resolve_provider(persona_ir, context)
        model_name = self._resolve_model(persona_ir, context)

        metadata = self._ensure_metadata(context)
        if hasattr(context, "registry"):
            context.registry = self._registry_hub
        if hasattr(context, "registry_hub"):
            context.registry_hub = self._registry_hub
        provider_context = getattr(context, "provider_context", None)
        if provider_context is not None:
            provider_context.registry_hub = self._registry_hub

        metadata["persona"] = {
            "name": persona_ir.name,
            "version": persona_ir.version,
            "profile": getattr(persona_ir, "profile", None),
        }
        metadata["runtime"] = {
            "provider": provider_name,
            "model": model_name,
            "expansions": metadata.get("expansions", []),
        }
        self._emit_log(context, logs, "persona.context.initialized")
        return provider_name, model_name

    def _run_pre_safety(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        context: Any,
    ) -> list[str]:
        violations: list[str] = []
        try:
            safety_pre_check(input_data, persona_ir, context)
        except SafetyViolationError as exc:
            violations.extend(exc.violations)

        if self._safety_hook is not None:
            violations.extend(list(self._safety_hook.pre_execute(persona_ir, input_data, context) or []))

        return violations

    def _run_post_safety(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        output_text: str,
        context: Any,
    ) -> list[str]:
        violations: list[str] = []
        try:
            safety_post_check(output_text, persona_ir, context)
        except SafetyViolationError as exc:
            violations.extend(exc.violations)

        if self._safety_hook is not None:
            violations.extend(list(self._safety_hook.post_execute(persona_ir, output_text, context) or []))

        return violations

    def _retrieve_memory(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        context: Any,
    ) -> list[Any]:
        entries: list[Any] = []
        metadata = self._ensure_metadata(context)
        runtime = metadata.setdefault("runtime", {})
        if isinstance(runtime, dict):
            runtime["memory_query"] = self._request_prompt(input_data)

        try:
            entries.extend(list(memory_retrieve(persona_ir, context) or []))
        except MemoryRetrievalError as exc:
            raise PersonaMemoryError(
                operation="retrieve",
                reason=str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

        if self._memory_hook is None:
            return entries

        try:
            entries.extend(list(self._memory_hook.retrieve(persona_ir, input_data, context) or []))
            return entries
        except Exception as exc:
            raise PersonaMemoryError(
                operation="retrieve",
                reason=str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

    def _write_memory(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        output_text: str,
        context: Any,
    ) -> list[Any]:
        memory_written: list[Any] = []
        try:
            memory_writeback(output_text, persona_ir, context)
            latest = self._latest_memory_entry(context)
            if latest is not None:
                memory_written.append(latest)
        except MemoryWritebackError as exc:
            raise PersonaMemoryError(
                operation="writeback",
                reason=str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

        if self._memory_hook is None:
            return memory_written

        try:
            memory_written.extend(list(self._memory_hook.writeback(persona_ir, input_data, output_text, context) or []))
            return memory_written
        except Exception as exc:
            raise PersonaMemoryError(
                operation="writeback",
                reason=str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

    def _latest_memory_entry(self, context: Any) -> dict[str, Any] | None:
        if isinstance(context, dict):
            state = context.get("memory_state")
            if not isinstance(state, dict):
                return None
            entries = state.get("entries")
            if isinstance(entries, list) and entries:
                latest = entries[-1]
                if isinstance(latest, dict):
                    return latest
            return None

        state = getattr(context, "memory_state", None)
        if not isinstance(state, dict):
            return None
        entries = state.get("entries")
        if isinstance(entries, list) and entries:
            latest = entries[-1]
            if isinstance(latest, dict):
                return latest
        return None

    def _invoke_provider(
        self,
        provider_name: str,
        model_name: str,
        request_payload: dict[str, Any],
        context: Any,
    ) -> ProviderResponse:
        x9_result = run_x9_gate_with_session_log(
            call_site="persona",
            category="providers",
            entry_name=provider_name,
            metadata=self._build_x9_persona_provider_metadata(context),
            extra_context={
                "persona_id": str(getattr(context, "persona_id", "") or ""),
                "requested_provider": provider_name,
            },
        )
        if not x9_result.allowed:
            self.compatibility_diagnostics.extend(list(x9_result.diagnostics))
            raise PersonaProviderError(
                provider_name,
                model_name,
                f"X.9 enforcement blocked provider invocation: {x9_result.reason}",
                context_snapshot=context_snapshot_from_context(context),
            )

        diagnostics = validate_registry_entry(
            construct_registry_entry(
                {"name": provider_name, "version": "1.0.0", "model": model_name},
                BoundaryContext(
                    boundary="persona_provider_resolution",
                    category="provider",
                    namespace="workspace",
                    entry_id=provider_name,
                    source="persona_executor",
                ),
            )
        )
        if diagnostics:
            self._emit_log(context, [], f"persona.provider.shadow_diagnostics count={len(diagnostics)}")
        
        # X.7.3: Compatibility gate evaluation (shadow mode)
        compat_diagnostics = evaluate_compatibility_for_resolution(
            provider_name,
            "1.0.0",  # Default version
            "provider",
        )
        if compat_diagnostics:
            record_compatibility_diagnostics(self, compat_diagnostics)
            self._emit_log(context, [], f"persona.provider.compatibility_diagnostics count={len(compat_diagnostics)}")

        try:
            adapter = self._registry_hub.get_provider(provider_name)
        except Exception as exc:
            raise PersonaProviderError(
                provider_name,
                model_name,
                f"adapter lookup failed: {exc}",
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

        provider_request = self._to_provider_request(
            provider_name,
            model_name,
            request_payload,
        )
        try:
            response = invoke_provider_backend(
                adapter,
                provider_request,
                context=context,
                strict_response=False,
            )
        except ProviderError as exc:
            raise PersonaProviderError(
                provider_name,
                model_name,
                str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc
        except Exception as exc:
            raise PersonaProviderError(
                provider_name,
                model_name,
                f"adapter invocation failed: {exc}",
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

        try:
            return self._normalize_provider_response(response)
        except ProviderNormalizationError as exc:
            raise PersonaProviderError(
                provider_name,
                model_name,
                str(exc),
                context_snapshot=context_snapshot_from_context(context),
                underlying=exc,
            ) from exc

    def _to_provider_request(
        self,
        provider_name: str,
        model_name: str,
        request_payload: dict[str, Any],
    ) -> ProviderRequest:
        provider_cfg = request_payload.get("provider_config")
        if not isinstance(provider_cfg, dict):
            provider_cfg = {}

        temperature = provider_cfg.get("temperature", 0.0)
        max_tokens = provider_cfg.get("max_tokens", 512)

        try:
            temperature_float = float(temperature)
        except (TypeError, ValueError):
            raise ProviderNormalizationError("Invalid temperature in provider config")

        try:
            max_tokens_int = int(max_tokens)
        except (TypeError, ValueError):
            raise ProviderNormalizationError("Invalid max_tokens in provider config")

        prompt = self._request_prompt(request_payload.get("input"))
        memory_entries = request_payload.get("memory")
        prompt_with_memory = self._inject_memory_into_prompt(prompt, memory_entries)
        metadata = {
            "persona": request_payload.get("persona", {}),
            "memory": request_payload.get("memory", []),
            "context": request_payload.get("context", {}),
            "input": request_payload.get("input"),
        }

        signal = ProviderSignal(
            text=prompt_with_memory,
            metadata=metadata,
            source="user",
            timestamp=datetime.now(timezone.utc),
        )

        return ProviderRequest(
            provider_name=provider_name,
            model_name=model_name,
            signal=signal,
            parameters={
                "temperature": temperature_float,
                "max_tokens": max_tokens_int,
            },
            metadata=metadata,
        )

    @staticmethod
    def _build_x9_persona_provider_metadata(context: Any) -> dict[str, Any]:
        if not isinstance(getattr(context, "metadata", None), dict):
            return {}
        context_metadata = dict(getattr(context, "metadata", {}))
        governance_metadata = context_metadata.get("governanceMetadata")
        if not isinstance(governance_metadata, dict):
            return {}
        governance_contract: dict[str, Any] = {}
        for field in ("governance_schema_version", "governanceId", "governance_profile_id", "posture_ref"):
            value = governance_metadata.get(field)
            if value is not None and str(value).strip():
                governance_contract[field] = str(value).strip()
        allowlist = governance_metadata.get("provider_allowlist")
        if isinstance(allowlist, (list, tuple, set, frozenset)):
            governance_contract["provider_allowlist"] = [
                str(item).strip() for item in allowlist if str(item).strip()
            ]
        elif isinstance(allowlist, str) and allowlist.strip():
            governance_contract["provider_allowlist"] = [allowlist.strip()]
        if not governance_contract:
            return {}
        return {"governance_contract": governance_contract}

    def _inject_memory_into_prompt(self, prompt: str, memory_entries: Any) -> str:
        if not isinstance(memory_entries, list) or not memory_entries:
            return prompt

        rendered: list[str] = []
        for entry in memory_entries:
            if isinstance(entry, dict):
                value = entry.get("value")
                if isinstance(value, str):
                    rendered.append(value)
                else:
                    rendered.append(json.dumps(entry, sort_keys=True))
            elif isinstance(entry, str):
                rendered.append(entry)

        if not rendered:
            return prompt

        memory_prefix = "\n".join(rendered)
        if not prompt:
            return f"[Memory]\n{memory_prefix}"
        return f"[Memory]\n{memory_prefix}\n\n[Input]\n{prompt}"

    def _normalize_provider_response(self, response: Any) -> ProviderResponse:
        if isinstance(response, ProviderResponse):
            return response

        if isinstance(response, dict):
            output = response.get("output")
            if not isinstance(output, str):
                text = response.get("text")
                if isinstance(text, str):
                    output = text
            if not isinstance(output, str):
                raise ProviderNormalizationError("Provider dict response missing string output/text")

            raw = response.get("raw")
            if not isinstance(raw, dict):
                raw = dict(response)

            provider_metadata = response.get("provider_metadata")
            if not isinstance(provider_metadata, dict):
                provider_metadata = {}

            provider_name = provider_metadata.get("provider")
            model_name = provider_metadata.get("model")
            return ProviderResponse(
                provider_name=provider_name if isinstance(provider_name, str) else "unknown",
                model_name=model_name if isinstance(model_name, str) else None,
                output_text=output,
                raw_output=raw,
                metadata=provider_metadata,
            )

        raise ProviderNormalizationError("Unsupported provider response type")

    def _request_prompt(self, input_data: Any) -> str:
        if isinstance(input_data, str):
            return input_data
        if isinstance(input_data, dict):
            for key in ("prompt", "input", "query", "text"):
                value = input_data.get(key)
                if isinstance(value, str):
                    return value
        if input_data is None:
            return ""
        if isinstance(input_data, (list, dict)):
            return json.dumps(input_data, sort_keys=True)
        return str(input_data)

    def _normalize_request(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        memory_entries: list[Any],
        context: Any,
    ) -> dict[str, Any]:
        fields = self._persona_fields(persona_ir)
        expansion_config = self._expansion_provider_config(context)
        provider_config = {
            "temperature": expansion_config.get(
                "temperature",
                self._extract_numeric_value(fields, "temperature", default=0.0),
            ),
            "max_tokens": expansion_config.get(
                "max_tokens",
                int(self._extract_numeric_value(fields, "max_tokens", default=512)),
            ),
        }

        return {
            "persona": {
                "name": persona_ir.name,
                "version": persona_ir.version,
                "profile": getattr(persona_ir, "profile", None),
            },
            "input": input_data,
            "memory": memory_entries,
            "provider_config": provider_config,
            "context": {
                "execution_id": getattr(context, "execution_id", None),
                "trace_id": getattr(context, "trace_id", None),
            },
        }

    def _normalize_response(self, response: Any) -> str:
        if isinstance(response, str):
            return response
        if isinstance(response, dict):
            for key in ("output", "text", "result"):
                value = response.get(key)
                if isinstance(value, str):
                    return value
            return json.dumps(response, sort_keys=True)
        if isinstance(response, list):
            return json.dumps(response, sort_keys=True)
        if response is None:
            return ""
        return str(response)

    def _resolve_provider(self, persona_ir: PersonaIR | PersonaEffectiveIR, context: Any) -> str:
        override = self._context_override(context, "provider")
        if override:
            validate_registry_entry(
                construct_registry_entry(
                    {"name": override, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="persona_provider_resolution",
                        category="provider",
                        namespace="workspace",
                        entry_id=override,
                        source="persona_executor",
                    ),
                )
            )
            return override

        expansion_provider = self._expansion_string(context, "provider")
        if expansion_provider:
            return expansion_provider

        fields = self._persona_fields(persona_ir)
        provider = self._extract_named_string(fields, "provider")
        if provider:
            validate_registry_entry(
                construct_registry_entry(
                    {"name": provider, "version": "1.0.0"},
                    BoundaryContext(
                        boundary="persona_provider_resolution",
                        category="provider",
                        namespace="workspace",
                        entry_id=provider,
                        source="persona_executor",
                    ),
                )
            )
            return provider
        raise PersonaExecutionError(
            "Persona provider binding is missing",
            context_snapshot=context_snapshot_from_context(context),
        )

    def _resolve_model(self, persona_ir: PersonaIR | PersonaEffectiveIR, context: Any) -> str:
        override = self._context_override(context, "model")
        if override:
            return override

        expansion_model = self._expansion_string(context, "model")
        if expansion_model:
            return expansion_model

        fields = self._persona_fields(persona_ir)
        model = self._extract_named_string(fields, "model")
        if model:
            return model
        return "default"

    def _extract_numeric_value(self, fields: dict[str, ValueIR], name: str, default: float) -> float:
        direct = fields.get(name)
        if isinstance(direct, NumberIR):
            return float(direct.value)
        if isinstance(direct, StringIR):
            try:
                return float(direct.value)
            except ValueError:
                return default
        return default

    def _expansion_provider_config(self, context: Any) -> dict[str, Any]:
        metadata = self._ensure_metadata(context)
        expansions = metadata.get("expansions")
        if not isinstance(expansions, list):
            return {}

        for item in expansions:
            if not isinstance(item, dict):
                continue

            provider_config = item.get("provider_config")
            if isinstance(provider_config, dict):
                return provider_config

            extracted = {
                key: item[key]
                for key in ("provider", "model", "temperature", "max_tokens")
                if key in item
            }
            if extracted:
                return extracted

        return {}

    def _expansion_string(self, context: Any, key: str) -> str | None:
        config = self._expansion_provider_config(context)
        value = config.get(key)
        if isinstance(value, str):
            return value
        return None

    def _persona_fields(self, persona_ir: PersonaIR | PersonaEffectiveIR) -> dict[str, ValueIR]:
        if isinstance(persona_ir, PersonaEffectiveIR):
            return persona_ir.fields

        combined: dict[str, ValueIR] = {}
        combined.update(persona_ir.cognition)
        combined.update(persona_ir.config)
        return combined

    def _extract_named_string(self, fields: dict[str, ValueIR], name: str) -> str | None:
        direct = fields.get(name)
        if isinstance(direct, StringIR):
            return direct.value

        entry_key = fields.get("key")
        entry_value = fields.get("value")
        if isinstance(entry_key, StringIR) and entry_key.value == name and isinstance(entry_value, StringIR):
            return entry_value.value

        return None

    def _context_override(self, context: Any, key: str) -> str | None:
        if isinstance(context, dict):
            value = context.get(key)
            if isinstance(value, str):
                return value

            overrides = context.get("overrides")
            if isinstance(overrides, dict):
                override_value = overrides.get(key)
                if isinstance(override_value, str):
                    return override_value

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            value = metadata.get(key)
            if isinstance(value, str):
                return value

            overrides = metadata.get("overrides")
            if isinstance(overrides, dict):
                override_value = overrides.get(key)
                if isinstance(override_value, str):
                    return override_value

        return None

    def _ensure_metadata(self, context: Any) -> dict[str, Any]:
        if isinstance(context, dict):
            metadata = context.setdefault("metadata", {})
            if isinstance(metadata, dict):
                return metadata
            raise PersonaExecutionError(
                "Execution context metadata must be a dictionary",
                context_snapshot=context_snapshot_from_context(context),
            )

        metadata = getattr(context, "metadata", None)
        if metadata is None:
            setattr(context, "metadata", {})
            metadata = getattr(context, "metadata")

        if not isinstance(metadata, dict):
            raise PersonaExecutionError(
                "Execution context metadata must be a dictionary",
                context_snapshot=context_snapshot_from_context(context),
            )
        return metadata

    def _emit_log(self, context: Any, logs: list[str], message: str) -> None:
        logs.append(message)
        log_func = getattr(context, "log", None)
        if callable(log_func):
            log_func(level="INFO", message=message, source="PersonaExecutor", category="persona")


def value_ir_to_python(value: ValueIR) -> Any:
    """Convert ValueIR to Python primitives for runtime payloads."""
    if isinstance(value, StringIR):
        return value.value
    if isinstance(value, NumberIR):
        return value.value
    if isinstance(value, BooleanIR):
        return value.value
    if isinstance(value, NullIR):
        return None
    if isinstance(value, ListIR):
        return [value_ir_to_python(item) for item in value.items]
    if isinstance(value, MapIR):
        return {k: value_ir_to_python(v) for k, v in value.entries.items()}
    if isinstance(value, ReferenceIR):
        return ".".join(value.path)
    if isinstance(value, InterpolatedStringIR):
        return "".join(part if isinstance(part, str) else "" for part in value.parts)
    if isinstance(value, HeredocIR):
        return value.content
    return str(value)


__all__ = [
    "MemoryRuntimeHook",
    "PersonaExecutionError",
    "PersonaExecutor",
    "PersonaMemoryError",
    "PersonaProviderError",
    "PersonaResult",
    "PersonaSafetyError",
    "SafetyRuntimeHook",
    "value_ir_to_python",
]
