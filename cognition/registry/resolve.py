from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING
from typing import Any

from chorais.core_identity import split_name_and_version
from chord.stdlib.loader import StandardLibrary, StdlibRegistry

from cognition.registry.chord_adapter import (
    compile_chord_file,
    load_json_manifest,
    materialize_cluster_ir,
    materialize_persona_ir,
)


if TYPE_CHECKING:
    from chorais.execution.hub import RuntimeRegistryHub


@dataclass(frozen=True)
class ParsedReference:
    scheme: str
    target: str
    name: str
    version: str


class RegistryResolutionError(ValueError):
    """Base resolver error for malformed or unresolved references."""


class InvalidReferenceError(RegistryResolutionError):
    """Raised when a reference does not follow the supported grammar."""


class ArtifactNotFoundError(RegistryResolutionError):
    """Raised when a valid reference cannot be resolved in the requested scope."""


class AmbiguousReferenceError(RegistryResolutionError):
    """Raised when version-equivalent spellings match more than one entry.

    ADR-0153 D-4 (Ambiguity): if the resolution rule leaves more than one
    candidate, resolution fails typed and fail-closed — an implicit pick is
    unrecorded selection freedom.
    """


def parse_reference(raw: str) -> ParsedReference:
    text = str(raw or "").strip()
    if not text:
        raise InvalidReferenceError("Reference cannot be empty")

    if text.startswith("path:"):
        target = text.split(":", 1)[1].strip()
        if not target:
            raise InvalidReferenceError("path: reference requires a file path")
        return ParsedReference(scheme="path", target=target, name="", version="")

    scheme = ""
    target = text
    if ":" in text:
        prefix, remainder = text.split(":", 1)
        if prefix in {"workspace", "plugin", "stdlib"}:
            scheme = prefix
            target = remainder.strip()
        elif "/" not in prefix and "@" not in prefix:
            raise InvalidReferenceError(f"Unknown reference scheme '{prefix}'")

    if "@" not in target:
        # Fail-closed identity versioning (ADR-0151): actor references must
        # declare their version. Resolution may apply deterministic
        # trailing-zero spelling equivalence (ADR-0152 D-E routes version
        # variant matching to resolution scope; ADR-0153 D-4), but an
        # undeclared version never resolves.
        raise InvalidReferenceError(f"Invalid reference '{raw}': missing version")
    name, version = split_name_and_version(target)
    if not name:
        raise InvalidReferenceError(f"Invalid reference '{raw}': missing name")
    if not version:
        raise InvalidReferenceError(f"Invalid reference '{raw}': missing version")

    return ParsedReference(scheme=scheme, target=target, name=name, version=version)


def _version_equivalents(version: str) -> list[str]:
    """Equivalent dotted-version spellings for resolution matching.

    ``1.0`` and ``1.0.0`` denote the same version (ADR-0152 D-E places
    version variant matching in resolution scope; the stdlib loader already
    canonicalises ``1.0.0`` directories to ``@1.0`` declarations). Equivalence
    covers trailing zero-padding only — ``1.2.3`` is never equivalent to
    ``1.2`` — and is a pure function of the spelling, so it is deterministic
    (ADR-0153 D-4 DD-1) and never selects a different identity. Non-numeric
    versions pass through unchanged.
    """
    parts = version.split(".")
    try:
        nums = [int(part) for part in parts]
    except ValueError:
        return [version]
    forms = [version]
    trimmed = list(nums)
    while len(trimmed) > 2 and trimmed[-1] == 0:
        trimmed.pop()
        forms.append(".".join(str(n) for n in trimmed))
    if len(nums) < 3:
        padded = nums + [0] * (3 - len(nums))
        forms.append(".".join(str(n) for n in padded))
    return list(dict.fromkeys(forms))


def _persona_name_forms(name: str) -> list[str]:
    namespace = ""
    local_name = name
    if "/" in name:
        namespace, local_name = name.rsplit("/", 1)

    local_pascal = StandardLibrary._snake_to_pascal(local_name)
    forms: list[str] = []
    if namespace:
        forms.append(f"{namespace}.{local_pascal}")
        forms.append(f"{namespace}.{local_name}")
    forms.append(local_pascal)
    forms.append(local_name)
    return list(dict.fromkeys(forms))


def _cluster_name_forms(name: str) -> list[str]:
    local_name = name.rsplit("/", 1)[-1]
    local_pascal = StandardLibrary._snake_to_pascal(local_name)
    return list(dict.fromkeys([local_pascal, local_name]))


def _persona_key_candidates(name: str, version: str) -> list[str]:
    candidates: list[str] = []
    for equivalent in _version_equivalents(version):
        for form in _persona_name_forms(name):
            candidates.append(f"{form}@{equivalent}")
    return list(dict.fromkeys(candidates))


def _cluster_key_candidates(name: str, version: str) -> list[str]:
    candidates: list[str] = []
    for equivalent in _version_equivalents(version):
        for form in _cluster_name_forms(name):
            candidates.append(f"{form}@{equivalent}")
    return list(dict.fromkeys(candidates))


def _assert_no_version_ambiguity(matched_keys: list[str]) -> None:
    """Fail typed when one name form matches multiple version spellings.

    Registry keys carrying the same name and equivalent versions (e.g. both
    ``Foo@1.0`` and ``Foo@1.0.0``) constitute resolution ambiguity under
    ADR-0153 D-4: fail closed, never silently pick a spelling.
    """
    groups: dict[str, list[str]] = {}
    for key in matched_keys:
        groups.setdefault(key.rpartition("@")[0], []).append(key)
    for _name, keys in sorted(groups.items()):
        if len(keys) > 1:
            raise AmbiguousReferenceError(
                "version-equivalent spellings match multiple registry entries: "
                + ", ".join(sorted(keys))
            )


def _resolve_from_stdlib(
    *,
    registry: StdlibRegistry,
    kind: str,
    parsed: ParsedReference,
) -> Any:
    equivalent_versions = set(_version_equivalents(parsed.version))
    name_forms = _persona_name_forms(parsed.name) if kind == "persona" else _cluster_name_forms(parsed.name)
    keys = sorted(registry.personas if kind == "persona" else registry.clusters)
    getter = registry.get_persona if kind == "persona" else registry.get_cluster

    def _matches(key: str, *, exact: bool) -> bool:
        key_name, _, key_version = key.rpartition("@")
        if key_version not in equivalent_versions:
            return False
        if exact:
            return key_name in name_forms
        # Namespaced-suffix form: stdlib keys qualify artifacts with a family
        # namespace (e.g. ``adversarial.AdversarialCritic@1.0``); unqualified
        # references may address them by local name.
        return any(key_name.endswith(f".{form}") for form in suffix_forms)

    # Exact name forms first (namespaced forms before bare forms), then the
    # namespaced-suffix form — the pre-existing candidate precedence. The
    # suffix scan matches the Pascal form for clusters and all forms for
    # personas, preserving the original per-kind scan widths.
    suffix_forms = name_forms if kind == "persona" else name_forms[:1]
    for exact in (True, False):
        if not exact and "/" in parsed.name:
            # A namespaced reference addresses its namespace exactly; the
            # suffix scan stays an unqualified-reference fallback.
            continue
        for form in name_forms if exact else suffix_forms:
            matched = [key for key in keys if _matches(key, exact=exact) and (not exact or key.rpartition("@")[0] == form)]
            if len(matched) > 1:
                _assert_no_version_ambiguity(matched)
            for key in matched:
                resolved = getter(key)
                if resolved is not None:
                    return _coerce_runtime_model(kind=kind, artifact=resolved)

    raise ArtifactNotFoundError(
        f"{kind} reference not found in stdlib scope: {parsed.name}@{parsed.version}"
    )


def _resolve_from_runtime_hub(
    *,
    runtime_hub: RuntimeRegistryHub | None,
    kind: str,
    parsed: ParsedReference,
) -> Any:
    if runtime_hub is None:
        return None

    key_candidates = (
        _persona_key_candidates(parsed.name, parsed.version)
        if kind == "persona"
        else _cluster_key_candidates(parsed.name, parsed.version)
    )
    registry_name = "personas" if kind == "persona" else "clusters"
    registry = runtime_hub.get_registry(registry_name)

    hits: list[tuple[str, Any]] = []
    for key in key_candidates:
        try:
            entry = registry.get(key)
        except KeyError:
            # Chorais typed hub registries signal a miss by raising a
            # KeyError-derived not-found error (e.g. ClusterNotFoundError);
            # treat it as a miss and keep walking candidates and the stdlib
            # fallback (single resolver path, R5 — cognition_integration.py
            # documents the hub-miss → stdlib-scope fallback contract).
            entry = None
        if entry is not None:
            hits.append((key, entry))

    if hits:
        # Ambiguity guard: equivalent version spellings matching multiple
        # entries fail typed (ADR-0153 D-4), never silently pick.
        _assert_no_version_ambiguity([key for key, _ in hits])
        return _coerce_runtime_model(kind=kind, artifact=hits[0][1].adapter)

    return None


def _resolve_path_reference(*, kind: str, path_value: str, repo_root: Path) -> Any:
    path = Path(path_value)
    resolved = path if path.is_absolute() else (repo_root / path)
    if not resolved.exists():
        raise ArtifactNotFoundError(f"path reference does not exist: {path_value}")

    stdlib_root = repo_root / "standard_library"
    try:
        relative_to_stdlib = resolved.resolve().relative_to(stdlib_root.resolve())
    except ValueError:
        relative_to_stdlib = None

    if relative_to_stdlib is not None and resolved.suffix.lower() == ".chord":
        registry = _load_stdlib_registry(repo_root=repo_root)
        if kind == "persona":
            personas_root = stdlib_root / "personas"
            namespace = StandardLibrary._namespace_from_path(resolved, personas_root)
            local_name = resolved.parent.parent.name
            version = StandardLibrary._major_minor_version(resolved.parent.name)
            pascal = StandardLibrary._snake_to_pascal(local_name)
            key = f"{namespace}.{pascal}@{version}" if namespace else f"{pascal}@{version}"
            resolved_persona = registry.get_persona(key)
            if resolved_persona is not None:
                return _coerce_runtime_model(kind=kind, artifact=resolved_persona)
        if kind == "cluster":
            clusters_root = stdlib_root / "clusters"
            namespace = StandardLibrary._namespace_from_path(resolved, clusters_root)
            local_name = resolved.parent.parent.name
            version = StandardLibrary._major_minor_version(resolved.parent.name)
            pascal = StandardLibrary._snake_to_pascal(local_name)
            key = f"{namespace}.{pascal}@{version}" if namespace else f"{pascal}@{version}"
            resolved_cluster = registry.get_cluster(key)
            if resolved_cluster is not None:
                return _coerce_runtime_model(kind=kind, artifact=resolved_cluster)

    suffix = resolved.suffix.lower()
    if suffix == ".chord":
        return compile_chord_file(resolved, kind=kind)
    if suffix == ".json":
        return load_json_manifest(resolved, kind=kind)

    raise InvalidReferenceError(
        f"Unsupported path reference extension '{resolved.suffix}' for {kind}: {path_value}"
    )


def _load_stdlib_registry(*, repo_root: Path) -> StdlibRegistry:
    """
    Load stdlib registry from standard_library directory.
    
    Checks CHORAIS_STD_DIR environment variable first, then defaults to
    repo_root/standard_library, then cwd/standard_library as fallback.
    
    Args:
        repo_root: Repository root path (used as fallback if env var not set)
        
    Returns:
        Loaded StdlibRegistry
    """
    # Check CHORAIS_STD_DIR environment variable
    std_dir_env = os.environ.get("CHORAIS_STD_DIR")
    if std_dir_env:
        std_path = Path(std_dir_env)
    else:
        # Try repo_root/standard_library
        std_path = repo_root / "standard_library"
        if not std_path.exists():
            # Fallback to cwd/standard_library
            std_path = Path.cwd() / "standard_library"
    
    # Ensure path exists
    if not std_path.exists():
        raise FileNotFoundError(
            f"Cannot find standard_library directory.\n"
            f"  Checked: {std_path}\n"
            f"  Set CHORAIS_STD_DIR environment variable to override."
        )
    
    registry = StdlibRegistry()
    StandardLibrary.load_all(registry, base_path=std_path)
    StandardLibrary.load_plugins(
        registry,
        plugins_path=repo_root / "plugins",
        stdlib_path=std_path,
    )
    StandardLibrary.load_workspace(
        registry,
        workspace_path=repo_root / "workspace",
        stdlib_path=std_path,
    )
    return registry


def _coerce_runtime_model(*, kind: str, artifact: Any) -> Any:
    if kind == "persona":
        if hasattr(artifact, "persona_id"):
            return artifact
        return materialize_persona_ir(artifact)
    if kind == "cluster":
        if hasattr(artifact, "cluster_id"):
            return artifact
        return materialize_cluster_ir(artifact)
    return artifact


def resolve_reference(
    *,
    kind: str,
    reference: str,
    repo_root: Path,
    runtime_hub: RuntimeRegistryHub | None = None,
) -> Any:
    parsed = parse_reference(reference)
    if parsed.scheme == "path":
        return _resolve_path_reference(kind=kind, path_value=parsed.target, repo_root=repo_root)

    stdlib_registry = _load_stdlib_registry(repo_root=repo_root)

    if parsed.scheme == "workspace":
        raise ArtifactNotFoundError(
            f"{kind} reference not found in workspace scope: {parsed.name}@{parsed.version}"
        )
    if parsed.scheme == "plugin":
        raise ArtifactNotFoundError(
            f"{kind} reference not found in plugin scope: {parsed.name}@{parsed.version}"
        )
    if parsed.scheme == "stdlib":
        return _resolve_from_stdlib(registry=stdlib_registry, kind=kind, parsed=parsed)

    runtime_resolved = _resolve_from_runtime_hub(runtime_hub=runtime_hub, kind=kind, parsed=parsed)
    if runtime_resolved is not None:
        return runtime_resolved

    return _resolve_from_stdlib(registry=stdlib_registry, kind=kind, parsed=parsed)
