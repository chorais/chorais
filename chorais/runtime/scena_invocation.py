from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import json
from typing import Any
from uuid import uuid4

from chord.ir.types import PersonaEffectiveIR, PersonaIR
from chorais.memory.memory_runtime import MemoryRuntime
from chorais.memory.models import MemoryEntry
from chorais.memory.pipeline import MemoryRetrievalConfig
from chorais.memory.runtime import memory_retrieve, memory_writeback
from chorais.memory.write_pipeline import MemoryWriteConfig
from chorais.runtime.context import ExecutionContext
from chorais.runtime.errors import ProviderFallbackRuntimeError, ProviderInvocationRuntimeError
from chorais.runtime.errors import GovernanceBlockedError, TypedRuntimeError, typed_error_payload
from chorais.runtime.provider_runtime import fallback_to_next_provider, invoke_provider, select_provider


class ProviderPolicyError(ValueError):
    """Raised when provider policy objects are malformed or contradictory."""


class MemoryPolicyError(ValueError):
    """Raised when memory policy objects are malformed or contradictory."""


@dataclass(slots=True)
class ProviderInvocationResult:
    output_text: str
    provider_name: str
    model_name: str
    retry_attempts: int = 0
    retry_metadata: dict[str, Any] = field(default_factory=dict)
    fallbacks_used: list[str] = field(default_factory=list)
    fallback_chain: list[str] = field(default_factory=list)
    provider_metadata: dict[str, Any] = field(default_factory=dict)
    provider_provenance: dict[str, Any] = field(default_factory=dict)
    diagnostics: list[dict[str, Any]] = field(default_factory=list)


@dataclass(slots=True)
class MemoryInvocationResult:
    operation: str
    backend_name: str
    payload: Any
    provenance: dict[str, Any]
    memory_provenance: dict[str, Any] = field(default_factory=dict)
    diagnostics: list[dict[str, Any]] = field(default_factory=list)


class ProviderInvocationEngine:
    """Canonical node-level provider invocation wrapper for scena execution."""

    def __init__(self, registry_hub: Any) -> None:
        self._registry_hub = registry_hub

    def invoke(
        self,
        context: ExecutionContext,
        node_descriptor: dict[str, Any],
        prompt_payload: Any,
        resolved_target: dict[str, Any] | None = None,
    ) -> ProviderInvocationResult:
        if not isinstance(node_descriptor, dict):
            raise ProviderPolicyError("node_descriptor must be a mapping")
        node_id = node_descriptor.get("id")
        if not isinstance(node_id, str) or not node_id.strip():
            raise ProviderPolicyError("node_descriptor.id must be a non-empty string")

        diagnostics: list[dict[str, Any]] = []
        retry_policy = self._resolve_retry_policy(node_descriptor)
        fallback_policy = self._resolve_fallback_policy(node_descriptor)
        selection_hints = self._resolve_selection_hints(node_descriptor)

        provider_name, model_name = self._resolve_provider_model(
            context=context,
            node_descriptor=node_descriptor,
            resolved_target=resolved_target,
            selection_hints=selection_hints,
        )

        request: dict[str, Any] = {
            "prompt": self._to_prompt(prompt_payload),
            "model": model_name,
            "metadata": {
                "node_id": str(node_descriptor.get("id", "")),
                "scena_run_id": str(node_descriptor.get("run_id", "")),
            },
        }
        if provider_name:
            request["provider"] = provider_name

        selected_provider = select_provider(context, request)
        request["provider"] = selected_provider
        invocation_started_at = datetime.now(timezone.utc).isoformat()

        max_attempts = int(retry_policy.get("max_attempts", 1)) if retry_policy else 1
        max_attempts = max(1, max_attempts)
        retry_on = set(str(item).strip() for item in retry_policy.get("retry_on", []) if str(item).strip()) if retry_policy else set()
        backoff_strategy = str(retry_policy.get("backoff_strategy", "constant")) if retry_policy else "constant"

        retry_events: list[dict[str, Any]] = []
        last_invocation_error: ProviderInvocationRuntimeError | None = None

        for attempt in range(1, max_attempts + 1):
            try:
                response = invoke_provider(context, selected_provider, request)
                return ProviderInvocationResult(
                    output_text=response.output_text,
                    provider_name=response.provider_name,
                    model_name=response.model_name or model_name,
                    retry_attempts=max(0, attempt - 1),
                    retry_metadata={
                        "max_attempts": max_attempts,
                        "backoff_strategy": backoff_strategy,
                        "retry_on": sorted(retry_on),
                        "events": retry_events,
                    },
                    fallbacks_used=[],
                    fallback_chain=[],
                    provider_metadata={
                        "selected_provider": selected_provider,
                        "requested_provider": provider_name,
                        "selection_hints": selection_hints,
                        "response_metadata": dict(getattr(response, "metadata", {})),
                    },
                    provider_provenance=self._build_provider_provenance(
                        provider_name=response.provider_name,
                        model_name=response.model_name or model_name,
                        retry_attempts=max(0, attempt - 1),
                        fallbacks_used=[],
                        started_at=invocation_started_at,
                        finished_at=datetime.now(timezone.utc).isoformat(),
                        retry_metadata={
                            "max_attempts": max_attempts,
                            "backoff_strategy": backoff_strategy,
                            "retry_on": sorted(retry_on),
                            "events": retry_events,
                        },
                    ),
                    diagnostics=diagnostics,
                )
            except ProviderInvocationRuntimeError as exc:
                last_invocation_error = exc
                governance_blocked = self._is_non_retryable_governance_error(exc)
                typed_payload = typed_error_payload(
                    exc,
                    default_error_code="runtime.provider.failed",
                    default_error_type="TypedProviderError",
                    details={
                        "node_id": str(node_descriptor.get("id", "")),
                        "provider": selected_provider,
                        "attempt": attempt,
                    },
                )
                diagnostics.append(
                    {
                        "code": "provider_governance_blocked" if governance_blocked else "provider_invocation_failed",
                        "message": str(exc),
                        "node_id": str(node_descriptor.get("id", "")),
                        "provider": selected_provider,
                        "attempt": attempt,
                        "error_code": typed_payload.get("error_code", ""),
                        "error_type": typed_payload.get("error_type", ""),
                        "details": typed_payload.get("details", {}),
                    }
                )

                if governance_blocked:
                    raise

                if attempt >= max_attempts:
                    break

                if not self._retry_allowed_for_error(exc, retry_on):
                    break

                retry_events.append(
                    {
                        "attempt": attempt,
                        "next_attempt": attempt + 1,
                        "backoff_strategy": backoff_strategy,
                        "backoff_delay_ms": self._compute_backoff_ms(backoff_strategy, attempt),
                        "reason": str(exc),
                    }
                )

        if not fallback_policy:
            if last_invocation_error is not None:
                raise last_invocation_error
            raise ProviderInvocationRuntimeError("Provider invocation failed without fallback policy")

        fallback_order = list(fallback_policy.get("fallback_providers", []))
        allowlist = list(fallback_policy.get("provider_allowlist", []))
        if allowlist:
            disallowed = [provider for provider in fallback_order if provider not in allowlist]
            if disallowed:
                raise ProviderPolicyError(
                    f"fallback_policy targets disallowed providers: {', '.join(disallowed)}"
                )
        fallback_chain: list[str] = []

        if allowlist:
            request_metadata = self._as_mapping(request.get("metadata"))
            request_metadata["provider_allowlist"] = allowlist
            request["metadata"] = request_metadata

        provider_context = getattr(context, "provider_context", None)
        previous_fallbacks = list(getattr(provider_context, "fallback_providers", []) or []) if provider_context else []
        if provider_context is not None:
            provider_context.fallback_providers = list(fallback_order)

        try:
            for _ in fallback_order:
                try:
                    fallback_response = fallback_to_next_provider(context, request)
                except ProviderFallbackRuntimeError as fallback_exc:
                    diagnostics.append(
                        {
                            "code": "provider_fallback_failed",
                            "message": str(fallback_exc),
                            "node_id": str(node_descriptor.get("id", "")),
                            "provider": selected_provider,
                        }
                    )
                    continue
                except ProviderInvocationRuntimeError as exc:
                    typed_payload = typed_error_payload(
                        exc,
                        default_error_code="runtime.provider.failed",
                        default_error_type="TypedProviderError",
                        details={
                            "node_id": str(node_descriptor.get("id", "")),
                            "provider": selected_provider,
                        },
                    )
                    if self._is_non_retryable_governance_error(exc):
                        diagnostics.append(
                            {
                                "code": "provider_governance_blocked",
                                "message": str(exc),
                                "node_id": str(node_descriptor.get("id", "")),
                                "error_code": typed_payload.get("error_code", ""),
                                "error_type": typed_payload.get("error_type", ""),
                                "details": typed_payload.get("details", {}),
                            }
                        )
                        raise
                    diagnostics.append(
                        {
                            "code": "provider_invocation_failed",
                            "message": str(exc),
                            "node_id": str(node_descriptor.get("id", "")),
                            "error_code": typed_payload.get("error_code", ""),
                            "error_type": typed_payload.get("error_type", ""),
                            "details": typed_payload.get("details", {}),
                        }
                    )
                    continue

                if allowlist and fallback_response.provider_name not in allowlist:
                    raise ProviderPolicyError(
                        f"fallback provider '{fallback_response.provider_name}' is not in provider_allowlist"
                    )

                fallback_chain.append(fallback_response.provider_name)
                return ProviderInvocationResult(
                    output_text=fallback_response.output_text,
                    provider_name=fallback_response.provider_name,
                    model_name=fallback_response.model_name or model_name,
                    retry_attempts=max(1, max_attempts - 1),
                    retry_metadata={
                        "max_attempts": max_attempts,
                        "backoff_strategy": backoff_strategy,
                        "retry_on": sorted(retry_on),
                        "events": retry_events,
                    },
                    fallbacks_used=fallback_chain,
                    fallback_chain=fallback_chain,
                    provider_metadata={
                        "selected_provider": fallback_response.provider_name,
                        "requested_provider": provider_name,
                        "selection_hints": selection_hints,
                        "response_metadata": dict(getattr(fallback_response, "metadata", {})),
                    },
                    provider_provenance=self._build_provider_provenance(
                        provider_name=fallback_response.provider_name,
                        model_name=fallback_response.model_name or model_name,
                        retry_attempts=max(1, max_attempts - 1),
                        fallbacks_used=fallback_chain,
                        started_at=invocation_started_at,
                        finished_at=datetime.now(timezone.utc).isoformat(),
                        retry_metadata={
                            "max_attempts": max_attempts,
                            "backoff_strategy": backoff_strategy,
                            "retry_on": sorted(retry_on),
                            "events": retry_events,
                        },
                    ),
                    diagnostics=diagnostics,
                )
        finally:
            if provider_context is not None:
                provider_context.fallback_providers = previous_fallbacks

        if last_invocation_error is not None:
            raise last_invocation_error
        raise ProviderInvocationRuntimeError("Provider fallback chain exhausted")

    def _resolve_provider_model(
        self,
        *,
        context: ExecutionContext,
        node_descriptor: dict[str, Any],
        resolved_target: dict[str, Any] | None,
        selection_hints: dict[str, str],
    ) -> tuple[str | None, str]:
        node_provider = self._first_non_empty(
            node_descriptor.get("provider"),
            node_descriptor.get("provider_id"),
            self._as_mapping(node_descriptor.get("target")).get("provider"),
        )
        node_model = self._first_non_empty(
            node_descriptor.get("model"),
            node_descriptor.get("model_name"),
            self._as_mapping(node_descriptor.get("target")).get("model"),
        )

        target_provider = self._first_non_empty(
            self._as_mapping(resolved_target).get("provider"),
            self._as_mapping(resolved_target).get("provider_id"),
            self._as_mapping(self._as_mapping(resolved_target).get("mapping")).get("provider"),
        )
        target_model = self._first_non_empty(
            self._as_mapping(resolved_target).get("model"),
            self._as_mapping(resolved_target).get("model_name"),
            self._as_mapping(self._as_mapping(resolved_target).get("mapping")).get("model"),
        )

        metadata = self._as_mapping(getattr(context, "metadata", {}))
        runtime = self._as_mapping(metadata.get("runtime"))
        context_provider = self._first_non_empty(runtime.get("provider"))
        context_model = self._first_non_empty(runtime.get("model"))

        provider_name = (
            node_provider
            or target_provider
            or self._first_non_empty(selection_hints.get("preferred_provider"))
            or context_provider
        )
        model_name = (
            node_model
            or target_model
            or self._first_non_empty(selection_hints.get("preferred_model"))
            or context_model
            or "default-model"
        )
        return provider_name, model_name

    def _resolve_retry_policy(self, node_descriptor: dict[str, Any]) -> dict[str, Any]:
        policy = self._as_mapping(node_descriptor.get("retry_policy"))
        if not policy:
            policy = self._as_mapping(self._as_mapping(node_descriptor.get("provider_policy")).get("retry"))
        if not policy:
            legacy = self._as_mapping(node_descriptor.get("retry_fallback_policy"))
            if legacy:
                policy = {
                    "max_attempts": int(legacy.get("max_attempts", 1)),
                    "backoff_strategy": str(legacy.get("backoff_strategy", "constant")),
                    "retry_on": list(legacy.get("retry_on", [])) if isinstance(legacy.get("retry_on"), list) else [],
                }

        if not policy:
            return {}

        max_attempts = policy.get("max_attempts", 1)
        if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
            raise ProviderPolicyError("retry_policy.max_attempts must be an integer >= 1")
        if max_attempts > 10:
            raise ProviderPolicyError("retry_policy.max_attempts must be <= 10")
        strategy = str(policy.get("backoff_strategy", "constant")).strip().lower()
        if strategy not in {"constant", "linear", "exponential"}:
            raise ProviderPolicyError("retry_policy.backoff_strategy must be one of constant|linear|exponential")
        retry_on = policy.get("retry_on", [])
        if retry_on is None:
            retry_on = []
        if not isinstance(retry_on, list):
            raise ProviderPolicyError("retry_policy.retry_on must be a list of provider error codes")
        if any(not isinstance(item, str) or not item.strip() for item in retry_on):
            raise ProviderPolicyError("retry_policy.retry_on entries must be non-empty strings")

        return {
            "max_attempts": max_attempts,
            "backoff_strategy": strategy,
            "retry_on": [str(item).strip() for item in retry_on if str(item).strip()],
        }

    def _resolve_fallback_policy(self, node_descriptor: dict[str, Any]) -> dict[str, Any]:
        policy = self._as_mapping(node_descriptor.get("fallback_policy"))
        if not policy:
            policy = self._as_mapping(self._as_mapping(node_descriptor.get("provider_policy")).get("fallback"))
        if not policy:
            return {}

        fallbacks = policy.get("fallback_providers")
        if not isinstance(fallbacks, list) or not all(isinstance(item, str) and item.strip() for item in fallbacks):
            raise ProviderPolicyError("fallback_policy.fallback_providers must be a non-empty list of provider ids")
        normalized_fallbacks = [item.strip() for item in fallbacks if item.strip()]
        if not normalized_fallbacks:
            raise ProviderPolicyError("fallback_policy.fallback_providers must not be empty")
        if len(set(normalized_fallbacks)) != len(normalized_fallbacks):
            raise ProviderPolicyError("fallback_policy.fallback_providers must not contain duplicates")

        allowlist = policy.get("provider_allowlist", [])
        if allowlist is None:
            allowlist = []
        if not isinstance(allowlist, list):
            raise ProviderPolicyError("fallback_policy.provider_allowlist must be a list when provided")
        if any(not isinstance(item, str) or not item.strip() for item in allowlist):
            raise ProviderPolicyError("fallback_policy.provider_allowlist entries must be non-empty strings")

        return {
            "fallback_providers": normalized_fallbacks,
            "provider_allowlist": [str(item).strip() for item in allowlist if str(item).strip()],
        }

    def _resolve_selection_hints(self, node_descriptor: dict[str, Any]) -> dict[str, str]:
        policy = self._as_mapping(node_descriptor.get("provider_selection_policy"))
        if not policy:
            policy = self._as_mapping(self._as_mapping(node_descriptor.get("provider_policy")).get("selection"))
        preferred_provider = self._first_non_empty(policy.get("preferred_provider"), node_descriptor.get("preferred_provider"))
        preferred_model = self._first_non_empty(policy.get("preferred_model"), node_descriptor.get("preferred_model"))
        return {
            "preferred_provider": preferred_provider or "",
            "preferred_model": preferred_model or "",
        }

    @staticmethod
    def _retry_allowed_for_error(exc: ProviderInvocationRuntimeError, retry_on: set[str]) -> bool:
        if not retry_on:
            return True
        normalized_retry = {str(code).strip().lower() for code in retry_on if str(code).strip()}
        if not normalized_retry:
            return True
        error_tokens = {
            str(type(exc).__name__).strip().lower(),
            str(getattr(exc, "error_code", "")).strip().lower(),
            str(getattr(exc, "error_type", "")).strip().lower(),
        }
        error_tokens.discard("")
        return bool(error_tokens & normalized_retry)

    @staticmethod
    def _compute_backoff_ms(strategy: str, attempt: int) -> int:
        unit_ms = 100
        if strategy == "linear":
            return attempt * unit_ms
        if strategy == "exponential":
            return (2 ** max(0, attempt - 1)) * unit_ms
        return unit_ms

    @staticmethod
    def _is_non_retryable_governance_error(exc: ProviderInvocationRuntimeError) -> bool:
        if isinstance(exc, GovernanceBlockedError):
            return True
        if isinstance(exc, TypedRuntimeError):
            return exc.error_code == "runtime.governance.blocked"
        return str(getattr(exc, "error_code", "")).strip().lower() == "runtime.governance.blocked"

    @staticmethod
    def _as_mapping(value: Any) -> dict[str, Any]:
        return value if isinstance(value, dict) else {}

    @staticmethod
    def _first_non_empty(*values: Any) -> str | None:
        for value in values:
            if isinstance(value, str) and value.strip():
                return value.strip()
        return None

    @staticmethod
    def _to_prompt(value: Any) -> str:
        if isinstance(value, str):
            return value
        if isinstance(value, dict):
            return " ".join(str(v) for v in value.values())
        if isinstance(value, list):
            return " ".join(str(v) for v in value)
        return str(value)

    @staticmethod
    def _build_provider_provenance(
        *,
        provider_name: str,
        model_name: str,
        retry_attempts: int,
        fallbacks_used: list[str],
        started_at: str,
        finished_at: str,
        retry_metadata: dict[str, Any],
    ) -> dict[str, Any]:
        latency_ms = 0
        try:
            started = datetime.fromisoformat(started_at)
            finished = datetime.fromisoformat(finished_at)
            latency_ms = max(0, int((finished - started).total_seconds() * 1000))
        except Exception:
            latency_ms = 0
        payload = {
            "provider_name": str(provider_name),
            "model_name": str(model_name),
            "retry_attempts": int(retry_attempts),
            "fallbacks_used": list(fallbacks_used),
            "started_at": str(started_at),
            "finished_at": str(finished_at),
            "latency_ms": int(latency_ms),
            "retry_metadata": dict(retry_metadata),
        }
        return ProviderInvocationEngine._sanitize_json_payload(payload, kind="provider_provenance")

    @staticmethod
    def _sanitize_json_payload(payload: dict[str, Any], *, kind: str) -> dict[str, Any]:
        def _walk(value: Any) -> Any:
            if value is None or isinstance(value, (str, int, float, bool)):
                return value
            if isinstance(value, dict):
                return {str(key): _walk(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
            if isinstance(value, list):
                return [_walk(item) for item in value]
            if isinstance(value, tuple):
                return [_walk(item) for item in value]
            if isinstance(value, set):
                return sorted((_walk(item) for item in value), key=lambda item: json.dumps(item, sort_keys=True))
            if callable(value):
                raise ProviderPolicyError(f"{kind} contains callable/live handle")
            raise ProviderPolicyError(f"{kind} contains unsupported value type '{type(value).__name__}'")

        normalized = _walk(payload)
        try:
            json.dumps(normalized, sort_keys=True, separators=(",", ":"))
        except TypeError as exc:
            raise ProviderPolicyError(f"{kind} is not JSON-serializable") from exc
        if not isinstance(normalized, dict):
            raise ProviderPolicyError(f"{kind} must normalize to a mapping")
        return normalized


class MemoryInvocationEngine:
    """Canonical node-level memory invocation wrapper for scena execution."""

    def __init__(self, registry_hub: Any) -> None:
        self._registry_hub = registry_hub
        self._runtime = MemoryRuntime(registry_hub)

    def read_for_node(
        self,
        context: ExecutionContext,
        node_descriptor: dict[str, Any],
        query_payload: Any,
    ) -> MemoryInvocationResult:
        if not isinstance(node_descriptor, dict):
            raise MemoryPolicyError("node_descriptor must be a mapping")
        backend_name = self._resolve_backend_name(context, node_descriptor)
        read_policy = self._resolve_read_policy(node_descriptor)
        provenance = self._build_provenance(context, node_descriptor, backend_name)
        if read_policy:
            provenance["memory_read_policy"] = dict(read_policy)
        diagnostics: list[dict[str, Any]] = []
        started_at = datetime.now(timezone.utc).isoformat()

        if self._should_use_legacy_hooks(node_descriptor):
            persona_ir = node_descriptor.get("persona_ir")
            payload = []
            if isinstance(persona_ir, (PersonaIR, PersonaEffectiveIR)):
                payload = list(memory_retrieve(persona_ir, context) or [])
            memory_provenance = {
                "memory_backend_id": backend_name,
                "operation": "read",
                "read_count": len(payload),
                "write_count": 0,
                "started_at": started_at,
                "finished_at": datetime.now(timezone.utc).isoformat(),
                "policy": dict(read_policy),
            }
            memory_provenance["latency_ms"] = self._latency_ms(
                str(memory_provenance["started_at"]),
                str(memory_provenance["finished_at"]),
            )
            memory_provenance = self._sanitize_json_payload(memory_provenance, kind="memory_provenance")
            return MemoryInvocationResult(
                operation="read",
                backend_name=backend_name,
                payload=payload,
                provenance=provenance,
                memory_provenance=memory_provenance,
                diagnostics=diagnostics,
            )

        query = self._to_query(query_payload)
        config = MemoryRetrievalConfig(
            backend_name=backend_name,
            top_k=int(read_policy.get("limit", 10)),
            filters=dict(read_policy.get("filter", {})),
        )
        result = self._runtime.retrieve(backend_name, query, config=config)
        payload = [item.entry.to_dict() for item in result.results]
        payload = self._apply_read_sort(payload, str(read_policy.get("sort", "")))
        memory_provenance = {
            "memory_backend_id": backend_name,
            "operation": "read",
            "read_count": len(payload),
            "write_count": 0,
            "started_at": started_at,
            "finished_at": datetime.now(timezone.utc).isoformat(),
            "policy": dict(read_policy),
        }
        memory_provenance["latency_ms"] = self._latency_ms(
            str(memory_provenance["started_at"]),
            str(memory_provenance["finished_at"]),
        )
        memory_provenance = self._sanitize_json_payload(memory_provenance, kind="memory_provenance")

        if read_policy:
            diagnostics.append(
                {
                    "code": "memory_read_policy_applied",
                    "message": "Read policy applied",
                    "policy": dict(read_policy),
                }
            )

        return MemoryInvocationResult(
            operation="read",
            backend_name=backend_name,
            payload=payload,
            provenance=provenance,
            memory_provenance=memory_provenance,
            diagnostics=diagnostics,
        )

    def write_from_node(
        self,
        context: ExecutionContext,
        node_descriptor: dict[str, Any],
        value_payload: Any,
    ) -> MemoryInvocationResult:
        if not isinstance(node_descriptor, dict):
            raise MemoryPolicyError("node_descriptor must be a mapping")
        backend_name = self._resolve_backend_name(context, node_descriptor)
        write_policy = self._resolve_write_policy(node_descriptor)
        self._validate_persona_memory_policy(node_descriptor, write_policy)
        provenance = self._build_provenance(context, node_descriptor, backend_name)
        if write_policy:
            provenance["memory_write_policy"] = dict(write_policy)
        diagnostics: list[dict[str, Any]] = []
        started_at = datetime.now(timezone.utc).isoformat()

        value_text = self._to_query(value_payload)
        value_text = self._apply_merge_strategy(backend_name, node_descriptor, value_text, write_policy)

        if self._should_use_legacy_hooks(node_descriptor):
            persona_ir = node_descriptor.get("persona_ir")
            if isinstance(persona_ir, (PersonaIR, PersonaEffectiveIR)):
                memory_writeback(value_text, persona_ir, context)
            payload = self._latest_entry(context)
            memory_provenance = {
                "memory_backend_id": backend_name,
                "operation": "write",
                "read_count": 0,
                "write_count": 1,
                "started_at": started_at,
                "finished_at": datetime.now(timezone.utc).isoformat(),
                "policy": dict(write_policy),
            }
            memory_provenance["latency_ms"] = self._latency_ms(
                str(memory_provenance["started_at"]),
                str(memory_provenance["finished_at"]),
            )
            memory_provenance = self._sanitize_json_payload(memory_provenance, kind="memory_provenance")
            if write_policy:
                diagnostics.append(
                    {
                        "code": "memory_write_policy_applied",
                        "message": "Write policy applied via legacy hooks",
                        "policy": dict(write_policy),
                    }
                )
            return MemoryInvocationResult(
                operation="write",
                backend_name=backend_name,
                payload=payload,
                provenance=provenance,
                memory_provenance=memory_provenance,
                diagnostics=diagnostics,
            )

        entry = MemoryEntry(
            id=str(uuid4()),
            text=value_text,
            source=str(node_descriptor.get("id", "scena_node")),
            timestamp=datetime.now(timezone.utc),
            metadata=provenance,
        )
        config = MemoryWriteConfig(backend_name=backend_name)
        self._runtime.write(backend_name, entry, write_config=config)
        memory_provenance = {
            "memory_backend_id": backend_name,
            "operation": "write",
            "read_count": 0,
            "write_count": 1,
            "started_at": started_at,
            "finished_at": datetime.now(timezone.utc).isoformat(),
            "policy": dict(write_policy),
        }
        memory_provenance["latency_ms"] = self._latency_ms(
            str(memory_provenance["started_at"]),
            str(memory_provenance["finished_at"]),
        )
        memory_provenance = self._sanitize_json_payload(memory_provenance, kind="memory_provenance")

        if write_policy:
            diagnostics.append(
                {
                    "code": "memory_write_policy_applied",
                    "message": "Write policy applied",
                    "policy": dict(write_policy),
                }
            )

        return MemoryInvocationResult(
            operation="write",
            backend_name=backend_name,
            payload=entry.to_dict(),
            provenance=provenance,
            memory_provenance=memory_provenance,
            diagnostics=diagnostics,
        )

    def _resolve_write_policy(self, node_descriptor: dict[str, Any]) -> dict[str, Any]:
        policy = self._as_mapping(node_descriptor.get("memory_write_policy"))
        if not policy:
            policy = self._as_mapping(self._as_mapping(node_descriptor.get("memory_policy")).get("write"))
        if not policy:
            return {}

        if not isinstance(policy.get("merge_strategy", "overwrite"), str):
            raise MemoryPolicyError("memory_write_policy.merge_strategy must be a string")
        merge_strategy = str(policy.get("merge_strategy", "overwrite")).strip().lower()
        if merge_strategy not in {"overwrite", "merge", "append"}:
            raise MemoryPolicyError("memory_write_policy.merge_strategy must be overwrite|merge|append")

        if not isinstance(policy.get("retention_hint", "medium"), str):
            raise MemoryPolicyError("memory_write_policy.retention_hint must be a string")
        retention_hint = str(policy.get("retention_hint", "medium")).strip().lower()
        if retention_hint not in {"short", "medium", "long"}:
            raise MemoryPolicyError("memory_write_policy.retention_hint must be short|medium|long")

        if not isinstance(policy.get("write_visibility", "local"), str):
            raise MemoryPolicyError("memory_write_policy.write_visibility must be a string")
        write_visibility = str(policy.get("write_visibility", "local")).strip().lower()
        if write_visibility not in {"local", "global"}:
            raise MemoryPolicyError("memory_write_policy.write_visibility must be local|global")

        return {
            "merge_strategy": merge_strategy,
            "retention_hint": retention_hint,
            "write_visibility": write_visibility,
        }

    def _resolve_read_policy(self, node_descriptor: dict[str, Any]) -> dict[str, Any]:
        policy = self._as_mapping(node_descriptor.get("memory_read_policy"))
        if not policy:
            policy = self._as_mapping(self._as_mapping(node_descriptor.get("memory_policy")).get("read"))
        if not policy:
            return {}

        filters = policy.get("filter", {})
        if not isinstance(filters, dict):
            raise MemoryPolicyError("memory_read_policy.filter must be a mapping")
        for key in filters:
            if not isinstance(key, str) or not key.strip():
                raise MemoryPolicyError("memory_read_policy.filter keys must be non-empty strings")

        limit = policy.get("limit", 10)
        if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
            raise MemoryPolicyError("memory_read_policy.limit must be an integer >= 1")
        if limit > 100:
            raise MemoryPolicyError("memory_read_policy.limit must be <= 100")

        raw_sort = policy.get("sort", "score_desc")
        if not isinstance(raw_sort, str):
            raise MemoryPolicyError("memory_read_policy.sort must be a string")
        sort = str(raw_sort).strip().lower()
        if sort not in {"score_desc", "score_asc", "timestamp_desc", "timestamp_asc", "id_asc", "id_desc"}:
            raise MemoryPolicyError("memory_read_policy.sort is invalid")

        return {
            "filter": dict(filters),
            "limit": limit,
            "sort": sort,
        }

    def _validate_persona_memory_policy(self, node_descriptor: dict[str, Any], write_policy: dict[str, Any]) -> None:
        if not write_policy:
            return

        persona_ir = node_descriptor.get("persona_ir")
        if not isinstance(persona_ir, (PersonaIR, PersonaEffectiveIR)):
            return

        persona_config = self._as_mapping(getattr(persona_ir, "config", {}))
        persona_visibility = str(persona_config.get("memory_write_visibility", "")).strip().lower()
        requested_visibility = str(write_policy.get("write_visibility", "")).strip().lower()
        if persona_visibility and requested_visibility and persona_visibility != requested_visibility:
            raise MemoryPolicyError(
                f"memory_write_policy.write_visibility '{requested_visibility}' contradicts persona rule '{persona_visibility}'"
            )

        persona_merge_strategy = str(persona_config.get("memory_merge_strategy", "")).strip().lower()
        requested_merge_strategy = str(write_policy.get("merge_strategy", "")).strip().lower()
        if persona_merge_strategy and requested_merge_strategy and persona_merge_strategy != requested_merge_strategy:
            raise MemoryPolicyError(
                f"memory_write_policy.merge_strategy '{requested_merge_strategy}' contradicts persona rule '{persona_merge_strategy}'"
            )

    def _apply_merge_strategy(
        self,
        backend_name: str,
        node_descriptor: dict[str, Any],
        value_text: str,
        write_policy: dict[str, Any],
    ) -> str:
        merge_strategy = str(write_policy.get("merge_strategy", "overwrite")).strip().lower() if write_policy else "overwrite"
        if merge_strategy == "overwrite":
            return value_text

        existing = self._load_latest_text(backend_name, str(node_descriptor.get("id", "")))
        if not existing:
            return value_text

        if merge_strategy == "append":
            return f"{existing}\n{value_text}" if value_text else existing
        if merge_strategy == "merge":
            if not value_text:
                return existing
            if value_text in existing:
                return existing
            return f"{existing} | {value_text}"
        return value_text

    def _load_latest_text(self, backend_name: str, query_seed: str) -> str:
        try:
            result = self._runtime.retrieve(
                backend_name,
                query_seed or "latest",
                config=MemoryRetrievalConfig(backend_name=backend_name, top_k=1),
            )
        except Exception:
            return ""
        if not result.results:
            return ""
        return str(result.results[0].entry.text)

    @staticmethod
    def _apply_read_sort(payload: list[dict[str, Any]], sort_key: str) -> list[dict[str, Any]]:
        if not payload:
            return payload

        if sort_key == "timestamp_desc":
            return sorted(payload, key=lambda item: str(item.get("timestamp", "")), reverse=True)
        if sort_key == "timestamp_asc":
            return sorted(payload, key=lambda item: str(item.get("timestamp", "")))
        if sort_key == "id_desc":
            return sorted(payload, key=lambda item: str(item.get("id", "")), reverse=True)
        if sort_key == "id_asc":
            return sorted(payload, key=lambda item: str(item.get("id", "")))
        if sort_key == "score_asc":
            return sorted(payload, key=lambda item: float(item.get("score", 0.0)))
        return sorted(payload, key=lambda item: float(item.get("score", 0.0)), reverse=True)

    def _resolve_backend_name(self, context: ExecutionContext, node_descriptor: dict[str, Any]) -> str:
        memory_payload = self._as_mapping(node_descriptor.get("memory"))
        nested_backend = memory_payload.get("backend")
        if isinstance(nested_backend, str) and nested_backend.strip():
            return nested_backend.strip()

        for key in ("memory_backend", "backend", "backend_name"):
            value = node_descriptor.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()

        memory_context = getattr(context, "memory_context", None)
        active_backend = getattr(memory_context, "active_backend_name", None)
        if isinstance(active_backend, str) and active_backend.strip():
            return active_backend.strip()

        backend = getattr(memory_context, "memory_backend", None)
        if isinstance(backend, str) and backend.strip():
            return backend.strip()

        return "default"

    def _build_provenance(
        self,
        context: ExecutionContext,
        node_descriptor: dict[str, Any],
        backend_name: str,
    ) -> dict[str, Any]:
        metadata = self._as_mapping(getattr(context, "metadata", {}))
        runtime = self._as_mapping(metadata.get("runtime"))
        return {
            "run_id": str(node_descriptor.get("run_id", metadata.get("run_id", ""))),
            "node_id": str(node_descriptor.get("id", "")),
            "persona_or_cluster_id": str(
                node_descriptor.get("persona_id")
                or node_descriptor.get("cluster_id")
                or runtime.get("persona")
                or runtime.get("cluster")
                or ""
            ),
            "provider": str(node_descriptor.get("provider") or runtime.get("provider") or ""),
            "model": str(node_descriptor.get("model") or runtime.get("model") or ""),
            "memory_backend_id": backend_name,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

    @staticmethod
    def _as_mapping(value: Any) -> dict[str, Any]:
        return value if isinstance(value, dict) else {}

    @staticmethod
    def _sanitize_json_payload(payload: dict[str, Any], *, kind: str) -> dict[str, Any]:
        def _walk(value: Any) -> Any:
            if value is None or isinstance(value, (str, int, float, bool)):
                return value
            if isinstance(value, dict):
                return {str(key): _walk(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
            if isinstance(value, list):
                return [_walk(item) for item in value]
            if isinstance(value, tuple):
                return [_walk(item) for item in value]
            if isinstance(value, set):
                return sorted((_walk(item) for item in value), key=lambda item: json.dumps(item, sort_keys=True))
            if callable(value):
                raise MemoryPolicyError(f"{kind} contains callable/live handle")
            raise MemoryPolicyError(f"{kind} contains unsupported value type '{type(value).__name__}'")

        normalized = _walk(payload)
        try:
            json.dumps(normalized, sort_keys=True, separators=(",", ":"))
        except TypeError as exc:
            raise MemoryPolicyError(f"{kind} is not JSON-serializable") from exc
        if not isinstance(normalized, dict):
            raise MemoryPolicyError(f"{kind} must normalize to a mapping")
        return normalized

    @staticmethod
    def _latency_ms(started_at: str, finished_at: str) -> int:
        try:
            started = datetime.fromisoformat(started_at)
            finished = datetime.fromisoformat(finished_at)
        except Exception:
            return 0
        return max(0, int((finished - started).total_seconds() * 1000))

    @staticmethod
    def _to_query(value: Any) -> str:
        if isinstance(value, str):
            return value
        if isinstance(value, dict):
            return " ".join(str(v) for v in value.values())
        if isinstance(value, list):
            return " ".join(str(v) for v in value)
        return str(value)

    @staticmethod
    def _should_use_legacy_hooks(node_descriptor: dict[str, Any]) -> bool:
        marker = node_descriptor.get("memory_mode")
        if isinstance(marker, str) and marker.strip().lower() == "hooks":
            return True
        return bool(node_descriptor.get("use_legacy_memory_hooks"))

    @staticmethod
    def _latest_entry(context: ExecutionContext) -> dict[str, Any] | None:
        state = getattr(context, "memory_state", None)
        if not isinstance(state, dict):
            return None
        entries = state.get("entries")
        if isinstance(entries, list) and entries and isinstance(entries[-1], dict):
            return entries[-1]
        return None


__all__ = [
    "MemoryPolicyError",
    "MemoryInvocationEngine",
    "MemoryInvocationResult",
    "ProviderPolicyError",
    "ProviderInvocationEngine",
    "ProviderInvocationResult",
]
