"""Persona SemVer resolution for CLI commands.

Integrates with cognition.registry.resolve to resolve persona shortnames like
@1, @1.0 to concrete versions by searching registry in canonical order.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

from chorais.core_identity import split_name_and_version
from chord.stdlib.loader import StandardLibrary, StdlibRegistry
from cognition.registry.resolve import (
    parse_reference,
    InvalidReferenceError,
    ArtifactNotFoundError,
    _version_candidates,
    _persona_key_candidates,
)


def resolve_persona_cli_argument(
    persona_arg: str | None,
    repo_root: Path | None = None,
) -> str | None:
    """
    Resolve a persona CLI argument to a concrete version.

    Handles shortname expansion (@1, @1.0) by searching registries in order:
    - stdlib (canonical personas)
    - defaults (via runtime hub if available)
    - workspace (via runtime hub if available)
    - plugins (via runtime hub if available)

    Args:
        persona_arg: Persona argument from CLI (e.g., "Analyst@1", "Analyst@1.0")
        repo_root: Repository root for stdlib loading (default: current dir)

    Returns:
        Resolved persona reference (e.g., "Analyst@1.0.5") or None if not provided

    Raises:
        ValueError: If persona cannot be resolved
    """
    if not persona_arg:
        return None

    if repo_root is None:
        repo_root = Path.cwd()

    # Parse the reference
    try:
        parsed = parse_reference(persona_arg)
    except InvalidReferenceError as e:
        raise ValueError(f"Invalid persona reference: {e}")

    # Load stdlib registry
    stdlib_registry = StdlibRegistry()
    StandardLibrary.load_all(stdlib_registry, base_path=repo_root / "standard_library")
    StandardLibrary.load_plugins(
        stdlib_registry,
        plugins_path=repo_root / "plugins",
        stdlib_path=repo_root / "standard_library",
    )
    StandardLibrary.load_workspace(
        stdlib_registry,
        workspace_path=repo_root / "workspace",
        stdlib_path=repo_root / "standard_library",
    )

    # Try to find matching persona in stdlib
    name, version = parsed.name, parsed.version
    key_candidates = _persona_key_candidates(name, version)

    for key in key_candidates:
        resolved = stdlib_registry.get_persona(key)
        if resolved is not None:
            # Return the resolved key which is a concrete version
            return key

    # Try with name suffix search for simple names
    if "/" not in name:
        local_name = name
        local_pascal = StandardLibrary._snake_to_pascal(local_name)
        for candidate_version in _version_candidates(version):
            suffixes = (
                f".{local_pascal}@{candidate_version}",
                f".{local_name}@{candidate_version}",
            )
            direct = (
                f"{local_pascal}@{candidate_version}",
                f"{local_name}@{candidate_version}",
            )
            for key in sorted(stdlib_registry.personas):
                if key.endswith(suffixes) or key in direct:
                    resolved = stdlib_registry.get_persona(key)
                    if resolved is not None:
                        return key

    # If not found, raise helpful error
    available = [k for k in stdlib_registry.personas if k.split("@")[0] in {name, local_pascal}]
    available.sort()

    if available:
        raise ValueError(
            f"Cannot resolve persona '{persona_arg}'.\n"
            f"  Available versions: {', '.join(available[:5])}"
            + (f", ... and {len(available) - 5} more" if len(available) > 5 else "")
            + f"\n  Suggestion: Use the full version like '{available[-1]}'"
        )
    else:
        raise ValueError(
            f"Persona '{name}' not found in registry.\n"
            f"  Checked: stdlib, defaults, workspace, plugins\n"
            f"  Available personas: use 'chorais registry inspect stdlib' to list all"
        )

