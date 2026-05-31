from __future__ import annotations

from abc import ABC, abstractmethod
import copy
from typing import Any, ClassVar, Generic, Mapping, TypeVar

from chorais.core_identity import (
    PROTECTION_PROTECTED_CORE,
    build_identity_contract,
    compute_identity_hash,
    normalize_protection_contract,
    protection_class_for_entry,
    split_name_and_version,
    validate_declared_identity_hash,
)
from chorais.registry_entry_boundary_adapter import (
    BoundaryDiagnostic,
    DiagnosticSeverity,
    RegistryEntry,
    validate_registry_entry,
)

AdapterT = TypeVar("AdapterT")
CapabilityT = TypeVar("CapabilityT")


class BaseCategoryRegistry(Generic[AdapterT, CapabilityT], ABC):
    """Shared mechanical substrate for runtime category registries.

    Subclasses own all category semantics via abstract hooks.
    """

    category_name: ClassVar[str]
    _METADATA_KEY_ALIASES: ClassVar[dict[str, str]] = {
        "security_metadata": "security_contract",
        # A+E remediation: preserve canonical governance domain when legacy
        # side-channel metadata is provided by older registration paths.
        "governance_metadata": "governance_contract",
        "provenance_metadata": "provenance_contract",
        "federation_metadata": "federation_contract",
        "precedence_metadata": "precedence_contract",
        "shim_metadata": "shim_contract",
        "capabilities_metadata": "capabilities_contract",
    }

    def __init__(self) -> None:
        self._entries: dict[str, RegistryEntry] = {}
        self._adapters: dict[str, AdapterT] = {}
        self._capabilities: dict[str, CapabilityT] = {}
        self._metadata_extensions: dict[str, dict[str, Any]] = {}
        self.boundary_diagnostics: list[BoundaryDiagnostic] = []

    def register(
        self,
        name: str,
        adapter: AdapterT,
        *,
        capabilities: CapabilityT | None = None,
        metadata_extensions: dict[str, Any] | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = "workspace",
    ) -> None:
        self._validate_capabilities(capabilities)

        metadata_snapshot = self._normalize_metadata_extensions(
            copy.deepcopy(metadata_extensions or {})
        )
        self._apply_protection_defaults(name=name, metadata_extensions=metadata_snapshot)
        self._enforce_registration_guards(
            name=name,
            adapter=adapter,
            metadata_extensions=metadata_snapshot,
            source=source,
            namespace=namespace,
        )
        if capabilities is not None:
            metadata_snapshot["capabilities_contract"] = capabilities
        identity_contract = build_identity_contract(
            category=self.category_name,
            name=name,
            namespace=namespace,
            adapter=adapter,
            metadata_extensions=metadata_snapshot,
        )
        identity_contract["hash"] = compute_identity_hash(identity_contract.get("payload", {}))
        metadata_snapshot["identity_contract"] = identity_contract
        self._validate_metadata_extensions(metadata_snapshot)

        entry = self._build_entry(
            name=name,
            adapter=adapter,
            capabilities=capabilities,
            metadata_extensions=metadata_snapshot,
            boundary=boundary,
            source=source,
            namespace=namespace,
        )

        self._entries[name] = entry
        self._adapters[name] = adapter
        if capabilities is not None:
            self._set_capabilities(name, capabilities)
        # Keep `_metadata_extensions` as a read-through backing store for the
        # canonical per-entry metadata dictionary.
        self._metadata_extensions[name] = entry.metadata_extensions

        # Emit authoritative validation diagnostics for the registered entry.
        for diag in validate_registry_entry(entry):
            self.attach_diagnostic(diag)

    def get(self, name: str) -> AdapterT:
        return self._adapters[name]

    def get_entry(self, name: str) -> RegistryEntry:
        return self._entries[name]

    def iter_entries(self) -> list[RegistryEntry]:
        return list(self._entries.values())

    def get_metadata_extensions(self, name: str) -> dict[str, Any]:
        return self._metadata_extensions[name]

    def get_capabilities(self, name: str) -> CapabilityT | None:
        return self._capabilities.get(name)

    def _set_capabilities(self, name: str, capabilities: CapabilityT) -> None:
        self._validate_capabilities(capabilities)
        self._capabilities[name] = capabilities
        entry = self._entries.get(name)
        if entry is not None:
            entry.metadata_extensions["capabilities_contract"] = capabilities

    def attach_diagnostic(self, diagnostic: BoundaryDiagnostic | dict[str, Any]) -> None:
        """Attach a diagnostic to this registry's canonical diagnostic list.

        Accepts either a typed ``BoundaryDiagnostic`` (preferred) or a plain
        dict (legacy path — converted to ``BoundaryDiagnostic`` on arrival).
        The list is kept sorted by (code, entry_id, message) after each insert.
        """
        if isinstance(diagnostic, BoundaryDiagnostic):
            typed = diagnostic
        else:
            # Legacy dict path: convert to canonical typed record.
            typed = BoundaryDiagnostic(
                code=str(diagnostic.get("code", "registry.normalization.unknown")),
                severity=str(diagnostic.get("severity", DiagnosticSeverity.WARNING)),
                boundary=str(diagnostic.get("boundary", "runtime_registry_registration")),
                category=str(diagnostic.get("category", self.category_name)),
                entry_id=str(diagnostic.get("entry_id", "")),
                message=str(diagnostic.get("message", "")),
                details=dict(diagnostic.get("details", {}))
                if isinstance(diagnostic.get("details", {}), Mapping)
                else {},
            )
        self.boundary_diagnostics.append(typed)
        self.boundary_diagnostics.sort(
            key=lambda d: (d.code, d.entry_id, d.message)
        )

    @abstractmethod
    def _build_entry(
        self,
        *,
        name: str,
        adapter: AdapterT,
        capabilities: CapabilityT | None,
        metadata_extensions: dict[str, Any],
        boundary: str,
        source: str,
        namespace: str,
    ) -> RegistryEntry:
        """Construct a category-specific canonical RegistryEntry."""

    @abstractmethod
    def _validate_capabilities(self, capabilities: CapabilityT | None) -> None:
        """Validate category-specific capability contract."""

    @abstractmethod
    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        """Validate category-specific metadata requirements."""

    @abstractmethod
    def _diagnostic_code(self, short_code: str) -> str:
        """Return the category-scoped diagnostic code for the given short code.

        Each subclass must prefix with its own X7xxx code space, e.g.::

            ProviderRegistry  → "X74" + short_code
            PersonaRegistry   → "X75" + short_code
            ClusterRegistry   → "X76" + short_code
            SafetyRegistry    → "X79" + short_code
            MemoryRegistry    → "X7A" + short_code
        """

    @classmethod
    def _normalize_metadata_extensions(
        cls,
        metadata_extensions: dict[str, Any],
    ) -> dict[str, Any]:
        normalized = dict(metadata_extensions)
        for legacy_key, canonical_key in cls._METADATA_KEY_ALIASES.items():
            if legacy_key in normalized and canonical_key not in normalized:
                normalized[canonical_key] = normalized[legacy_key]
        protection_contract = normalize_protection_contract(normalized.get("protection_contract"))
        if protection_contract:
            normalized["protection_contract"] = protection_contract
        return normalized

    def _apply_protection_defaults(self, *, name: str, metadata_extensions: dict[str, Any]) -> None:
        protection_class = protection_class_for_entry(
            category=self.category_name,
            name=name,
            metadata_extensions=metadata_extensions,
        )
        metadata_extensions["protection_contract"] = {"class": protection_class}

    def _enforce_registration_guards(
        self,
        *,
        name: str,
        adapter: AdapterT,
        metadata_extensions: dict[str, Any],
        source: str,
        namespace: str,
    ) -> None:
        protection_contract = normalize_protection_contract(metadata_extensions.get("protection_contract"))
        protection_class = str(protection_contract.get("class") or "").strip().lower()

        source_lower = str(source or "").strip().lower()
        namespace_lower = str(namespace or "").strip().lower()
        if namespace_lower == "stdlib" and source_lower not in {
            "stdlib",
            "stdlib_loader",
            "stdlib_registry",
            "runtime_stdlib",
            "runtime_hub_builder",
        }:
            raise ValueError(
                f"Namespace impersonation blocked for {self.category_name}:{name} (namespace=stdlib, source={source})"
            )

        existing_entry = self._entries.get(name)
        if existing_entry is not None:
            existing_contract = normalize_protection_contract(
                existing_entry.metadata_extensions.get("protection_contract")
            )
            existing_class = str(existing_contract.get("class") or "").strip().lower()
            if existing_class == PROTECTION_PROTECTED_CORE:
                raise ValueError(
                    f"Protected core overwrite blocked for {self.category_name}:{name}"
                )

        base_name, version = split_name_and_version(name)
        for existing_name, entry in self._entries.items():
            existing_base, existing_version = split_name_and_version(existing_name)
            if existing_base != base_name:
                continue
            existing_contract = normalize_protection_contract(entry.metadata_extensions.get("protection_contract"))
            existing_class = str(existing_contract.get("class") or "").strip().lower()
            if existing_class == PROTECTION_PROTECTED_CORE and existing_version != version:
                raise ValueError(
                    f"Protected core version gazumping blocked for {self.category_name}:{name}; "
                    f"existing protected core version is {existing_version}"
                )

        valid_identity, declared_hash, expected_hash = validate_declared_identity_hash(
            category=self.category_name,
            name=name,
            namespace=namespace,
            adapter=adapter,
            metadata_extensions=metadata_extensions,
        )
        if not valid_identity:
            raise ValueError(
                f"Identity hash mismatch for {self.category_name}:{name}; "
                f"declared={declared_hash} expected={expected_hash}"
            )
