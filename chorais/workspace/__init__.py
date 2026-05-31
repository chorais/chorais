"""Workspace registry package.

Provides canonical workspace-scoped registry storage as RegistryEntry objects.
"""

from chorais.workspace.registry import (
    WorkspaceEntryNotFoundError,
    WorkspaceMetadataError,
    WorkspaceRegistry,
)

__all__ = [
    "WorkspaceEntryNotFoundError",
    "WorkspaceMetadataError",
    "WorkspaceRegistry",
]
