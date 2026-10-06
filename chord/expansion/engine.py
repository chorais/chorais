from __future__ import annotations

import copy
from pathlib import Path
from typing import Protocol, TypeAlias

from chord.ir.types import (
    AllowEffectiveIR,
    ArtifactPatternIR,
    BooleanIR,
    ClusterEffectiveIR,
    DenyEffectiveIR,
    AssemblyEffectiveIR,
    ExpansionDependencyIR,
    ExpansionIR,
    IngressEffectiveIR,
    IngressEntryEffectiveIR,
    ListIR,
    MapIR,
    MemoryConfigEffectiveIR,
    NullIR,
    NumberIR,
    PersonaEffectiveIR,
    ProviderConfigEffectiveIR,
    RegistryOverlayEffectiveIR,
    ResourceCategoryEffectiveIR,
    ResourcesEffectiveIR,
    RunChorusEffectiveIR,
    ScenaEffectiveIR,
    ScalarIR,
    SafetyEffectiveIR,
    StringIR,
    ValueIR,
)


class Registry(Protocol):
    expansions: dict[str, ExpansionIR]
    _expansion_sources: dict[str, Path]


BaseIR: TypeAlias = PersonaEffectiveIR | ClusterEffectiveIR | AssemblyEffectiveIR | ScenaEffectiveIR
ExpandedIR: TypeAlias = PersonaEffectiveIR | ClusterEffectiveIR | AssemblyEffectiveIR | ScenaEffectiveIR


_EXPANSION_CATEGORIES = {
    "providers",
    "memory",
    "safety",
    "cognition",
    "persona",
    "cluster",
    "assembly",
    "composition",
    "general",
}


class ExpansionMergeError(Exception):
    pass


class ExpansionCycleError(ExpansionMergeError):
    def __init__(self, cycle: list[str]):
        self.cycle = cycle
        super().__init__(f"Expansion dependency cycle detected: {' -> '.join(cycle)}")


class ExpansionCategoryError(ExpansionMergeError):
    pass


class ExpansionPrecedenceError(ExpansionMergeError):
    pass


def _source_rank(path: Path | None) -> int:
    if path is None:
        return -1
    p = str(path).replace("\\", "/")
    if "/workspace/" in p:
        return 3
    if "/scena/" in p:
        return 4
    if "/plugins/" in p:
        return 2
    if "/standard_library/" in p:
        return 1
    return 0


def _artifact_name(ir: BaseIR) -> str:
    if isinstance(ir, PersonaEffectiveIR):
        return "persona"
    if isinstance(ir, ClusterEffectiveIR):
        return "cluster"
    return "assembly"


def _applicable_categories(ir: BaseIR) -> set[str]:
    if isinstance(ir, PersonaEffectiveIR):
        return {"general", "persona", "cognition", "memory", "safety", "providers"}
    if isinstance(ir, ClusterEffectiveIR):
        return {"general", "cluster", "cognition", "memory", "safety", "providers"}
    if isinstance(ir, ScenaEffectiveIR):
        return {"general", "providers", "memory", "safety"}
    return {"general", "assembly", "composition", "providers", "memory", "safety", "cognition"}


def _as_scalar(value: ValueIR, *, context: str) -> ScalarIR:
    if isinstance(value, (StringIR, NumberIR, BooleanIR, NullIR)):
        return copy.deepcopy(value)
    raise ExpansionMergeError(f"{context} entries must be scalar values")


def _resource_categories_to_map(resources: ResourcesEffectiveIR) -> dict[str, ValueIR]:
    as_map: dict[str, ValueIR] = {}
    for category, block in resources.categories.items():
        as_map[category] = MapIR(entries=copy.deepcopy(block.entries))
    return as_map


def _resource_categories_from_map(entries: dict[str, ValueIR]) -> ResourcesEffectiveIR:
    categories: dict[str, ResourceCategoryEffectiveIR] = {}
    for category, value in entries.items():
        if not isinstance(value, MapIR):
            raise ExpansionMergeError("scena.resources categories must be maps")
        categories[category] = ResourceCategoryEffectiveIR(
            name=category,
            entries={k: _as_scalar(v, context=f"scena.resources.{category}") for k, v in value.entries.items()},
        )
    return ResourcesEffectiveIR(categories=categories)


def _ingress_to_map(ingress: IngressEffectiveIR) -> dict[str, ValueIR]:
    as_map: dict[str, ValueIR] = {}
    for entry_name, entry in ingress.entries.items():
        as_map[entry_name] = MapIR(entries=copy.deepcopy(entry.fields))
    return as_map


def _ingress_from_map(entries: dict[str, ValueIR]) -> IngressEffectiveIR:
    ingress_entries: dict[str, IngressEntryEffectiveIR] = {}
    for entry_name, value in entries.items():
        if not isinstance(value, MapIR):
            raise ExpansionMergeError("scena.ingress entries must be maps")
        ingress_entries[entry_name] = IngressEntryEffectiveIR(
            name=entry_name,
            fields={k: _as_scalar(v, context=f"scena.ingress.{entry_name}") for k, v in value.entries.items()},
        )
    return IngressEffectiveIR(entries=ingress_entries)


def _patterns_to_map(
    patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]],
) -> dict[str, ValueIR]:
    as_map: dict[str, ValueIR] = {}
    for kind, value in patterns.items():
        if isinstance(value, ArtifactPatternIR):
            as_map[kind] = StringIR(value.pattern)
        else:
            as_map[kind] = ListIR(items=[StringIR(item.pattern) for item in value])
    return as_map


def _patterns_from_map(
    entries: dict[str, ValueIR],
) -> dict[str, ArtifactPatternIR | list[ArtifactPatternIR]]:
    patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]] = {}
    for kind, value in entries.items():
        if isinstance(value, StringIR):
            patterns[kind] = ArtifactPatternIR(kind=kind, pattern=value.value)
            continue
        if isinstance(value, ListIR):
            items: list[ArtifactPatternIR] = []
            for item in value.items:
                if not isinstance(item, StringIR):
                    raise ExpansionMergeError(f"scena.{kind} patterns must be string literals")
                items.append(ArtifactPatternIR(kind=kind, pattern=item.value))
            patterns[kind] = items
            continue
        raise ExpansionMergeError("scena allow/deny entries must be string or list of strings")
    return patterns


def _merge_run_chorus(base: RunChorusEffectiveIR, overlay: MapIR) -> RunChorusEffectiveIR:
    chorus_ref = overlay.entries.get("chorus")
    if isinstance(chorus_ref, StringIR):
        if "@" not in chorus_ref.value:
            raise ExpansionMergeError("scena.run.chorus must be Name@Version")
        name, version = chorus_ref.value.split("@", 1)
        return RunChorusEffectiveIR(name=name, version=version)

    merged_name = base.name
    merged_version = base.version

    name_value = overlay.entries.get("name")
    if name_value is not None:
        if not isinstance(name_value, StringIR):
            raise ExpansionMergeError("scena.run.name must be a string")
        merged_name = name_value.value

    version_value = overlay.entries.get("version")
    if version_value is not None:
        if not isinstance(version_value, StringIR):
            raise ExpansionMergeError("scena.run.version must be a string")
        merged_version = version_value.value

    return RunChorusEffectiveIR(name=merged_name, version=merged_version)


def _list_remove_items(items: list[ValueIR], removal: ValueIR) -> list[ValueIR]:
    if isinstance(removal, ListIR):
        remove_items = removal.items
    else:
        remove_items = [removal]
    return [item for item in items if item not in remove_items]


def _merge_value(base: ValueIR | None, overlay: ValueIR) -> ValueIR:
    if isinstance(base, ListIR) and isinstance(overlay, MapIR):
        entries = overlay.entries
        result = copy.deepcopy(base.items)

        if "_remove" in entries:
            result = _list_remove_items(result, entries["_remove"])

        extension = entries.get("_extend")
        if extension is not None:
            if not isinstance(extension, ListIR):
                raise ExpansionMergeError("List _extend directive must be a list")
            for item in extension.items:
                if item not in result:
                    result.append(copy.deepcopy(item))
        return ListIR(result)

    if isinstance(overlay, MapIR):
        merged = dict(copy.deepcopy(base.entries if isinstance(base, MapIR) else {}))

        remove = overlay.entries.get("_remove")
        if remove is not None:
            if isinstance(remove, ListIR):
                remove_keys: list[str] = []
                for item in remove.items:
                    if not isinstance(item, StringIR):
                        raise ExpansionMergeError("Map _remove entries must be string literals")
                    remove_keys.append(item.value)
            elif isinstance(remove, StringIR):
                remove_keys = [remove.value]
            else:
                raise ExpansionMergeError("Map _remove must be a string or list of strings")

            for key in remove_keys:
                merged.pop(key, None)

        for key, value in overlay.entries.items():
            if key == "_remove":
                continue
            merged[key] = _merge_value(merged.get(key), value)

        return MapIR(merged)

    if isinstance(overlay, ListIR):
        current = list(copy.deepcopy(base.items if isinstance(base, ListIR) else []))
        for item in overlay.items:
            if item not in current:
                current.append(copy.deepcopy(item))
        return ListIR(current)

    return copy.deepcopy(overlay)


def _merge_mapping(base: dict[str, ValueIR], overlay: dict[str, ValueIR]) -> dict[str, ValueIR]:
    base_map = MapIR(entries=copy.deepcopy(base))
    overlay_map = MapIR(entries=copy.deepcopy(overlay))
    merged = _merge_value(base_map, overlay_map)
    if not isinstance(merged, MapIR):
        raise ExpansionMergeError("Internal merge failure: expected map")
    return merged.entries


def _resolve_dependency_key(
    dep: ExpansionDependencyIR,
    expansions: dict[str, ExpansionIR],
    sources: dict[str, Path],
) -> str:
    matches: list[str] = []
    for key, exp in expansions.items():
        if exp.category == dep.category and exp.name == dep.name and exp.version == dep.version:
            matches.append(key)

    if not matches:
        raise ExpansionMergeError(
            f"Unresolved expansion dependency: {dep.category} {dep.name}@{dep.version}"
        )

    # Highest precedence source wins for dependency resolution.
    matches.sort(key=lambda k: (_source_rank(sources.get(k)), k))
    return matches[-1]


def _expand_with_dependencies(
    selected_keys: list[str],
    expansions: dict[str, ExpansionIR],
    sources: dict[str, Path],
) -> list[str]:
    visited: set[str] = set()
    visiting: list[str] = []
    ordered: list[str] = []

    def dfs(key: str) -> None:
        if key in visited:
            return
        if key in visiting:
            cycle_start = visiting.index(key)
            raise ExpansionCycleError(visiting[cycle_start:] + [key])

        visiting.append(key)
        exp = expansions[key]
        for dep in exp.uses:
            dep_key = _resolve_dependency_key(dep, expansions, sources)
            dfs(dep_key)

        visiting.pop()
        visited.add(key)
        ordered.append(key)

    # Apply lower precedence first so higher precedence overlays win.
    ordered_roots = sorted(selected_keys, key=lambda k: (_source_rank(sources.get(k)), k))
    for key in ordered_roots:
        dfs(key)

    return ordered


def _collect_applicable_expansion_keys(ir: BaseIR, registry: Registry) -> list[str]:
    categories = _applicable_categories(ir)
    selected: list[str] = []

    for key, exp in registry.expansions.items():
        if exp.category not in _EXPANSION_CATEGORIES:
            raise ExpansionCategoryError(f"Unknown expansion category '{exp.category}' in '{key}'")

        if exp.category in categories:
            selected.append(key)

    return selected


def _apply_expansion_to_persona(ir: PersonaEffectiveIR, exp: ExpansionIR) -> None:
    ir.fields = _merge_mapping(ir.fields, exp.fields)


def _apply_expansion_to_cluster(ir: ClusterEffectiveIR, exp: ExpansionIR) -> None:
    ir.fields = _merge_mapping(ir.fields, exp.fields)


def _apply_expansion_to_assembly(ir: AssemblyEffectiveIR, exp: ExpansionIR) -> None:
    for key, value in exp.fields.items():
        if key == "metadata":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("assembly.metadata expansion field must be a map")
            ir.metadata = _merge_mapping(ir.metadata, value.entries)
            continue
        if key == "inputs":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("assembly.inputs expansion field must be a map")
            ir.inputs = _merge_mapping(ir.inputs, value.entries)
            continue
        if key == "outputs":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("assembly.outputs expansion field must be a map")
            ir.outputs = _merge_mapping(ir.outputs, value.entries)
            continue
        if key == "memory":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("assembly.memory expansion field must be a map")
            ir.memory = _merge_mapping(ir.memory, value.entries)
            continue

        # Unknown top-level assembly merge key: surface explicit diagnostics.
        raise ExpansionMergeError(f"Unsupported assembly expansion field '{key}'")


def _apply_expansion_to_scena(ir: ScenaEffectiveIR, exp: ExpansionIR) -> None:
    for key, value in exp.fields.items():
        if key == "providers":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("scena.providers expansion field must be a map")
            ir.providers = ProviderConfigEffectiveIR(
                values=_merge_mapping(ir.providers.values, value.entries)
            )
            continue

        if key == "memory":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("scena.memory expansion field must be a map")
            ir.memory = MemoryConfigEffectiveIR(
                values=_merge_mapping(ir.memory.values, value.entries)
            )
            continue

        if key == "safety":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("scena.safety expansion field must be a map")
            ir.safety = SafetyEffectiveIR(
                values=_merge_mapping(ir.safety.values, value.entries)
            )
            continue

        if key == "resources":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("scena.resources expansion field must be a map")
            merged_resources = _merge_mapping(
                _resource_categories_to_map(ir.resources),
                value.entries,
            )
            ir.resources = _resource_categories_from_map(merged_resources)
            continue

        if key == "ingress":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("scena.ingress expansion field must be a map")
            merged_ingress = _merge_mapping(
                _ingress_to_map(ir.ingress),
                value.entries,
            )
            ir.ingress = _ingress_from_map(merged_ingress)
            continue

        if key == "allow":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("scena.allow expansion field must be a map")
            merged_allow = _merge_mapping(_patterns_to_map(ir.allow.patterns), value.entries)
            ir.allow = AllowEffectiveIR(patterns=_patterns_from_map(merged_allow))
            continue

        if key == "deny":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("scena.deny expansion field must be a map")
            merged_deny = _merge_mapping(_patterns_to_map(ir.deny.patterns), value.entries)
            ir.deny = DenyEffectiveIR(patterns=_patterns_from_map(merged_deny))
            continue

        if key == "registry":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("scena.registry expansion field must be a map")
            merged_registry = _merge_mapping(ir.registry.entries, value.entries)
            ir.registry = RegistryOverlayEffectiveIR(
                entries={k: _as_scalar(v, context="scena.registry") for k, v in merged_registry.items()}
            )
            continue

        if key == "run":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("scena.run expansion field must be a map")
            ir.run = _merge_run_chorus(ir.run, value)
            continue

        if key == "metadata":
            if not isinstance(value, MapIR):
                raise ExpansionMergeError("scena.metadata expansion field must be a map")
            ir.metadata = _merge_mapping(ir.metadata, value.entries)
            continue

        raise ExpansionMergeError(f"Unsupported scena expansion field '{key}'")


def _ensure_precedence_stability(order: list[str], registry: Registry) -> None:
    ranks = [_source_rank(registry._expansion_sources.get(key)) for key in order]
    if ranks != sorted(ranks):
        raise ExpansionPrecedenceError(
            f"Expansion application order violates precedence sorting: {ranks}"
        )


def apply_expansions(ir: BaseIR, registry: Registry) -> ExpandedIR:
    expanded: ExpandedIR = copy.deepcopy(ir)
    base_scena_registry: dict[str, ScalarIR] | None = None
    if isinstance(expanded, ScenaEffectiveIR):
        # Registry overlays are applied after expansion layering.
        base_scena_registry = copy.deepcopy(expanded.registry.entries)

    selected = _collect_applicable_expansion_keys(expanded, registry)
    if not selected:
        return expanded

    order = _expand_with_dependencies(selected, registry.expansions, registry._expansion_sources)
    _ensure_precedence_stability(order, registry)

    for key in order:
        exp = registry.expansions[key]

        if isinstance(expanded, PersonaEffectiveIR):
            _apply_expansion_to_persona(expanded, exp)
        elif isinstance(expanded, ClusterEffectiveIR):
            _apply_expansion_to_cluster(expanded, exp)
        elif isinstance(expanded, AssemblyEffectiveIR):
            _apply_expansion_to_assembly(expanded, exp)
        elif isinstance(expanded, ScenaEffectiveIR):
            _apply_expansion_to_scena(expanded, exp)
        else:
            raise ExpansionMergeError(f"Unsupported IR type '{type(expanded).__name__}'")

    if isinstance(expanded, ScenaEffectiveIR) and base_scena_registry is not None:
        expanded.registry = RegistryOverlayEffectiveIR(
            entries={
                k: _as_scalar(v, context="scena.registry")
                for k, v in _merge_mapping(expanded.registry.entries, base_scena_registry).items()
            }
        )

    return expanded


__all__ = [
    "BaseIR",
    "ExpandedIR",
    "ExpansionCategoryError",
    "ExpansionCycleError",
    "ExpansionMergeError",
    "ExpansionPrecedenceError",
    "Registry",
    "apply_expansions",
]
