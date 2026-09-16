from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from cognition.registry.resolve import resolve_reference


if TYPE_CHECKING:
    from chorais.execution.hub import RuntimeRegistryHub


def resolve_persona_reference(
    reference: str,
    *,
    repo_root: Path,
    runtime_hub: RuntimeRegistryHub | None = None,
):
    return resolve_reference(
        kind="persona",
        reference=reference,
        repo_root=repo_root,
        runtime_hub=runtime_hub,
    )


def resolve_cluster_reference(
    reference: str,
    *,
    repo_root: Path,
    runtime_hub: RuntimeRegistryHub | None = None,
):
    return resolve_reference(
        kind="cluster",
        reference=reference,
        repo_root=repo_root,
        runtime_hub=runtime_hub,
    )
