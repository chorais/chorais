"""Workspace-scoped structural registry.

Stores workspace entries as canonical RegistryEntry objects while preserving
their source category in metadata_extensions["workspace_category"].
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, ClassVar, Mapping

from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_constants import DEFAULT_WORKSPACE_NAMESPACE
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    attach_boundary_metadata,
    construct_registry_entry,
)


@dataclass(slots=True)
class WorkspaceStoredAdapter:
    """Adapter envelope for workspace entries.

    Holds the original entry category and the adapter/payload object.
    """

    workspace_category: str
    adapter: Any


class WorkspaceEntryNotFoundError(KeyError):
    """Raised when a workspace entry is not present."""

    def __init__(self, name: str) -> None:
        self.name = name
        super().__init__(f"Workspace entry '{name}' is not registered")


class WorkspaceMetadataError(ValueError):
    """Raised when workspace metadata extensions are structurally invalid."""


class WorkspaceRegistry(BaseCategoryRegistry[Any, Any]):
    """Structural registry for workspace-scoped entries across categories."""

    category_name: ClassVar[str] = "workspace"
    _entry_category: ClassVar[str] = "governor"
    _required_metadata_domains: ClassVar[tuple[str, ...]] = (
        "governance_contract",
        "security_contract",
        "provenance_contract",
        "federation_contract",
        "precedence_contract",
    )

    _allowed_workspace_categories: ClassVar[set[str]] = {
        "personas",
        "clusters",
        "pipes",
        "providers",
        "scena_templates",
        "assemblies",
        "memory",
        "safety",
        "ingress",
        "governors",
    }

    def register(
        self,
        name: str,
        adapter: Any,
        *,
        capabilities: Any | None = None,
        metadata_extensions: dict[str, Any] | None = None,
        workspace_category: str,
        boundary: str = "workspace_registry_registration",
        source: str = "workspace_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        identity_version: str | None = None,
    ) -> None:
        metadata = dict(metadata_extensions or {})
        metadata.setdefault("workspace_category", workspace_category)
        super().register(
            name,
            adapter,
            capabilities=capabilities,
            metadata_extensions=metadata,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def get(self, name: str) -> Any:
        try:
            return super().get(name)
        except KeyError as exc:
            raise WorkspaceEntryNotFoundError(name) from exc

    def get_entry(self, name: str) -> RegistryEntry:
        try:
            return super().get_entry(name)
        except KeyError as exc:
            raise WorkspaceEntryNotFoundError(name) from exc

    def list(self) -> list[str]:
        return sorted(self._adapters)

    def capabilities(self, name: str) -> Any | None:
        cached = self._capabilities.get(name)
        if cached is not None:
            return cached
        entry = self._entries.get(name)
        if entry is not None:
            return entry.metadata_extensions.get("capabilities_contract")
        return None

    def list_assets(self, workspace_category: str | None = None) -> list[dict[str, Any]]:
        """Return deterministic workspace asset metadata for hub/CLI/LSP views."""

        category_filter = workspace_category.strip().lower() if workspace_category else None
        assets: list[dict[str, Any]] = []
        for entry in self.iter_entries():
            metadata = dict(entry.metadata_extensions)
            category = str(metadata.get("workspace_category", "")).strip().lower()
            if category_filter and category != category_filter:
                continue
            assets.append(
                {
                    "id": entry.id,
                    "category": category,
                    "namespace": entry.namespace,
                    "version": str(entry.version),
                    "source": metadata.get("provenance_contract", {}).get("source_uri"),
                }
            )
        assets.sort(key=lambda item: (str(item["category"]), str(item["id"])))
        return assets

    def snapshot(self) -> dict[str, list[str]]:
        """Return deterministic grouped workspace asset ids."""

        grouped: dict[str, list[str]] = {}
        for asset in self.list_assets():
            category = str(asset["category"])
            grouped.setdefault(category, []).append(str(asset["id"]))
        for key in grouped:
            grouped[key].sort()
        return dict(sorted(grouped.items(), key=lambda item: item[0]))

    def _declared_identity_version(
        self,
        *,
        name: str,
        adapter: Any,
        metadata_extensions: dict[str, Any],
    ) -> str | None:
        """Workspace assets declare their version through heterogeneous
        declaration content; the first non-empty declared source wins."""
        del name, adapter
        for candidate in (
            metadata_extensions.get("version"),
            (metadata_extensions.get("pipe_contract") or {}).get("version")
            if isinstance(metadata_extensions.get("pipe_contract"), dict)
            else None,
            metadata_extensions.get("chain_version"),
        ):
            text = str(candidate or "").strip()
            if text:
                return text
        return None

    def _build_entry(
        self,
        *,
        name: str,
        adapter: Any,
        capabilities: Any | None,
        metadata_extensions: dict[str, Any],
        boundary: str,
        source: str,
        namespace: str,
        identity_version: str,
    ) -> RegistryEntry:
        del capabilities
        workspace_category = str(metadata_extensions.get("workspace_category", "workspace")).strip().lower()
        entry = construct_registry_entry(
            {
                "name": name,
                "version": identity_version,
                "adapter": WorkspaceStoredAdapter(
                    workspace_category=workspace_category,
                    adapter=adapter,
                ),
            },
            BoundaryContext(
                boundary=boundary,
                category=self._entry_category,
                namespace=namespace,
                entry_id=name,
                source=source,
                metadata=metadata_extensions,
            ),
        )
        entry = attach_boundary_metadata(
            entry,
            BoundaryContext(
                boundary=boundary,
                category=self._entry_category,
                namespace=namespace,
                entry_id=name,
                source=source,
                metadata=metadata_extensions,
            ),
        )
        entry.metadata_extensions.update(metadata_extensions)
        return entry

    def _validate_capabilities(self, capabilities: Any | None) -> None:
        del capabilities

    def _diagnostic_code(self, short_code: str) -> str:
        return "X7W" + short_code

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        if not isinstance(metadata_extensions, dict):
            raise WorkspaceMetadataError("Workspace metadata_extensions must be a dict")

        for domain in self._required_metadata_domains:
            if domain not in metadata_extensions:
                self.attach_diagnostic(
                    {
                        "code": self._diagnostic_code("01"),
                        "severity": "warning",
                        "boundary": "workspace_registry_registration",
                        "category": self.category_name,
                        "entry_id": "*",
                        "message": f"Missing required workspace metadata domain: {domain}",
                        "details": {"domain": domain},
                    }
                )

        category = str(metadata_extensions.get("workspace_category", "")).strip().lower()
        if not category:
            raise WorkspaceMetadataError("workspace_category is required")
        if category not in self._allowed_workspace_categories:
            raise WorkspaceMetadataError(
                f"workspace_category '{category}' is not allowed"
            )

        security = metadata_extensions.get("security_contract")
        if isinstance(security, Mapping):
            if "trust_level" not in security:
                raise WorkspaceMetadataError("security_contract requires trust_level")
        elif security is not None and not hasattr(security, "trust_level"):
            raise WorkspaceMetadataError("security_contract must expose trust_level")


__all__ = [
    "WorkspaceEntryNotFoundError",
    "WorkspaceMetadataError",
    "WorkspaceRegistry",
    "WorkspaceStoredAdapter",
]
