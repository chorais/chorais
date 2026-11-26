from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any, ClassVar, Mapping

from chorais.provider.backend.interface import (
    ProviderBackend,
    assert_provider_backend_conformance,
)
from chorais.providers.adapter import ProviderNotFoundError
from chorais.providers.models import ProviderBackendCapabilities
from chorais.registry.base_registry import (
    BaseCategoryRegistry,
    configuration_requirement_missing,
    parse_configuration_requirements,
    undeclared_configuration_values,
)
from chorais.registry_constants import DEFAULT_WORKSPACE_NAMESPACE
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    _extract_adapter_config,
    attach_boundary_metadata,
    construct_registry_entry,
)
if TYPE_CHECKING:
    from chorais.runtime.orchestration.identity_governance import (
        BehavioralProfile,
        CompatibilityDeclaration,
        CompatibilityProfile,
        EthicalProfile,
        ForensicsProfile,
        GovernanceProfile,
        LifecycleGovernanceProfile,
    )


ProviderCapabilities = ProviderBackendCapabilities


@dataclass(slots=True)
class ProviderMetadataExtension:
    """Posture compatibility metadata stored alongside provider backends."""

    posture: str = "chorais@1.0.0"
    governance: GovernanceProfile | None = None
    behavioral: BehavioralProfile | None = None
    lifecycle_governance: LifecycleGovernanceProfile | None = None
    forensics: ForensicsProfile | None = None
    ethics: EthicalProfile | None = None
    compatibility_profile: CompatibilityProfile | None = None
    compatibility: CompatibilityDeclaration | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


class ProviderCapabilityError(TypeError):
    """Raised when provider capabilities are structurally invalid."""


class ProviderMetadataError(ValueError):
    """Raised when provider metadata extensions are structurally invalid."""


class ProviderRegistry(BaseCategoryRegistry[ProviderBackend, ProviderBackendCapabilities]):
    """Runtime registry for provider backends and their capabilities."""

    category_name: ClassVar[str] = "providers"
    _entry_category: ClassVar[str] = "provider"
    _required_metadata_domains: ClassVar[tuple[str, ...]] = (
        "version_contract",
        "security_contract",
        "provenance_contract",
        "federation_contract",
        "governance_contract",
    )

    def __init__(self) -> None:
        super().__init__()
        self._provider_metadata_extensions: dict[str, ProviderMetadataExtension] = {}

    def register(
        self,
        name: str,
        adapter: ProviderBackend,
        *,
        capabilities: ProviderBackendCapabilities | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        metadata_extensions: dict[str, Any] | None = None,
        identity_version: str | None = None,
    ) -> None:
        projected = capabilities
        if projected is None:
            projected = self._project_capabilities_from_adapter(adapter)
        super().register(
            name,
            adapter,
            capabilities=projected,
            metadata_extensions=metadata_extensions,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def register_backend(
        self,
        name: str,
        backend: ProviderBackend,
        *,
        capabilities: ProviderBackendCapabilities | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        metadata_extensions: dict[str, Any] | None = None,
        identity_version: str | None = None,
    ) -> None:
        """Alias for register() to support backend-oriented runtime paths."""
        assert_provider_backend_conformance(backend)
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

    def register_llm_backend(
        self,
        name: str,
        backend: ProviderBackend,
        *,
        capabilities: ProviderBackendCapabilities | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        metadata_extensions: dict[str, Any] | None = None,
        identity_version: str | None = None,
    ) -> None:
        projected = capabilities or self._project_capabilities_from_adapter(backend) or ProviderBackendCapabilities()
        llm_caps = self._with_backend_kind(projected, "llm")
        self.register_backend(
            name,
            backend,
            capabilities=llm_caps,
            boundary=boundary,
            source=source,
            namespace=namespace,
            metadata_extensions=metadata_extensions,
            identity_version=identity_version,
        )

    def register_embeddings_backend(
        self,
        name: str,
        backend: ProviderBackend,
        *,
        capabilities: ProviderBackendCapabilities | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        metadata_extensions: dict[str, Any] | None = None,
        identity_version: str | None = None,
    ) -> None:
        projected = capabilities or self._project_capabilities_from_adapter(backend) or ProviderBackendCapabilities()
        embedding_caps = self._with_backend_kind(projected, "embeddings")
        self.register_backend(
            name,
            backend,
            capabilities=embedding_caps,
            boundary=boundary,
            source=source,
            namespace=namespace,
            metadata_extensions=metadata_extensions,
            identity_version=identity_version,
        )

    def select_backend(self, name: str, *, backend_kind: str | None = None) -> ProviderBackend:
        backend = self.get(name)
        if backend_kind is None:
            return backend
        normalized = str(backend_kind).strip().lower()
        capability_kind = self.backend_kind(name)
        if capability_kind != normalized:
            raise ProviderNotFoundError(name)
        return backend

    def backend_kind(self, name: str) -> str:
        caps = self.get_capabilities(name)
        metadata = dict(getattr(caps, "metadata", {}) or {})
        return str(metadata.get("backend_kind", "llm")).strip().lower() or "llm"

    def list_backend_names(self, *, backend_kind: str | None = None) -> list[str]:
        names = self.list_providers()
        if backend_kind is None:
            return names
        normalized = str(backend_kind).strip().lower()
        return [name for name in names if self.backend_kind(name) == normalized]

    def register_capabilities(
        self, name: str, capabilities: ProviderBackendCapabilities
    ) -> None:
        self._set_capabilities(name, capabilities)

    def get(self, name: str) -> ProviderBackend:
        try:
            return super().get(name)
        except KeyError as exc:
            raise ProviderNotFoundError(name) from exc

    def get_entry(self, name: str) -> RegistryEntry:
        try:
            return super().get_entry(name)
        except KeyError as exc:
            raise ProviderNotFoundError(name) from exc

    def get_capabilities(self, name: str) -> ProviderBackendCapabilities:
        cached = self._capabilities.get(name)
        if cached is not None:
            return cached

        entry = self._entries.get(name)
        if entry is not None:
            contract = entry.metadata_extensions.get("capabilities_contract")
            if isinstance(contract, ProviderBackendCapabilities):
                self._set_capabilities(name, contract)
                return contract

        adapter = self._adapters.get(name)
        if adapter is None:
            return ProviderBackendCapabilities()

        projected = self._project_capabilities_from_adapter(adapter)
        if projected is not None:
            self._set_capabilities(name, projected)
            return projected
        return ProviderBackendCapabilities()

    def capabilities(self, name: str) -> ProviderBackendCapabilities:
        """Protocol alias for capability lookup."""
        return self.get_capabilities(name)

    def list(self) -> list[str]:
        """Protocol alias for listing registry keys."""
        return self.list_providers()

    def list_providers(self) -> list[str]:
        """Return a stable-sorted list of all registered provider names."""
        return sorted(self._adapters)

    def register_metadata_extension(self, name: str, extension: ProviderMetadataExtension) -> None:
        self._provider_metadata_extensions[name] = extension

    def get_metadata_extension(self, name: str) -> ProviderMetadataExtension | None:
        return self._provider_metadata_extensions.get(name)

    def _build_entry(
        self,
        *,
        name: str,
        adapter: ProviderBackend,
        capabilities: ProviderBackendCapabilities | None,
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

    def _validate_capabilities(self, capabilities: ProviderBackendCapabilities | None) -> None:
        if capabilities is None:
            return
        if not isinstance(capabilities, ProviderBackendCapabilities):
            raise ProviderCapabilityError(
                "Provider capabilities must be ProviderBackendCapabilities"
            )

    def _diagnostic_code(self, short_code: str) -> str:
        """Return category-scoped diagnostic code for providers (X74xx)."""
        return "X74" + short_code

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        if not isinstance(metadata_extensions, dict):
            raise ProviderMetadataError("Provider metadata_extensions must be a dict")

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
                raise ProviderMetadataError("Provider metadata keys must be strings")
            if key == "capabilities_contract":
                self._validate_capabilities(value)
                continue
            if not isinstance(value, Mapping) and not hasattr(value, "canonical_payload"):
                raise ProviderMetadataError(
                    f"Provider metadata domain '{key}' must be a mapping or typed contract"
                )

        security = metadata_extensions.get("security_contract")
        if isinstance(security, Mapping):
            if "trust_level" not in security:
                raise ProviderMetadataError("security_contract requires trust_level")
        elif security is not None and not hasattr(security, "trust_level"):
            raise ProviderMetadataError("security_contract must expose trust_level")

        governance = metadata_extensions.get("governance_contract")
        if isinstance(governance, Mapping):
            missing = [field for field in ("risk_class", "impact_class") if field not in governance]
            if missing:
                raise ProviderMetadataError(
                    "governance_contract missing required fields: " + ", ".join(missing)
                )
        elif governance is not None:
            missing = [field for field in ("risk_class", "impact_class") if not hasattr(governance, field)]
            if missing:
                raise ProviderMetadataError(
                    "governance_contract missing required attributes: " + ", ".join(missing)
                )

    def _validate_configuration_requirements(
        self,
        *,
        name: str,
        adapter: ProviderBackend,
        metadata_extensions: dict[str, Any],
    ) -> None:
        """FC-003B G-1: admission validation of declared configuration.

        Provider owns requirements (declaration content); the deployment owns
        supplied values. Required values absent from the adapter's own
        configuration snapshot reject registration. Undeclared supplied values
        produce a warning diagnostic. The admission outcome is recorded as a
        redacted metadata domain: key names and status only, never values.
        """
        requirements = metadata_extensions.get("configuration_requirements")
        if requirements is None:
            return
        required, optional = parse_configuration_requirements(
            requirements, error_factory=ProviderMetadataError
        )
        adapter_config = _extract_adapter_config(adapter)
        missing = sorted(
            key for key in required if configuration_requirement_missing(adapter_config, key)
        )
        if missing:
            raise ProviderMetadataError(
                f"provider '{name}' configuration requirements unsatisfied: "
                "missing required values: " + ", ".join(missing)
            )
        undeclared = undeclared_configuration_values(adapter_config, required, optional)
        if undeclared:
            self.attach_diagnostic(
                {
                    "code": self._diagnostic_code("02"),
                    "severity": "warning",
                    "boundary": "runtime_registry_registration",
                    "category": self.category_name,
                    "entry_id": name,
                    "message": (
                        f"provider '{name}' supplied undeclared configuration values"
                    ),
                    "details": {"keys": undeclared},
                }
            )
        metadata_extensions["configuration_admission"] = {
            "status": "admitted_with_warnings" if undeclared else "admitted",
            "required_declared": list(required),
            "optional_declared": list(optional),
            "required_satisfied": list(required),
            "missing_required": [],
            "undeclared_values": undeclared,
            "redacted": True,
        }

    @staticmethod
    def _project_capabilities_from_adapter(
        adapter: ProviderBackend,
    ) -> ProviderBackendCapabilities | None:
        """Explicit capability projector for ProviderBackend adapters."""
        if hasattr(adapter, "capabilities") and callable(adapter.capabilities):
            try:
                caps = adapter.capabilities()
            except Exception:
                caps = None
            if isinstance(caps, ProviderBackendCapabilities):
                return caps

        adapter_capabilities = getattr(adapter, "capabilities", None)
        if isinstance(adapter_capabilities, ProviderBackendCapabilities):
            return adapter_capabilities
        if isinstance(adapter_capabilities, dict):
            return ProviderBackendCapabilities(**_capability_fields(adapter_capabilities))

        adapter_metadata = getattr(adapter, "metadata", None)
        if isinstance(adapter_metadata, dict):
            return ProviderBackendCapabilities(**_capability_fields(adapter_metadata))
        return None

    @staticmethod
    def _with_backend_kind(
        capabilities: ProviderBackendCapabilities,
        backend_kind: str,
    ) -> ProviderBackendCapabilities:
        metadata = dict(getattr(capabilities, "metadata", {}) or {})
        metadata["backend_kind"] = str(backend_kind).strip().lower()
        return ProviderBackendCapabilities(
            supports_streaming=bool(getattr(capabilities, "supports_streaming", False)),
            supports_batch=bool(getattr(capabilities, "supports_batch", False)),
            supported_models=tuple(getattr(capabilities, "supported_models", tuple())),
            metadata=metadata,
            supports_tools=bool(getattr(capabilities, "supports_tools", False)),
            supports_vision=bool(getattr(capabilities, "supports_vision", False)),
        )


__all__ = [
    "ProviderCapabilityError",
    "ProviderCapabilities",
    "ProviderMetadataError",
    "ProviderMetadataExtension",
    "ProviderRegistry",
]


def _capability_fields(metadata: dict[str, Any]) -> dict[str, Any]:
    return {
        "supports_streaming": bool(metadata.get("supports_streaming", False)),
        "supports_batch": bool(metadata.get("supports_batch", False)),
        "supported_models": tuple(
            item
            for item in metadata.get("supported_models", [])
            if isinstance(item, str) and item
        )
        if isinstance(metadata.get("supported_models"), (list, tuple))
        else tuple(),
        "supports_tools": bool(metadata.get("supports_tools", False)),
        "supports_vision": bool(metadata.get("supports_vision", False)),
        "metadata": dict(metadata.get("metadata", {}))
        if isinstance(metadata.get("metadata"), dict)
        else {},
    }
