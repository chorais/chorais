from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from types import MappingProxyType
from typing import Any


def freeze_mapping(value: Mapping[str, Any] | None) -> Mapping[str, Any]:
    if not value:
        return MappingProxyType({})
    frozen: dict[str, Any] = {}
    for key in sorted(value):
        frozen[str(key)] = freeze_value(value[key])
    return MappingProxyType(frozen)


def freeze_value(value: Any) -> Any:
    if isinstance(value, Mapping):
        return freeze_mapping({str(k): v for k, v in value.items()})
    if isinstance(value, (list, tuple)):
        return tuple(freeze_value(v) for v in value)
    return value


def to_jsonable(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): to_jsonable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [to_jsonable(v) for v in value]
    return value


def stable_hash(payload: Mapping[str, Any]) -> str:
    encoded = json.dumps(to_jsonable(payload), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def merge_python_values(base: Any, override: Any) -> Any:
    if isinstance(base, Mapping) and isinstance(override, Mapping):
        merged: dict[str, Any] = {str(k): v for k, v in base.items()}
        for key, value in override.items():
            key_s = str(key)
            if key_s in merged:
                merged[key_s] = merge_python_values(merged[key_s], value)
            else:
                merged[key_s] = value
        return merged
    return override


def extract_string_refs(value: Any) -> tuple[str, ...]:
    if isinstance(value, str):
        return (value,)
    if isinstance(value, (list, tuple)):
        refs = [str(item) for item in value if isinstance(item, str)]
        return tuple(sorted(set(refs)))
    if isinstance(value, Mapping):
        refs = [str(k) for k, v in value.items() if bool(v)]
        return tuple(sorted(set(refs)))
    return ()


def as_mapping(value: Any) -> Mapping[str, Any]:
    if isinstance(value, Mapping):
        return {str(k): v for k, v in value.items()}
    return {}


def registry_map(registries: Mapping[str, Mapping[str, Any]] | None, key: str) -> Mapping[str, Any]:
    if not registries:
        return {}
    value = registries.get(key, {})
    if isinstance(value, Mapping):
        return {str(k): v for k, v in value.items()}
    return {}


def coerce_bool(value: Any, default: bool = False) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return bool(value)
    if isinstance(value, str):
        token = value.strip().lower()
        if token in {"1", "true", "yes", "on", "enabled"}:
            return True
        if token in {"0", "false", "no", "off", "disabled"}:
            return False
    return default


# Backward-compatible internal aliases for orchestration_models naming style.
_freeze_mapping = freeze_mapping
_freeze_value = freeze_value
_to_jsonable = to_jsonable
_stable_hash = stable_hash
_merge_python_values = merge_python_values
_extract_string_refs = extract_string_refs
_as_mapping = as_mapping
_registry_map = registry_map
_coerce_bool = coerce_bool
