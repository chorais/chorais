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

    name, version = split_name_and_version(target)
    if not name:
        raise InvalidReferenceError(f"Invalid reference '{raw}': missing name")
    if "@" not in target:
        raise InvalidReferenceError(f"Invalid reference '{raw}': missing version")
    if not version:
        raise InvalidReferenceError(f"Invalid reference '{raw}': missing version")

    return ParsedReference(scheme=scheme, target=target, name=name, version=version)


def _version_candidates(version: str) -> list[str]:
    value = str(version or "").strip()
    if not value:
        return []
    parts = value.split(".")
    candidates = [value]
    if len(parts) >= 3:
        candidates.append(StandardLibrary._major_minor_version(value))
    return list(dict.fromkeys(candidates))


def _persona_key_candidates(name: str, version: str) -> list[str]:
    namespace = ""
    local_name = name
    if "/" in name:
        namespace, local_name = name.rsplit("/", 1)

    local_pascal = StandardLibrary._snake_to_pascal(local_name)
    candidates: list[str] = []
    for v in _version_candidates(version):
        if namespace:
            candidates.append(f"{namespace}.{local_pascal}@{v}")
            candidates.append(f"{namespace}.{local_name}@{v}")
        candidates.append(f"{local_pascal}@{v}")
        candidates.append(f"{local_name}@{v}")
    return list(dict.fromkeys(candidates))


def _cluster_key_candidates(name: str, version: str) -> list[str]:
    local_name = name.rsplit("/", 1)[-1]
    local_pascal = StandardLibrary._snake_to_pascal(local_name)
    candidates: list[str] = []
    for v in _version_candidates(version):
        candidates.append(f"{local_pascal}@{v}")
        candidates.append(f"{local_name}@{v}")
    return list(dict.fromkeys(candidates))


def _resolve_from_stdlib(
    *,
    registry: StdlibRegistry,
    kind: str,
    parsed: ParsedReference,
) -> Any:
    key_candidates = (
        _persona_key_candidates(parsed.name, parsed.version)
        if kind == "persona"
        else _cluster_key_candidates(parsed.name, parsed.version)
    )
    getter = registry.get_persona if kind == "persona" else registry.get_cluster
    for key in key_candidates:
        resolved = getter(key)
        if resolved is not None:
            return _coerce_runtime_model(kind=kind, artifact=resolved)

    if kind == "persona" and "/" not in parsed.name:
        local_name = parsed.name
        local_pascal = StandardLibrary._snake_to_pascal(local_name)
        for candidate_version in _version_candidates(parsed.version):
            suffixes = (f".{local_pascal}@{candidate_version}", f".{local_name}@{candidate_version}")
            direct = (f"{local_pascal}@{candidate_version}", f"{local_name}@{candidate_version}")
            for key in sorted(registry.personas):
                if key.endswith(suffixes) or key in direct:
                    resolved = registry.get_persona(key)
                    if resolved is not None:
                        return _coerce_runtime_model(kind=kind, artifact=resolved)

    if kind == "cluster" and "/" not in parsed.name:
        local_name = parsed.name
        local_pascal = StandardLibrary._snake_to_pascal(local_name)
        for candidate_version in _version_candidates(parsed.version):
            direct = (f"{local_pascal}@{candidate_version}", f"{local_name}@{candidate_version}")
            for key in sorted(registry.clusters):
                if key in direct or key.endswith(f".{local_pascal}@{candidate_version}"):
                    resolved = registry.get_cluster(key)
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
            return _coerce_runtime_model(kind=kind, artifact=entry.adapter)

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
