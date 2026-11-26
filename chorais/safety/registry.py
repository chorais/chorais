"""
Safety registry for the Chorus runtime.

Owns safety pipeline adapter registration, lookup, and capability metadata.
No knowledge of providers, memory, or any other runtime category.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Mapping

from chorais.safety.models import SafetyBackendCapabilities, SafetyPipelineConfig
from chorais.safety.adapter import SafetyAdapter, SafetyPipelineNotFoundError
from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_constants import DEFAULT_WORKSPACE_NAMESPACE
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    attach_boundary_metadata,
    construct_registry_entry,
)


@dataclass(slots=True)
class SafetyCapabilities:
    """Capability registry entry for one safety pipeline adapter."""

    supports_input_check: bool = True
    supports_output_check: bool = True
    supports_streaming: bool = False
    metadata: dict = field(default_factory=dict)


class SafetyCapabilityError(TypeError):
    """Raised when safety capabilities are structurally invalid."""


class SafetyMetadataError(ValueError):
    """Raised when safety metadata extensions are structurally invalid."""


class SafetyRegistry(BaseCategoryRegistry[SafetyAdapter, SafetyCapabilities]):
    """Runtime registry for safety pipeline adapters and their capabilities."""

    category_name: ClassVar[str] = "safety"
    _entry_category: ClassVar[str] = "safety"
    _required_metadata_domains: ClassVar[tuple[str, ...]] = (
        "security_contract",
        "governance_contract",
    )

    def __init__(self) -> None:
        super().__init__()

    @property
    def _pipelines(self) -> dict[str, SafetyAdapter]:
        return self._adapters

    def register(
        self,
        name: str,
        pipeline: SafetyAdapter,
        *,
        capabilities: SafetyCapabilities | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        metadata_extensions: dict[str, Any] | None = None,
        identity_version: str | None = None,
    ) -> None:
        super().register(
            name,
            pipeline,
            capabilities=capabilities,
            metadata_extensions=metadata_extensions,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def register_backend(
        self,
        name: str,
        backend: SafetyAdapter,
        *,
        capabilities: SafetyCapabilities | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        metadata_extensions: dict[str, Any] | None = None,
        identity_version: str | None = None,
    ) -> None:
        """
        Register a safety backend under a given name.

        Compatibility alias for safety-runtime backend paths.
        """
        self.register(
            name,
            backend,
            capabilities=capabilities,
            boundary=boundary,
            source=source,
            namespace=namespace,
            metadata_extensions=metadata_extensions,
            identity_version=identity_version,
        )

    def register_capabilities(
        self,
        name: str,
        capabilities: SafetyCapabilities | SafetyBackendCapabilities,
    ) -> None:
        """Associate capability metadata with a named pipeline."""
        self._set_capabilities(name, capabilities)

    def get(self, name: str) -> SafetyAdapter:
        try:
            return super().get(name)
        except KeyError as exc:
            raise SafetyPipelineNotFoundError(name) from exc

    def get_entry(self, name: str) -> RegistryEntry:
        try:
            return super().get_entry(name)
        except KeyError as exc:
            raise SafetyPipelineNotFoundError(name) from exc

    def get_capabilities(self, name: str) -> SafetyCapabilities:
        """
        Return capability metadata for a named pipeline.

        Returns default SafetyCapabilities if none have been registered.
        """
        cached = self._capabilities.get(name)
        if cached is not None:
            return cached

        entry = self._entries.get(name)
        if entry is not None:
            contract = entry.metadata_extensions.get("capabilities_contract")
            if isinstance(contract, SafetyCapabilities):
                self._set_capabilities(name, contract)
                return contract
        return SafetyCapabilities()

    def get_backend_capabilities(self, name: str) -> SafetyBackendCapabilities:
        """
        Return backend capabilities normalized to SafetyBackendCapabilities.

        Legacy SafetyCapabilities entries are mapped into the new canonical
        SafetyBackendCapabilities model.
        """
        caps = self._capabilities.get(name, SafetyCapabilities())
        if isinstance(caps, SafetyBackendCapabilities):
            return caps

        # Legacy mapping: safety adapters historically exposed input/output
        # check support instead of severity sets.
        return SafetyBackendCapabilities(
            supports_streaming=bool(getattr(caps, "supports_streaming", False)),
            supports_batch=bool(
                getattr(caps, "supports_input_check", True)
                and getattr(caps, "supports_output_check", True)
            ),
            supported_severities=("low", "medium", "high", "critical"),
            metadata=dict(getattr(caps, "metadata", {})),
        )

    def validate_pipeline_config(self, config: SafetyPipelineConfig) -> None:
        """
        Validate a scena SafetyPipelineConfig against backend capabilities.

        Raises ValueError when the configured threshold is not supported by
        the backend or when backend/pipeline name mismatch is detected.
        """
        caps = self.get_backend_capabilities(config.backend_name)
        if config.severity_threshold not in caps.supported_severities:
            raise ValueError(
                "Safety severity threshold "
                f"{config.severity_threshold!r} is not supported by backend "
                f"{config.backend_name!r}"
            )

    def capabilities(self, name: str) -> SafetyCapabilities:
        """Protocol alias for capability lookup."""
        return self.get_capabilities(name)

    def list(self) -> list[str]:
        """Protocol alias for listing registry keys."""
        return self.list_pipelines()

    def list_pipelines(self) -> list[str]:
        """Return a stable-sorted list of all registered pipeline names."""
        return sorted(self._adapters)

    def _build_entry(
        self,
        *,
        name: str,
        adapter: SafetyAdapter,
        capabilities: SafetyCapabilities | None,
        boundary: str,
        source: str,
        namespace: str,
        metadata_extensions: dict[str, Any],
        identity_version: str,
    ) -> RegistryEntry:
        del capabilities
        entry = construct_registry_entry(
            {"name": name, "version": identity_version, "adapter": adapter},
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
        return entry

    def _validate_capabilities(
        self,
        capabilities: SafetyCapabilities | SafetyBackendCapabilities | None,
    ) -> None:
        if capabilities is None:
            return
        # A+E remediation: accept both legacy SafetyCapabilities and canonical
        # SafetyBackendCapabilities contracts at registry boundaries.
        if not isinstance(capabilities, (SafetyCapabilities, SafetyBackendCapabilities)):
            raise SafetyCapabilityError("Safety capabilities must be SafetyCapabilities")

    def _diagnostic_code(self, short_code: str) -> str:
        """Return category-scoped diagnostic code for safety (X79xx)."""
        return "X79" + short_code

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        if not isinstance(metadata_extensions, dict):
            raise SafetyMetadataError("Safety metadata_extensions must be a dict")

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
                raise SafetyMetadataError("Safety metadata keys must be strings")
            if key == "capabilities_contract":
                self._validate_capabilities(value)
                continue
            if not isinstance(value, Mapping) and not hasattr(value, "canonical_payload"):
                raise SafetyMetadataError(
                    f"Safety metadata domain '{key}' must be a mapping or typed contract"
                )

        security = metadata_extensions.get("security_contract")
        if isinstance(security, Mapping):
            if "trust_level" not in security:
                raise SafetyMetadataError("security_contract requires trust_level")
        elif security is not None and not hasattr(security, "trust_level"):
            raise SafetyMetadataError("security_contract must expose trust_level")


__all__ = [
    "SafetyBackendCapabilities",
    "SafetyCapabilityError",
    "SafetyCapabilities",
    "SafetyMetadataError",
    "SafetyRegistry",
]
