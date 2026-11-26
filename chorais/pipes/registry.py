"""
Pipe registry for the Chorus runtime.

Owns pipe adapter registration, lookup, and capability metadata.
No knowledge of providers, memory, safety, or any other runtime category.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Mapping

from chorais.core_identity import (
    build_identity_contract,
    compute_identity_hash,
    normalize_protection_contract,
)
from chorais.pipes.adapters import PIPES_PACK_V1_ADAPTERS
from chorais.pipes.adapter import PipeAdapter, PipeNotFoundError
from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_constants import DEFAULT_WORKSPACE_NAMESPACE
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


# Declared Built-In Behaviour (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §5 A3-B,
# CODIFIED): the estate-supplied Pipes Pack v1 carries a declared pack version
# where no external per-member version carrier exists. The pack registration
# function is the declaration surface: it implies ``@1.0`` for every member and
# stamps the same declared version into each member's pipe_contract.
PIPES_PACK_V1_VERSION = "1.0"


class PipeRegistry(BaseCategoryRegistry[PipeAdapter, PipeCapabilityContract]):
    """Runtime registry for pipe adapters and their capability contracts."""

    category_name: ClassVar[str] = "pipes"
    _entry_category: ClassVar[str] = "pipe"
    _required_metadata_domains: ClassVar[tuple[str, ...]] = (
        "security_contract",
        "provenance_contract",
    )
    _PROTECTED_CORE_PIPES: ClassVar[frozenset[str]] = frozenset({"sanitize", "extract"})
    _PIPES_PACK_V1: ClassVar[tuple[str, ...]] = (
        "sanitize",
        "extract",
        "transform",
        "route",
        "aggregate",
        "emit",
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
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        metadata_extensions: dict[str, Any] | None = None,
        identity_version: str | None = None,
    ) -> None:
        super().register(
            name,
            pipe,
            capabilities=capabilities,
            metadata_extensions=metadata_extensions,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def _declared_identity_version(
        self,
        *,
        name: str,
        adapter: PipeAdapter,
        metadata_extensions: dict[str, Any],
    ) -> str | None:
        del name, adapter
        pipe_contract = metadata_extensions.get("pipe_contract")
        if isinstance(pipe_contract, Mapping):
            text = str(pipe_contract.get("version") or "").strip()
            if text:
                return text
        return None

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

    def register_pipes_pack_v1(
        self,
        *,
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
    ) -> None:
        """Register X.13.3 Pipes Pack v1 canonical entries.

        Canonical IDs are registered as ``<name>@1.0`` and include deterministic
        metadata schema, execution/governance contract references, compatibility
        contract defaults, and protected-core precedence posture.
        """
        for canonical_name in self._PIPES_PACK_V1:
            adapter_cls = PIPES_PACK_V1_ADAPTERS[canonical_name]
            registry_name = f"{canonical_name}@{PIPES_PACK_V1_VERSION}"
            if registry_name in self._entries:
                continue
            metadata_extensions = self._pack_v1_metadata(canonical_name=canonical_name)
            capabilities = self._pack_v1_capabilities(canonical_name=canonical_name)
            self.register(
                registry_name,
                adapter_cls(),
                capabilities=capabilities,
                source=source,
                namespace=namespace,
                metadata_extensions=metadata_extensions,
            )
            entry = self.get_entry(registry_name)
            canonical_identity = build_identity_contract(
                category=self.category_name,
                name=registry_name,
                namespace=entry.namespace,
                adapter=entry.adapter_config.get("adapter"),
                metadata_extensions=entry.metadata_extensions,
            )
            canonical_identity["hash"] = compute_identity_hash(canonical_identity.get("payload", {}))
            entry.metadata_extensions["identity_contract"] = canonical_identity
            self._metadata_extensions[registry_name] = entry.metadata_extensions

    def _pack_v1_metadata(self, *, canonical_name: str) -> dict[str, Any]:
        protected_core = canonical_name in self._PROTECTED_CORE_PIPES
        precedence_rank = 0 if protected_core else 100
        protection_class = "protected_core" if protected_core else "overrideable"
        return {
            "pipe_contract": {
                "category": "pipe",
                "name": canonical_name,
                "version": PIPES_PACK_V1_VERSION,
                "metadata_schema_ref": "docs/design/capabilities/pipes/contracts/pipe-metadata-schema.md",
                "execution_contract_ref": "docs/design/capabilities/pipes/contracts/pipe-execution-contract.md",
                "governance_contract_ref": "docs/design/capabilities/pipes/contracts/pipe-governance-contract.md",
            },
            "protection_contract": {"class": protection_class},
            "precedence_contract": {
                "layer": "stdlib_default",
                "source_type": "runtime",
                "overlay_depth": 0,
                "precedence_policy": "authoritative",
                "precedence_rank": precedence_rank,
                "protected_core_dominance": bool(protected_core),
            },
            "compatibility_contract": {
                "compatibility_level": "stable",
                "compatibility_override": None,
                "compatibility_evaluator_inputs": {
                    "category": "pipe",
                    "canonical_name": canonical_name,
                    "version": "1.0",
                },
            },
            "security_contract": {
                "trust_level": "authorized",
                "posture": "open",
                "policy_version": "1.0",
            },
            "federation_contract": {
                "source_type": "runtime",
                "source_id": f"pipes-pack-v1:{canonical_name}@1.0",
                "source_uri": f"runtime://pipes/{canonical_name}@1.0",
                "trust_level": "local",
                "federation_boundary": "local",
                "conflict_policy": "local-default",
            },
            "provenance_contract": {
                "source_type": "runtime",
                "source_id": "x13.3.pipes-pack-v1",
                "source_uri": "runtime://x13.3/pipes-pack-v1",
            },
        }

    @staticmethod
    def _pack_v1_capabilities(*, canonical_name: str) -> PipeCapabilityContract:
        tags = {canonical_name}
        side_effects: list[str] = []
        if canonical_name == "emit":
            side_effects = ["io:emit"]
        return PipeCapabilityContract(
            input_schema={"type": "any"},
            output_schema={"type": "any"},
            supports_streaming=False,
            side_effects=side_effects,
            tags=tags,
        )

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

        pipe_contract = metadata_extensions.get("pipe_contract")
        if pipe_contract is not None:
            if not isinstance(pipe_contract, Mapping):
                raise PipeMetadataError("pipe_contract must be a mapping")
            if str(pipe_contract.get("category") or "").strip().lower() != "pipe":
                raise PipeMetadataError("pipe_contract.category must be 'pipe'")
            contract_version = str(pipe_contract.get("version") or "").strip()
            if not contract_version:
                raise PipeMetadataError("pipe_contract.version must be set")

        compatibility = metadata_extensions.get("compatibility_contract")
        if compatibility is not None and not isinstance(compatibility, Mapping):
            raise PipeMetadataError("compatibility_contract must be a mapping")

        protection = normalize_protection_contract(metadata_extensions.get("protection_contract"))
        if protection:
            klass = str(protection.get("class") or "").strip().lower()
            if klass == "protected_core":
                precedence = metadata_extensions.get("precedence_contract")
                if not isinstance(precedence, Mapping):
                    metadata_extensions["precedence_contract"] = {
                        "layer": "runtime_registry_hub",
                        "source_type": "runtime",
                        "overlay_depth": 0,
                        "precedence_policy": "authoritative",
                        "precedence_rank": 0,
                        "protected_core_dominance": True,
                    }
                    precedence = metadata_extensions.get("precedence_contract")
                if str(precedence.get("precedence_policy") or "").strip().lower() != "authoritative":
                    metadata_extensions["precedence_contract"] = {
                        **dict(precedence),
                        "precedence_policy": "authoritative",
                        "protected_core_dominance": True,
                    }


__all__ = [
    "PipeCapabilityContract",
    "PipeCapabilityError",
    "PipeMetadataError",
    "PipeRegistry",
]
