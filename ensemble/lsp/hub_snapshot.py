from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ensemble.personas.loader import PersonaBundleLoader
from ensemble.providers.loader import ProviderBundleLoader
from ensemble.scena_library.loader import ScenaLibraryLoader
from ensemble.workspace.loader import WorkspaceAssetLoader


@dataclass(frozen=True)
class EcosystemHubSnapshot:
    """Temporary ecosystem snapshot for LSP until hub-native snapshots arrive in X.11."""

    providers: tuple[str, ...]
    personas: tuple[str, ...]
    templates: tuple[str, ...]
    macros: tuple[str, ...]
    workspace_personas: tuple[str, ...]
    workspace_providers: tuple[str, ...]
    workspace_pipes: tuple[str, ...]
    workspace_templates: tuple[str, ...]
    workspace_assemblies: tuple[str, ...]


def build_ecosystem_hub_snapshot(*, workspace_roots: list[str] | None = None) -> EcosystemHubSnapshot:
    provider_loader = ProviderBundleLoader()
    provider_loader.load()

    persona_loader = PersonaBundleLoader()
    persona_loader.load()

    scena_loader = ScenaLibraryLoader()
    scena_loader.load()

    workspace_loader = WorkspaceAssetLoader(
        workspace_roots=[Path(item) for item in workspace_roots] if workspace_roots else None
    )
    workspace_loader.load()

    return EcosystemHubSnapshot(
        providers=provider_loader.list_provider_ids(),
        personas=persona_loader.list_persona_ids(),
        templates=scena_loader.list_template_ids(),
        macros=scena_loader.list_macro_ids(),
        workspace_personas=workspace_loader.list_persona_ids(),
        workspace_providers=workspace_loader.list_provider_ids(),
        workspace_pipes=workspace_loader.list_pipe_names(),
        workspace_templates=workspace_loader.list_scena_template_ids(),
        workspace_assemblies=workspace_loader.list_assembly_ids(),
    )


__all__ = ["EcosystemHubSnapshot", "build_ecosystem_hub_snapshot"]