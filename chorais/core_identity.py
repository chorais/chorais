from __future__ import annotations

import hashlib
import json
from typing import Any, Mapping


PROTECTION_OVERRIDEABLE = "overrideable"
PROTECTION_PROTECTED_CORE = "protected_core"


_PROTECTED_CORE_CANONICAL_IDS: frozenset[str] = frozenset(
    {
        "providers:openai@1.0",
        "memory:in_memory@1.0",
        "memory:sqlite@1.0",
        "memory:faiss_vector@1.0",
        "personas:analyst@1.0",
        "personas:governor@1.0",
        "clusters:personareplay@1.0",
        "pipes:sanitize@1.0",
        "pipes:extract@1.0",
    }
)


_EPHEMERAL_IDENTITY_KEYS: frozenset[str] = frozenset(
    {
        "created_at",
        "updated_at",
        "creation_timestamp",
        "update_timestamp",
        "sealing_timestamp",
        "runtime_context",
        "runtime_metadata",
        "identity_contract",
        "replay_sealing_contract",
        "persistence_contract",
        "projection_contract",
        "projection_metadata",
        "distributed_projection",
        "boundary_context",
        "diagnostics",
        "protection_contract",
    }
)


def protected_core_catalog() -> tuple[str, ...]:
    return tuple(sorted(_PROTECTED_CORE_CANONICAL_IDS))


def protected_core_hash_catalog() -> dict[str, str]:
    result: dict[str, str] = {}
    for canonical_id in protected_core_catalog():
        result[canonical_id] = hashlib.sha256(canonical_id.encode("utf-8")).hexdigest()
    return result


def serialize_identity(identity_obj: Any) -> bytes:
    canonical = _strip_ephemeral(_canonicalize(identity_obj))
    return json.dumps(
        canonical,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")


def compute_identity_hash(identity_obj: Any) -> str:
    return hashlib.sha256(serialize_identity(identity_obj)).hexdigest()


def protection_class_for_entry(*, category: str, name: str, metadata_extensions: Mapping[str, Any] | None = None) -> str:
    metadata = metadata_extensions if isinstance(metadata_extensions, Mapping) else {}
    declared = _declared_protection_class(metadata)
    if declared:
        return declared
    if is_protected_core_entry(category=category, name=name):
        return PROTECTION_PROTECTED_CORE
    return PROTECTION_OVERRIDEABLE


def is_protected_core_entry(*, category: str, name: str) -> bool:
    return canonical_entry_identity(category=category, name=name) in _PROTECTED_CORE_CANONICAL_IDS


def canonical_entry_identity(*, category: str, name: str) -> str:
    category_norm = str(category or "").strip().lower()
    base_name, version = split_name_and_version(name)
    return f"{category_norm}:{base_name.lower()}@{version}"


def split_name_and_version(name: str) -> tuple[str, str]:
    raw = str(name or "").strip()
    if "@" not in raw:
        return raw, "1.0"
    base, version = raw.rsplit("@", 1)
    version_norm = version.strip() or "1.0"
    return base.strip(), version_norm


def normalize_protection_contract(value: Any) -> dict[str, Any]:
    if isinstance(value, Mapping):
        contract = dict(value)
        klass = str(contract.get("class") or "").strip().lower()
        if klass in {PROTECTION_OVERRIDEABLE, PROTECTION_PROTECTED_CORE}:
            contract["class"] = klass
            return contract
        if "level" in contract:
            level = str(contract.get("level") or "").strip().lower()
            if level in {PROTECTION_OVERRIDEABLE, PROTECTION_PROTECTED_CORE}:
                contract["class"] = level
                return contract
        return contract
    text = str(value or "").strip().lower()
    if text in {PROTECTION_OVERRIDEABLE, PROTECTION_PROTECTED_CORE}:
        return {"class": text}
    return {}


def build_identity_contract(*, category: str, name: str, namespace: str, adapter: Any, metadata_extensions: Mapping[str, Any]) -> dict[str, Any]:
    canonical_id = canonical_entry_identity(category=category, name=name)
    payload = {
        "canonical_id": canonical_id,
        "category": str(category or "").strip().lower(),
        "name": str(name or "").strip(),
        "namespace": str(namespace or "").strip().lower(),
        "adapter_fingerprint": _adapter_fingerprint(adapter),
        "metadata": _metadata_identity_snapshot(metadata_extensions),
    }
    payload_hash = compute_identity_hash(payload)
    return {
        "canonical_id": canonical_id,
        "schema": "x13.core.identity.v1",
        "payload": payload,
        "hash": payload_hash,
    }


def validate_declared_identity_hash(
    *,
    category: str,
    name: str,
    namespace: str,
    adapter: Any,
    metadata_extensions: Mapping[str, Any],
) -> tuple[bool, str | None, str | None]:
    declared = metadata_extensions.get("identity_contract")
    if not isinstance(declared, Mapping):
        return True, None, None
    declared_hash = str(declared.get("hash") or "").strip()
    if not declared_hash:
        return True, None, None

    declared_payload = declared.get("payload")
    if isinstance(declared_payload, Mapping):
        payload_map = _canonicalize(dict(declared_payload))
        expected = compute_identity_hash(payload_map)
        return declared_hash == expected, declared_hash, expected

    expected = build_identity_contract(
        category=category,
        name=name,
        namespace=namespace,
        adapter=adapter,
        metadata_extensions=metadata_extensions,
    )["hash"]
    return declared_hash == expected, declared_hash, expected


def _declared_protection_class(metadata_extensions: Mapping[str, Any]) -> str | None:
    raw = metadata_extensions.get("protection_contract")
    normalized = normalize_protection_contract(raw)
    klass = str(normalized.get("class") or "").strip().lower()
    if klass in {PROTECTION_OVERRIDEABLE, PROTECTION_PROTECTED_CORE}:
        return klass
    return None


def _adapter_fingerprint(adapter: Any) -> dict[str, str]:
    adapter_type = type(adapter)
    fingerprint: dict[str, str] = {
        "type": f"{adapter_type.__module__}.{adapter_type.__qualname__}",
    }
    stable_ref = getattr(adapter, "canonical_id", None) or getattr(adapter, "adapter_id", None)
    if isinstance(stable_ref, str) and stable_ref.strip():
        fingerprint["id"] = stable_ref.strip()
    return fingerprint


def _metadata_identity_snapshot(metadata_extensions: Mapping[str, Any]) -> dict[str, Any]:
    snapshot: dict[str, Any] = {}
    for key, value in sorted(metadata_extensions.items(), key=lambda item: str(item[0])):
        if key in {"runtime_context", "identity_contract"}:
            continue
        key_s = str(key)
        if key_s in _EPHEMERAL_IDENTITY_KEYS:
            continue
        snapshot[key_s] = _canonicalize(value)
    return snapshot


def _strip_ephemeral(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {
            str(key): _strip_ephemeral(val)
            for key, val in sorted(value.items(), key=lambda item: str(item[0]))
            if str(key) not in _EPHEMERAL_IDENTITY_KEYS
        }
    if isinstance(value, list):
        return [_strip_ephemeral(item) for item in value]
    return value


def _canonicalize(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): _canonicalize(v) for k, v in sorted(value.items(), key=lambda item: str(item[0]))}
    if isinstance(value, (list, tuple)):
        return [_canonicalize(item) for item in value]
    if isinstance(value, set):
        return sorted(_canonicalize(item) for item in value)
    if hasattr(value, "canonical_payload"):
        try:
            return _canonicalize(value.canonical_payload())
        except Exception:
            return str(value)
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)


__all__ = [
    "PROTECTION_OVERRIDEABLE",
    "PROTECTION_PROTECTED_CORE",
    "build_identity_contract",
    "canonical_entry_identity",
    "compute_identity_hash",
    "is_protected_core_entry",
    "protected_core_catalog",
    "protected_core_hash_catalog",
    "normalize_protection_contract",
    "protection_class_for_entry",
    "serialize_identity",
    "split_name_and_version",
    "validate_declared_identity_hash",
]
