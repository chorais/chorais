"""X.8.3.6 — Runtime caching model for scena execution.

Defines canonical runtime caches for evaluator outputs, execution envelopes,
and replay validation surfaces with deterministic keys and invalidation rules.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, fields, is_dataclass
import hashlib
import json
from pathlib import Path
from types import MappingProxyType
from collections.abc import Mapping
from typing import Any, Callable


def _resolve_runtime_trace_schema_fingerprint() -> str:
    # Batch L (Gap 5) relocation baseline: the runtime package copy is the
    # canonical contract surface; the docs mirror (docs/spec/runtime/) is the
    # fallback. The retired docs/specs/ location is no longer referenced.
    runtime_schema = Path(__file__).resolve().parents[1] / "runtime" / "runtime_trace_schema.json"
    docs_schema = Path(__file__).resolve().parents[2] / "docs" / "spec" / "runtime" / "runtime_trace_schema.json"
    schema_path = runtime_schema if runtime_schema.exists() else docs_schema
    if not schema_path.exists():
        return "missing"
    payload = schema_path.read_text(encoding="utf-8")
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


_RUNTIME_TRACE_SCHEMA_FINGERPRINT = _resolve_runtime_trace_schema_fingerprint()
_REPLAY_SCHEMA_VERSION = "1.0.0"


@dataclass(frozen=True, slots=True)
class RuntimeCacheScope:
    """Canonical invalidation scope metadata for runtime cache entries."""

    scena_hash: str | None = None
    registry_hash: str | None = None
    envelope_hash: str | None = None
    metadata_hash: str | None = None
    posture_hash: str | None = None
    trust_level: str | None = None
    federated_node_id: str | None = None
    federated_trust: str | None = None
    routing_policy: str | None = None
    lifecycle_state: str | None = None


@dataclass(frozen=True, slots=True)
class RuntimeCacheStats:
    evaluator_hits: int = 0
    evaluator_misses: int = 0
    envelope_hits: int = 0
    envelope_misses: int = 0
    replay_hits: int = 0
    replay_misses: int = 0


@dataclass(frozen=True, slots=True)
class RuntimeEvaluatorCacheValue:
    evaluator_name: str
    evaluator_result_hash: str
    allowed: bool
    diagnostics: tuple[dict[str, Any], ...] = ()
    evaluator_provenance: tuple[str, ...] = ()
    transformed_subject: Any = None
    sealing_metadata: Mapping[str, Any] = MappingProxyType({})

    def __post_init__(self) -> None:
        object.__setattr__(self, "diagnostics", tuple(self.diagnostics))
        object.__setattr__(self, "evaluator_provenance", tuple(self.evaluator_provenance))
        object.__setattr__(
            self,
            "sealing_metadata",
            MappingProxyType(dict(self.sealing_metadata)),
        )


@dataclass(frozen=True, slots=True)
class RuntimeEnvelopeCacheValue:
    envelope_hash: str
    canonical_serialization: str
    envelope_payload: Mapping[str, Any]

    def __post_init__(self) -> None:
        object.__setattr__(self, "envelope_payload", MappingProxyType(dict(self.envelope_payload)))


@dataclass(frozen=True, slots=True)
class RuntimeReplayCacheValue:
    replay_hash: str
    replay_result: bool
    replay_diagnostics: tuple[dict[str, Any], ...] = ()
    replay_provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "replay_diagnostics", tuple(self.replay_diagnostics))
        object.__setattr__(self, "replay_provenance", tuple(self.replay_provenance))


class RuntimeExecutionCacheStore:
    """In-memory deterministic runtime cache for evaluator, envelope, and replay."""

    def __init__(self) -> None:
        self._evaluator: dict[str, tuple[RuntimeEvaluatorCacheValue, RuntimeCacheScope]] = {}
        self._envelope: dict[str, tuple[RuntimeEnvelopeCacheValue, RuntimeCacheScope]] = {}
        self._replay: dict[str, tuple[RuntimeReplayCacheValue, RuntimeCacheScope]] = {}
        self._evaluator_hits = 0
        self._evaluator_misses = 0
        self._envelope_hits = 0
        self._envelope_misses = 0
        self._replay_hits = 0
        self._replay_misses = 0

    @property
    def stats(self) -> RuntimeCacheStats:
        return RuntimeCacheStats(
            evaluator_hits=self._evaluator_hits,
            evaluator_misses=self._evaluator_misses,
            envelope_hits=self._envelope_hits,
            envelope_misses=self._envelope_misses,
            replay_hits=self._replay_hits,
            replay_misses=self._replay_misses,
        )

    def get_evaluator_runtime(self, key: str) -> RuntimeEvaluatorCacheValue | None:
        row = self._evaluator.get(key)
        if row is None:
            self._evaluator_misses += 1
            return None
        self._evaluator_hits += 1
        return _safe_copy(row[0])

    def set_evaluator_runtime(
        self,
        key: str,
        value: RuntimeEvaluatorCacheValue,
        *,
        scope: RuntimeCacheScope,
    ) -> None:
        self._evaluator[key] = (_safe_copy(value), scope)

    def get_envelope_runtime(self, key: str) -> RuntimeEnvelopeCacheValue | None:
        row = self._envelope.get(key)
        if row is None:
            self._envelope_misses += 1
            return None
        self._envelope_hits += 1
        return _safe_copy(row[0])

    def set_envelope_runtime(
        self,
        key: str,
        value: RuntimeEnvelopeCacheValue,
        *,
        scope: RuntimeCacheScope,
    ) -> None:
        self._envelope[key] = (_safe_copy(value), scope)

    def get_replay_runtime(self, key: str) -> RuntimeReplayCacheValue | None:
        row = self._replay.get(key)
        if row is None:
            self._replay_misses += 1
            return None
        self._replay_hits += 1
        return _safe_copy(row[0])

    def set_replay_runtime(
        self,
        key: str,
        value: RuntimeReplayCacheValue,
        *,
        scope: RuntimeCacheScope,
    ) -> None:
        self._replay[key] = (_safe_copy(value), scope)

    def invalidate_for_scena_hash(self, scena_hash: str) -> None:
        if not scena_hash:
            return
        self._invalidate(lambda scope: scope.scena_hash == scena_hash)

    def invalidate_for_registry_hash(self, registry_hash: str) -> None:
        if not registry_hash:
            return
        self._invalidate(lambda scope: scope.registry_hash == registry_hash)

    def invalidate_for_metadata_hash(self, metadata_hash: str) -> None:
        if not metadata_hash:
            return
        self._invalidate(lambda scope: scope.metadata_hash == metadata_hash)

    def invalidate_for_lifecycle_state(self, state: str) -> None:
        lifecycle = state.strip().upper()
        if not lifecycle:
            return
        self._invalidate(lambda scope: (scope.lifecycle_state or "").strip().upper() == lifecycle)

    def invalidate_for_posture_or_trust(
        self,
        *,
        posture_hash: str | None,
        trust_level: str | None,
    ) -> None:
        posture_key = (posture_hash or "").strip()
        trust_key = (trust_level or "").strip().lower()
        self._invalidate(
            lambda scope: (
                (posture_key and (scope.posture_hash or "").strip() == posture_key)
                or (trust_key and (scope.trust_level or "").strip().lower() == trust_key)
            )
        )

    def invalidate_for_federated_context(
        self,
        *,
        federated_node_id: str | None,
        federated_trust: str | None,
        routing_policy: str | None,
    ) -> None:
        node_key = (federated_node_id or "").strip()
        trust_key = (federated_trust or "").strip().lower()
        routing_key = (routing_policy or "").strip().lower()
        self._invalidate(
            lambda scope: (
                (node_key and (scope.federated_node_id or "").strip() == node_key)
                or (trust_key and (scope.federated_trust or "").strip().lower() == trust_key)
                or (routing_key and (scope.routing_policy or "").strip().lower() == routing_key)
            )
        )

    def clear(self) -> None:
        self._evaluator.clear()
        self._envelope.clear()
        self._replay.clear()

    def _invalidate(self, predicate: Callable[[RuntimeCacheScope], bool]) -> None:
        evaluator_keys = [key for key, (_, scope) in self._evaluator.items() if predicate(scope)]
        for key in evaluator_keys:
            self._evaluator.pop(key, None)

        envelope_keys = [key for key, (_, scope) in self._envelope.items() if predicate(scope)]
        for key in envelope_keys:
            self._envelope.pop(key, None)

        replay_keys = [key for key, (_, scope) in self._replay.items() if predicate(scope)]
        for key in replay_keys:
            self._replay.pop(key, None)


def build_runtime_evaluator_cache_key(
    *,
    evaluator_name: str,
    scena_hash: str,
    registry_hash: str,
    envelope_hash: str | None,
    runtime_posture_hash: str,
    runtime_trust_level: str,
    federated_node_id: str | None,
    capability_version_matrix_hash: str,
    binding_metadata_hash: str,
    scena_parameters_hash: str,
) -> str:
    return canonical_runtime_cache_fingerprint(
        {
            "kind": "runtime-evaluator",
            # P2-Stability determinism/trace/docs/cache remediation:
            # force evaluator cache invalidation on canonical trace/replay schema shifts.
            "trace_schema_fingerprint": _RUNTIME_TRACE_SCHEMA_FINGERPRINT,
            "replay_schema_version": _REPLAY_SCHEMA_VERSION,
            "evaluator_name": evaluator_name,
            "scena_hash": scena_hash,
            "registry_hash": registry_hash,
            "envelope_hash": envelope_hash,
            "runtime_posture_hash": runtime_posture_hash,
            "runtime_trust_level": runtime_trust_level,
            "federated_node_id": federated_node_id,
            "capability_version_matrix_hash": capability_version_matrix_hash,
            "binding_metadata_hash": binding_metadata_hash,
            "scena_parameters_hash": scena_parameters_hash,
        }
    )


def build_runtime_envelope_cache_key(
    *,
    scena_hash: str,
    registry_hash: str,
    binding_metadata_hash: str,
    runtime_posture_hash: str,
    runtime_trust_hash: str,
    federated_metadata_hash: str,
    capability_matrix_hash: str,
) -> str:
    return canonical_runtime_cache_fingerprint(
        {
            "kind": "runtime-envelope",
            "trace_schema_fingerprint": _RUNTIME_TRACE_SCHEMA_FINGERPRINT,
            "replay_schema_version": _REPLAY_SCHEMA_VERSION,
            "scena_hash": scena_hash,
            "registry_hash": registry_hash,
            "binding_metadata_hash": binding_metadata_hash,
            "runtime_posture_hash": runtime_posture_hash,
            "runtime_trust_hash": runtime_trust_hash,
            "federated_metadata_hash": federated_metadata_hash,
            "capability_matrix_hash": capability_matrix_hash,
        }
    )


def build_runtime_replay_cache_key(
    *,
    scena_hash: str,
    registry_hash: str,
    envelope_hash: str,
    sealing_metadata_hash: str,
) -> str:
    return canonical_runtime_cache_fingerprint(
        {
            "kind": "runtime-replay",
            "trace_schema_fingerprint": _RUNTIME_TRACE_SCHEMA_FINGERPRINT,
            "replay_schema_version": _REPLAY_SCHEMA_VERSION,
            "scena_hash": scena_hash,
            "registry_hash": registry_hash,
            "envelope_hash": envelope_hash,
            "sealing_metadata_hash": sealing_metadata_hash,
        }
    )


def build_runtime_cache_scope(
    *,
    scena_hash: str | None,
    registry_hash: str | None,
    envelope_hash: str | None,
    metadata_hash: str | None,
    posture_hash: str | None,
    trust_level: str | None,
    federated_node_id: str | None,
    federated_trust: str | None,
    routing_policy: str | None,
    lifecycle_state: str | None,
) -> RuntimeCacheScope:
    return RuntimeCacheScope(
        scena_hash=scena_hash,
        registry_hash=registry_hash,
        envelope_hash=envelope_hash,
        metadata_hash=metadata_hash,
        posture_hash=posture_hash,
        trust_level=trust_level,
        federated_node_id=federated_node_id,
        federated_trust=federated_trust,
        routing_policy=routing_policy,
        lifecycle_state=(lifecycle_state or "").strip().upper() or None,
    )


def canonical_runtime_cache_fingerprint(payload: Any) -> str:
    canonical = json.dumps(_normalize(payload), sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _normalize(value: Any) -> Any:
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, dict):
        return {str(key): _normalize(val) for key, val in value.items()}
    if isinstance(value, (list, tuple)):
        return [_normalize(item) for item in value]
    if isinstance(value, (set, frozenset)):
        values = [_normalize(item) for item in value]
        return sorted(values, key=lambda item: json.dumps(item, sort_keys=True, separators=(",", ":"), default=str))
    return str(value)


def _safe_copy(value: Any) -> Any:
    if value is None or isinstance(value, (bool, int, float, str, bytes)):
        return value
    if isinstance(value, MappingProxyType):
        return {key: _safe_copy(val) for key, val in value.items()}
    if isinstance(value, Mapping):
        return {key: _safe_copy(val) for key, val in value.items()}
    if isinstance(value, list):
        return [_safe_copy(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_safe_copy(item) for item in value)
    if isinstance(value, set):
        return {_safe_copy(item) for item in value}
    if isinstance(value, frozenset):
        return frozenset(_safe_copy(item) for item in value)
    if is_dataclass(value):
        values = {field.name: _safe_copy(getattr(value, field.name)) for field in fields(value)}
        return type(value)(**values)
    try:
        return deepcopy(value)
    except Exception:
        return value
