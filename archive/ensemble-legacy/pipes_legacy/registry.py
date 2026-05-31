"""
Pipe registry for the Chorus runtime.

Owns pipe adapter registration, lookup, and capability metadata.
No knowledge of providers, memory, safety, or any other runtime category.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Mapping

from chorais.pipes.adapter import PipeAdapter, PipeNotFoundError
from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    attach_boundary_metadata,
    construct_registry_entry,
)


@dataclass(slots=True)
class PipeCapabilityContract:
    """Capability contract for one pipe adapter."""

    input_schema: Any = None
    output_schema: Any = None
    supports_streaming: bool = False
    side_effects: list[str] = field(default_factory=list)
    tags: set[str] = field(default_factory=set)


class PipeCapabilityError(TypeError):
    """Raised when pipe capabilities are structurally invalid."""


class PipeMetadataError(ValueError):
    """Raised when pipe metadata extensions are structurally invalid."""


class PipeRegistry(BaseCategoryRegistry[PipeAdapter, PipeCapabilityContract]):
    """Runtime registry for pipe adapters and their capability contracts."""

    category_name: ClassVar[str] = "pipes"
    _entry_category: ClassVar[str] = "pipe"
    _required_metadata_domains: ClassVar[tuple[str, ...]] = (
        "security_contract",
        "provenance_contract",
    )

    def __init__(self) -> None:
        super().__init__()

    def register(
        self,
        name: str,
        pipe: PipeAdapter,
        *,
        capabilities: PipeCapabilityContract | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = "workspace",
        metadata_extensions: dict[str, Any] | None = None,
    ) -> None:
        super().register(
            name,
            pipe,
            capabilities=capabilities,
            metadata_extensions=metadata_extensions,
            boundary=boundary,
            source=source,
            namespace=namespace,
        )

    def register_capabilities(self, name: str, capabilities: PipeCapabilityContract) -> None:
        """Associate capability metadata with a named pipe."""
        self._set_capabilities(name, capabilities)

    def get(self, name: str) -> PipeAdapter:
        try:
            return super().get(name)
        except KeyError as exc:
            raise PipeNotFoundError(name) from exc

    def get_entry(self, name: str) -> RegistryEntry:
        try:
            return super().get_entry(name)
        except KeyError as exc:
            raise PipeNotFoundError(name) from exc

    def get_capabilities(self, name: str) -> PipeCapabilityContract | None:
        """
        Return capability contract for a named pipe.

        Returns None if no contract has been registered.
        """
        cached = self._capabilities.get(name)
        if cached is not None:
            return cached

        entry = self._entries.get(name)
        if entry is not None:
            contract = entry.metadata_extensions.get("capabilities_contract")
            if isinstance(contract, PipeCapabilityContract):
                self._set_capabilities(name, contract)
                return contract
        return None

    def capabilities(self, name: str) -> PipeCapabilityContract | None:
        """Protocol alias for capability lookup."""
        return self.get_capabilities(name)

    def list(self) -> list[str]:
        """Protocol alias for listing registry keys."""
        return self.list_pipes()

    def list_pipes(self) -> list[str]:
        """Return a stable-sorted list of all registered pipe names."""
        return sorted(self._adapters)

    def _build_entry(
        self,
        *,
        name: str,
        adapter: PipeAdapter,
        capabilities: PipeCapabilityContract | None,
        boundary: str,
        source: str,
        namespace: str,
        metadata_extensions: dict[str, Any],
    ) -> RegistryEntry:
        del capabilities
        entry = construct_registry_entry(
            {"name": name, "version": "1.0.0", "adapter": adapter},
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
        # Preserve pipe-specific metadata domains (e.g. runtime/compatibility context)
        # that are not part of the generic boundary metadata projection list.
        entry.metadata_extensions.update(metadata_extensions)
        return entry

    def _validate_capabilities(self, capabilities: PipeCapabilityContract | None) -> None:
        if capabilities is None:
            return
        if not isinstance(capabilities, PipeCapabilityContract):
            raise PipeCapabilityError("Pipe capabilities must be a PipeCapabilityContract")

    def _diagnostic_code(self, short_code: str) -> str:
        """Return category-scoped diagnostic code for pipes (X7Bxx)."""
        return "X7B" + short_code

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        if not isinstance(metadata_extensions, dict):
            raise PipeMetadataError("Pipe metadata_extensions must be a dict")

        for domain in self._required_metadata_domains:
            if domain not in metadata_extensions:
                self.attach_diagnostic(
                    {
                        "code": self._diagnostic_code("01"),
                        "severity": "warning",
                        "boundary": "runtime_registry_registration",
                        "category": self.category_name,
                        "entry_id": "*",
                        "message": f"Missing recommended metadata domain: {domain}",
                        "details": {"domain": domain},
                    }
                )

        for key, value in metadata_extensions.items():
            if not isinstance(key, str):
                raise PipeMetadataError("Pipe metadata keys must be strings")
            if key == "capabilities_contract":
                self._validate_capabilities(value)
                continue
            if not isinstance(value, Mapping) and not hasattr(value, "canonical_payload"):
                raise PipeMetadataError(
                    f"Pipe metadata domain '{key}' must be a mapping or typed contract"
                )

        security = metadata_extensions.get("security_contract")
        if isinstance(security, Mapping):
            if "trust_level" not in security:
                raise PipeMetadataError("security_contract requires trust_level")
        elif security is not None and not hasattr(security, "trust_level"):
            raise PipeMetadataError("security_contract must expose trust_level")


__all__ = [
    "PipeCapabilityContract",
    "PipeCapabilityError",
    "PipeMetadataError",
    "PipeRegistry",
]
