from __future__ import annotations

from abc import ABC, abstractmethod
import copy
import re
from typing import Any, Callable, ClassVar, Generic, Mapping, TypeVar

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


# ---------------------------------------------------------------------------
# FC-003B G-1: configuration-requirement admission helpers
# ---------------------------------------------------------------------------

def parse_configuration_requirements(
    requirements: Any,
    *,
    error_factory: Callable[[str], Exception],
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Parse a ``configuration_requirements`` declaration domain.

    Accepted shape: a mapping with optional ``required`` and ``optional``
    lists of non-empty, unique field names. No other keys are accepted.
    Returns ``(required, optional)``.
    """
    if not isinstance(requirements, Mapping):
        raise error_factory("configuration_requirements must be a mapping")
    unsupported = sorted(str(key) for key in requirements if key not in ("required", "optional"))
    if unsupported:
        raise error_factory(
            "configuration_requirements contains unsupported keys: " + ", ".join(unsupported)
        )
    parsed: list[tuple[str, ...]] = []
    for field_name in ("required", "optional"):
        value = requirements.get(field_name)
        if value is None:
            value = []
        if not isinstance(value, (list, tuple)):
            raise error_factory(
                f"configuration_requirements.{field_name} must be a list of field names"
            )
        names: list[str] = []
        for item in value:
            if not isinstance(item, str) or not item.strip():
                raise error_factory(
                    f"configuration_requirements.{field_name} entries must be non-empty strings"
                )
            names.append(item)
        if len(set(names)) != len(names):
            raise error_factory(
                f"configuration_requirements.{field_name} contains duplicate entries"
            )
        parsed.append(tuple(names))
    required, optional = parsed
    overlap = sorted(set(required) & set(optional))
    if overlap:
        raise error_factory(
            "configuration_requirements fields cannot be both required and optional: "
            + ", ".join(overlap)
        )
    return required, optional


def configuration_requirement_missing(adapter_config: Mapping[str, Any], key: str) -> bool:
    """Return True when a declared requirement has no usable supplied value.

    A requirement is satisfied when the adapter configuration exposes the key
    directly or with a leading underscore; a value counts as supplied only
    when it is present and neither ``None`` nor an empty string.
    """
    candidates = [candidate for candidate in (key, f"_{key}") if candidate in adapter_config]
    if not candidates:
        return True
    return all(
        adapter_config[candidate] is None
        or (isinstance(adapter_config[candidate], str) and adapter_config[candidate] == "")
        for candidate in candidates
    )


def undeclared_configuration_values(
    adapter_config: Mapping[str, Any],
    required: tuple[str, ...],
    optional: tuple[str, ...],
) -> list[str]:
    """Return supplied public configuration keys not declared by the provider.

    Private (underscore-prefixed) attributes are treated as internal state,
    not configuration, and are never reported. When the adapter configuration
    cannot be enumerated (the ``repr`` fallback), the result is empty: no
    conclusion is drawn rather than a false one.
    """
    if set(adapter_config) == {"repr"}:
        return []
    declared = set(required) | set(optional)
    undeclared = {
        key
        for key in adapter_config
        if key != "repr" and not key.startswith("_") and key not in declared
    }
    return sorted(undeclared)


def _normalize_semver(version: str) -> str:
    """Normalize semantic version to 3-part format (1.0 → 1.0.0).
    
    Args:
        version: Version string to normalize (e.g., "1.0" or "1.0.0")
        
    Returns:
        Normalized 3-part version string (e.g., "1.0.0")
    """
    if not version or not isinstance(version, str):
        return version
    
    version = version.strip()
    # Match version pattern with optional prerelease and build metadata
    match = re.match(r"^(\d+)\.(\d+)(?:\.(\d+))?(.*)$", version)
    if not match:
        return version
    
    major, minor, patch, rest = match.groups()
    patch = patch or "0"
    return f"{major}.{minor}.{patch}{rest or ''}"


def _get_version_variants(name_with_version: str) -> list[str]:
    """Generate possible version variants for lookup.
    
    For "researcher@1.0", returns ["researcher@1.0", "researcher@1.0.0"]
    For "researcher@1.0.0", returns ["researcher@1.0.0", "researcher@1.0"]
    
    Args:
        name_with_version: Name with version (e.g., "researcher@1.0.0")
        
    Returns:
        List of possible variants to try in order
    """
    variants = [name_with_version]
    
    if "@" not in name_with_version:
        return variants
    
    try:
        name, version = split_name_and_version(name_with_version)
        
        # Extract the base version (without prerelease/build metadata)
        base_version = version.split("-")[0].split("+")[0]
        version_parts = base_version.split(".")
        
        if len(version_parts) == 2:
            # 2-part version: add 3-part variant
            three_part = f"{version_parts[0]}.{version_parts[1]}.0"
            # Preserve prerelease and build metadata
            suffix = version[len(base_version):]
            variant = f"{name}@{three_part}{suffix}"
            if variant not in variants:
                variants.append(variant)
        elif len(version_parts) == 3:
            # 3-part version: add 2-part variant
            two_part = f"{version_parts[0]}.{version_parts[1]}"
            # Preserve prerelease and build metadata
            suffix = version[len(base_version):]
            variant = f"{name}@{two_part}{suffix}"
            if variant not in variants:
                variants.append(variant)
    except (ValueError, AttributeError, IndexError):
        pass
    
    return variants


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
        # FC-003B G-1 admission seam: providers may declare configuration
        # requirements as declaration content; admission validates the declared
        # requirements against the adapter's own configuration snapshot before
        # the entry identity is committed. Opt-in per category via override.
        self._validate_configuration_requirements(
            name=name,
            adapter=adapter,
            metadata_extensions=metadata_snapshot,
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
        
        # Register alternate semver format for cross-version compatibility
        # E.g., if registering "researcher@1.0", also register "researcher@1.0.0"
        for variant in _get_version_variants(name):
            if variant != name and variant not in self._entries:
                self._entries[variant] = entry
                self._adapters[variant] = adapter
                if capabilities is not None:
                    self._capabilities[variant] = capabilities
                self._metadata_extensions[variant] = entry.metadata_extensions

        # Emit authoritative validation diagnostics for the registered entry.
        for diag in validate_registry_entry(entry):
            self.attach_diagnostic(diag)

    def get(self, name: str) -> AdapterT:
        """Get adapter with semver-compatible version lookup.
        
        Supports looking up entries across version formats:
        - researcher@1.0 matches registered researcher@1.0.0
        - researcher@1.0.0 matches registered researcher@1.0
        
        Args:
            name: Entry name with version (e.g., "researcher@1.0.0")
            
        Returns:
            Adapter
            
        Raises:
            KeyError: If no matching entry found
        """
        # Try exact match first
        if name in self._adapters:
            return self._adapters[name]
        
        # Try semver variants
        for variant in _get_version_variants(name):
            if variant in self._adapters:
                return self._adapters[variant]
        
        # Not found, raise KeyError with original name
        raise KeyError(name)

    def get_entry(self, name: str) -> RegistryEntry:
        """Get registry entry with semver-compatible version lookup.
        
        Supports looking up entries across version formats:
        - researcher@1.0 matches registered researcher@1.0.0
        - researcher@1.0.0 matches registered researcher@1.0
        
        Args:
            name: Entry name with version (e.g., "researcher@1.0.0")
            
        Returns:
            RegistryEntry
            
        Raises:
            KeyError: If no matching entry found
        """
        # Try exact match first
        if name in self._entries:
            return self._entries[name]
        
        # Try semver variants
        for variant in _get_version_variants(name):
            if variant in self._entries:
                return self._entries[variant]
        
        # Not found, raise KeyError with original name
        raise KeyError(name)

    def iter_entries(self) -> list[RegistryEntry]:
        return list(self._entries.values())

    def get_metadata_extensions(self, name: str) -> dict[str, Any]:
        """Get metadata extensions with semver-compatible version lookup.
        
        Args:
            name: Entry name with version (e.g., "researcher@1.0.0")
            
        Returns:
            Metadata extensions dict
            
        Raises:
            KeyError: If no matching entry found
        """
        # Try exact match first
        if name in self._metadata_extensions:
            return self._metadata_extensions[name]
        
        # Try semver variants
        for variant in _get_version_variants(name):
            if variant in self._metadata_extensions:
                return self._metadata_extensions[variant]
        
        # Not found, raise KeyError
        raise KeyError(name)

    def get_capabilities(self, name: str) -> CapabilityT | None:
        """Get capabilities with semver-compatible version lookup.
        
        Args:
            name: Entry name with version (e.g., "researcher@1.0.0")
            
        Returns:
            Capabilities or None
        """
        # Try exact match first
        if name in self._capabilities:
            return self._capabilities[name]
        
        # Try semver variants
        for variant in _get_version_variants(name):
            if variant in self._capabilities:
                return self._capabilities[variant]
        
        return None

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

    def _validate_configuration_requirements(
        self,
        *,
        name: str,
        adapter: AdapterT,
        metadata_extensions: dict[str, Any],
    ) -> None:
        """FC-003B G-1: validate declared configuration requirements.

        Opt-in admission seam. The base implementation is a no-op so existing
        category registries are unaffected; provider and memory registries
        override this to enforce ``configuration_requirements`` declared in
        metadata extensions. Runs before identity-contract construction so the
        recorded admission outcome (key names only, never values) is part of
        the committed entry metadata.
        """
        return None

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
