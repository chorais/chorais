"""X.8.2.M — Evaluator performance and caching contract utilities."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, fields, is_dataclass
import hashlib
import json
from types import MappingProxyType
from collections.abc import Mapping
from typing import Any, Callable


@dataclass(frozen=True, slots=True)
class CacheScope:
    """Canonical invalidation scope metadata for cache entries."""

    run_id: str | None = None
    registry_hash: str | None = None
    metadata_hash: str | None = None
    context_hash: str | None = None
    posture: str | None = None
    trust_level: str | None = None
    federated_node_id: str | None = None
    lifecycle_state: str | None = None


@dataclass(frozen=True, slots=True)
class CacheStats:
    evaluator_hits: int = 0
    evaluator_misses: int = 0
    pipeline_hits: int = 0
    pipeline_misses: int = 0


class EvaluatorCacheStore:
    """In-memory O(1) evaluator/pipeline cache store with scope invalidation."""

    def __init__(self) -> None:
        self._evaluator: dict[str, tuple[Any, CacheScope]] = {}
        self._pipeline: dict[str, tuple[Any, CacheScope]] = {}
        self._evaluator_hits = 0
        self._evaluator_misses = 0
        self._pipeline_hits = 0
        self._pipeline_misses = 0

    @property
    def stats(self) -> CacheStats:
        return CacheStats(
            evaluator_hits=self._evaluator_hits,
            evaluator_misses=self._evaluator_misses,
            pipeline_hits=self._pipeline_hits,
            pipeline_misses=self._pipeline_misses,
        )

    def get_evaluator(self, key: str) -> Any | None:
        row = self._evaluator.get(key)
        if row is None:
            self._evaluator_misses += 1
            return None
        self._evaluator_hits += 1
        return _safe_copy(row[0])

    def set_evaluator(self, key: str, value: Any, *, scope: CacheScope) -> None:
        self._evaluator[key] = (_safe_copy(value), scope)

    def get_pipeline(self, key: str) -> Any | None:
        row = self._pipeline.get(key)
        if row is None:
            self._pipeline_misses += 1
            return None
        self._pipeline_hits += 1
        return _safe_copy(row[0])

    def set_pipeline(self, key: str, value: Any, *, scope: CacheScope) -> None:
        self._pipeline[key] = (_safe_copy(value), scope)

    def invalidate_for_scena(self, run_id: str) -> None:
        if not run_id:
            return
        self._invalidate(lambda scope: scope.run_id == run_id)

    def invalidate_for_registry_hash(self, registry_hash: str) -> None:
        if not registry_hash:
            return
        self._invalidate(lambda scope: scope.registry_hash == registry_hash)

    def invalidate_for_metadata_hash(self, metadata_hash: str) -> None:
        if not metadata_hash:
            return
        self._invalidate(lambda scope: scope.metadata_hash == metadata_hash)

    def invalidate_for_posture_or_trust(self, *, posture: str | None, trust_level: str | None) -> None:
        posture_key = (posture or "").strip().lower()
        trust_key = (trust_level or "").strip().lower()
        self._invalidate(
            lambda scope: (
                (posture_key and (scope.posture or "").strip().lower() == posture_key)
                or (trust_key and (scope.trust_level or "").strip().lower() == trust_key)
            )
        )

    def invalidate_for_federated_node(self, federated_node_id: str) -> None:
        node = federated_node_id.strip()
        if not node:
            return
        self._invalidate(lambda scope: (scope.federated_node_id or "").strip() == node)

    def invalidate_for_lifecycle_state(self, state: str) -> None:
        lifecycle = state.strip().upper()
        if not lifecycle:
            return
        self._invalidate(lambda scope: (scope.lifecycle_state or "").strip().upper() == lifecycle)

    def clear(self) -> None:
        self._evaluator.clear()
        self._pipeline.clear()

    def _invalidate(self, predicate: Callable[[CacheScope], bool]) -> None:
        evaluator_keys = [key for key, (_, scope) in self._evaluator.items() if predicate(scope)]
        for key in evaluator_keys:
            self._evaluator.pop(key, None)

        pipeline_keys = [key for key, (_, scope) in self._pipeline.items() if predicate(scope)]
        for key in pipeline_keys:
            self._pipeline.pop(key, None)


def build_evaluator_cache_key(
    *,
    invocation_context: str,
    evaluator_name: str,
    subject: Any,
    metadata_payload: dict[str, Any],
    context_payload: dict[str, Any],
    posture: str,
    trust_level: str,
    federated_node_id: str | None,
) -> str:
    return _fingerprint(
        {
            "kind": "evaluator",
            "invocation_context": invocation_context,
            "evaluator_name": evaluator_name,
            "subject": _normalize(subject),
            "metadata_payload": _normalize(metadata_payload),
            "context_payload": _normalize(context_payload),
            "posture": posture,
            "trust_level": trust_level,
            "federated_node_id": federated_node_id,
        }
    )


def build_pipeline_cache_key(
    *,
    invocation_context: str,
    evaluator_order: tuple[str, ...],
    subject: Any,
    metadata_payload: dict[str, Any],
    context_payload: dict[str, Any],
    posture: str,
    trust_level: str,
    federated_node_id: str | None,
) -> str:
    return _fingerprint(
        {
            "kind": "pipeline",
            "invocation_context": invocation_context,
            "evaluator_order": list(evaluator_order),
            "subject": _normalize(subject),
            "metadata_payload": _normalize(metadata_payload),
            "context_payload": _normalize(context_payload),
            "posture": posture,
            "trust_level": trust_level,
            "federated_node_id": federated_node_id,
        }
    )


def build_cache_scope(
    *,
    subject: Any,
    metadata_payload: dict[str, Any],
    context_payload: dict[str, Any],
    posture: str,
    trust_level: str,
    federated_node_id: str | None,
) -> CacheScope:
    run_id = ""
    if isinstance(subject, dict):
        run_id = str(subject.get("run_id") or subject.get("id") or "").strip()

    metadata_extensions = metadata_payload.get("metadata_extensions")
    lifecycle_state = None
    if isinstance(metadata_extensions, dict):
        lifecycle = metadata_extensions.get("scena_lifecycle_contract")
        if isinstance(lifecycle, dict):
            lifecycle_state = str(lifecycle.get("state") or "").strip().upper() or None

    registry_hash = str(context_payload.get("registry_canonical_hash") or "").strip() or None
    return CacheScope(
        run_id=run_id or None,
        registry_hash=registry_hash,
        metadata_hash=_fingerprint(metadata_payload),
        context_hash=_fingerprint(context_payload),
        posture=posture,
        trust_level=trust_level,
        federated_node_id=federated_node_id,
        lifecycle_state=lifecycle_state,
    )


def _fingerprint(payload: Any) -> str:
    canonical = json.dumps(_normalize(payload), sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def canonical_cache_fingerprint(payload: Any) -> str:
    """Stable hash helper for external invalidation callers."""
    return _fingerprint(payload)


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
