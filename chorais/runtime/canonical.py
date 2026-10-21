"""Authoritative canonical-form and digest helpers (ECOS-A WU-3D, DECOR-ECOS.1).

Single implementation of the compact canonical JSON family previously duplicated
across the runtime's v2 surfaces (``errors_v2``, ``invocation_executor_v2``,
``runtime_loop_v2``, ``state_transition_v2``) and ``chord.pipeline_v2.ordering``.
Assimilated under the ECOS-A convergence mandate: one semantic model, one lowering
authority, one digest authority.

Semantics (preserved exactly from the assimilated implementations):

- dataclasses expand to mappings of field name -> canonicalised field value
- mappings canonicalise recursively with stringified, str-sorted keys
- lists and tuples canonicalise recursively element-wise (tuples convert to
  lists, matching ``dataclasses.asdict`` so nested dataclasses always expand)
- serialisation is compact (``,``/``:`` separators), ``sort_keys``, ``ensure_ascii=True``
- digests are SHA-256 over the UTF-8 encoding of the canonical JSON
- ``digest_of_parts`` digests a ``"|"-joined`` string (transition-chain form)

Distinct from ``chorais.runtime.runtime_classes.to_canonical_dict`` (the runtime
spine's dataclass-aware pretty-form canonicaliser) and from the
``chorais.runtime.replay_contract`` canonical helpers, whose output forms are
golden-pinned and must not change.
"""

from __future__ import annotations

import dataclasses
import hashlib
import json
from collections.abc import Mapping
from typing import Any

__all__ = [
    "canonical_digest",
    "canonical_json",
    "canonicalize",
    "canonicalize_map",
    "digest_of_parts",
]


def canonicalize(value: Any) -> Any:
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return {
            item.name: canonicalize(getattr(value, item.name))
            for item in dataclasses.fields(value)
        }
    if isinstance(value, Mapping):
        return {str(key): canonicalize(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))}
    if isinstance(value, (list, tuple)):
        return [canonicalize(item) for item in value]
    return value


def canonical_json(value: Any) -> str:
    return json.dumps(canonicalize(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def canonical_digest(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def canonicalize_map(map_value: Mapping[str, Any]) -> dict[str, Any]:
    return {key: canonicalize(map_value[key]) for key in sorted(map_value)}


def digest_of_parts(*parts: str) -> str:
    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()