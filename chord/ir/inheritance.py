from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Literal

from chord.ir.types import (
    AssemblyIR,
    ClusterIR,
    ListIR,
    MapIR,
    PersonaEffectiveIR,
    PersonaIR,
    ReferenceIR,
    StringIR,
    ValueIR,
)


SourceKind = Literal["stdlib", "plugin", "workspace"]


class InheritanceError(Exception):
    pass


class ParentNotFoundError(InheritanceError):
    pass


class InvalidParentTypeError(InheritanceError):
    pass


class LockedNamespaceInheritanceError(InheritanceError):
    pass


class InheritanceCycleError(InheritanceError):
    pass


@dataclass(slots=True)
class PersonaEntry:
    key: str
    persona: PersonaIR
    source: SourceKind


@dataclass(slots=True)
class InheritanceResult:
    effective: PersonaEffectiveIR
    removed_fields: list[str]
    lineage: list[str]


@dataclass(slots=True)
class InheritanceRegistry:
    personas: dict[str, PersonaEntry] = field(default_factory=dict)
    clusters: dict[str, ClusterIR] = field(default_factory=dict)
    assemblies: dict[str, AssemblyIR] = field(default_factory=dict)

    def add_persona(self, key: str, persona: PersonaIR, source: SourceKind) -> None:
        self.personas[key] = PersonaEntry(key=key, persona=persona, source=source)

    def add_cluster(self, key: str, cluster: ClusterIR) -> None:
        self.clusters[key] = cluster

    def add_assembly(self, key: str, assembly: AssemblyIR) -> None:
        self.assemblies[key] = assembly


def _namespace_of_key(key: str) -> str:
    name_part = key.split("@", 1)[0]
    if "." not in name_part:
        return ""
    return name_part.rsplit(".", 1)[0]


def _is_explicit_remove(value: ValueIR) -> bool:
    return isinstance(value, ListIR) and len(value.items) == 0


def _merge_values(parent: ValueIR, child: ValueIR) -> ValueIR:
    # Child map values override parent recursively.
    if isinstance(parent, MapIR) and isinstance(child, MapIR):
        merged = copy.deepcopy(parent.entries)
        for key, child_value in child.entries.items():
            if key in merged:
                merged[key] = _merge_values(merged[key], child_value)
            else:
                merged[key] = copy.deepcopy(child_value)
        return MapIR(entries=merged)

    # Child list extends parent list deterministically with de-duplication.
    if isinstance(parent, ListIR) and isinstance(child, ListIR):
        merged: list[ValueIR] = []
        seen: set[str] = set()
        for value in parent.items + child.items:
            token = repr(value)
            if token in seen:
                continue
            seen.add(token)
            merged.append(copy.deepcopy(value))
        return ListIR(items=merged)

    # Any scalar/special type is a direct override.
    return copy.deepcopy(child)


def _merge_field_maps(
    parent_fields: dict[str, ValueIR],
    child_fields: dict[str, ValueIR],
) -> tuple[dict[str, ValueIR], list[str]]:
    merged = copy.deepcopy(parent_fields)
    removed: list[str] = []

    for key, child_value in child_fields.items():
        # `inherits` is control metadata, not part of effective fields.
        if key == "inherits":
            continue

        if _is_explicit_remove(child_value):
            if key in merged:
                merged.pop(key)
                removed.append(key)
            continue

        if key in merged:
            merged[key] = _merge_values(merged[key], child_value)
        else:
            merged[key] = copy.deepcopy(child_value)

    return merged, removed


def _extract_parent_key(child_fields: dict[str, ValueIR]) -> str | None:
    value = child_fields.get("inherits")
    if isinstance(value, StringIR) and value.value.strip():
        return value.value.strip()
    return None


def _persona_fields(persona: PersonaIR) -> dict[str, ValueIR]:
    fields = copy.deepcopy(persona.cognition)
    for key, value in persona.config.items():
        if key in fields:
            fields[key] = _merge_values(fields[key], value)
        else:
            fields[key] = copy.deepcopy(value)
    return fields


def build_effective_persona_with_inheritance(
    persona_key: str,
    registry: InheritanceRegistry,
    *,
    allow_plugin_inherit_stdlib: bool = False,
    locked_namespaces: set[str] | None = None,
) -> InheritanceResult:
    locked_namespaces = locked_namespaces or set()
    cache: dict[str, InheritanceResult] = {}
    visiting: set[str] = set()

    def resolve(key: str) -> InheritanceResult:
        if key in cache:
            return cache[key]

        if key in visiting:
            raise InheritanceCycleError(f"Inheritance cycle detected at '{key}'")

        entry = registry.personas.get(key)
        if entry is None:
            if key in registry.clusters:
                raise InvalidParentTypeError(
                    f"Invalid inheritance parent '{key}': parent is a cluster"
                )
            if key in registry.assemblies:
                raise InvalidParentTypeError(
                    f"Invalid inheritance parent '{key}': parent is an assembly"
                )
            raise ParentNotFoundError(f"Missing inheritance parent '{key}'")

        visiting.add(key)

        child_fields = _persona_fields(entry.persona)
        parent_key = _extract_parent_key(child_fields)

        if parent_key is None:
            effective = PersonaEffectiveIR(
                name=entry.persona.name,
                version=entry.persona.version,
                fields={k: v for k, v in child_fields.items() if k != "inherits"},
            )
            result = InheritanceResult(
                effective=effective,
                removed_fields=[],
                lineage=[key],
            )
            cache[key] = result
            visiting.remove(key)
            return result

        if parent_key in registry.clusters:
            raise InvalidParentTypeError(
                f"Invalid inheritance parent '{parent_key}': parent is a cluster"
            )
        if parent_key in registry.assemblies:
            raise InvalidParentTypeError(
                f"Invalid inheritance parent '{parent_key}': parent is an assembly"
            )

        parent_entry = registry.personas.get(parent_key)
        if parent_entry is None:
            raise ParentNotFoundError(f"Missing inheritance parent '{parent_key}'")

        parent_namespace = _namespace_of_key(parent_key)
        if entry.source == "plugin" and parent_entry.source == "stdlib":
            if not allow_plugin_inherit_stdlib:
                raise LockedNamespaceInheritanceError(
                    "Plugin persona inheritance from standard library is disabled"
                )
            if parent_namespace in locked_namespaces:
                raise LockedNamespaceInheritanceError(
                    f"Parent namespace '{parent_namespace}' is locked"
                )

        parent_result = resolve(parent_key)
        merged_fields, removed_fields = _merge_field_maps(
            parent_result.effective.fields,
            child_fields,
        )

        # Expose explicit removal markers for regression visibility.
        if removed_fields:
            merged_fields["_removed_fields"] = ListIR(
                items=[StringIR(value=f) for f in sorted(removed_fields)]
            )

        result = InheritanceResult(
            effective=PersonaEffectiveIR(
                name=entry.persona.name,
                version=entry.persona.version,
                fields=merged_fields,
            ),
            removed_fields=sorted(removed_fields),
            lineage=parent_result.lineage + [key],
        )

        cache[key] = result
        visiting.remove(key)
        return result

    return resolve(persona_key)


__all__ = [
    "InheritanceCycleError",
    "InheritanceError",
    "InheritanceRegistry",
    "InheritanceResult",
    "InvalidParentTypeError",
    "LockedNamespaceInheritanceError",
    "ParentNotFoundError",
    "build_effective_persona_with_inheritance",
]
