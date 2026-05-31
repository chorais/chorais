from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Protocol
import json

from .memory_governance import DefaultMemoryGovernanceEnforcer, MemoryGovernanceEnforcerProtocol
from .runtime_classes import CanonicalError, PersonaRuntimeContext, RuntimeState, to_canonical_dict


@dataclass(frozen=True, slots=True)
class MemoryReadResult:
    success: bool
    value: Any | None
    canonical_errors: tuple[CanonicalError, ...] = ()


@dataclass(frozen=True, slots=True)
class MemoryWriteResult:
    success: bool
    canonical_errors: tuple[CanonicalError, ...] = ()


@dataclass(frozen=True, slots=True)
class MemorySearchResult:
    success: bool
    results: tuple[Any, ...] = ()
    canonical_errors: tuple[CanonicalError, ...] = ()


@dataclass(frozen=True, slots=True)
class MemoryDeleteResult:
    success: bool
    canonical_errors: tuple[CanonicalError, ...] = ()


class MemoryBackendProtocol(Protocol):
    def supports_scope(self, scope: str) -> bool:
        ...

    def read(self, scope: str, query: Mapping[str, Any], *, context: PersonaRuntimeContext) -> Any:
        ...

    def write(self, scope: str, entry: Mapping[str, Any], *, context: PersonaRuntimeContext) -> Any:
        ...

    def search(self, scope: str, query: Mapping[str, Any], *, context: PersonaRuntimeContext) -> list[Any]:
        ...

    def delete(self, scope: str, key: str, *, context: PersonaRuntimeContext) -> None:
        ...


class MemoryAdapterProtocol(Protocol):
    def read(self, scope: str, query: dict[str, Any], *, context: PersonaRuntimeContext) -> MemoryReadResult:
        ...

    def write(self, scope: str, entry: dict[str, Any], *, context: PersonaRuntimeContext) -> MemoryWriteResult:
        ...

    def search(self, scope: str, query: dict[str, Any], *, context: PersonaRuntimeContext) -> MemorySearchResult:
        ...

    def delete(self, scope: str, key: str, *, context: PersonaRuntimeContext) -> MemoryDeleteResult:
        ...


@dataclass(slots=True)
class InMemoryBackend:
    data: dict[str, dict[str, dict[str, Any]]] | None = None

    def __post_init__(self) -> None:
        if self.data is None:
            self.data = {
                "short_term": {},
                "long_term": {},
                "persona": {},
                "session": {},
            }

    def supports_scope(self, scope: str) -> bool:
        return scope in self.data

    def read(self, scope: str, query: Mapping[str, Any], *, context: PersonaRuntimeContext) -> Any:
        key = str(query.get("key") or "")
        if not key:
            raise KeyError("read query requires key")
        if key not in self.data[scope]:
            raise KeyError(key)
        return to_canonical_dict({"value": self.data[scope][key]})["value"]

    def write(self, scope: str, entry: Mapping[str, Any], *, context: PersonaRuntimeContext) -> Any:
        key = str(entry.get("key") or "")
        if not key:
            raise KeyError("write entry requires key")
        value = entry.get("value")
        normalized = to_canonical_dict({"value": value if isinstance(value, Mapping) else {"value": value}})["value"]
        self.data[scope][key] = normalized
        return None

    def search(self, scope: str, query: Mapping[str, Any], *, context: PersonaRuntimeContext) -> list[Any]:
        key_substring = str(query.get("key_contains") or "")
        items = []
        for key in sorted(self.data[scope].keys()):
            if key_substring and key_substring not in key:
                continue
            items.append({"key": key, "value": self.data[scope][key]})
        return items

    def delete(self, scope: str, key: str, *, context: PersonaRuntimeContext) -> None:
        if key not in self.data[scope]:
            raise KeyError(key)
        del self.data[scope][key]


@dataclass(slots=True)
class DefaultMemoryAdapter:
    backend: MemoryBackendProtocol
    governance_enforcer: MemoryGovernanceEnforcerProtocol = field(default_factory=DefaultMemoryGovernanceEnforcer)

    def read(
        self,
        scope: str,
        query: dict[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState | None = None,
        stage_id: str = "",
    ) -> MemoryReadResult:
        unknown_scope = self._check_scope(scope)
        if unknown_scope is not None:
            return MemoryReadResult(success=False, value=None, canonical_errors=(unknown_scope,))

        decision = self._validate("read", scope, query, context=context, state=state, stage_id=stage_id)
        if not decision.allowed:
            return MemoryReadResult(success=False, value=None, canonical_errors=decision.canonical_errors)

        try:
            value = self.backend.read(scope, decision.normalized_payload or query, context=context)
        except Exception as exc:
            return MemoryReadResult(success=False, value=None, canonical_errors=(self._map_backend_error(exc, scope, "read"),))

        sanitized = self.governance_enforcer.sanitize_response(
            "read",
            scope,
            value if isinstance(value, dict) else {"value": value},
            context=context,
            stage_id=stage_id,
        )
        if sanitized.canonical_errors:
            return MemoryReadResult(success=False, value=None, canonical_errors=sanitized.canonical_errors)
        output = sanitized.output if sanitized.output is not None else value
        if isinstance(output, dict) and "value" in output and len(output) == 1:
            output = output["value"]
        return MemoryReadResult(success=True, value=output, canonical_errors=())

    def write(
        self,
        scope: str,
        entry: dict[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState | None = None,
        stage_id: str = "",
    ) -> MemoryWriteResult:
        unknown_scope = self._check_scope(scope)
        if unknown_scope is not None:
            return MemoryWriteResult(success=False, canonical_errors=(unknown_scope,))

        decision = self._validate("write", scope, entry, context=context, state=state, stage_id=stage_id)
        if not decision.allowed:
            return MemoryWriteResult(success=False, canonical_errors=decision.canonical_errors)

        try:
            self.backend.write(scope, decision.normalized_payload or entry, context=context)
        except Exception as exc:
            return MemoryWriteResult(success=False, canonical_errors=(self._map_backend_error(exc, scope, "write"),))
        return MemoryWriteResult(success=True, canonical_errors=())

    def search(
        self,
        scope: str,
        query: dict[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState | None = None,
        stage_id: str = "",
    ) -> MemorySearchResult:
        unknown_scope = self._check_scope(scope)
        if unknown_scope is not None:
            return MemorySearchResult(success=False, results=(), canonical_errors=(unknown_scope,))

        decision = self._validate("search", scope, query, context=context, state=state, stage_id=stage_id)
        if not decision.allowed:
            return MemorySearchResult(success=False, results=(), canonical_errors=decision.canonical_errors)

        try:
            results = self.backend.search(scope, decision.normalized_payload or query, context=context)
        except Exception as exc:
            return MemorySearchResult(success=False, results=(), canonical_errors=(self._map_backend_error(exc, scope, "search"),))

        ordered = sorted(
            results,
            key=lambda item: json.dumps(
                to_canonical_dict({"value": item if isinstance(item, Mapping) else {"value": item}})["value"],
                sort_keys=True,
            ),
        )
        sanitized = self.governance_enforcer.sanitize_response(
            "search",
            scope,
            ordered,
            context=context,
            stage_id=stage_id,
        )
        if sanitized.canonical_errors:
            return MemorySearchResult(success=False, results=(), canonical_errors=sanitized.canonical_errors)
        output = sanitized.output if isinstance(sanitized.output, list) else ordered
        return MemorySearchResult(success=True, results=tuple(output), canonical_errors=())

    def delete(
        self,
        scope: str,
        key: str,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState | None = None,
        stage_id: str = "",
    ) -> MemoryDeleteResult:
        unknown_scope = self._check_scope(scope)
        if unknown_scope is not None:
            return MemoryDeleteResult(success=False, canonical_errors=(unknown_scope,))

        payload = {"key": key}
        decision = self._validate("delete", scope, payload, context=context, state=state, stage_id=stage_id)
        if not decision.allowed:
            return MemoryDeleteResult(success=False, canonical_errors=decision.canonical_errors)

        try:
            self.backend.delete(scope, key, context=context)
        except Exception as exc:
            return MemoryDeleteResult(success=False, canonical_errors=(self._map_backend_error(exc, scope, "delete"),))
        return MemoryDeleteResult(success=True, canonical_errors=())

    def _validate(
        self,
        operation: str,
        scope: str,
        payload: dict[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState | None,
        stage_id: str,
    ):
        return self.governance_enforcer.validate_request(
            operation,  # type: ignore[arg-type]
            scope,
            payload,
            context=context,
            state=state or RuntimeState(current_stage_id=stage_id or "memory"),
            stage_id=stage_id or "memory",
        )

    def _check_scope(self, scope: str) -> CanonicalError | None:
        if self.backend.supports_scope(scope):
            return None
        return {
            "severity": "error",
            "code": "runtime.memory.unknown_scope",
            "message": f"Unknown memory scope {scope!r}",
            "origin": "memory_adapter",
            "metadata": {"scope": scope},
        }

    def _map_backend_error(self, error: Exception, scope: str, operation: str) -> CanonicalError:
        if isinstance(error, KeyError):
            code = "runtime.memory.not_found"
            message = str(error) or "Memory key not found"
        elif isinstance(error, PermissionError):
            code = "runtime.memory.backend_permission_denied"
            message = str(error) or "Memory backend permission denied"
        elif isinstance(error, ValueError):
            code = "runtime.memory.malformed_backend_response"
            message = str(error) or "Malformed memory backend response"
        else:
            code = "runtime.memory.backend_unavailable"
            message = str(error) or error.__class__.__name__
        return {
            "severity": "error",
            "code": code,
            "message": message,
            "origin": "memory_adapter",
            "metadata": {
                "scope": scope,
                "operation": operation,
                "error_type": error.__class__.__name__,
            },
        }


__all__ = [
    "DefaultMemoryAdapter",
    "InMemoryBackend",
    "MemoryAdapterProtocol",
    "MemoryBackendProtocol",
    "MemoryDeleteResult",
    "MemoryReadResult",
    "MemorySearchResult",
    "MemoryWriteResult",
]
