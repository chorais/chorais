from __future__ import annotations

import copy
import hashlib
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any, Callable, Mapping

from .runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
    to_canonical_dict,
    to_canonical_json,
)
from .governance_defaults import (
    resolve_runtime_governance_posture,
    runtime_governance_defaults_from_mapping,
)
from chorais.governance_metadata_family import ensure_canonical_governance_metadata

from chord.ir.types import (
    AssemblyIR,
    BooleanIR,
    ClusterEffectiveIR,
    ClusterIR,
    AssemblyEffectiveIR,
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

# ---------------------------------------------------------------------------
# Immutability contract
# ---------------------------------------------------------------------------

#: Fields that must not be reassigned after context construction.
_IMMUTABLE_FIELDS: frozenset[str] = frozenset(
    {"request_id", "timestamp", "persona_id", "cluster_id", "assembly_id"}
)


def _value_ir_to_python(value: ValueIR) -> Any:
    """Local ValueIR conversion helper to keep context builder dependency-free."""
    if isinstance(value, StringIR):
        return value.value
    if isinstance(value, NumberIR):
        return value.value
    if isinstance(value, BooleanIR):
        return value.value
    if isinstance(value, NullIR):
        return None
    if isinstance(value, ListIR):
        return [_value_ir_to_python(item) for item in value.items]
    if isinstance(value, MapIR):
        return {k: _value_ir_to_python(v) for k, v in value.entries.items()}
    if isinstance(value, ReferenceIR):
        return ".".join(value.path)
    return str(value)


# ---------------------------------------------------------------------------
# Typed errors
# ---------------------------------------------------------------------------


class ExecutionContextError(RuntimeError):
    """Base error for execution context problems."""


class ExecutionContextMutationError(ExecutionContextError):
    """Raised when an attempt is made to reassign an immutable context field."""

    def __init__(self, field_name: str) -> None:
        self.field_name = field_name
        super().__init__(f"Cannot mutate immutable context field '{field_name}'")


class PersonaRuntimeContextBuildError(RuntimeError):
    """Base error for PersonaRuntimeContext construction failures."""


class PersonaRuntimeContextValidationError(PersonaRuntimeContextBuildError):
    """Raised when required PersonaRuntimeContext inputs are invalid."""


class PersonaRuntimeContextGovernanceError(PersonaRuntimeContextBuildError):
    """Raised when governance profile resolution or validation fails."""


class PersonaRuntimeContextProviderError(PersonaRuntimeContextBuildError):
    """Raised when provider registry or provider adapter binding fails."""


class PersonaRuntimeContextMemoryError(PersonaRuntimeContextBuildError):
    """Raised when memory registry or memory adapter binding fails."""


def _deep_merge_dict(base: dict[str, Any], updates: dict[str, Any]) -> dict[str, Any]:
    """Recursively merge dictionaries without mutating either input."""
    merged: dict[str, Any] = copy.deepcopy(base)
    for key, value in updates.items():
        if (
            key in merged
            and isinstance(merged[key], dict)
            and isinstance(value, dict)
        ):
            merged[key] = _deep_merge_dict(merged[key], value)
        else:
            merged[key] = copy.deepcopy(value)
    return merged


def _clone_provider_context(context: ProviderContext | None) -> ProviderContext | None:
    if context is None:
        return None
    return ProviderContext(
        provider_registry=context.provider_registry,
        registry_hub=context.registry_hub,
        active_provider=context.active_provider,
        fallback_providers=list(context.fallback_providers),
        provider_config=copy.deepcopy(context.provider_config),
        provider_token_usage=copy.deepcopy(context.provider_token_usage),
        provider_token_breakdown=copy.deepcopy(context.provider_token_breakdown),
        fallback_attempts=list(context.fallback_attempts),
        provider_declarations=copy.deepcopy(context.provider_declarations),
    )


def _normalize_declarations(value: Any, *, subject: str) -> dict[str, dict[str, Any]]:
    """FC-003B G-2: normalize hydrated declarations into canonical form.

    Canonical declaration: ``{"provider": <backend name>, "config": <mapping>}``
    keyed by declaration alias. Malformed shapes fail loudly.
    """
    if value is None:
        return {}
    if not isinstance(value, Mapping):
        raise ExecutionContextError(f"{subject}_declarations must be a mapping keyed by alias")
    normalized: dict[str, dict[str, Any]] = {}
    for alias, declaration in value.items():
        if not isinstance(alias, str) or not alias:
            raise ExecutionContextError(
                f"{subject}_declarations aliases must be non-empty strings"
            )
        if not isinstance(declaration, Mapping):
            raise ExecutionContextError(f"{subject} declaration '{alias}' must be a mapping")
        provider = declaration.get("provider")
        if not isinstance(provider, str) or not provider:
            raise ExecutionContextError(
                f"{subject} declaration '{alias}' requires a non-empty string 'provider'"
            )
        config = declaration.get("config")
        if config is None:
            config = {}
        if not isinstance(config, Mapping):
            raise ExecutionContextError(
                f"{subject} declaration '{alias}' config must be a mapping"
            )
        normalized[alias] = {"provider": provider, "config": dict(config)}
    return normalized


def normalize_provider_declarations(value: Any) -> dict[str, dict[str, Any]]:
    """FC-003B G-2: normalize provider declarations for ProviderContext."""
    return _normalize_declarations(value, subject="provider")


def normalize_memory_declarations(value: Any) -> dict[str, dict[str, Any]]:
    """FC-003B G-2: normalize memory declarations for MemoryContext."""
    return _normalize_declarations(value, subject="memory")


def declaration_config_for(
    declarations: Mapping[str, Mapping[str, Any]],
    provider_name: str,
) -> dict[str, Any]:
    """FC-003B G-2: merge declaration config for one resolved backend name.

    Deterministic: aliases are visited in sorted order; when several aliases
    declare the same backend, later aliases win per key. Returns key/value
    config only — provenance surfaces are recorded separately by callers.
    """
    merged: dict[str, Any] = {}
    for alias in sorted(declarations):
        declaration = declarations[alias]
        if not isinstance(declaration, Mapping) or declaration.get("provider") != provider_name:
            continue
        config = declaration.get("config")
        if isinstance(config, Mapping):
            merged.update(config)
    return merged


def declaration_aliases_for(
    declarations: Mapping[str, Mapping[str, Any]],
    provider_name: str,
) -> list[str]:
    """FC-003B I-1: aliases declaring a backend, in sorted order (keys only)."""
    return sorted(
        alias
        for alias, declaration in declarations.items()
        if isinstance(declaration, Mapping) and declaration.get("provider") == provider_name
    )


@dataclass(slots=True)
class TokenBudgetContext:
    token_ceiling: int | None = None
    consumed_tokens: int = 0

    def remaining_tokens(self) -> int | None:
        if self.token_ceiling is None:
            return None
        return self.token_ceiling - self.consumed_tokens

    def can_consume(self, tokens: int) -> bool:
        if tokens < 0:
            return False
        if self.token_ceiling is None:
            return True
        return (self.consumed_tokens + tokens) <= self.token_ceiling

    def consume(self, tokens: int) -> None:
        if tokens < 0:
            raise ExecutionContextError("Token consumption cannot be negative")
        if not self.can_consume(tokens):
            raise ExecutionContextError("Token budget exceeded")
        self.consumed_tokens += tokens


@dataclass(slots=True)
class ScenaRuntimeContext:
    resources_effective_ir: Any
    concurrency_limits: dict[str, int] = field(default_factory=dict)
    timeout_limits: dict[str, int] = field(default_factory=dict)
    token_ceiling: int | None = None
    provider_token_ceilings: dict[str, int] = field(default_factory=dict)
    ingress_map: dict[str, Any] = field(default_factory=dict)
    safety_config: Any = None
    ingress_config: Any = None

    def check_timeout(self, elapsed_seconds: int | float) -> bool:
        max_seconds = self.timeout_limits.get("max_seconds")
        if max_seconds is None:
            return True
        return elapsed_seconds <= max_seconds

    def check_concurrency(self, active_count: int) -> bool:
        limit = self.concurrency_limits.get("max_parallel")
        if limit is None:
            limit = self.concurrency_limits.get("max_concurrency")
        if limit is None:
            return True
        return active_count <= limit

    def check_token_budget(self, consumed_tokens: int) -> bool:
        if self.token_ceiling is None:
            return True
        return consumed_tokens <= self.token_ceiling

    def check_provider_token_budget(self, provider: str, consumed_tokens: int) -> bool:
        ceiling = self.provider_token_ceilings.get(provider)
        if ceiling is None:
            return True
        return consumed_tokens <= ceiling


@dataclass(slots=True)
class ProviderContext:
    provider_registry: Any = field(default_factory=dict)
    registry_hub: Any = None
    active_provider: str | None = None
    fallback_providers: list[str] = field(default_factory=list)
    provider_config: dict[str, Any] = field(default_factory=dict)
    provider_token_usage: dict[str, int] = field(default_factory=dict)
    provider_token_breakdown: dict[str, dict[str, int]] = field(default_factory=dict)
    fallback_attempts: list[str] = field(default_factory=list)
    # FC-003B G-2: canonical hydrated provider declarations keyed by alias;
    # each entry is {"provider": <backend name>, "config": <mapping>}.
    provider_declarations: dict[str, dict[str, Any]] = field(default_factory=dict)

    def select_provider(self, preferred: str | None = None) -> str:
        if preferred is not None and self._has_provider(preferred):
            self.active_provider = preferred
            self._normalize_fallback_order()
            return preferred

        if self.active_provider is not None and self._has_provider(self.active_provider):
            self._normalize_fallback_order()
            return self.active_provider

        provider_names = self._provider_names()
        if not provider_names:
            raise ExecutionContextError("No providers available in provider registry")

        selected = sorted(provider_names)[0]
        self.active_provider = selected
        self._normalize_fallback_order()
        return selected

    def record_token_usage(
        self,
        provider_or_tokens: str | int,
        tokens_in: int | None = None,
        tokens_out: int | None = None,
        scena_context: ScenaRuntimeContext | None = None,
    ) -> None:
        if isinstance(provider_or_tokens, str):
            target = provider_or_tokens
            in_tokens = int(tokens_in or 0)
            out_tokens = int(tokens_out or 0)
        else:
            target = self.active_provider
            in_tokens = int(provider_or_tokens)
            out_tokens = int(tokens_in or 0)

        if target is None:
            raise ExecutionContextError("No active provider selected")
        if in_tokens < 0 or out_tokens < 0:
            raise ExecutionContextError("Token usage cannot be negative")

        total_increment = in_tokens + out_tokens
        next_total = self.provider_token_usage.get(target, 0) + total_increment
        aggregate_total = self.get_total_tokens_all_providers() + total_increment

        if scena_context is not None:
            if not scena_context.check_token_budget(aggregate_total):
                raise ExecutionContextError("Scena token ceiling exceeded")
            if not scena_context.check_provider_token_budget(target, next_total):
                raise ExecutionContextError(f"Provider token ceiling exceeded for '{target}'")

        self.provider_token_usage[target] = next_total
        breakdown = self.provider_token_breakdown.setdefault(
            target,
            {"tokens_in": 0, "tokens_out": 0, "total": 0},
        )
        breakdown["tokens_in"] += in_tokens
        breakdown["tokens_out"] += out_tokens
        breakdown["total"] += total_increment

    def get_total_tokens(self, provider: str) -> int:
        return self.provider_token_usage.get(provider, 0)

    def get_total_tokens_all_providers(self) -> int:
        return sum(self.provider_token_usage.values())

    def fallback_to_next_provider(self) -> str:
        if not self.fallback_providers:
            raise ExecutionContextError("No fallback providers available")
        next_provider = self.fallback_providers.pop(0)
        if next_provider in self.fallback_attempts or next_provider == self.active_provider:
            raise ExecutionContextError(f"Circular fallback reference detected for '{next_provider}'")
        if not self._has_provider(next_provider):
            raise ExecutionContextError(f"Fallback provider '{next_provider}' is not available")
        if self.active_provider is not None:
            self.fallback_attempts.append(self.active_provider)
        self.active_provider = next_provider
        self._normalize_fallback_order()
        return next_provider

    def _normalize_fallback_order(self) -> None:
        ordered = sorted(
            {
                provider
                for provider in self.fallback_providers
                if provider != self.active_provider and self._has_provider(provider)
            }
        )
        self.fallback_providers = ordered

    def _provider_names(self) -> list[str]:
        registry = self.provider_registry
        if self.registry_hub is not None and hasattr(self.registry_hub, "providers"):
            registry = self.registry_hub.providers
        if hasattr(registry, "list_providers") and callable(registry.list_providers):
            return list(registry.list_providers())
        if hasattr(registry, "_adapters") and isinstance(registry._adapters, dict):
            return list(registry._adapters.keys())
        if hasattr(registry, "backends") and isinstance(registry.backends, dict):
            return list(registry.backends.keys())
        if isinstance(registry, dict):
            return list(registry.keys())
        return []

    def _has_provider(self, provider: str) -> bool:
        return provider in self._provider_names()


@dataclass(slots=True)
class MemoryContext:
    memory_backend: Any
    retrieval_config: dict[str, Any] = field(default_factory=dict)
    write_policy: str = "append"
    # X.4.3.4: logical name of the active backend for hub-wired resolution.
    # When set, MemoryRuntime resolves the backend via
    # hub.get_memory_backend(active_backend_name) rather than using the
    # memory_backend field directly.
    active_backend_name: str | None = None
    memory_stats: dict[str, int] = field(
        default_factory=lambda: {"reads": 0, "writes": 0, "embeds": 0, "scores": 0}
    )
    # FC-003B G-2: canonical hydrated memory provider declarations keyed by
    # alias; each entry is {"provider": <backend name>, "config": <mapping>}.
    memory_declarations: dict[str, dict[str, Any]] = field(default_factory=dict)

    def retrieve(self, query: Any):
        if self.memory_backend is None or not hasattr(self.memory_backend, "retrieve"):
            raise ExecutionContextError("Memory backend does not support retrieve()")
        self.memory_stats["reads"] = self.memory_stats.get("reads", 0) + 1
        try:
            return self.memory_backend.retrieve(query, self.retrieval_config)
        except TypeError:
            return self.memory_backend.retrieve(query)

    def embed(self, text: str):
        if self.memory_backend is None or not hasattr(self.memory_backend, "embed"):
            raise ExecutionContextError("Memory backend does not support embed()")
        self.memory_stats["embeds"] = self.memory_stats.get("embeds", 0) + 1
        return self.memory_backend.embed(text)

    def write(self, entry: Any):
        if self.write_policy == "deny":
            raise ExecutionContextError("Write policy forbids memory writes")
        if self.memory_backend is None or not hasattr(self.memory_backend, "write"):
            raise ExecutionContextError("Memory backend does not support write()")
        self.memory_stats["writes"] = self.memory_stats.get("writes", 0) + 1
        return self.memory_backend.write(entry)

    def score(self, results: list[Any]):
        if self.memory_backend is not None and hasattr(self.memory_backend, "score"):
            self.memory_stats["scores"] = self.memory_stats.get("scores", 0) + 1
            return self.memory_backend.score(results)
        self.memory_stats["scores"] = self.memory_stats.get("scores", 0) + 1
        return results


# ---------------------------------------------------------------------------
# ExecutionContext
# ---------------------------------------------------------------------------


@dataclass
class ExecutionContext:
    """
    Core runtime object that flows through persona, cluster, and assembly execution.

    Identity fields (request_id, timestamp, persona_id, cluster_id, assembly_id)
    are immutable after construction and raise ExecutionContextMutationError on
    attempted reassignment.

    All state containers (execution_flags, memory_state, safety_state,
    provider_info, logs, metadata) are mutable in-place.
    """

    # --- Identity (immutable) ---
    request_id: str
    timestamp: datetime
    persona_id: str | None
    cluster_id: str | None
    assembly_id: str | None

    # --- Expansion-derived execution flags (mutable) ---
    execution_flags: dict = field(default_factory=dict)

    # --- Runtime state (mutable) ---
    memory_state: dict = field(default_factory=dict)
    safety_state: dict = field(default_factory=dict)
    provider_info: dict = field(default_factory=dict)

    # --- Logs (mutable, append-only by convention) ---
    logs: list[str] = field(default_factory=list)

    # --- Arbitrary metadata (mutable) ---
    metadata: dict = field(default_factory=dict)

    # --- X.4 runtime sub-contexts ---
    scena_context: ScenaRuntimeContext | None = None
    provider_context: ProviderContext | None = None
    memory_context: MemoryContext | None = None
    safety_context: dict[str, Any] = field(default_factory=dict)
    token_budget_context: TokenBudgetContext | None = None
    runtime_state: MappingProxyType = field(default_factory=lambda: MappingProxyType({}))
    registry: Any = None
    registry_hub: Any = None

    # --- Compatibility fields for legacy provider backends ---
    execution_id: str | None = field(default=None)
    trace_id: str | None = field(default=None)

    # --- Private initialisation sentinel (not part of public API) ---
    _initialized: bool = field(default=False, init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        if self.registry is None and self.registry_hub is not None:
            self.registry = self.registry_hub
        if self.registry_hub is None and self.registry is not None:
            self.registry_hub = self.registry
        object.__setattr__(
            self,
            "runtime_state",
            MappingProxyType(copy.deepcopy(dict(self.runtime_state))),
        )
        self._assert_no_self_references()
        object.__setattr__(self, "_initialized", True)

    def __setattr__(self, name: str, value: Any) -> None:
        if getattr(self, "_initialized", False) and name in _IMMUTABLE_FIELDS:
            raise ExecutionContextMutationError(name)
        object.__setattr__(self, name, value)

    # ------------------------------------------------------------------
    # Convenience
    # ------------------------------------------------------------------

    def log(self, message: str = "", **kwargs: Any) -> None:
        """
        Append a message to ``logs``.

        Accepts and silently ignores ``level``, ``source``, ``category``,
        and any other keyword arguments so that existing executor call sites
        such as ``context.log(level="INFO", message=..., source=...,
        category=...)`` work without modification.
        """
        self.logs.append(message)

    def clone(self) -> ExecutionContext:
        """Return a deep-cloned context preserving immutable identity fields."""
        # P1-Infra provider-adapter + loader/pipe remediation:
        # provider_context can capture registry capability objects with
        # mappingproxy metadata; deepcopy on that graph raises TypeError.
        return ExecutionContext(
            request_id=self.request_id,
            timestamp=self.timestamp,
            persona_id=self.persona_id,
            cluster_id=self.cluster_id,
            assembly_id=self.assembly_id,
            execution_flags=copy.deepcopy(self.execution_flags),
            memory_state=copy.deepcopy(self.memory_state),
            safety_state=copy.deepcopy(self.safety_state),
            provider_info=copy.deepcopy(self.provider_info),
            logs=copy.deepcopy(self.logs),
            metadata=copy.deepcopy(self.metadata),
            scena_context=copy.deepcopy(self.scena_context),
            provider_context=_clone_provider_context(self.provider_context),
            memory_context=copy.deepcopy(self.memory_context),
            safety_context=copy.deepcopy(self.safety_context),
            token_budget_context=copy.deepcopy(self.token_budget_context),
            runtime_state=MappingProxyType(copy.deepcopy(dict(self.runtime_state))),
            registry=self.registry,
            registry_hub=self.registry_hub,
            execution_id=self.execution_id,
            trace_id=self.trace_id,
        )

    def shallow_update(self, **updates: Any) -> ExecutionContext:
        """Return a context copy with top-level fields replaced (shallow)."""
        next_ctx = self.clone()
        for key, value in updates.items():
            if key in _IMMUTABLE_FIELDS:
                raise ExecutionContextMutationError(key)
            object.__setattr__(next_ctx, key, value)
        if "runtime_state" in updates:
            object.__setattr__(
                next_ctx,
                "runtime_state",
                MappingProxyType(copy.deepcopy(dict(next_ctx.runtime_state))),
            )
        next_ctx._assert_no_self_references()
        return next_ctx

    def deep_update(self, **updates: Any) -> ExecutionContext:
        """Return a context copy with recursive updates for dict-like fields."""
        next_ctx = self.clone()
        for key, value in updates.items():
            if key in _IMMUTABLE_FIELDS:
                raise ExecutionContextMutationError(key)
            current = getattr(next_ctx, key)
            if isinstance(current, dict) and isinstance(value, dict):
                object.__setattr__(next_ctx, key, _deep_merge_dict(current, value))
            elif key == "runtime_state":
                if isinstance(value, dict):
                    merged_state = _deep_merge_dict(dict(next_ctx.runtime_state), value)
                    object.__setattr__(next_ctx, key, MappingProxyType(merged_state))
                else:
                    object.__setattr__(
                        next_ctx,
                        key,
                        MappingProxyType(copy.deepcopy(dict(value))),
                    )
            elif key == "provider_context" and isinstance(value, ProviderContext):
                object.__setattr__(next_ctx, key, _clone_provider_context(value))
            else:
                object.__setattr__(next_ctx, key, copy.deepcopy(value))
        next_ctx._assert_no_self_references()
        return next_ctx

    def layer(self, **layer_updates: Any) -> ExecutionContext:
        """Apply context layering semantics via deep update."""
        return self.deep_update(**layer_updates)

    def _assert_no_self_references(self) -> None:
        """Prevent direct or nested ExecutionContext references in sub-contexts."""

        def _contains_context_reference(value: Any) -> bool:
            if isinstance(value, ExecutionContext):
                return True
            if isinstance(value, dict):
                return any(_contains_context_reference(v) for v in value.values())
            if isinstance(value, (list, tuple, set)):
                return any(_contains_context_reference(v) for v in value)
            return False

        for field_name in (
            "scena_context",
            "provider_context",
            "memory_context",
            "safety_context",
            "token_budget_context",
            "metadata",
            "runtime_state",
        ):
            if _contains_context_reference(getattr(self, field_name)):
                raise ExecutionContextError(
                    f"ExecutionContext cannot contain circular self-reference in '{field_name}'"
                )


# ---------------------------------------------------------------------------
# ExecutionContextBuilder
# ---------------------------------------------------------------------------

#: Union type accepted by the builder.
_AnyIR = (
    PersonaIR
    | PersonaEffectiveIR
    | ClusterIR
    | ClusterEffectiveIR
    | AssemblyIR
    | AssemblyEffectiveIR
)


class ExecutionContextBuilder:
    """
    Constructs a fully-initialised ExecutionContext from an IR node.

    Usage::

        builder = ExecutionContextBuilder()
        ctx = builder.from_ir(persona_ir, input_data={"prompt": "hello"})
    """

    def from_ir(
        self,
        ir: (
            PersonaIR
            | PersonaEffectiveIR
            | ClusterIR
            | ClusterEffectiveIR
            | AssemblyIR
            | AssemblyEffectiveIR
        ),
        input_data: Any = None,
    ) -> ExecutionContext:
        """
        Build an ExecutionContext for the given IR node.

        Responsibilities:
        - Generate a unique ``request_id`` (UUID4).
        - Capture a UTC ``timestamp``.
        - Identify the IR kind and set the appropriate identity field.
        - Extract expansion-derived ``execution_flags`` from the IR fields.
        - Populate ``provider_info`` from the IR's provider/model fields.
        - Initialise empty ``memory_state`` and ``safety_state``.

        Args:
            ir:         The persona, cluster, or assembly IR node.
            input_data: Optional input payload (not stored on context,
                        present for subclass extension).

        Returns:
            A fully-initialised, partially-immutable ExecutionContext.
        """
        request_id = str(uuid.uuid4())
        timestamp = datetime.now(tz=timezone.utc)

        persona_id: str | None = None
        cluster_id: str | None = None
        assembly_id: str | None = None

        if isinstance(ir, (PersonaIR, PersonaEffectiveIR)):
            persona_id = f"{ir.name}@{ir.version}"
        elif isinstance(ir, (ClusterIR, ClusterEffectiveIR)):
            cluster_id = f"{ir.name}@{ir.version}"
        elif isinstance(ir, (AssemblyIR, AssemblyEffectiveIR)):
            assembly_id = f"{ir.name}@{ir.version}"

        ir_fields = self._get_ir_fields(ir)
        execution_flags = self._extract_execution_flags(ir_fields)
        provider_info = self._extract_provider_info(ir_fields)

        return ExecutionContext(
            request_id=request_id,
            timestamp=timestamp,
            persona_id=persona_id,
            cluster_id=cluster_id,
            assembly_id=assembly_id,
            execution_flags=execution_flags,
            memory_state={},
            safety_state={},
            provider_info=provider_info,
            logs=[],
            metadata={},
            scena_context=None,
            provider_context=ProviderContext(
                provider_registry={},
                active_provider=provider_info.get("provider"),
                fallback_providers=[],
                provider_config=copy.deepcopy(provider_info),
                provider_token_usage={},
            ),
            memory_context=MemoryContext(memory_backend=None),
            safety_context={},
            token_budget_context=TokenBudgetContext(
                token_ceiling=execution_flags.get("token_ceiling")
                if isinstance(execution_flags.get("token_ceiling"), int)
                else None,
                consumed_tokens=0,
            ),
            runtime_state=MappingProxyType({}),
        )

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _get_ir_fields(
        self,
        ir: (
            PersonaIR
            | PersonaEffectiveIR
            | ClusterIR
            | ClusterEffectiveIR
            | AssemblyIR
            | AssemblyEffectiveIR
        ),
    ) -> dict[str, ValueIR]:
        """Extract the relevant field dict from any IR type."""
        if isinstance(ir, (PersonaEffectiveIR, ClusterEffectiveIR)):
            return ir.fields
        if isinstance(ir, (PersonaIR, ClusterIR)):
            merged: dict[str, ValueIR] = {}
            merged.update(ir.cognition)
            merged.update(ir.config)
            return merged
        if isinstance(ir, (AssemblyIR, AssemblyEffectiveIR)):
            return ir.metadata
        return {}

    def _extract_execution_flags(self, ir_fields: dict[str, ValueIR]) -> dict:
        """
        Extract execution flags from the IR field dict.

        Looks for an ``execution_flags`` key whose value is a MapIR and
        converts it to a plain Python dict.
        """
        flags_value = ir_fields.get("execution_flags")
        if flags_value is not None:
            converted = _value_ir_to_python(flags_value)
            if isinstance(converted, dict):
                return converted
        return {}

    def _extract_provider_info(self, ir_fields: dict[str, ValueIR]) -> dict:
        """Extract provider and model names from the IR field dict."""
        info: dict[str, str] = {}
        for key in ("provider", "model"):
            val = ir_fields.get(key)
            if val is not None:
                converted = _value_ir_to_python(val)
                if isinstance(converted, str):
                    info[key] = converted
        return info


@dataclass(slots=True)
class PersonaRuntimeContextBuilder:
    """Constructs deterministic, governance-bound PersonaRuntimeContext objects."""

    registries: Mapping[str, Any]
    governance_loader: Callable[[str], Mapping[str, Any] | None]
    provider_loader: Callable[[str, Any], Any]
    memory_loader: Callable[[str, Any], Any]
    _build_counter: int = 0

    def build(
        self,
        persona_id: str,
        initial_payload: Mapping[str, Any],
        initial_memory_handles: list[str] | tuple[str, ...],
        governance_profile_id: str,
        correlation_id: str | None = None,
        randomness_seed: str | None = None,
    ) -> PersonaRuntimeContext:
        if not isinstance(persona_id, str) or not persona_id.strip():
            raise PersonaRuntimeContextValidationError("persona_id must be a non-empty string")

        governance_profile = self.governance_loader(governance_profile_id)
        if governance_profile is None:
            raise PersonaRuntimeContextGovernanceError(
                f"unknown governance profile '{governance_profile_id}'"
            )
        if not isinstance(governance_profile, Mapping):
            raise PersonaRuntimeContextGovernanceError(
                "governance profile payload must be a mapping"
            )

        governance_metadata = self._resolve_governance_metadata(
            governance_profile=governance_profile,
            governance_profile_id=governance_profile_id,
        )

        capability_profile = self._resolve_capability_profile(
            persona_id=persona_id,
            governance_profile=governance_profile,
        )

        provider_registry = self.registries.get("provider_registry")
        if provider_registry is None:
            raise PersonaRuntimeContextProviderError("provider_registry is not configured")

        provider_bindings = self._bind_providers(
            provider_registry=provider_registry,
            allowed_providers=capability_profile.providers,
        )

        memory_registry = self.registries.get("memory_registry")
        if memory_registry is None:
            raise PersonaRuntimeContextMemoryError("memory_registry is not configured")
        memory_bindings = self._bind_memory_scopes(
            memory_registry=memory_registry,
            allowed_scopes=capability_profile.memory_scopes,
        )

        runtime_clock = RuntimeClock(logical_time=0)

        correlation = correlation_id or self._generate_correlation_id(
            persona_id=persona_id,
            governance_profile_id=governance_profile_id,
            initial_payload=initial_payload,
            initial_memory_handles=initial_memory_handles,
        )
        if not correlation:
            raise PersonaRuntimeContextValidationError("correlation_id must be non-empty")

        trace_id = self._generate_trace_id(correlation)

        seed = randomness_seed or self._generate_randomness_seed(
            persona_id=persona_id,
            governance_profile_id=governance_profile_id,
            correlation_id=correlation,
            initial_payload=initial_payload,
            initial_memory_handles=initial_memory_handles,
        )
        if not seed:
            raise PersonaRuntimeContextValidationError("randomness_seed must be non-empty")

        provider_registry_ref_raw = governance_profile.get("provider_registry_ref")
        if provider_registry_ref_raw is None:
            provider_registry_ref_raw = self.registries.get("provider_registry_ref")
        provider_registry_ref = str(provider_registry_ref_raw or "").strip()
        if not provider_registry_ref:
            raise PersonaRuntimeContextGovernanceError(
                "provider_registry_ref must be explicitly configured"
            )

        context = PersonaRuntimeContext(
            persona_id=persona_id,
            correlation_id=correlation,
            governance_profile_id=governance_profile_id,
            initial_payload=dict(initial_payload),
            initial_memory_handles=tuple(initial_memory_handles),
            capability_profile=capability_profile,
            provider_registry_ref=provider_registry_ref,
            randomness_seed=seed,
            runtime_clock=runtime_clock,
            trace_id=trace_id,
            execution_limits=self._resolve_execution_limits(governance_profile),
            provider_bindings=provider_bindings,
            memory_bindings=memory_bindings,
            governanceMetadata=governance_metadata,
            default_governance_schema_version=runtime_governance_defaults_from_mapping(
                governance_profile
            ).default_governance_schema_version,
            default_governanceMetadata=runtime_governance_defaults_from_mapping(
                governance_profile
            ).default_governanceMetadata or {},
        )

        self._validate_invariants(context)
        return context

    def to_canonical_dict(self, context: PersonaRuntimeContext) -> dict[str, Any]:
        return to_canonical_dict(context)

    def to_canonical_json(self, context: PersonaRuntimeContext) -> str:
        return to_canonical_json(context)

    def _resolve_capability_profile(
        self,
        persona_id: str,
        governance_profile: Mapping[str, Any],
    ) -> CapabilityProfile:
        persona_capabilities = self.registries.get("persona_capabilities", {})
        raw = persona_capabilities.get(persona_id, {})

        tool_allowlist = tuple(str(x) for x in governance_profile.get("tool_allowlist", []))
        tool_denylist = set(str(x) for x in governance_profile.get("tool_denylist", []))
        provider_allowlist = tuple(str(x) for x in governance_profile.get("provider_allowlist", []))
        scope_allowlist = tuple(
            str(x) for x in governance_profile.get("memory_scope_permissions", [])
        )

        raw_tools = tuple(str(x) for x in raw.get("tools", tool_allowlist))
        raw_providers = tuple(str(x) for x in raw.get("providers", provider_allowlist))
        raw_scopes = tuple(str(x) for x in raw.get("memory_scopes", scope_allowlist))

        tools = tuple(tool for tool in raw_tools if tool not in tool_denylist)
        if tool_allowlist:
            tools = tuple(tool for tool in tools if tool in tool_allowlist)

        if provider_allowlist:
            providers = tuple(provider for provider in raw_providers if provider in provider_allowlist)
        else:
            providers = raw_providers

        if scope_allowlist:
            memory_scopes = tuple(scope for scope in raw_scopes if scope in scope_allowlist)
        else:
            memory_scopes = raw_scopes

        if not providers:
            raise PersonaRuntimeContextProviderError(
                "capability profile resolved no allowed providers"
            )
        if not memory_scopes:
            raise PersonaRuntimeContextMemoryError(
                "capability profile resolved no allowed memory scopes"
            )

        return CapabilityProfile(
            tools=tools,
            providers=providers,
            memory_scopes=memory_scopes,
        )

    def _bind_providers(
        self,
        provider_registry: Any,
        allowed_providers: tuple[str, ...],
    ) -> dict[str, str]:
        available = set(self._registry_keys(provider_registry))
        bindings: dict[str, str] = {}
        for provider_id in sorted(allowed_providers):
            if provider_id not in available:
                raise PersonaRuntimeContextProviderError(f"unknown provider '{provider_id}'")
            adapter = self.provider_loader(provider_id, provider_registry)
            if adapter is None:
                raise PersonaRuntimeContextProviderError(
                    f"provider adapter binding failed for '{provider_id}'"
                )
            bindings[provider_id] = provider_id
        return bindings

    def _bind_memory_scopes(
        self,
        memory_registry: Any,
        allowed_scopes: tuple[str, ...],
    ) -> dict[str, str]:
        available = set(self._registry_keys(memory_registry))
        bindings: dict[str, str] = {}
        for scope in sorted(allowed_scopes):
            if scope not in available:
                raise PersonaRuntimeContextMemoryError(f"unknown memory scope '{scope}'")
            adapter = self.memory_loader(scope, memory_registry)
            if adapter is None:
                raise PersonaRuntimeContextMemoryError(
                    f"memory adapter binding failed for scope '{scope}'"
                )
            bindings[scope] = scope
        return bindings

    def _resolve_execution_limits(self, governance_profile: Mapping[str, Any]) -> dict[str, int]:
        limits = governance_profile.get("execution_limits", {})
        if not isinstance(limits, Mapping):
            raise PersonaRuntimeContextGovernanceError("execution_limits must be a mapping")
        resolved: dict[str, int] = {}
        for key in ("timeout_ms", "max_stages", "max_tool_calls"):
            value = limits.get(key)
            if value is None:
                continue
            if not isinstance(value, int) or value <= 0:
                raise PersonaRuntimeContextGovernanceError(
                    f"execution limit '{key}' must be a positive integer"
                )
            resolved[key] = value
        return resolved

    def _resolve_governance_metadata(
        self,
        *,
        governance_profile: Mapping[str, Any],
        governance_profile_id: str,
    ) -> dict[str, Any]:
        """Resolve runtime governance metadata with governed/ungoverned branching."""

        # Canonical contract: no defaults and no snake_case fallback.
        raw_profile_id = governance_profile.get("governance_profile_id")
        if raw_profile_id is not None and str(raw_profile_id).strip() != governance_profile_id:
            raise PersonaRuntimeContextGovernanceError(
                "governance_profile_id mismatch between request and profile payload"
            )

        metadata = governance_profile.get("governanceMetadata")
        projected: dict[str, Any] = {}

        limits = governance_profile.get("execution_limits")
        if isinstance(limits, Mapping) and "max_stages" in limits:
            projected["max_stages_executed"] = limits.get("max_stages")
        if "max_stages_executed" in governance_profile:
            projected["max_stages_executed"] = governance_profile.get("max_stages_executed")

        for key in (
            "max_composite_recursion_depth",
            "tool_allowlist",
            "tool_denylist",
            "provider_allowlist",
            "memory_scope_permissions",
        ):
            if key in governance_profile:
                projected[key] = governance_profile.get(key)

        if "max_composite_recursion_depth" not in projected:
            projected["max_composite_recursion_depth"] = 32

        explicit_metadata = dict(metadata) if isinstance(metadata, Mapping) else None
        explicit_schema_version = str(
            (explicit_metadata or {}).get("governance_schema_version")
            or governance_profile.get("governance_schema_version")
            or ""
        ).strip() or None

        # G3-R1 runtime context compatibility: governed flows require explicit
        # canonical governance metadata and cannot be synthesized.
        if explicit_schema_version:
            if explicit_metadata is None:
                raise PersonaRuntimeContextGovernanceError(
                    "governed flow requires explicit governanceMetadata"
                )
            try:
                ensure_canonical_governance_metadata(
                    explicit_metadata,
                    context="runtime.context_builder.governance_profile",
                )
            except ValueError as exc:
                raise PersonaRuntimeContextGovernanceError(str(exc)) from exc
            merged = dict(explicit_metadata)
            for key, value in projected.items():
                merged.setdefault(key, value)
            return to_canonical_dict({"value": merged})["value"]

        defaults = runtime_governance_defaults_from_mapping(governance_profile)
        posture = resolve_runtime_governance_posture(
            explicit_governance_schema_version=None,
            explicit_governance_metadata=None,
            defaults=defaults,
            governance_profile_id=governance_profile_id,
            namespace="runtime",
            policy_set=governance_profile_id,
        )
        if posture.governance_schema_version:
            # G3-R1 runtime context compatibility: default posture applies only
            # for ungoverned flows and never overrides explicit governance.
            merged = dict(projected)
            for key, value in dict(posture.governanceMetadata).items():
                merged.setdefault(key, value)
            return to_canonical_dict({"value": merged})["value"]

        return to_canonical_dict({"value": projected})["value"]

    def _validate_invariants(self, context: PersonaRuntimeContext) -> None:
        if context.runtime_clock.logical_time != 0:
            raise PersonaRuntimeContextValidationError(
                "runtime_clock.logical_time must be 0 at construction"
            )
        if not context.provider_bindings:
            raise PersonaRuntimeContextProviderError("no providers bound in context")
        if not context.memory_bindings:
            raise PersonaRuntimeContextMemoryError("no memory scopes bound in context")
        if not context.randomness_seed:
            raise PersonaRuntimeContextValidationError("randomness_seed must be non-empty")

    def _generate_correlation_id(
        self,
        persona_id: str,
        governance_profile_id: str,
        initial_payload: Mapping[str, Any],
        initial_memory_handles: list[str] | tuple[str, ...],
    ) -> str:
        seed_material = to_canonical_json(
            {
                "persona_id": persona_id,
                "governance_profile_id": governance_profile_id,
                "initial_payload": dict(initial_payload),
                "initial_memory_handles": list(initial_memory_handles),
            }
        )
        return f"corr-{uuid.uuid5(uuid.NAMESPACE_URL, seed_material)}"

    def _generate_trace_id(self, correlation_id: str) -> str:
        self._build_counter += 1
        basis = f"{correlation_id}:{self._build_counter}"
        return f"trace-{uuid.uuid5(uuid.NAMESPACE_URL, basis)}"

    def _generate_randomness_seed(
        self,
        persona_id: str,
        governance_profile_id: str,
        correlation_id: str,
        initial_payload: Mapping[str, Any],
        initial_memory_handles: list[str] | tuple[str, ...],
    ) -> str:
        material = to_canonical_json(
            {
                "persona_id": persona_id,
                "governance_profile_id": governance_profile_id,
                "correlation_id": correlation_id,
                "initial_payload": dict(initial_payload),
                "initial_memory_handles": list(initial_memory_handles),
            }
        )
        digest = hashlib.sha256(material.encode("utf-8")).hexdigest()
        return f"seed-{digest}"

    def _registry_keys(self, registry: Any) -> list[str]:
        if isinstance(registry, Mapping):
            return [str(key) for key in registry.keys()]
        if hasattr(registry, "keys") and callable(registry.keys):
            return [str(key) for key in registry.keys()]
        if hasattr(registry, "list") and callable(registry.list):
            return [str(key) for key in registry.list()]
        if hasattr(registry, "list_scopes") and callable(registry.list_scopes):
            return [str(key) for key in registry.list_scopes()]
        return []


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

__all__ = [
    "ExecutionContext",
    "ExecutionContextBuilder",
    "ExecutionContextError",
    "ExecutionContextMutationError",
    "PersonaRuntimeContextBuildError",
    "PersonaRuntimeContextBuilder",
    "PersonaRuntimeContextGovernanceError",
    "PersonaRuntimeContextMemoryError",
    "PersonaRuntimeContextProviderError",
    "PersonaRuntimeContextValidationError",
    "MemoryContext",
    "ProviderContext",
    "ScenaRuntimeContext",
    "TokenBudgetContext",
]
