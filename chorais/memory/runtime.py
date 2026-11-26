from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Mapping

from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    construct_registry_entry,
    validate_registry_entry,
)
from chorais.compatibility_gate import (
    evaluate_compatibility_for_resolution,
)
from chord.ir.types import (
    BooleanIR,
    ListIR,
    MapIR,
    PersonaEffectiveIR,
    PersonaIR,
    StringIR,
    ValueIR,
)


@dataclass(slots=True)
class MemoryRuleSet:
    enabled: bool
    writeback_enabled: bool
    mode: str
    max_entries: int


class MemoryRetrievalError(RuntimeError):
    """Raised when memory retrieval fails."""


class MemoryWritebackError(RuntimeError):
    """Raised when memory writeback fails."""


def _resolve_memory_backend(context: Any) -> Any:
    memory_context = getattr(context, "memory_context", None)
    backend = getattr(memory_context, "memory_backend", None)
    if backend is None:
        return None
    if not isinstance(backend, str):
        return backend

    # PC-2 fail-closed versioning (ADR-0151): the backend is resolved through
    # the hub first and its declared version is used exactly — no fabricated
    # default version enters validation. Hub absent → nothing to resolve.
    registry_hub = getattr(context, "registry_hub", None)
    if registry_hub is None:
        return None

    entry = registry_hub.get_registry("memory").get_entry(backend)
    stored_version = str(entry.version)

    validate_registry_entry(
        construct_registry_entry(
            {"name": backend, "version": stored_version},
            BoundaryContext(
                boundary="memory_backend_resolution",
                category="memory",
                namespace="workspace",
                entry_id=backend,
                source="memory_runtime",
            ),
        )
    )

    # X.7.3: Compatibility gate evaluation (shadow mode) — evaluated against
    # the backend's declared identity version.
    evaluate_compatibility_for_resolution(
        backend,
        stored_version,
        "memory",
    )

    return registry_hub.get_memory_backend(backend)


def memory_retrieve(persona_ir: PersonaIR | PersonaEffectiveIR, context: Any) -> list:
    try:
        rules = _resolve_rules(persona_ir, context)
        if not rules.enabled:
            return []

        memory_state = _ensure_dict_state(context, "memory_state")
        entries = memory_state.setdefault("entries", [])
        if not isinstance(entries, list):
            raise MemoryRetrievalError("memory_state.entries must be a list")

        backend = _resolve_memory_backend(context)
        if backend is not None:
            declaration_config, declaration_origin = _memory_declaration_config(context)
            if declaration_config:
                # FC-003B G-2/I-1: hydrated memory declaration config is
                # consumed at runtime; provenance records key names only.
                _log(
                    context,
                    f"memory.retrieve config_source={declaration_origin} "
                    f"keys={sorted(declaration_config)}",
                )
                try:
                    retrieved = backend.retrieve(
                        _memory_query(context), context, **declaration_config
                    )
                except TypeError:
                    # MemoryBackend-protocol backends accept retrieval keywords
                    # (top_k/filters) without a context parameter.
                    retrieved = backend.retrieve(
                        _memory_query(context), **declaration_config
                    )
            else:
                retrieved = backend.retrieve(_memory_query(context), context)
            if isinstance(retrieved, list):
                entries = list(entries) + list(retrieved)

        relevant = entries[-rules.max_entries :] if rules.max_entries > 0 else list(entries)
        _log(context, f"memory.retrieve count={len(relevant)} mode={rules.mode}")
        return list(relevant)
    except MemoryRetrievalError:
        raise
    except Exception as exc:
        raise MemoryRetrievalError(str(exc)) from exc


def memory_writeback(output_data: Any, persona_ir: PersonaIR | PersonaEffectiveIR, context: Any) -> None:
    try:
        rules = _resolve_rules(persona_ir, context)
        if not rules.enabled or not rules.writeback_enabled:
            return

        memory_state = _ensure_dict_state(context, "memory_state")
        entries = memory_state.setdefault("entries", [])
        if not isinstance(entries, list):
            raise MemoryWritebackError("memory_state.entries must be a list")

        persona_id = f"{persona_ir.name}@{persona_ir.version}"
        entry = {
            "persona": persona_id,
            "timestamp": datetime.now(tz=timezone.utc).isoformat(),
            "value": _to_text(output_data),
            "mode": rules.mode,
        }

        if rules.mode == "persistent":
            # Persistent mode is intentionally stubbed for now.
            memory_state.setdefault("persistent_queue", []).append(entry)
            backend = _resolve_memory_backend(context)
            if backend is not None:
                backend.write(entry, context)
            _log(context, "memory.writeback.persistent.stubbed")
            return

        entries.append(entry)
        backend = _resolve_memory_backend(context)
        if backend is not None:
            backend.write(entry, context)
        if rules.max_entries > 0 and len(entries) > rules.max_entries:
            del entries[:-rules.max_entries]

        _log(context, f"memory.writeback count={len(entries)} mode={rules.mode}")
    except MemoryWritebackError:
        raise
    except Exception as exc:
        raise MemoryWritebackError(str(exc)) from exc


def _resolve_rules(persona_ir: PersonaIR | PersonaEffectiveIR, context: Any) -> MemoryRuleSet:
    defaults = _default_rules(context)
    persona_rules = _persona_rules(persona_ir)
    expansion_rules = _expansion_rules(context)

    enabled = bool(expansion_rules.get("enabled", persona_rules.get("enabled", defaults.get("enabled", True))))
    writeback_enabled = bool(
        expansion_rules.get(
            "writeback_enabled",
            persona_rules.get("writeback_enabled", defaults.get("writeback_enabled", False)),
        )
    )
    mode = str(expansion_rules.get("mode", persona_rules.get("mode", defaults.get("mode", "ephemeral"))))
    max_entries = int(
        expansion_rules.get("max_entries", persona_rules.get("max_entries", defaults.get("max_entries", 10)))
    )

    return MemoryRuleSet(
        enabled=enabled,
        writeback_enabled=writeback_enabled,
        mode=mode,
        max_entries=max_entries,
    )


def _default_rules(context: Any) -> dict[str, Any]:
    memory_state = _ensure_dict_state(context, "memory_state")
    defaults = memory_state.get("defaults")
    if isinstance(defaults, dict):
        return defaults
    return {
        "enabled": True,
        "writeback_enabled": False,
        "mode": "ephemeral",
        "max_entries": 10,
    }


def _persona_rules(persona_ir: PersonaIR | PersonaEffectiveIR) -> dict[str, Any]:
    fields = _persona_fields(persona_ir)
    rules: dict[str, Any] = {}

    memory_value = fields.get("memory")
    if isinstance(memory_value, MapIR):
        converted = _value_ir_to_python(memory_value)
        if isinstance(converted, dict):
            rules.update(converted)

    for key in ("enabled", "writeback_enabled", "mode", "max_entries"):
        prefixed = f"memory_{key}"
        value = fields.get(prefixed)
        if value is not None:
            rules[key] = _value_ir_to_python(value)

    return rules


def _expansion_rules(context: Any) -> dict[str, Any]:
    metadata = _metadata(context)
    expansions = metadata.get("expansions")
    if not isinstance(expansions, list):
        return {}

    merged: dict[str, Any] = {}
    for item in expansions:
        if not isinstance(item, dict):
            continue

        memory_value = item.get("memory")
        if isinstance(memory_value, dict):
            merged.update(memory_value)

        for key in ("enabled", "writeback_enabled", "mode", "max_entries"):
            prefixed = f"memory_{key}"
            if prefixed in item:
                merged[key] = item[prefixed]

    return merged


def _persona_fields(persona_ir: PersonaIR | PersonaEffectiveIR) -> dict[str, ValueIR]:
    if isinstance(persona_ir, PersonaEffectiveIR):
        return persona_ir.fields
    combined: dict[str, ValueIR] = {}
    combined.update(persona_ir.cognition)
    combined.update(persona_ir.config)
    return combined


def _metadata(context: Any) -> dict[str, Any]:
    if isinstance(context, dict):
        metadata = context.setdefault("metadata", {})
        if isinstance(metadata, dict):
            return metadata
        return {}

    metadata = getattr(context, "metadata", None)
    if isinstance(metadata, dict):
        return metadata
    return {}


def _ensure_dict_state(context: Any, key: str) -> dict[str, Any]:
    if isinstance(context, dict):
        value = context.setdefault(key, {})
        if isinstance(value, dict):
            return value
        context[key] = {}
        return context[key]

    value = getattr(context, key, None)
    if isinstance(value, dict):
        return value

    metadata = getattr(context, "metadata", None)
    if isinstance(metadata, dict):
        fallback_key = f"runtime_{key}"
        fallback = metadata.setdefault(fallback_key, {})
        if isinstance(fallback, dict):
            return fallback
        metadata[fallback_key] = {}
        return metadata[fallback_key]

    return {}


def _to_text(value: Any) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        return " ".join(_to_text(v) for v in value.values())
    if isinstance(value, list):
        return " ".join(_to_text(v) for v in value)
    if value is None:
        return ""
    return str(value)


def _memory_declaration_config(context: Any) -> tuple[dict[str, Any], str]:
    """FC-003B G-2: declaration config for the resolved memory backend.

    Returns ``(config, origin)``. Config keys are merged deterministically
    across aliases declaring the resolved backend (sorted alias order, later
    aliases win per key). Origin names the declaring aliases for provenance;
    values are never recorded. Empty config when no declarations apply.
    """
    memory_context = getattr(context, "memory_context", None)
    declarations = getattr(memory_context, "memory_declarations", None) or {}
    if not declarations:
        return {}, ""
    backend_name = getattr(memory_context, "active_backend_name", None)
    if backend_name is None:
        backend = getattr(memory_context, "memory_backend", None)
        backend_name = backend if isinstance(backend, str) else None
    if backend_name is None:
        return {}, ""
    merged: dict[str, Any] = {}
    aliases: list[str] = []
    for alias in sorted(declarations):
        declaration = declarations[alias]
        if not isinstance(declaration, Mapping) or declaration.get("provider") != backend_name:
            continue
        config = declaration.get("config")
        if isinstance(config, Mapping) and config:
            merged.update(config)
            aliases.append(alias)
    if not merged:
        return {}, ""
    return merged, "declaration:" + "+".join(aliases)


def _log(context: Any, message: str) -> None:
    log_func = getattr(context, "log", None)
    if callable(log_func):
        log_func(level="INFO", message=message, source="MemoryHooks", category="memory")


def _memory_query(context: Any) -> str:
    metadata = _metadata(context)
    runtime = metadata.get("runtime") if isinstance(metadata.get("runtime"), dict) else {}
    query = runtime.get("memory_query")
    return query if isinstance(query, str) else ""


def _value_ir_to_python(value: ValueIR) -> Any:
    if isinstance(value, StringIR):
        return value.value
    if isinstance(value, BooleanIR):
        return value.value
    if isinstance(value, ListIR):
        return [_value_ir_to_python(item) for item in value.items]
    if isinstance(value, MapIR):
        return {k: _value_ir_to_python(v) for k, v in value.entries.items()}
    return str(value)


__all__ = [
    "MemoryRetrievalError",
    "MemoryRuleSet",
    "MemoryWritebackError",
    "memory_retrieve",
    "memory_writeback",
]
