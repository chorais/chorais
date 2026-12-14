"""SQLite-backed runtime memory scope backend (WS3-D3).

Bridges the runtime ``MemoryBackendProtocol`` (``chorais.runtime.memory_adapter``)
onto the durable JSON KV surface of ``chorais.memory.backends.sqlite_memory.SQLiteMemoryBackend``.

Scope parity: exactly the four ``InMemoryBackend`` scopes (``short_term``,
``long_term``, ``persona``, ``session``) map onto SQLite ``memory_kv``
namespaces. Any other scope is unsupported (``supports_scope`` returns False);
``DefaultMemoryAdapter`` refuses such scopes before the backend is reached.

Error parity with ``InMemoryBackend``:

- missing key on ``read``/``delete`` raises ``KeyError(key)`` — the adapter maps
  this to ``runtime.memory.not_found`` (Missing);
- empty key on ``read``/``write`` raises ``KeyError`` with the hub-level message;
- hub ``read_json`` returns ``None`` on miss, so a miss is converted to
  ``KeyError(key)`` here; ``None`` is never passed through as a value.

Null vs Missing parity (verified, not assumed): the hub returns ``None`` only
for an ABSENT row (mapped here to ``KeyError(key)`` → ``runtime.memory.not_found``
→ Missing), while an explicitly stored null round-trips as the stored row
``{"value": None}`` and reaches the adapter as a successful read returning
``None`` (Null). The WS3-D4 absence distinction therefore survives SQLite
persistence with the same shape as ``InMemoryBackend`` — no envelope hack is
needed and no divergence is accepted.

Search enumeration: the hub exposes no key-list API, so ``search`` enumerates a
namespace via ``search_json`` with a large ``top_k`` bound and then applies the
``key_contains`` substring filter itself. The bound caps the enumerated row
count; results are re-sorted canonically by the adapter afterwards.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

from chorais.memory.backends.sqlite_memory import SQLiteMemoryBackend
from chorais.runtime.runtime_classes import PersonaRuntimeContext, to_canonical_dict

_SCOPES = ("short_term", "long_term", "persona", "session")

# Enumeration bound for hub-backed search (see module docstring).
_SEARCH_TOP_K = 10_000


@dataclass(slots=True)
class SQLiteScopeBackend:
    """Durable scope-keyed memory backend backed by a SQLite KV store."""

    db_path: str
    _backend: SQLiteMemoryBackend = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self._backend = SQLiteMemoryBackend(db_path=str(self.db_path))

    def supports_scope(self, scope: str) -> bool:
        return scope in _SCOPES

    def read(self, scope: str, query: Mapping[str, Any], *, context: PersonaRuntimeContext) -> Any:
        if scope not in _SCOPES:
            raise KeyError(f"unsupported memory scope: {scope}")
        key = str(query.get("key") or "")
        if not key:
            raise KeyError("read query requires key")
        value = self._backend.read_json(namespace=scope, key=key)
        if value is None:
            raise KeyError(key)
        return to_canonical_dict({"value": value})["value"]

    def write(self, scope: str, entry: Mapping[str, Any], *, context: PersonaRuntimeContext) -> Any:
        if scope not in _SCOPES:
            raise KeyError(f"unsupported memory scope: {scope}")
        key = str(entry.get("key") or "")
        if not key:
            raise KeyError("write entry requires key")
        value = entry.get("value")
        # Mirror InMemoryBackend normalisation exactly so adapter-level parity
        # holds for non-mapping scalars and mapping values alike.
        normalized = to_canonical_dict(
            {"value": value if isinstance(value, Mapping) else {"value": value}}
        )["value"]
        self._backend.write_json(namespace=scope, key=key, value=normalized)
        return None

    def search(self, scope: str, query: Mapping[str, Any], *, context: PersonaRuntimeContext) -> list[Any]:
        if scope not in _SCOPES:
            raise KeyError(f"unsupported memory scope: {scope}")
        key_substring = str(query.get("key_contains") or "")
        rows = self._backend.search_json(namespace=scope, query="", top_k=_SEARCH_TOP_K)
        items = []
        for row in sorted(rows, key=lambda item: str(item["key"])):
            key = str(row["key"])
            if key_substring and key_substring not in key:
                continue
            items.append({"key": key, "value": row["value"]})
        return items

    def delete(self, scope: str, key: str, *, context: PersonaRuntimeContext) -> None:
        if scope not in _SCOPES:
            raise KeyError(f"unsupported memory scope: {scope}")
        if not self._backend.delete_json(namespace=scope, key=str(key)):
            raise KeyError(key)
