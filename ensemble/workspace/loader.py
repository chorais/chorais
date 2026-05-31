from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Mapping


class WorkspaceAssetValidationError(ValueError):
    """Raised when workspace asset manifests are malformed."""


@dataclass(frozen=True)
class WorkspaceAssetRecord:
    asset_type: str
    asset_id: str
    metadata_path: Path
    payload: Mapping[str, Any]


@dataclass(frozen=True)
class WorkspaceAssetSnapshot:
    personas: tuple[WorkspaceAssetRecord, ...]
    providers: tuple[WorkspaceAssetRecord, ...]
    pipes: tuple[WorkspaceAssetRecord, ...]
    scena_templates: tuple[WorkspaceAssetRecord, ...]
    assemblies: tuple[WorkspaceAssetRecord, ...]


class WorkspaceAssetLoader:
    """Deterministic loader for workspace-level assets.

    Supported manifest shapes:
    - chorais.workspace.json with top-level arrays
    - .chorais/workspace.json with top-level arrays
    """

    _MANIFEST_CANDIDATES: tuple[str, ...] = (
        "chorais.workspace.json",
        ".chorais/workspace.json",
    )

    def __init__(self, workspace_roots: list[Path] | None = None) -> None:
        roots = workspace_roots or [Path.cwd()]
        self._workspace_roots: tuple[Path, ...] = tuple(Path(item) for item in roots)
        self._snapshot = WorkspaceAssetSnapshot((), (), (), (), ())

    def discover_manifests(self) -> tuple[Path, ...]:
        manifests: list[Path] = []
        for root in self._workspace_roots:
            for relative in self._MANIFEST_CANDIDATES:
                candidate = (root / relative).resolve()
                if candidate.is_file():
                    manifests.append(candidate)
        return tuple(sorted(set(manifests), key=lambda item: item.as_posix()))

    def load(self) -> None:
        personas: dict[str, WorkspaceAssetRecord] = {}
        providers: dict[str, WorkspaceAssetRecord] = {}
        pipes: dict[str, WorkspaceAssetRecord] = {}
        scena_templates: dict[str, WorkspaceAssetRecord] = {}
        assemblies: dict[str, WorkspaceAssetRecord] = {}

        for manifest_path in self.discover_manifests():
            payload = json.loads(manifest_path.read_text(encoding="utf-8"))
            if not isinstance(payload, Mapping):
                raise WorkspaceAssetValidationError(f"workspace manifest must be a mapping: {manifest_path}")

            self._collect_records(
                payload=payload,
                manifest_path=manifest_path,
                section="personas",
                id_key="persona_id",
                sink=personas,
            )
            self._collect_records(
                payload=payload,
                manifest_path=manifest_path,
                section="providers",
                id_key="provider_id",
                sink=providers,
            )
            self._collect_records(
                payload=payload,
                manifest_path=manifest_path,
                section="pipes",
                id_key="name",
                sink=pipes,
            )
            self._collect_records(
                payload=payload,
                manifest_path=manifest_path,
                section="scena_templates",
                id_key="template_id",
                sink=scena_templates,
            )
            self._collect_records(
                payload=payload,
                manifest_path=manifest_path,
                section="assemblies",
                id_key="assembly_id",
                sink=assemblies,
            )

        self._snapshot = WorkspaceAssetSnapshot(
            personas=tuple(personas[item] for item in sorted(personas)),
            providers=tuple(providers[item] for item in sorted(providers)),
            pipes=tuple(pipes[item] for item in sorted(pipes)),
            scena_templates=tuple(scena_templates[item] for item in sorted(scena_templates)),
            assemblies=tuple(assemblies[item] for item in sorted(assemblies)),
        )

    def snapshot(self) -> WorkspaceAssetSnapshot:
        return self._snapshot

    def list_persona_ids(self) -> tuple[str, ...]:
        return tuple(item.asset_id for item in self._snapshot.personas)

    def list_provider_ids(self) -> tuple[str, ...]:
        return tuple(item.asset_id for item in self._snapshot.providers)

    def list_pipe_names(self) -> tuple[str, ...]:
        return tuple(item.asset_id for item in self._snapshot.pipes)

    def list_scena_template_ids(self) -> tuple[str, ...]:
        return tuple(item.asset_id for item in self._snapshot.scena_templates)

    def list_assembly_ids(self) -> tuple[str, ...]:
        return tuple(item.asset_id for item in self._snapshot.assemblies)

    def to_summary(self) -> dict[str, Any]:
        return {
            "workspace_roots": [item.as_posix() for item in self._workspace_roots],
            "manifest_paths": [item.as_posix() for item in self.discover_manifests()],
            "personas": list(self.list_persona_ids()),
            "providers": list(self.list_provider_ids()),
            "pipes": list(self.list_pipe_names()),
            "scena_templates": list(self.list_scena_template_ids()),
            "assemblies": list(self.list_assembly_ids()),
        }

    def _collect_records(
        self,
        *,
        payload: Mapping[str, Any],
        manifest_path: Path,
        section: str,
        id_key: str,
        sink: dict[str, WorkspaceAssetRecord],
    ) -> None:
        raw_section = payload.get(section, [])
        if not isinstance(raw_section, list):
            raise WorkspaceAssetValidationError(
                f"manifest section '{section}' must be a list in {manifest_path}"
            )

        for item in raw_section:
            if not isinstance(item, Mapping):
                raise WorkspaceAssetValidationError(
                    f"manifest section '{section}' entries must be mappings in {manifest_path}"
                )
            asset_id = item.get(id_key)
            if not isinstance(asset_id, str) or not asset_id.strip():
                raise WorkspaceAssetValidationError(
                    f"section '{section}' requires non-empty key '{id_key}' in {manifest_path}"
                )
            canonical_id = asset_id.strip()
            if canonical_id in sink:
                raise WorkspaceAssetValidationError(
                    f"duplicate {section} id '{canonical_id}' across workspace manifests"
                )
            sink[canonical_id] = WorkspaceAssetRecord(
                asset_type=section,
                asset_id=canonical_id,
                metadata_path=manifest_path,
                payload=dict(item),
            )


__all__ = [
    "WorkspaceAssetLoader",
    "WorkspaceAssetRecord",
    "WorkspaceAssetSnapshot",
    "WorkspaceAssetValidationError",
]
