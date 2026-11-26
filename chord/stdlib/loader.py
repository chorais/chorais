"""
StandardLibrary loader.

Discovers, parses, validates, and registers all persona and cluster chord files
from the standard_library/ directory tree.

Namespace derivation
--------------------
The path components between the collection root (``personas/`` or ``clusters/``)
and the artifact's ``<name>/<version>/`` pair form the namespace.

Examples::

    personas/core/analyst/1.0.0/analyst.chord    → namespace "core"  → key "core.Analyst@1.0"
    personas/specialists/critic/1.0.0/critic.chord → namespace "specialists" → "specialists.Critic@1.0"
    clusters/arbiter/1.0.0/arbiter.chord           → no namespace           → "Arbiter@1.0"
    clusters/supercluster/fred/1.0.0/fred.chord    → namespace "supercluster" → "supercluster.Fred@1.0"

In chord source the same artifacts are addressed as::

    persona core.Analyst@1.0
    cluster supercluster.Fred@1.0
"""

from __future__ import annotations

from dataclasses import dataclass, field, asdict
import copy
from pathlib import Path
import re
from typing import Any, Iterator
import warnings

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import (
    BooleanIR,
    ChordFileIR,
    ClusterIR,
    ExpansionIR,
    MapIR,
    NullIR,
    NumberIR,
    PersonaIR,
    PostureDefinitionIR,
    ProfileDefinitionIR,
    ScalarIR,
    StringIR,
)
from chord.ir.validator import IRValidator
from chord.parser.ast import parse_chord_file
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    attach_boundary_metadata,
    construct_registry_entry,
    record_boundary_diagnostics,
    validate_registry_entry_canonical,
)
from chorais.registry_errors import (
    RegistryIdentityNamespaceError,
    RegistryIdentityVersionError,
)
from chorais.execution.precedence_engine import (
    EvaluatorSignal,
    PrecedenceArbitrationEngine,
    PrecedenceResultState,
)
from chorais.execution.evaluators.contract import EvaluatorContext, EvaluatorMetadata
from chorais.execution.governance_metadata_bridge import (
    GovernanceBridgeContext,
    GovernanceMetadataError,
    attach_governance_metadata,
    project_governance_metadata,
    record_governance_diagnostics,
    validate_governance_metadata_authoritative,
)
from chorais.execution.shim_lifecycle_bridge import (
    RegistryShimForbiddenError,
    ShimLifecycleContext,
    ShimLifecycleViolation,
    attach_shim_coupling_metadata,
    attach_shim_metadata,
    default_shim_metadata,
    evaluate_shim_lifecycle_authoritative,
    record_shim_diagnostics,
    validate_shim_metadata,
)
from chorais.execution.federation_metadata_bridge import (
    FederationContext,
    attach_federation_metadata,
    merge_federation_metadata,
    project_federation_metadata,
    record_federation_diagnostics,
    validate_federation_metadata,
)
from chorais.runtime.governance_profile_resolver import validate_runtime_governance_admissibility
from chorais.registry.base_registry import BaseCategoryRegistry

DiscoveryRecord = tuple[str, str, str, Path]
NamespaceResolutionRecord = tuple[str, str, Path]


@dataclass(frozen=True, slots=True)
class ResolutionLayer:
    """Describes a recognized artifact resolution layer."""

    name: str
    path: Path
    enabled: bool
    present: bool

_SNAKE_CASE_RE = re.compile(r"^[a-z][a-z0-9_]*$")
_SEMVER_DIR_RE = re.compile(r"^\d+\.\d+(?:\.\d+)?$")
_RESERVED_FUTURE_CATEGORIES = {"assemblies", "pipes", "tools", "memory", "templates"}
_EXPANSION_CATEGORIES = {
    "providers",
    "memory",
    "safety",
    "cognition",
    "persona",
    "cluster",
    "assembly",
    "composition",
    "general",
}
_ALLOWED_TOP_LEVEL_DIRS = {"personas", "clusters", "expansions", *_RESERVED_FUTURE_CATEGORIES}
_PERSONA_NAMESPACE_RESERVED = {"clusters", "personas", "expansions", *_RESERVED_FUTURE_CATEGORIES}
_CLUSTER_NAMESPACE_RESERVED = {
    "core",
    "specialists",
    "adversarial",
    "personas",
    "clusters",
    "expansions",
    *_RESERVED_FUTURE_CATEGORIES,
}
_REGISTRY_LAYER_ORDER: tuple[str, ...] = (
    "standard_library",
    "plugins",
    "workspace",
    "scena",
)


def discover_standard_library(root_path: Path | str) -> list[DiscoveryRecord]:
    """
    Discover standard-library artifacts by directory convention.

    Expected relative layout under each collection root:
        [namespace_parts ...] / <snake_case_name> / <version> / <file>.chord

    Returns tuples of:
        (kind, name, version, path)
    where kind is "persona" or "cluster".

    Malformed entries are skipped with warnings (never raises for shape issues).
    """
    root = Path(root_path)
    results: list[DiscoveryRecord] = []

    if not root.exists():
        warnings.warn(
                f"stdlib load skipped: root does not exist at {root}",
            UserWarning,
            stacklevel=2,
        )
        return results

    for collection_name, kind in (("personas", "persona"), ("clusters", "cluster")):
        collection_root = root / collection_name
        if not collection_root.exists():
            continue

        for path in sorted(collection_root.rglob("*.chord")):
            rel_parts = path.relative_to(collection_root).parts

            if len(rel_parts) < 3:
                warnings.warn(
                    f"stdlib load skipped: path is too shallow for a declared artifact: {path}",
                    UserWarning,
                    stacklevel=2,
                )
                continue

            name_dir = rel_parts[-3]
            version_dir = rel_parts[-2]
            file_stem = path.stem

            if not _SNAKE_CASE_RE.match(name_dir):
                warnings.warn(
                    f"stdlib load skipped: invalid name directory '{name_dir}' in {path}",
                    UserWarning,
                    stacklevel=2,
                )
                continue

            if not _SEMVER_DIR_RE.match(version_dir):
                warnings.warn(
                    f"stdlib load skipped: invalid version directory '{version_dir}' in {path}",
                    UserWarning,
                    stacklevel=2,
                )
                continue

            if not _SNAKE_CASE_RE.match(file_stem):
                warnings.warn(
                    f"stdlib load skipped: invalid filename stem '{file_stem}' in {path}",
                    UserWarning,
                    stacklevel=2,
                )
                continue

            if file_stem != name_dir:
                warnings.warn(
                    f"stdlib load skipped: filename '{file_stem}.chord' must match directory '{name_dir}' in {path}",
                    UserWarning,
                    stacklevel=2,
                )
                continue

            results.append((kind, name_dir, version_dir, path))

    expansions_root = root / "expansions"
    if expansions_root.exists():
        for category in sorted(_EXPANSION_CATEGORIES):
            category_root = expansions_root / category
            if not category_root.exists():
                continue

            for path in sorted(category_root.rglob("*.chord")):
                rel_parts = path.relative_to(category_root).parts
                if len(rel_parts) < 3:
                    warnings.warn(
                        f"Malformed stdlib expansion path (too shallow): {path}",
                        UserWarning,
                        stacklevel=2,
                    )
                    continue

                name_dir = rel_parts[-3]
                version_dir = rel_parts[-2]
                file_stem = path.stem

                if not _SNAKE_CASE_RE.match(name_dir):
                    warnings.warn(
                        f"stdlib expansion skipped: invalid name directory '{name_dir}' in {path}",
                        UserWarning,
                        stacklevel=2,
                    )
                    continue

                if not _SEMVER_DIR_RE.match(version_dir):
                    warnings.warn(
                        f"stdlib expansion skipped: invalid version directory '{version_dir}' in {path}",
                        UserWarning,
                        stacklevel=2,
                    )
                    continue

                if not _SNAKE_CASE_RE.match(file_stem):
                    warnings.warn(
                        f"stdlib expansion skipped: invalid filename stem '{file_stem}' in {path}",
                        UserWarning,
                        stacklevel=2,
                    )
                    continue

                if file_stem != name_dir:
                    warnings.warn(
                        f"Malformed stdlib expansion path (filename '{file_stem}.chord' must match directory '{name_dir}'): {path}",
                        UserWarning,
                        stacklevel=2,
                    )
                    continue

                results.append(("expansion", f"{category}/{name_dir}", version_dir, path))

    return results


class NamespaceCollisionError(Exception):
    """Raised when two artifacts resolve to the same kind+namespace key."""

    def __init__(self, kind: str, key: str, existing: Path, duplicate: Path) -> None:
        self.kind = kind
        self.key = key
        self.existing = existing
        self.duplicate = duplicate
        super().__init__(
            f"Namespace collision for {kind} '{key}': "
            f"{existing} conflicts with {duplicate}"
        )


def resolve_standard_library_namespaces(
    root_path: Path | str,
) -> list[NamespaceResolutionRecord]:
    """
    Resolve discovered stdlib artifacts into namespace keys.

    Resolution rules:
    - folder names before artifact directory become namespace segments
    - artifact directory (and matching file stem) becomes artifact name segment
    - version directory becomes key version

    Returns tuples of:
        (kind, namespace_key, path)

    Example outputs:
    - ("persona", "core.researcher@1.0", ...)
    - ("persona", "specialists.linguist@1.0", ...)
    - ("cluster", "arbiter@1.0", ...)

    Raises NamespaceCollisionError for duplicate kind+namespace_key resolutions.
    """
    root = Path(root_path)
    records = discover_standard_library(root)
    resolved: list[NamespaceResolutionRecord] = []
    seen: dict[tuple[str, str], Path] = {}

    for kind, name, version, path in records:
        if kind in {"persona", "cluster"}:
            collection_root = root / ("personas" if kind == "persona" else "clusters")
            rel_parts = path.relative_to(collection_root).parts
            namespace_parts = list(rel_parts[:-3])
            namespace_parts.append(name)
            fq_name = ".".join(namespace_parts) if namespace_parts else name
            namespace_key = f"{fq_name}@{version}"
        else:
            category, name_dir = name.split("/", 1)
            collection_root = root / "expansions" / category
            rel_parts = path.relative_to(collection_root).parts
            namespace_parts = ["expansions", category]
            namespace_parts.extend(list(rel_parts[:-3]))
            namespace_parts.append(name_dir)
            fq_name = ".".join(namespace_parts)
            namespace_key = f"{fq_name}@{version}"

        dedupe_key = (kind, namespace_key)
        existing = seen.get(dedupe_key)
        if existing is not None:
            raise NamespaceCollisionError(
                kind=kind,
                key=namespace_key,
                existing=existing,
                duplicate=path,
            )

        seen[dedupe_key] = path
        resolved.append((kind, namespace_key, path))

    return resolved

# ---------------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------------


class StdlibLoadError(Exception):
    """Raised when a chord file in the standard library fails to load."""

    def __init__(self, path: Path, cause: Exception) -> None:
        self.path = path
        self.cause = cause
        super().__init__(f"Failed to load stdlib file {path}: {cause}")


class DuplicateStdlibError(Exception):
    """Raised when two files register the same qualified name@version key."""

    def __init__(self, kind: str, key: str, existing: Path, duplicate: Path) -> None:
        self.kind = kind
        self.key = key
        self.existing = existing
        self.duplicate = duplicate
        super().__init__(
            f"Duplicate stdlib {kind} '{key}': "
            f"already registered from {existing}, conflicts with {duplicate}"
        )


class ExpansionLoadOrderError(Exception):
    """Raised when expansion layering load order is violated."""


class PluginLoadOrderError(ExpansionLoadOrderError):
    """Raised when plugin loading is attempted before standard library loading."""


class WorkspaceLoadOrderError(ExpansionLoadOrderError):
    """Raised when workspace loading is attempted before standard library loading."""


class ExpansionNamespaceProtectedError(Exception):
    """Raised when an expansion namespace is locked and cannot be overridden."""

    def __init__(self, namespace: str, path: Path, layer: str) -> None:
        self.namespace = namespace
        self.path = path
        self.layer = layer
        super().__init__(
            f"Expansion namespace '{namespace}' is protected at layer '{layer}' and cannot be overridden ({path})."
        )


class PluginNamespaceProtectedError(ExpansionNamespaceProtectedError):
    """Raised when a plugin artifact uses a namespace reserved by standard library."""

    def __init__(self, namespace: str, path: Path) -> None:
        self.namespace = namespace
        self.path = path
        self.layer = "standard_library"
        Exception.__init__(self, f"Namespace '{namespace}' is reserved by the Standard Library.")


class WorkspaceNamespaceProtectedError(ExpansionNamespaceProtectedError):
    """Raised when a workspace artifact uses a namespace reserved by standard library."""

    def __init__(self, namespace: str, path: Path) -> None:
        self.namespace = namespace
        self.path = path
        self.layer = "standard_library"
        Exception.__init__(self, f"Namespace '{namespace}' is reserved by the Standard Library.")


class ExpansionShadowingError(Exception):
    """Raised when an expansion registration illegally shadows an existing one."""

    def __init__(self, key: str, existing: Path, attempted: Path, layer: str) -> None:
        self.key = key
        self.existing = existing
        self.attempted = attempted
        self.layer = layer
        super().__init__(
            f"Expansion '{key}' from {attempted} attempts to shadow existing item from {existing} at layer '{layer}'."
        )


class PluginShadowingError(ExpansionShadowingError):
    """Raised when a plugin artifact attempts to shadow an existing standard item."""

    def __init__(self, kind: str, key: str, existing: Path, plugin_path: Path) -> None:
        self.kind = kind
        self.plugin_path = plugin_path
        super().__init__(key=key, existing=existing, attempted=plugin_path, layer="plugins")


class WorkspaceShadowingError(ExpansionShadowingError):
    """Raised when a workspace artifact attempts to shadow an existing standard item."""

    def __init__(self, kind: str, key: str, existing: Path, workspace_path: Path) -> None:
        self.kind = kind
        self.workspace_path = workspace_path
        super().__init__(key=key, existing=existing, attempted=workspace_path, layer="workspace")


class StandardLibraryOverrideError(Exception):
    """Raised when plugin/workspace attempts to override a stdlib persona/cluster."""

    def __init__(self, kind: str) -> None:
        self.kind = kind
        super().__init__(f"Cannot override Standard Library {kind}.")


class CategoryEnforcementError(Exception):
    """Raised when a file declares the wrong artifact type for its directory category."""

    def __init__(self, path: Path, expected: str, found: str) -> None:
        self.path = path
        self.expected = expected
        self.found = found
        super().__init__(
            f"Category enforcement failed for {path}: expected only {expected} declarations, found {found}."
        )


class ExpansionCategoryEnforcementError(Exception):
    """Raised when expansion category or path structure validation fails."""

    def __init__(self, path: Path, expected: str, found: str) -> None:
        self.path = path
        self.expected = expected
        self.found = found
        super().__init__(
            f"Expansion category enforcement failed for {path}: expected '{expected}', found '{found}'."
        )


class DeclaredIdentityMismatchError(Exception):
    """Raised when declaration identity does not match path-derived identity."""

    def __init__(
        self,
        *,
        path: Path,
        kind: str,
        expected_name: str,
        expected_version: str,
        found_name: str,
        found_version: str,
    ) -> None:
        self.path = path
        self.kind = kind
        self.expected_name = expected_name
        self.expected_version = expected_version
        self.found_name = found_name
        self.found_version = found_version
        super().__init__(
            "Declared identity mismatch for "
            f"{kind} in {path}: expected {expected_name}@{expected_version} from path, "
            f"found {found_name}@{found_version}."
        )


class ReservedCategoryError(Exception):
    """Raised when a plugin defines or uses a reserved future category name."""

    def __init__(self, category: str, path: Path) -> None:
        self.category = category
        self.path = path
        super().__init__(
            f"Category '{category}' is reserved for future expansion and cannot be used by plugins ({path})."
        )


class ExpansionCategoryMismatchError(ExpansionCategoryEnforcementError):
    """Raised when expansion declaration category does not match directory category."""

    def __init__(self, path: Path, expected: str, found: str) -> None:
        super().__init__(path=path, expected=expected, found=found)


@dataclass(slots=True)
class StandardLibraryStructureIssue:
    code: str
    message: str
    path: str


class StandardLibraryStructureError(Exception):
    """Raised when standard_library directory structure is non-canonical."""

    def __init__(self, issues: list[StandardLibraryStructureIssue]):
        self.issues = issues
        super().__init__(f"Standard library structure validation failed with {len(issues)} issue(s)")


class DefaultProfileResolutionError(Exception):
    """Raised when a resolved default governance profile cannot be applied safely."""


def validate_standard_library_structure(root_path: Path | str) -> None:
    """
    Validate canonical standard_library structure.

    Canonical top-level directories:
    - personas/
    - clusters/
    - assemblies/, pipes/, tools/, memory/, templates/ (reserved)

    Rejections include:
    - personas/clusters/
    - clusters/core/
    - any unknown top-level directory
    """
    root = Path(root_path)
    issues: list[StandardLibraryStructureIssue] = []

    if not root.exists():
        raise StandardLibraryStructureError(
            [
                StandardLibraryStructureIssue(
                    code="stdlib.structure.missing_root",
                    message=f"standard_library root does not exist: {root}",
                    path=str(root),
                )
            ]
        )

    for entry in root.iterdir():
        if not entry.is_dir():
            # Allow common non-directory metadata files.
            if entry.name in {"README.md", ".gitkeep"}:
                continue
            continue
        if entry.name not in _ALLOWED_TOP_LEVEL_DIRS:
            issues.append(
                StandardLibraryStructureIssue(
                    code="stdlib.structure.unknown_top_level",
                    message=f"Unknown top-level standard_library category '{entry.name}'",
                    path=str(entry),
                )
            )

    personas_root = root / "personas"
    if personas_root.exists():
        for entry in personas_root.iterdir():
            if not entry.is_dir():
                continue
            if entry.name in _PERSONA_NAMESPACE_RESERVED:
                issues.append(
                    StandardLibraryStructureIssue(
                        code="stdlib.structure.invalid_persona_namespace",
                        message=(
                            f"Invalid personas namespace '{entry.name}' under personas/ "
                            "(reserved or misplaced category)"
                        ),
                        path=str(entry),
                    )
                )

    clusters_root = root / "clusters"
    if clusters_root.exists():
        for entry in clusters_root.iterdir():
            if not entry.is_dir():
                continue
            if entry.name in _CLUSTER_NAMESPACE_RESERVED:
                issues.append(
                    StandardLibraryStructureIssue(
                        code="stdlib.structure.invalid_cluster_namespace",
                        message=(
                            f"Invalid clusters namespace '{entry.name}' under clusters/ "
                            "(reserved or non-canonical category)"
                        ),
                        path=str(entry),
                    )
                )

    if issues:
        raise StandardLibraryStructureError(issues)


# ---------------------------------------------------------------------------
# Registry
# ---------------------------------------------------------------------------


@dataclass
class StdlibCapabilityContract:
    """Capability contract for stdlib registry overlays and artifacts."""

    supports_overlay_resolution: bool = True
    supports_namespace_layering: bool = True
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class StdlibRegistry(BaseCategoryRegistry[object, StdlibCapabilityContract]):
    """
    Holds all loaded standard-library personas and clusters, keyed by their
    qualified name (``namespace.Name@version`` or ``Name@version``).
    """

    personas: dict[str, PersonaIR] = field(default_factory=dict)
    clusters: dict[str, ClusterIR] = field(default_factory=dict)
    profiles: dict[str, ProfileDefinitionIR] = field(default_factory=dict)
    postures: dict[str, PostureDefinitionIR] = field(default_factory=dict)
    expansions: dict[str, ExpansionIR] = field(default_factory=dict)
    registry_overlays: dict[str, dict[str, ScalarIR]] = field(
        default_factory=lambda: {layer: {} for layer in _REGISTRY_LAYER_ORDER}
    )
    # SF-2 (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6, REMOVED): each overlay
    # layer carries the identity version DECLARED by the caller when entries
    # were written; materialization uses it verbatim instead of fabricating
    # "1.0.0" (ADR-0151 fail-closed versioning).
    registry_overlay_identity_versions: dict[str, str | None] = field(
        default_factory=lambda: {layer: None for layer in _REGISTRY_LAYER_ORDER}
    )

    # Internal source-path tracking for duplicate detection
    _persona_sources: dict[str, Path] = field(default_factory=dict, repr=False)
    _cluster_sources: dict[str, Path] = field(default_factory=dict, repr=False)
    _profile_sources: dict[str, Path] = field(default_factory=dict, repr=False)
    _posture_sources: dict[str, Path] = field(default_factory=dict, repr=False)
    _expansion_sources: dict[str, Path] = field(default_factory=dict, repr=False)
    _locked_expansion_namespaces: set[str] = field(default_factory=set, repr=False)
    _persona_profile_explicit: dict[str, bool] = field(default_factory=dict, repr=False)
    _cluster_profile_explicit: dict[str, bool] = field(default_factory=dict, repr=False)
    boundary_diagnostics: list[dict[str, Any]] = field(default_factory=list, repr=False)
    provenance_metadata: dict[str, dict[str, Any]] = field(default_factory=dict, repr=False)
    provenance_diagnostics: list[dict[str, Any]] = field(default_factory=list, repr=False)
    precedence_metadata: dict[str, dict[str, Any]] = field(default_factory=dict, repr=False)
    precedence_diagnostics: list[dict[str, Any]] = field(default_factory=list, repr=False)
    governance_metadata: dict[str, dict[str, Any]] = field(default_factory=dict, repr=False)
    governance_diagnostics: list[dict[str, Any]] = field(default_factory=list, repr=False)
    shim_diagnostics: list[dict[str, Any]] = field(default_factory=list, repr=False)
    federation_metadata: dict[str, dict[str, Any]] = field(default_factory=dict, repr=False)
    federation_diagnostics: list[dict[str, Any]] = field(default_factory=list, repr=False)
    canonical_registry_entries: dict[str, RegistryEntry] = field(default_factory=dict, repr=False)

    _STDLIB_DEFAULT_PROFILE_REF: str = "chorais@1.0"
    _STDLIB_DEFAULT_POSTURE_REF: str = "raise-aligned@1.0"
    _DEFAULT_PROFILE_KEYS: tuple[str, ...] = (
        "default_profile",
        "governance.default_profile",
    )

    category_name: str = "stdlib"

    def __post_init__(self) -> None:
        BaseCategoryRegistry.__init__(self)
        # Keep compatibility with existing call sites that read canonical_registry_entries.
        self.canonical_registry_entries = self._entries
        self._ensure_canonical_stdlib_profile()

    def register(
        self,
        name: str,
        adapter: object,
        *,
        capabilities: StdlibCapabilityContract | None = None,
        metadata_extensions: dict[str, Any] | None = None,
        boundary: str = "stdlib_registry_registration",
        source: str = "stdlib",
        namespace: str = "stdlib",
        identity_version: str | None = None,
    ) -> None:
        super().register(
            name,
            adapter,
            capabilities=capabilities,
            metadata_extensions=metadata_extensions,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def get(self, name: str) -> object:
        return super().get(name)

    def get_entry(self, name: str) -> RegistryEntry:
        return super().get_entry(name)

    def _build_entry(
        self,
        *,
        name: str,
        adapter: object,
        capabilities: object | None,
        metadata_extensions: dict[str, Any],
        boundary: str,
        source: str,
        namespace: str,
        identity_version: str,
    ) -> RegistryEntry:
        del capabilities
        # SF-1 hygiene (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6): the signature
        # now matches the base abstract contract (``identity_version`` required)
        # and the resolved, declared identity version is used verbatim — the
        # former fabricated "1.0.0" on this path is removed (ADR-0151).
        entry = construct_registry_entry(
            {"name": name, "version": identity_version, "adapter": adapter},
            BoundaryContext(
                boundary=boundary,
                category="governor",
                namespace=namespace,
                entry_id=name,
                source=source,
                source_uri=source,
                metadata=metadata_extensions,
            ),
        )
        return attach_boundary_metadata(
            entry,
            BoundaryContext(
                boundary=boundary,
                category="governor",
                namespace=namespace,
                entry_id=name,
                source=source,
                source_uri=source,
                metadata=metadata_extensions,
            ),
        )

    def _diagnostic_code(self, short_code: str) -> str:
        """Return category-scoped diagnostic code for stdlib (X7Cxx is reserved; use X7Sxx)."""
        return "X7S" + short_code

    def _validate_capabilities(self, capabilities: object | None) -> None:
        if capabilities is None:
            return
        if not isinstance(capabilities, StdlibCapabilityContract):
            raise TypeError("Stdlib capabilities must be StdlibCapabilityContract")

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        if not isinstance(metadata_extensions, dict):
            raise TypeError("Stdlib metadata_extensions must be a dict")
        for key, value in metadata_extensions.items():
            if not isinstance(key, str):
                raise TypeError("Stdlib metadata keys must be strings")
            if key == "capabilities_contract":
                self._validate_capabilities(value)
                continue
            if not isinstance(value, dict) and not hasattr(value, "canonical_payload"):
                raise TypeError(
                    f"Stdlib metadata domain '{key}' must be a dict or typed contract"
                )

    def _stdlib_entry_metadata(
        self,
        *,
        category: str,
        key: str,
        source: Path,
        namespace: str,
        boundary: str,
    ) -> dict[str, Any]:
        metadata_key = f"{category}:{key}"
        precedence = self._authoritative_precedence_metadata(
            layer="standard_library",
            source_type="stdlib",
            overlay_depth=0,
            override_flags={"stdlib_default": True},
        )
        self.precedence_metadata[metadata_key] = precedence
        federation = self.federation_metadata.get(metadata_key, {})
        if isinstance(federation, dict):
            federation = dict(federation)
        federation.update(
            {
                "source_type": "stdlib",
                "trust_level": "trusted",
                "federation_boundary": "local",
            }
        )
        self.federation_metadata[metadata_key] = federation
        return {
            "provenance_contract": self.provenance_metadata.get(key, {}),
            "governance_contract": self.governance_metadata.get(metadata_key, {}),
            "federation_contract": federation,
            "precedence_contract": precedence,
            "security_contract": {
                "trust_level": "trusted",
                "source": "stdlib",
                "source_uri": str(source),
            },
            "shim_contract": {
                "active": False,
                "stage": "none",
            },
            # Declared Built-In Behaviour (AD-REAL-CHO-02 §6, CODIFIED — SF-7):
            # this schema_version is the stdlib entry-contract epoch inside
            # entry metadata, not the entry's canonical identity version.
            "version_contract": {
                "schema_version": "1.0.0",
                "boundary": boundary,
            },
        }

    @staticmethod
    def _authoritative_precedence_metadata(
        *,
        layer: str,
        source_type: str,
        overlay_depth: int,
        override_flags: dict[str, bool] | None = None,
    ) -> dict[str, Any]:
        return {
            "layer": layer,
            "source_type": source_type,
            "overlay_depth": overlay_depth,
            "override_flags": dict(override_flags or {}),
            "precedence_policy": "authoritative",
        }

    def _register_canonical_stdlib_entry(
        self,
        *,
        category: str,
        key: str,
        ir: PersonaIR | ClusterIR,
        source: Path,
        boundary: str,
    ) -> None:
        namespace = self._infer_namespace(source)
        metadata = self._stdlib_entry_metadata(
            category=category,
            key=key,
            source=source,
            namespace=namespace,
            boundary=boundary,
        )
        entry = construct_registry_entry(
            {"name": key, "version": ir.version, "adapter": ir},
            BoundaryContext(
                boundary=boundary,
                category=category,
                namespace=namespace,
                entry_id=key,
                source="stdlib",
                source_uri=str(source),
            ),
        )
        entry = attach_boundary_metadata(
            entry,
            BoundaryContext(
                boundary=boundary,
                category=category,
                namespace=namespace,
                entry_id=key,
                source="stdlib",
                source_uri=str(source),
                metadata=metadata,
            ),
        )

        entry_key = f"{category}:{key}"
        self._entries[entry_key] = entry
        self._adapters[entry_key] = ir
        self._metadata_extensions[entry_key] = copy.deepcopy(metadata)

    def _ensure_canonical_stdlib_profile(self) -> None:
        profile_key = self._STDLIB_DEFAULT_PROFILE_REF
        posture_key = self._STDLIB_DEFAULT_POSTURE_REF

        if posture_key not in self.postures:
            # Declared Built-In Behaviour (AD-REAL-CHO-02 §6, CODIFIED — SF-8):
            # the synthesized default posture/profile are estate-supplied
            # built-in declarations whose @1.0 versions are pinned by the named
            # refs _STDLIB_DEFAULT_PROFILE_REF / _STDLIB_DEFAULT_POSTURE_REF
            # above; the literals below agree with those named declarations.
            self.postures[posture_key] = PostureDefinitionIR(
                name="raise-aligned",
                version="1.0",
                defaults={},
                requires={},
                forbids={},
                compatibility={},
                metadata={},
            )

        if profile_key not in self.profiles:
            self.profiles[profile_key] = ProfileDefinitionIR(
                name="chorais",
                version="1.0",
                posture=posture_key,
                identity={},
                governance={},
                compatibility={},
                metadata={
                    "behavioral": MapIR(entries={}),
                    "lifecycle": MapIR(entries={}),
                    "forensics": MapIR(entries={}),
                    "ethics": MapIR(entries={}),
                    "metadata": MapIR(entries={}),
                },
            )

    def _profile_override_from_layer(self, layer: str) -> str | None:
        entries = self.registry_overlays.get(layer, {})
        if not isinstance(entries, dict):
            return None
        for key in self._DEFAULT_PROFILE_KEYS:
            raw = entries.get(key)
            if isinstance(raw, StringIR) and raw.value.strip():
                return raw.value.strip()
        return None

    def resolve_default_profile_ref(self) -> str:
        scena_override = self._profile_override_from_layer("scena")
        if scena_override is not None:
            return scena_override

        workspace_override = self._profile_override_from_layer("workspace")
        if workspace_override is not None:
            return workspace_override

        return self._STDLIB_DEFAULT_PROFILE_REF

    def _validate_default_profile_ref(self, default_ref: str) -> None:
        profile_ir = self.profiles.get(default_ref)
        if profile_ir is None:
            raise DefaultProfileResolutionError(
                f"Resolved default profile '{default_ref}' is not present in registry."
            )

        posture_ref = profile_ir.posture
        if isinstance(posture_ref, str) and posture_ref:
            if posture_ref not in self.postures:
                raise DefaultProfileResolutionError(
                    f"Default profile '{default_ref}' references unknown posture '{posture_ref}'."
                )

    def _apply_default_profile_injection(self) -> None:
        # Preserve explicit refs; apply resolved default only to non-explicit entities.
        default_ref = self.resolve_default_profile_ref()
        self._validate_default_profile_ref(default_ref)

        for key, persona in self.personas.items():
            if not self._persona_profile_explicit.get(key, False):
                persona.profile_refs = [default_ref]
                continue
            refs = StandardLibrary._normalized_explicit_profile_refs(
                list(persona.profile_refs),
                persona.profile,
            )
            if refs:
                if refs != list(persona.profile_refs):
                    persona.profile_refs = refs

        for key, cluster in self.clusters.items():
            if not self._cluster_profile_explicit.get(key, False):
                cluster.profile_refs = [default_ref]
                continue
            refs = StandardLibrary._normalized_explicit_profile_refs(
                list(cluster.profile_refs),
                cluster.profile,
            )
            if refs:
                if refs != list(cluster.profile_refs):
                    cluster.profile_refs = refs

    def to_chord_file_ir(self) -> ChordFileIR:
        """Materialize a ChordFileIR snapshot suitable for EffectiveIR construction."""
        return ChordFileIR(
            personas=copy.deepcopy(self.personas),
            clusters=copy.deepcopy(self.clusters),
            assemblies={},
            profiles=copy.deepcopy(self.profiles),
            postures=copy.deepcopy(self.postures),
            expansions=copy.deepcopy(self.expansions),
            choruses={},
            scenas={},
        )

    def register_persona(self, key: str, ir: PersonaIR, source: Path) -> None:
        if key in self.personas:
            raise DuplicateStdlibError("persona", key, self._persona_sources[key], source)
        profile_refs = StandardLibrary._normalized_explicit_profile_refs(
            list(ir.profile_refs),
            ir.profile,
        )
        if profile_refs:
            ir.profile_refs = profile_refs
        governance_profile_id = profile_refs[0] if profile_refs else None
        if (
            governance_profile_id is None
            and not self._is_registry_collection_source(source)
            and not self._is_fixture_compat_source(source)
        ):
            raise DefaultProfileResolutionError(
                f"Explicit governance profile required for persona '{key}'"
            )
        if governance_profile_id is not None and governance_profile_id not in self.profiles:
            raise DefaultProfileResolutionError(
                f"Profile resolution failed for persona '{key}': unknown profile ref '{governance_profile_id}'"
            )
        self.personas[key] = ir
        self._persona_sources[key] = source
        self._persona_profile_explicit[key] = bool(profile_refs)
        try:
            self._apply_default_profile_injection()
        except Exception:
            self.personas.pop(key, None)
            self._persona_sources.pop(key, None)
            self._persona_profile_explicit.pop(key, None)
            raise
        self._authoritative_boundary_validate(
            category="persona",
            key=key,
            payload={
                "name": ir.name,
                "version": ir.version,
                "source": str(source),
                "governance_profile_id": governance_profile_id,
            },
            source=source,
        )
        self._attach_provenance_metadata(
            category="persona",
            key=key,
            source=source,
            namespace=self._infer_namespace(source),
        )
        self._attach_federation_metadata(
            category="persona",
            key=key,
            source=source,
            namespace=self._infer_namespace(source),
        )
        self._register_canonical_stdlib_entry(
            category="persona",
            key=key,
            ir=ir,
            source=source,
            boundary="stdlib_persona_registration",
        )
        self._validate_registered_governance_admissibility(
            category="persona",
            key=key,
            governance_profile_id=governance_profile_id,
        )

    def register_cluster(self, key: str, ir: ClusterIR, source: Path) -> None:
        if key in self.clusters:
            raise DuplicateStdlibError("cluster", key, self._cluster_sources[key], source)
        profile_refs = StandardLibrary._normalized_explicit_profile_refs(
            list(ir.profile_refs),
            ir.profile,
        )
        if profile_refs:
            ir.profile_refs = profile_refs
        governance_profile_id = profile_refs[0] if profile_refs else None
        if (
            governance_profile_id is None
            and not self._is_registry_collection_source(source)
            and not self._is_fixture_compat_source(source)
        ):
            raise DefaultProfileResolutionError(
                f"Explicit governance profile required for cluster '{key}'"
            )
        if governance_profile_id is not None and governance_profile_id not in self.profiles:
            raise DefaultProfileResolutionError(
                f"Profile resolution failed for cluster '{key}': unknown profile ref '{governance_profile_id}'"
            )
        self.clusters[key] = ir
        self._cluster_sources[key] = source
        self._cluster_profile_explicit[key] = bool(profile_refs)
        try:
            self._apply_default_profile_injection()
        except Exception:
            self.clusters.pop(key, None)
            self._cluster_sources.pop(key, None)
            self._cluster_profile_explicit.pop(key, None)
            raise
        self._authoritative_boundary_validate(
            category="cluster",
            key=key,
            payload={
                "name": ir.name,
                "version": ir.version,
                "source": str(source),
                "governance_profile_id": governance_profile_id,
            },
            source=source,
        )
        self._attach_provenance_metadata(
            category="cluster",
            key=key,
            source=source,
            namespace=self._infer_namespace(source),
        )
        self._attach_federation_metadata(
            category="cluster",
            key=key,
            source=source,
            namespace=self._infer_namespace(source),
        )
        self._register_canonical_stdlib_entry(
            category="cluster",
            key=key,
            ir=ir,
            source=source,
            boundary="stdlib_cluster_registration",
        )
        self._validate_registered_governance_admissibility(
            category="cluster",
            key=key,
            governance_profile_id=governance_profile_id,
        )

    def get_persona(self, key: str) -> PersonaIR | None:
        return self.personas.get(key)

    def get_cluster(self, key: str) -> ClusterIR | None:
        return self.clusters.get(key)

    def get_registry_entry(self, category: str, key: str) -> RegistryEntry | None:
        return self.canonical_registry_entries.get(f"{category}:{key}")

    def register_profile(self, key: str, ir: ProfileDefinitionIR, source: Path) -> None:
        if key in self.profiles:
            raise DuplicateStdlibError("profile", key, self._profile_sources[key], source)
        self.profiles[key] = ir
        self._profile_sources[key] = source

    def get_profile(self, key: str) -> ProfileDefinitionIR | None:
        return self.profiles.get(key)

    def list_profiles(self) -> list[str]:
        return sorted(self.profiles)

    def register_posture(self, key: str, ir: PostureDefinitionIR, source: Path) -> None:
        if key in self.postures:
            raise DuplicateStdlibError("posture", key, self._posture_sources[key], source)
        self.postures[key] = ir
        self._posture_sources[key] = source

    def get_posture(self, key: str) -> PostureDefinitionIR | None:
        return self.postures.get(key)

    def list_postures(self) -> list[str]:
        return sorted(self.postures)

    def register_expansion(self, key: str, ir: ExpansionIR, source: Path) -> None:
        if key in self.expansions:
            raise DuplicateStdlibError("expansion", key, self._expansion_sources[key], source)
        self.expansions[key] = ir
        self._expansion_sources[key] = source
        self._authoritative_boundary_validate(
            category="governor",
            key=key,
            payload={"name": ir.name, "version": ir.version, "source": str(source)},
            source=source,
        )
        self._attach_provenance_metadata(
            category="governor",
            key=key,
            source=source,
            namespace=self._infer_namespace(source),
        )
        self._attach_federation_metadata(
            category="governor",
            key=key,
            source=source,
            namespace=self._infer_namespace(source),
        )

    def get_expansion(self, key: str) -> ExpansionIR | None:
        return self.expansions.get(key)

    def replace_expansion(self, key: str, ir: ExpansionIR, source: Path) -> None:
        self.expansions[key] = ir
        self._expansion_sources[key] = source

    def _ensure_registry_layer(self, layer: str) -> None:
        if layer not in self.registry_overlays:
            self.registry_overlays[layer] = {}

    def replace_registry_overlay(
        self,
        layer: str,
        entries: dict[str, ScalarIR],
        *,
        identity_version: str | None = None,
    ) -> None:
        """Replace an overlay layer with declared entries.

        SF-2 REMOVED (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6): overlay
        entries must declare their identity version — a non-empty overlay
        written without a declared version fails closed with
        :class:`RegistryIdentityVersionError` instead of materializing a
        fabricated "1.0.0" (ADR-0151 fail-closed versioning). An empty
        overlay declares nothing and needs no version.
        """
        declared = str(identity_version or "").strip()
        if entries and not declared:
            raise RegistryIdentityVersionError(
                f"registry overlay '{layer}' declares no identity version for "
                f"{len(entries)} overlay entries; overlay entries must declare "
                "their identity version (fail-closed versioning, ADR-0151; "
                "AD-REAL-CHO-02 §6 SF-2 REMOVED)"
            )
        self._ensure_registry_layer(layer)
        previous = copy.deepcopy(self.registry_overlays[layer])
        previous_version = self.registry_overlay_identity_versions.get(layer)
        self.registry_overlays[layer] = {
            key: copy.deepcopy(entries[key])
            for key in sorted(entries)
        }
        self.registry_overlay_identity_versions[layer] = declared or None
        try:
            self._apply_default_profile_injection()
        except Exception:
            self.registry_overlays[layer] = previous
            self.registry_overlay_identity_versions[layer] = previous_version
            self._apply_default_profile_injection()
            raise
        for key in sorted(entries):
            self.precedence_metadata[f"governor:{key}"] = {
                "layer": layer,
                "source_type": layer,
                "overlay_depth": 1,
                "override_flags": {"replace": True, "merge": False},
                "precedence_policy": "authoritative",
            }
            # Operational Metadata (AD-REAL-CHO-02 §6, RECLASSIFIED — SF-3):
            # this validation payload's version is a boundary-validation
            # context value, not the entry's canonical identity version; it
            # does not participate in identity formation.
            self._authoritative_boundary_validate(
                category="governor",
                key=key,
                payload={"name": key, "version": "1.0.0", "layer": layer},
                source=Path(layer),
                namespace_hint=layer,
            )
            self._attach_federation_metadata(
                category="governor",
                key=key,
                source=Path(layer),
                namespace=layer,
            )
            self._merge_federation_for_overlay(
                base_key=f"governor:{key}",
                overlay_key=f"governor:{key}:{layer}",
                merge_point=f"overlay_replace:{layer}",
            )

        self._evaluate_precedence_authoritative_for_layer(
            boundary="loader_overlay_replace",
            category="governor",
        )

    def merge_registry_overlay(
        self,
        layer: str,
        entries: dict[str, ScalarIR],
        *,
        identity_version: str | None = None,
    ) -> None:
        """Merge declared entries into an overlay layer.

        SF-2 REMOVED (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6): as with
        :meth:`replace_registry_overlay`, a non-empty merge must declare its
        identity version, and the declaration must agree with any version
        already declared for the layer (fail-closed, ADR-0151).
        """
        declared = str(identity_version or "").strip()
        if entries and not declared:
            raise RegistryIdentityVersionError(
                f"registry overlay '{layer}' declares no identity version for "
                f"{len(entries)} overlay entries; overlay entries must declare "
                "their identity version (fail-closed versioning, ADR-0151; "
                "AD-REAL-CHO-02 §6 SF-2 REMOVED)"
            )
        self._ensure_registry_layer(layer)
        existing_declared = self.registry_overlay_identity_versions.get(layer)
        if entries and existing_declared and existing_declared != declared:
            raise RegistryIdentityVersionError(
                f"registry overlay '{layer}' declares inconsistent identity "
                f"versions: existing={existing_declared!r} declared={declared!r}; "
                "versions match exactly (fail-closed versioning, ADR-0151)"
            )
        previous = copy.deepcopy(self.registry_overlays[layer])
        previous_version = self.registry_overlay_identity_versions.get(layer)
        merged = dict(self.registry_overlays[layer])
        for key in sorted(entries):
            merged[key] = copy.deepcopy(entries[key])
        self.registry_overlays[layer] = merged
        self.registry_overlay_identity_versions[layer] = declared or existing_declared
        try:
            self._apply_default_profile_injection()
        except Exception:
            self.registry_overlays[layer] = previous
            self.registry_overlay_identity_versions[layer] = previous_version
            self._apply_default_profile_injection()
            raise
        for key in sorted(entries):
            self.precedence_metadata[f"governor:{key}"] = {
                "layer": layer,
                "source_type": layer,
                "overlay_depth": 1,
                "override_flags": {"replace": False, "merge": True},
                "precedence_policy": "authoritative",
            }
            # Operational Metadata (AD-REAL-CHO-02 §6, RECLASSIFIED — SF-4):
            # same validation-payload classification as the replace path
            # (SF-3); no identity participation.
            self._authoritative_boundary_validate(
                category="governor",
                key=key,
                payload={"name": key, "version": "1.0.0", "layer": layer},
                source=Path(layer),
                namespace_hint=layer,
            )
            self._attach_federation_metadata(
                category="governor",
                key=key,
                source=Path(layer),
                namespace=layer,
            )
            self._merge_federation_for_overlay(
                base_key=f"governor:{key}",
                overlay_key=f"governor:{key}:{layer}",
                merge_point=f"overlay_merge:{layer}",
            )

        self._evaluate_precedence_authoritative_for_layer(
            boundary="loader_overlay_merge",
            category="governor",
        )

    def get_registry_overlay(self, layer: str) -> dict[str, ScalarIR]:
        self._ensure_registry_layer(layer)
        return copy.deepcopy(self.registry_overlays[layer])

    def merged_registry_entries(self) -> dict[str, RegistryEntry]:
        merged: dict[str, RegistryEntry] = {}
        for layer in _REGISTRY_LAYER_ORDER:
            for key in sorted(self.registry_overlays.get(layer, {})):
                metadata_key = f"governor:{key}"
                incoming = self.federation_metadata.get(f"governor:{key}:{layer}") or self.federation_metadata.get(metadata_key)
                if key in merged:
                    current = self.federation_metadata.get(metadata_key)
                    self.federation_metadata[metadata_key] = merge_federation_metadata(
                        current,
                        incoming,
                        merge_point=f"overlay_materialize:{layer}",
                    )
                elif incoming is not None:
                    self.federation_metadata[metadata_key] = merge_federation_metadata(
                        None,
                        incoming,
                        merge_point=f"overlay_materialize:{layer}",
                    )
                scalar_adapter = copy.deepcopy(self.registry_overlays[layer][key])
                metadata = {
                    "provenance_contract": self.provenance_metadata.get(key, {}),
                    "governance_contract": self.governance_metadata.get(metadata_key, {}),
                    "federation_contract": self.federation_metadata.get(metadata_key, {}),
                    "precedence_contract": self._authoritative_precedence_metadata(
                        layer=layer,
                        source_type=layer,
                        overlay_depth=1,
                    ),
                    "security_contract": {
                        "trust_level": "authorized",
                        "source": layer,
                    },
                    # Operational Metadata (AD-REAL-CHO-02 §6, RECLASSIFIED):
                    # this schema_version is the overlay entry-contract epoch,
                    # not the entry's canonical identity version — it does not
                    # participate in identity formation (cf. SF-7 class).
                    "version_contract": {"schema_version": "1.0.0"},
                }
                # SF-2 REMOVED (AD-REAL-CHO-02 §6): the identity version is the
                # DECLARED overlay identity version recorded at replace/merge
                # time; the former fabricated "1.0.0" is removed (ADR-0151).
                declared_overlay_version = self.registry_overlay_identity_versions.get(layer)
                if not declared_overlay_version:
                    raise RegistryIdentityVersionError(
                        f"registry overlay '{layer}' entry '{key}' has no declared "
                        "identity version; overlay entries must declare their "
                        "identity version before materialization (fail-closed "
                        "versioning, ADR-0151; AD-REAL-CHO-02 §6 SF-2 REMOVED)"
                    )
                entry = construct_registry_entry(
                    {"name": key, "version": declared_overlay_version, "adapter": scalar_adapter},
                    BoundaryContext(
                        boundary="loader_overlay_materialize",
                        category="governor",
                        namespace=self._infer_namespace(Path(layer), layer),
                        entry_id=key,
                        source=layer,
                        source_uri=layer,
                    ),
                )
                merged[key] = attach_boundary_metadata(
                    entry,
                    BoundaryContext(
                        boundary="loader_overlay_materialize",
                        category="governor",
                        namespace=self._infer_namespace(Path(layer), layer),
                        entry_id=key,
                        source=layer,
                        source_uri=layer,
                        metadata=metadata,
                    ),
                )

        self._evaluate_precedence_authoritative_for_layer(
            boundary="loader_overlay_materialize",
            category="governor",
        )
        return merged

    def merged_registry_scalar_entries(self) -> dict[str, ScalarIR]:
        merged_entries = self.merged_registry_entries()
        scalars: dict[str, ScalarIR] = {}
        for key, entry in merged_entries.items():
            adapter = entry.adapter_config.get("adapter")
            if isinstance(adapter, (StringIR, NumberIR, BooleanIR, NullIR)):
                scalars[key] = copy.deepcopy(adapter)
        return scalars

    def _evaluate_precedence_authoritative_for_layer(self, *, boundary: str, category: str) -> None:
        candidate_entries: dict[str, list[dict[str, Any]]] = {}
        for layer in _REGISTRY_LAYER_ORDER:
            for key in sorted(self.registry_overlays.get(layer, {})):
                candidate_entries.setdefault(key, []).append(
                    {
                        "entry_name": key,
                        "layer": layer,
                        "source_type": layer,
                        "provenance_source": self.precedence_metadata.get(f"governor:{key}", {}).get(
                            "source_type",
                            layer,
                        ),
                        "security_trust_level": "authorized",
                        "compatibility_status": "compatible",
                    }
                )

        engine = PrecedenceArbitrationEngine()
        for key, candidates in candidate_entries.items():
            signals: list[EvaluatorSignal] = []
            for entry in candidates:
                signals.append(
                    EvaluatorSignal(
                        evaluator_name="precedence",
                        diagnostics=(),
                        provider_id=None,
                        persona_id=None,
                        node_id=None,
                        transformed_subject=entry,
                    )
                )
            metadata = EvaluatorMetadata(provenance_metadata={"source_type": "workspace"})
            context = EvaluatorContext(
                workspace_id=f"stdlib:{boundary}",
                posture="bootstrap",
                security_level="authorized",
            )
            result = engine.arbitrate(signals=signals, metadata=metadata, context=context)
            if result.terminal_state != PrecedenceResultState.DOMINANT or result.authoritative_outcome is None:
                raise RuntimeError(
                    "Stdlib scena construction blocked by authoritative precedence conflict "
                    f"for {category}:{key} in {boundary}: {result.terminal_state}. "
                    f"Diagnostics: {result.diagnostic_details}"
                )

    def _authoritative_boundary_validate(
        self,
        *,
        category: str,
        key: str,
        payload: dict[str, Any],
        source: Path,
        namespace_hint: str | None = None,
    ) -> None:
        namespace = self._infer_namespace(source, namespace_hint)
        context = BoundaryContext(
            boundary="loader_ingestion",
            category=category,
            namespace=namespace,
            entry_id=key,
            # Operational Metadata (AD-REAL-CHO-02 §6, RECLASSIFIED — SF-5):
            # the BoundaryContext version feeds diagnostics/provenance capture,
            # not canonical identity formation.
            version=str(payload.get("version", "1.0.0")),
            source=namespace,
            source_uri=str(source),
            metadata={
                "provenance_contract": {
                    "source": namespace,
                    "source_uri": str(source),
                },
                "federation_contract": {
                    "source": namespace,
                    "boundary": "local",
                },
                "precedence_contract": self.precedence_metadata.get(
                    f"{category}:{key}",
                    self._authoritative_precedence_metadata(
                        layer=namespace,
                        source_type=namespace,
                        overlay_depth=0,
                    ),
                ),
            },
        )
        entry = construct_registry_entry(payload, context)
        entry = attach_boundary_metadata(entry, context)
        federation_context = FederationContext(
            category=category,
            entry_name=key,
            source_id=f"{namespace}:{key}",
            source_type=namespace,
            source_uri=str(source),
            boundary="loader_ingestion",
        )
        federation_metadata = project_federation_metadata(federation_context)
        self.federation_metadata[f"{category}:{key}"] = federation_metadata
        attach_federation_metadata(entry, federation_metadata)
        attach_shim_metadata(
            entry,
            default_shim_metadata(
                shim_source="stdlib_loader",
                lifecycle_stage="active",
                shim_reason="loader_boundary_contract",
                shim_path="stdlib.loader.StdlibRegistry._shadow_boundary_validate",
                deprecation_level="info",
                override_flags={"loader_contract": True},
            ),
        )
        attach_shim_coupling_metadata(entry)

        governance_map = {
            "identity": payload.get("identity", {}),
            "governance": payload.get("governance", {}),
            "compatibility": payload.get("compatibility", {}),
            "lifecycle": {
                "source": str(source),
                "layer": namespace,
            },
            "metadata": {
                "category": category,
            },
        }
        governance_metadata = project_governance_metadata(
            governance_map,
            GovernanceBridgeContext(
                category=category,
                entry_name=key,
                source_type=namespace,
                layer=namespace,
                overlay_depth=0,
            ),
        )
        self.governance_metadata[f"{category}:{key}"] = governance_metadata.canonical_payload()
        # G3-C2 compatibility surface cleanup: envelope compatibility projections
        # are removed; only canonical governance metadata is retained.
        attach_governance_metadata(entry, governance_metadata)

        governance_profile_id = payload.get("governance_profile_id")
        diagnostics = validate_registry_entry_canonical(
            entry,
            governance_profile_id if isinstance(governance_profile_id, str) else None,
        )
        record_boundary_diagnostics(self, diagnostics)
        # X.8.8.3: Authoritative governance validation
        try:
            gov_diags = validate_governance_metadata_authoritative(entry, diagnostic_mode=False)
        except GovernanceMetadataError as exc:
            gov_diags = [
                {
                    "code": exc.code,
                    "severity": "error",
                    "category": category,
                    "entry_name": key,
                    "message": str(exc),
                    "details": exc.details,
                }
            ]
        record_governance_diagnostics(self, gov_diags)
        shim_context = ShimLifecycleContext(
            category=category,
            entry_name=key,
            boundary="loader_ingestion",
            source_type="shim" if ("shim" in key.lower() or "legacy" in key.lower()) else "loader",
            lifecycle_stage="active",
        )
        try:
            shim_diags = evaluate_shim_lifecycle_authoritative(entry, shim_context)
        except (RegistryShimForbiddenError, ShimLifecycleViolation) as exc:
            shim_diags = [getattr(exc, "diagnostic", {"code": "X8710", "severity": "error", "message": str(exc)})]
        shim_diags.extend(validate_shim_metadata(entry, shim_context))
        if (
            ("shim" in key.lower() or "legacy" in key.lower())
            and not any(str(diag.get("code")) == "X8709" for diag in shim_diags if isinstance(diag, dict))
        ):
            shim_diags.append(
                {
                    "code": "X8709",
                    "severity": "warning",
                    "category": category,
                    "entry_name": key,
                    "message": "Shim-originated entry is missing canonical shim metadata",
                    "details": {},
                }
            )
        record_shim_diagnostics(self, shim_diags)
        federation_diags = validate_federation_metadata(entry, federation_context)
        record_federation_diagnostics(self, federation_diags)

    def _validate_registered_governance_admissibility(
        self,
        *,
        category: str,
        key: str,
        governance_profile_id: str | None,
    ) -> None:
        if governance_profile_id is None:
            return
        entry = self.get_registry_entry(category, key)
        if entry is None:
            return
        governance_metadata = self.governance_metadata.get(f"{category}:{key}:runtime")
        if not isinstance(governance_metadata, dict):
            # G3-C1 compatibility surface normalisation: stdlib loader must not
            # synthesize runtime governance metadata from partial canonical payloads.
            return
        StandardLibrary._validate_governance_admissibility(
            entry=entry,
            governance_profile_id=governance_profile_id,
            governanceMetadata=governance_metadata,
        )

    @staticmethod
    def _infer_namespace(source: Path, namespace_hint: str | None = None) -> str:
        """Resolve a namespace from a declared hint or the source path layout.

        AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §4 (A2 CODIFIED, fail-closed
        rider): resolution runs against declared carriers only — a namespace
        hint or a recognized path-layout part (``standard_library``,
        ``plugins``, ``workspace``, ``scena``). When neither carrier resolves,
        this fails closed instead of silently coercing to the workspace
        execution context: silent coercion would fabricate a namespace
        component of the canonical identity triple (ADR-0151).
        """
        if namespace_hint:
            hint = namespace_hint.lower()
            if hint in {"standard_library", "stdlib"}:
                return "stdlib"
            if hint in {"plugins", "plugin"}:
                return "plugins"
            if hint in {"workspace"}:
                return "workspace"
            if hint in {"scena"}:
                return "scena"

        parts = {part.lower() for part in source.parts}
        if "standard_library" in parts:
            return "stdlib"
        if "plugins" in parts:
            return "plugins"
        if "workspace" in parts:
            return "workspace"
        if "scena" in parts:
            return "scena"
        raise RegistryIdentityNamespaceError(
            f"source path {str(source)!r} resolves no namespace: expected a "
            "namespace hint or a path-layout part (standard_library, plugins, "
            "workspace, scena) — path-failure namespaces fail closed rather "
            "than coercing to the workspace execution context (fail-closed "
            "namespace resolution, ADR-0151; AD-REAL-CHO-02 §4)"
        )

    @staticmethod
    def _is_registry_collection_source(source: Path) -> bool:
        parts = {part.lower() for part in source.parts}
        return bool(parts & {"personas", "clusters"})

    @staticmethod
    def _is_fixture_compat_source(source: Path) -> bool:
        return source.name.lower() == "fixture.chord"


    def _attach_provenance_metadata(
        self,
        *,
        category: str,
        key: str,
        source: Path,
        namespace: str,
    ) -> None:
        """Attach provenance metadata to a loaded entry."""
        from chorais.registry_provenance_attacher import (
            create_provenance_metadata,
            ProvenanceContext,
            validate_provenance_metadata_shadow,
            record_provenance_diagnostics,
        )
        
        context = ProvenanceContext(
            source=namespace,
            source_type="loader",
            source_uri=str(source),
            entry_id=key,
            # Operational Metadata (AD-REAL-CHO-02 §6, RECLASSIFIED — SF-6):
            # the provenance record's version is a provenance-record field
            # (schema/provenance epoch), not the entry's identity version.
            version="1.0.0",
            namespace=namespace,
            loader_context={
                "category": category,
                "loader_name": "StandardLibrary",
            },
        )
        
        provenance = create_provenance_metadata(context)
        self.provenance_metadata[key] = provenance
        
        diagnostics = validate_provenance_metadata_shadow(provenance, key)
        record_provenance_diagnostics(self, diagnostics)

    def _merge_provenance_for_overlay(
        self,
        *,
        base_key: str,
        overlay_key: str,
        merge_point: str = "overlay_merge",
    ) -> None:
        """Merge provenance when overlays are applied."""
        from chorais.registry_provenance_attacher import (
            merge_provenance_metadata,
            validate_provenance_metadata_shadow,
            record_provenance_diagnostics,
        )
        
        base_provenance = self.provenance_metadata.get(base_key, {})
        overlay_provenance = self.provenance_metadata.get(overlay_key, {})
        
        if not base_provenance and not overlay_provenance:
            return
        
        if base_provenance and not overlay_provenance:
            # Use base as-is
            return
        
        if overlay_provenance and not base_provenance:
            # Use overlay as-is
            self.provenance_metadata[base_key] = overlay_provenance
            return
        
        # Merge both
        merged = merge_provenance_metadata(
            base_provenance,
            overlay_provenance,
            merge_point=merge_point,
        )
        self.provenance_metadata[base_key] = asdict(merged) if hasattr(merged, '__dataclass_fields__') else merged
        
        # Validate merged provenance
        diagnostics = validate_provenance_metadata_shadow(merged if isinstance(merged, dict) else asdict(merged), base_key)
        record_provenance_diagnostics(self, diagnostics)

    def _attach_federation_metadata(
        self,
        *,
        category: str,
        key: str,
        source: Path,
        namespace: str,
    ) -> None:
        source_type = "plugin" if namespace == "plugins" else namespace
        federation_context = FederationContext(
            category=category,
            entry_name=key,
            source_id=f"{source_type}:{key}",
            source_type=source_type,
            source_uri=str(source),
            boundary="loader_ingestion",
        )
        metadata = project_federation_metadata(federation_context)
        metadata_key = f"{category}:{key}"
        self.federation_metadata[metadata_key] = metadata
        self.federation_metadata[f"{category}:{key}:{namespace}"] = metadata

        entry = {
            "category": category,
            "entry_name": key,
            "provenance_metadata": self.provenance_metadata.get(key, {}),
            "governanceMetadata": self.governance_metadata.get(metadata_key, {}),
        }
        attach_federation_metadata(entry, metadata)
        diagnostics = validate_federation_metadata(entry, federation_context)
        record_federation_diagnostics(self, diagnostics)

    def _merge_federation_for_overlay(
        self,
        *,
        base_key: str,
        overlay_key: str,
        merge_point: str = "overlay_merge",
    ) -> None:
        base_metadata = self.federation_metadata.get(base_key)
        overlay_metadata = self.federation_metadata.get(overlay_key)
        if not base_metadata and not overlay_metadata:
            return

        merged = merge_federation_metadata(base_metadata, overlay_metadata, merge_point=merge_point)
        self.federation_metadata[base_key] = merged
        category, entry_name = (base_key.split(":", 1) + [""])[:2]
        context = FederationContext(
            category=category or "governor",
            entry_name=entry_name or base_key,
            source_id=str(merged.get("source_id", "unknown")),
            source_type=str(merged.get("source_type", "unknown")),
            source_uri=str(merged.get("source_uri", "unknown")),
            boundary="loader_overlay_merge",
        )
        target_entry = {
            "category": category,
            "entry_name": entry_name,
            "federation_metadata": merged,
            "provenance_metadata": self.provenance_metadata.get(entry_name, {}),
            "governanceMetadata": self.governance_metadata.get(base_key, {}),
        }
        diagnostics = validate_federation_metadata(target_entry, context)
        record_federation_diagnostics(self, diagnostics)


# ---------------------------------------------------------------------------
# Loader
# ---------------------------------------------------------------------------


class StandardLibrary:
    """
    Discovers and loads all standard-library chord files into a
    :class:`StdlibRegistry`.

    Usage::

        registry = StdlibRegistry()
        StandardLibrary.load_all(registry)
    """

    _PERSONAS_DIR = "personas"
    _CLUSTERS_DIR = "clusters"
    _EXPANSIONS_DIR = "expansions"
    _EXPANSION_CATEGORIES = _EXPANSION_CATEGORIES

    @classmethod
    def _stdlib_root(cls) -> Path:
        """Default root: ``standard_library/`` sibling of the project root."""
        # __file__ is chord/stdlib/loader.py  →  ../../standard_library
        return Path(__file__).resolve().parent.parent.parent / "standard_library"

    @classmethod
    def _plugins_root(cls) -> Path:
        """Default plugin root: `plugins/` sibling of the project root."""
        return Path(__file__).resolve().parent.parent.parent / "plugins"

    @classmethod
    def _workspace_root(cls) -> Path:
        """Default workspace root: `workspace/` sibling of the project root."""
        return Path(__file__).resolve().parent.parent.parent / "workspace"

    @classmethod
    def _scena_root(cls) -> Path:
        """Default scena root: `scena/` sibling of the project root."""
        return Path(__file__).resolve().parent.parent.parent / "scena"

    @classmethod
    def resolution_layers(
        cls,
        *,
        stdlib_path: Path | None = None,
        plugins_path: Path | None = None,
        workspace_path: Path | None = None,
        scena_path: Path | None = None,
    ) -> list[ResolutionLayer]:
        """Return recognized resolution layers in deterministic precedence order."""
        stdlib_root = Path(stdlib_path) if stdlib_path is not None else cls._stdlib_root()
        plugins_root = Path(plugins_path) if plugins_path is not None else cls._plugins_root()
        workspace_root = Path(workspace_path) if workspace_path is not None else cls._workspace_root()
        scena_root = Path(scena_path) if scena_path is not None else cls._scena_root()

        return [
            ResolutionLayer(
                name="standard_library",
                path=stdlib_root,
                enabled=True,
                present=stdlib_root.exists(),
            ),
            ResolutionLayer(
                name="plugins",
                path=plugins_root,
                enabled=True,
                present=plugins_root.exists(),
            ),
            ResolutionLayer(
                name="workspace",
                path=workspace_root,
                enabled=True,
                present=workspace_root.exists(),
            ),
            ResolutionLayer(
                name="scena",
                path=scena_root,
                enabled=True,
                present=scena_root.exists(),
            ),
        ]

    @classmethod
    def scan_scena_root(
        cls,
        scena_path: Path | None = None,
    ) -> Path | None:
        """Probe for the scena overlay root without loading scena artifacts."""
        scena_root = Path(scena_path) if scena_path is not None else cls._scena_root()
        if not scena_root.exists():
            return None

        return scena_root

    @classmethod
    def scan_scena_placeholder(
        cls,
        scena_path: Path | None = None,
    ) -> Path | None:
        """Compatibility alias for scan_scena_root()."""
        return cls.scan_scena_root(scena_path=scena_path)

    @classmethod
    def load_scena_registry(
        cls,
        registry: StdlibRegistry,
        scena_path: Path | None = None,
    ) -> None:
        """Load scena registry overlays into the highest-precedence registry layer."""
        scena_root = Path(scena_path) if scena_path is not None else cls._scena_root()
        if not scena_root.exists():
            registry.replace_registry_overlay("scena", {})
            return

        merged_entries: dict[str, ScalarIR] = {}
        # SF-2 REMOVED (AD-REAL-CHO-02 §6): the scena registry overlay's
        # identity version is DECLARED by the enclosing scena(s) whose registry
        # blocks contribute entries — the same declared-IR.version carrier as
        # the primary stdlib path. Divergent declared versions across
        # contributing scenas fail closed; nothing is fabricated.
        declared_versions: set[str] = set()
        validator = IRValidator()

        for path in cls._discover(scena_root):
            try:
                ast = parse_chord_file(str(path))
                file_ir = IRBuilder().build_file_ir(ast)
                for scena_key in sorted(file_ir.scenas):
                    scena_ir = file_ir.scenas[scena_key]
                    validator.validate_scena(scena_ir)
                    contributed = False
                    for key in sorted(scena_ir.registry.entries):
                        value = scena_ir.registry.entries[key]
                        if not isinstance(value, StringIR):
                            raise ValueError(
                                f"scena registry entry '{key}' must be a non-empty string path"
                            )
                        merged_entries[key] = copy.deepcopy(value)
                        contributed = True
                    if contributed:
                        declared = str(scena_ir.version).strip()
                        if not declared:
                            raise RegistryIdentityVersionError(
                                f"scena '{scena_key}' in {path} contributes registry "
                                "overlay entries but declares no identity version "
                                "(fail-closed versioning, ADR-0151; AD-REAL-CHO-02 §6 SF-2 REMOVED)"
                            )
                        declared_versions.add(declared)
            except Exception as exc:
                raise StdlibLoadError(path, exc) from exc

        if merged_entries and len(declared_versions) != 1:
            raise RegistryIdentityVersionError(
                "scena registry overlay entries declare divergent identity "
                f"versions {sorted(declared_versions)!r}; a registry overlay "
                "layer carries exactly one declared identity version "
                "(fail-closed versioning, ADR-0151; AD-REAL-CHO-02 §6 SF-2 REMOVED)"
            )

        registry.replace_registry_overlay(
            "scena",
            merged_entries,
            identity_version=next(iter(declared_versions)) if declared_versions else None,
        )

    @classmethod
    def load_all(
        cls,
        registry: StdlibRegistry,
        base_path: Path | None = None,
    ) -> None:
        """
        Parse, validate, and register every chord file in the standard library.

        :param registry: Target :class:`StdlibRegistry` to populate.
        :param base_path: Path to the ``standard_library/`` directory.
                          Defaults to the repo-local ``standard_library/``.
        :raises StdlibLoadError: If any file fails to parse or validate.
        :raises DuplicateStdlibError: If two files declare the same qualified key.
        """
        root = Path(base_path) if base_path is not None else cls._stdlib_root()
        validate_standard_library_structure(root)
        personas_root = root / cls._PERSONAS_DIR
        clusters_root = root / cls._CLUSTERS_DIR
        expansions_root = root / cls._EXPANSIONS_DIR

        for path in cls._discover(personas_root):
            cls._load_persona_file(path, personas_root, registry)

        for path in cls._discover(clusters_root):
            cls._load_cluster_file(path, clusters_root, registry)

        cls._load_expansions(registry=registry, expansions_root=expansions_root)
        registry._ensure_registry_layer("standard_library")

    @classmethod
    def load_plugins(
        cls,
        registry: StdlibRegistry,
        plugins_path: Path | None = None,
        stdlib_path: Path | None = None,
    ) -> None:
        """
        Parse, validate, and register plugin personas/clusters.

        Plugins must load after standard library and cannot:
        - use protected standard-library namespaces
        - shadow existing standard-library items
        """
        if not registry.personas and not registry.clusters and not registry.expansions:
            raise PluginLoadOrderError(
                "Plugins must be loaded after standard library items are present in the registry"
            )

        plugin_root = Path(plugins_path) if plugins_path is not None else cls._plugins_root()
        if not plugin_root.exists():
            return

        cls._enforce_reserved_plugin_categories(plugin_root)

        stdlib_root = Path(stdlib_path) if stdlib_path is not None else cls._stdlib_root()
        protected_namespace_ids = cls._protected_stdlib_namespace_ids(stdlib_root)

        personas_root = plugin_root / cls._PERSONAS_DIR
        clusters_root = plugin_root / cls._CLUSTERS_DIR
        expansions_root = plugin_root / cls._EXPANSIONS_DIR

        for path in cls._discover(personas_root):
            cls._load_plugin_persona_file(
                path=path,
                collection_root=personas_root,
                registry=registry,
                protected_namespace_ids=protected_namespace_ids,
                stdlib_root=stdlib_root,
            )

        for path in cls._discover(clusters_root):
            cls._load_plugin_cluster_file(
                path=path,
                collection_root=clusters_root,
                registry=registry,
                protected_namespace_ids=protected_namespace_ids,
                stdlib_root=stdlib_root,
            )

        cls._load_plugin_expansions(
            registry=registry,
            expansions_root=expansions_root,
            protected_namespace_ids=protected_namespace_ids,
            stdlib_root=stdlib_root,
        )
        registry._ensure_registry_layer("plugins")

    @classmethod
    def _load_workspace_persona_file(
        cls,
        path: Path,
        collection_root: Path,
        registry: StdlibRegistry,
        protected_namespace_ids: set[str],
        stdlib_root: Path,
    ) -> None:
        try:
            ast = parse_chord_file(str(path))
            file_ir = IRBuilder().build_file_ir(ast)
            IRValidator().validate_file(file_ir)
        except Exception as exc:
            raise StdlibLoadError(path, exc) from exc

        if file_ir.clusters:
            raise CategoryEnforcementError(path, expected="persona", found="cluster")

        cls._validate_file_governance_profiles(registry=registry, file_ir=file_ir, path=path)
        cls._register_profile_posture_definitions(registry=registry, file_ir=file_ir, source=path)

        namespace = cls._namespace_from_path(path, collection_root)
        namespace_id = cls._namespace_id_from_path(path, collection_root)
        cls._enforce_workspace_namespace_policy(namespace_id, path, protected_namespace_ids)

        for persona_ir in file_ir.personas.values():
            cls._enforce_declared_identity(
                path=path,
                collection_root=collection_root,
                kind="persona",
                declared_name=persona_ir.name,
                declared_version=persona_ir.version,
            )
            key = cls._qualified_key(namespace, persona_ir.name, persona_ir.version)
            if key in registry.personas:
                if cls._is_under_root(registry._persona_sources[key], stdlib_root):
                    raise StandardLibraryOverrideError("persona")
                raise WorkspaceShadowingError(
                    kind="persona",
                    key=key,
                    existing=registry._persona_sources[key],
                    workspace_path=path,
                )
            registry.register_persona(key, persona_ir, path)

    @classmethod
    def _load_workspace_cluster_file(
        cls,
        path: Path,
        collection_root: Path,
        registry: StdlibRegistry,
        protected_namespace_ids: set[str],
        stdlib_root: Path,
    ) -> None:
        try:
            ast = parse_chord_file(str(path))
            file_ir = IRBuilder().build_file_ir(ast)
            IRValidator().validate_file(file_ir)
        except Exception as exc:
            raise StdlibLoadError(path, exc) from exc

        if file_ir.personas:
            raise CategoryEnforcementError(path, expected="cluster", found="persona")

        cls._validate_file_governance_profiles(registry=registry, file_ir=file_ir, path=path)
        cls._register_profile_posture_definitions(registry=registry, file_ir=file_ir, source=path)

        namespace = cls._namespace_from_path(path, collection_root)
        namespace_id = cls._namespace_id_from_path(path, collection_root)
        cls._enforce_workspace_namespace_policy(namespace_id, path, protected_namespace_ids)

        for cluster_ir in file_ir.clusters.values():
            cls._enforce_declared_identity(
                path=path,
                collection_root=collection_root,
                kind="cluster",
                declared_name=cluster_ir.name,
                declared_version=cluster_ir.version,
            )
            key = cls._qualified_key(namespace, cluster_ir.name, cluster_ir.version)
            if key in registry.clusters:
                if cls._is_under_root(registry._cluster_sources[key], stdlib_root):
                    raise StandardLibraryOverrideError("cluster")
                raise WorkspaceShadowingError(
                    kind="cluster",
                    key=key,
                    existing=registry._cluster_sources[key],
                    workspace_path=path,
                )
            registry.register_cluster(key, cluster_ir, path)

    @classmethod
    def _load_workspace_expansions(
        cls,
        registry: StdlibRegistry,
        expansions_root: Path,
        protected_namespace_ids: set[str],
        stdlib_root: Path,
    ) -> None:
        cls._validate_known_expansion_categories(expansions_root)
        if not expansions_root.exists():
            return
        for category in sorted(_EXPANSION_CATEGORIES):
            category_root = expansions_root / category
            for path in cls._discover(category_root):
                cls._load_workspace_expansion_file(
                    path=path,
                    category_root=category_root,
                    expected_category=category,
                    registry=registry,
                    protected_namespace_ids=protected_namespace_ids,
                    stdlib_root=stdlib_root,
                )

    @classmethod
    def _load_workspace_expansion_file(
        cls,
        path: Path,
        category_root: Path,
        expected_category: str,
        registry: StdlibRegistry,
        protected_namespace_ids: set[str],
        stdlib_root: Path,
    ) -> None:
        cls._validate_expansion_path(
            path=path,
            category_root=category_root,
            expected_category=expected_category,
        )
        try:
            ast = parse_chord_file(str(path))
            file_ir = IRBuilder().build_file_ir(ast)
            IRValidator().validate_file(file_ir)
        except Exception as exc:
            raise StdlibLoadError(path, exc) from exc

        if file_ir.personas or file_ir.clusters or file_ir.assemblies:
            raise ExpansionCategoryEnforcementError(path, expected="expansion", found="non-expansion")

        cls._register_profile_posture_definitions(registry=registry, file_ir=file_ir, source=path)

        namespace = cls._namespace_from_path(path, category_root)
        namespace_id = cls._expansion_namespace_id_from_path(
            path,
            category_root,
            expected_category,
        )
        if namespace_id in protected_namespace_ids:
            raise WorkspaceNamespaceProtectedError(namespace_id, path)
        if namespace_id in registry._locked_expansion_namespaces:
            raise ExpansionNamespaceProtectedError(namespace_id, path, "plugins")
        cls._enforce_workspace_namespace_policy(namespace_id, path, protected_namespace_ids)

        for expansion_ir in file_ir.expansions.values():
            if expansion_ir.category != expected_category:
                raise ExpansionCategoryMismatchError(path, expected_category, expansion_ir.category)

            cls._enforce_declared_identity(
                path=path,
                collection_root=category_root,
                kind="expansion",
                declared_name=expansion_ir.name,
                declared_version=expansion_ir.version,
            )
            key = cls._expansion_registry_key(
                expected_category,
                namespace,
                expansion_ir.name,
                expansion_ir.version,
            )
            if key in registry.expansions:
                if cls._is_under_root(registry._expansion_sources[key], stdlib_root):
                    raise StandardLibraryOverrideError("expansion")
                registry.replace_expansion(key, expansion_ir, path)
            else:
                registry.register_expansion(key, expansion_ir, path)
            if cls._is_namespace_locked(expansion_ir):
                registry._locked_expansion_namespaces.add(namespace_id)

    @classmethod
    def load_workspace(
        cls,
        registry: StdlibRegistry,
        workspace_path: Path | None = None,
        stdlib_path: Path | None = None,
    ) -> None:
        """
        Parse, validate, and register workspace personas/clusters.

        Workspace files must load after standard library and cannot:
        - use protected standard-library namespaces
        - shadow existing standard-library items
        """
        if not registry.personas and not registry.clusters and not registry.expansions:
            raise WorkspaceLoadOrderError(
                "Workspace files must be loaded after standard library items are present in the registry"
            )

        workspace_root = Path(workspace_path) if workspace_path is not None else cls._workspace_root()
        if not workspace_root.exists():
            return

        stdlib_root = Path(stdlib_path) if stdlib_path is not None else cls._stdlib_root()
        protected_namespace_ids = cls._protected_stdlib_namespace_ids(stdlib_root)

        personas_root = workspace_root / cls._PERSONAS_DIR
        clusters_root = workspace_root / cls._CLUSTERS_DIR
        expansions_root = workspace_root / cls._EXPANSIONS_DIR

        for path in cls._discover(personas_root):
            cls._load_workspace_persona_file(
                path=path,
                collection_root=personas_root,
                registry=registry,
                protected_namespace_ids=protected_namespace_ids,
                stdlib_root=stdlib_root,
            )

        for path in cls._discover(clusters_root):
            cls._load_workspace_cluster_file(
                path=path,
                collection_root=clusters_root,
                registry=registry,
                protected_namespace_ids=protected_namespace_ids,
                stdlib_root=stdlib_root,
            )

        cls._load_workspace_expansions(
            registry=registry,
            expansions_root=expansions_root,
            protected_namespace_ids=protected_namespace_ids,
            stdlib_root=stdlib_root,
        )
        registry._ensure_registry_layer("workspace")

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _discover(collection_root: Path) -> Iterator[Path]:
        """Yield all ``*.chord`` files under *collection_root*, sorted for determinism."""
        if not collection_root.exists():
            return
        yield from sorted(collection_root.rglob("*.chord"))

    @staticmethod
    def _namespace_from_path(chord_path: Path, collection_root: Path) -> str:
        """
        Derive the dot-separated namespace from the chord file's location.

        The path relative to *collection_root* looks like::

            [ns_part ...] / <name_dir> / <version_dir> / <stem>.chord

        The namespace is every component before the ``<name_dir>/<version_dir>`` pair.
        Returns an empty string when the file lives directly under
        ``<name_dir>/<version_dir>`` with no intervening directories.
        """
        rel_parts = chord_path.relative_to(collection_root).parts
        # parts[-1] = filename, parts[-2] = version_dir, parts[-3] = name_dir
        # everything before [-3] is the namespace
        namespace_parts = rel_parts[:-3]
        return ".".join(namespace_parts)

    @staticmethod
    def _qualified_key(namespace: str, name: str, version: str) -> str:
        if namespace:
            return f"{namespace}.{name}@{version}"
        return f"{name}@{version}"

    @classmethod
    def _expansion_registry_key(
        cls,
        category: str,
        namespace: str,
        name: str,
        version: str,
    ) -> str:
        q = cls._qualified_key(namespace, name, version)
        return f"expansions.{category}.{q}"

    @classmethod
    def _expansion_namespace_id_from_path(
        cls,
        chord_path: Path,
        category_root: Path,
        category: str,
    ) -> str:
        rel_parts = chord_path.relative_to(category_root).parts
        namespace_parts = ["expansions", category]
        namespace_parts.extend(list(rel_parts[:-2]))
        return ".".join(namespace_parts)

    @staticmethod
    def _is_namespace_locked(expansion_ir: ExpansionIR) -> bool:
        locked = expansion_ir.fields.get("namespace_locked")
        if locked is not None:
            return bool(getattr(locked, "value", False))

        # Some expansion field maps are represented as a generic map-entry pair
        # with "key" and "value" entries.
        entry_key = expansion_ir.fields.get("key")
        entry_value = expansion_ir.fields.get("value")
        if getattr(entry_key, "value", None) == "namespace_locked":
            return bool(getattr(entry_value, "value", False))

        return False
    @classmethod
    def _validate_expansion_path(
        cls,
        *,
        path: Path,
        category_root: Path,
        expected_category: str,
    ) -> None:
        rel_parts = path.relative_to(category_root).parts
        if len(rel_parts) < 3:
            raise ExpansionCategoryEnforcementError(path, "<namespace?>/<name>/<version>/<file>.chord", "too_shallow")

        namespace_parts = rel_parts[:-3]
        name_dir = rel_parts[-3]
        version_dir = rel_parts[-2]
        file_stem = path.stem

        if any(not _SNAKE_CASE_RE.fullmatch(part) for part in namespace_parts):
            raise ExpansionCategoryEnforcementError(path, "snake_case namespace", "invalid_namespace")
        if not _SNAKE_CASE_RE.fullmatch(name_dir):
            raise ExpansionCategoryEnforcementError(path, "snake_case name", name_dir)
        if not _SEMVER_DIR_RE.fullmatch(version_dir):
            raise ExpansionCategoryEnforcementError(path, "semver directory", version_dir)
        if not _SNAKE_CASE_RE.fullmatch(file_stem):
            raise ExpansionCategoryEnforcementError(path, "snake_case filename", file_stem)
        if file_stem != name_dir:
            raise ExpansionCategoryEnforcementError(path, f"filename {name_dir}.chord", f"filename {file_stem}.chord")

        category_dir = category_root.name
        if category_dir != expected_category:
            raise ExpansionCategoryEnforcementError(path, expected_category, category_dir)

    @classmethod
    def _validate_known_expansion_categories(cls, expansions_root: Path) -> None:
        if not expansions_root.exists():
            return
        for entry in sorted(expansions_root.iterdir()):
            if not entry.is_dir():
                continue
            if entry.name not in _EXPANSION_CATEGORIES:
                raise ExpansionCategoryEnforcementError(
                    entry,
                    f"one of {sorted(_EXPANSION_CATEGORIES)}",
                    entry.name,
                )

    @staticmethod
    def _snake_to_pascal(snake_name: str) -> str:
        return "".join(segment[:1].upper() + segment[1:] for segment in snake_name.split("_"))

    @staticmethod
    def _major_minor_version(version: str) -> str:
        if not _SEMVER_DIR_RE.fullmatch(version):
            return version
        parts = version.split(".")
        return f"{parts[0]}.{parts[1]}"

    @classmethod
    def _expected_declared_identity_from_path(
        cls,
        chord_path: Path,
        collection_root: Path,
    ) -> tuple[str, str]:
        rel_parts = chord_path.relative_to(collection_root).parts
        name_dir = rel_parts[-3]
        version_dir = rel_parts[-2]
        expected_name = cls._snake_to_pascal(name_dir)
        expected_version = cls._major_minor_version(version_dir)
        return expected_name, expected_version

    @classmethod
    def _enforce_declared_identity(
        cls,
        *,
        path: Path,
        collection_root: Path,
        kind: str,
        declared_name: str,
        declared_version: str,
    ) -> None:
        expected_name, expected_version = cls._expected_declared_identity_from_path(path, collection_root)
        found_version = cls._major_minor_version(declared_version)
        if declared_name != expected_name or found_version != expected_version:
            raise DeclaredIdentityMismatchError(
                path=path,
                kind=kind,
                expected_name=expected_name,
                expected_version=expected_version,
                found_name=declared_name,
                found_version=declared_version,
            )

    @classmethod
    def _protected_stdlib_namespace_ids(cls, stdlib_root: Path) -> set[str]:
        namespace_ids: set[str] = set()
        for _kind, namespace_key, _ in resolve_standard_library_namespaces(stdlib_root):
            name, _version = namespace_key.split("@", 1)
            namespace_ids.add(name)
        return namespace_ids

    @staticmethod
    def _namespace_id_from_path(chord_path: Path, collection_root: Path) -> str:
        rel_parts = chord_path.relative_to(collection_root).parts
        # [ns_part ...] / <name_dir> / <version_dir> / <file>.chord
        namespace_parts = list(rel_parts[:-2])
        return ".".join(namespace_parts)

    @classmethod
    def _enforce_reserved_plugin_categories(cls, plugin_root: Path) -> None:
        # Top-level reservation: plugins/<reserved>/... is not allowed.
        for reserved in _RESERVED_FUTURE_CATEGORIES:
            reserved_path = plugin_root / reserved
            if reserved_path.exists():
                raise ReservedCategoryError(reserved, reserved_path)

    @staticmethod
    def _is_under_root(path: Path, root: Path) -> bool:
        try:
            path.resolve().relative_to(root.resolve())
            return True
        except Exception:
            return False

    @staticmethod
    def _enforce_plugin_namespace_policy(
        namespace_id: str,
        path: Path,
        protected_namespace_ids: set[str],
    ) -> None:
        if not namespace_id:
            return

        root_segment = namespace_id.split(".", 1)[0]
        if root_segment in _RESERVED_FUTURE_CATEGORIES:
            raise ReservedCategoryError(root_segment, path)

        if namespace_id in protected_namespace_ids:
            raise PluginNamespaceProtectedError(namespace_id, path)

    @staticmethod
    def _enforce_workspace_namespace_policy(
        namespace_id: str,
        path: Path,
        protected_namespace_ids: set[str],
    ) -> None:
        if not namespace_id:
            return
        if namespace_id in protected_namespace_ids:
            raise WorkspaceNamespaceProtectedError(namespace_id, path)

    @staticmethod
    def _normalized_explicit_profile_refs(
        profile_refs: list[str],
        profile: str | None,
    ) -> list[str]:
        refs: list[str] = []
        for raw_ref in profile_refs:
            if isinstance(raw_ref, str):
                candidate = raw_ref.strip()
                if candidate and candidate not in refs:
                    refs.append(candidate)
        if isinstance(profile, str):
            candidate = profile.strip()
            if candidate and candidate not in refs:
                refs.append(candidate)
        return refs

    @classmethod
    def _validate_file_governance_profiles(
        cls,
        *,
        registry: StdlibRegistry,
        file_ir: ChordFileIR,
        path: Path,
    ) -> None:
        """Validate explicit governance profile admissibility for stdlib entities.

        G-S1 shadow-API remediation:
        - canonical replacement for prior shadow admissibility paths
        - explicit-only profile declaration checks
        - no implicit profile synthesis

        G-P1 governance-profile remediation:
        - accept only explicit profile declarations (`profile_refs` / `profile`)
        - disallow implicit/default synthesis
        - validate resolved profile ids against file+registry profile sets
        """

        file_profiles = set(file_ir.profiles.keys())
        registry_profiles = set(registry.profiles.keys())
        known_profiles = file_profiles | registry_profiles

        for persona_ir in file_ir.personas.values():
            refs = cls._normalized_explicit_profile_refs(
                list(persona_ir.profile_refs),
                persona_ir.profile,
            )
            if refs:
                missing = sorted(ref for ref in refs if ref not in known_profiles)
                if missing:
                    raise DefaultProfileResolutionError(
                        "Profile resolution failed for persona "
                        f"stdlib profile resolution failed for '{persona_ir.name}@{persona_ir.version}': unknown profile refs {missing}"
                    )
                persona_ir.profile_refs = refs

        for cluster_ir in file_ir.clusters.values():
            refs = cls._normalized_explicit_profile_refs(
                list(cluster_ir.profile_refs),
                cluster_ir.profile,
            )
            if refs:
                missing = sorted(ref for ref in refs if ref not in known_profiles)
                if missing:
                    raise DefaultProfileResolutionError(
                        "Profile resolution failed for cluster "
                        f"stdlib profile resolution failed for '{cluster_ir.name}@{cluster_ir.version}': unknown profile refs {missing}"
                    )
                cluster_ir.profile_refs = refs

    @classmethod
    def _validate_governance_admissibility(
        cls,
        *,
        entry: RegistryEntry,
        governance_profile_id: str,
        governanceMetadata: dict[str, Any],
    ) -> None:
        if not governance_profile_id.strip():
            raise DefaultProfileResolutionError(
                f"Canonical governance admissibility failed for {entry.category.value}:{entry.id}: "
                "governance_profile_id must be non-empty"
            )
        validate_runtime_governance_admissibility(
            governance_profile_id=governance_profile_id,
            governance_metadata=governanceMetadata,
            namespace_hint=entry.namespace,
            persona_id=entry.id.lower() if entry.category.value == "persona" else None,
            cluster_id=entry.id.lower() if entry.category.value == "cluster" else None,
        )

    @classmethod
    def _load_persona_file(
        cls,
        path: Path,
        collection_root: Path,
        registry: StdlibRegistry,
    ) -> None:
        try:
            ast = parse_chord_file(str(path))
            file_ir = IRBuilder().build_file_ir(ast)
            IRValidator().validate_file(file_ir)
        except Exception as exc:
            raise StdlibLoadError(path, exc) from exc

        if file_ir.clusters:
            raise CategoryEnforcementError(path, expected="persona", found="cluster")

        cls._validate_file_governance_profiles(registry=registry, file_ir=file_ir, path=path)

        cls._register_profile_posture_definitions(registry=registry, file_ir=file_ir, source=path)

        namespace = cls._namespace_from_path(path, collection_root)

        for persona_ir in file_ir.personas.values():
            cls._enforce_declared_identity(
                path=path,
                collection_root=collection_root,
                kind="persona",
                declared_name=persona_ir.name,
                declared_version=persona_ir.version,
            )
            key = cls._qualified_key(namespace, persona_ir.name, persona_ir.version)
            registry.register_persona(key, persona_ir, path)

    @classmethod
    def _register_profile_posture_definitions(
        cls,
        *,
        registry: StdlibRegistry,
        file_ir: ChordFileIR,
        source: Path,
    ) -> None:
        for key, profile_ir in file_ir.profiles.items():
            registry.register_profile(key, profile_ir, source)
        for key, posture_ir in file_ir.postures.items():
            registry.register_posture(key, posture_ir, source)

    @classmethod
    def _load_cluster_file(
        cls,
        path: Path,
        collection_root: Path,
        registry: StdlibRegistry,
    ) -> None:
        try:
            ast = parse_chord_file(str(path))
            file_ir = IRBuilder().build_file_ir(ast)
            IRValidator().validate_file(file_ir)
        except Exception as exc:
            raise StdlibLoadError(path, exc) from exc

        if file_ir.personas:
            raise CategoryEnforcementError(path, expected="cluster", found="persona")

        cls._validate_file_governance_profiles(registry=registry, file_ir=file_ir, path=path)

        cls._register_profile_posture_definitions(registry=registry, file_ir=file_ir, source=path)

        namespace = cls._namespace_from_path(path, collection_root)

        for cluster_ir in file_ir.clusters.values():
            cls._enforce_declared_identity(
                path=path,
                collection_root=collection_root,
                kind="cluster",
                declared_name=cluster_ir.name,
                declared_version=cluster_ir.version,
            )
            key = cls._qualified_key(namespace, cluster_ir.name, cluster_ir.version)
            registry.register_cluster(key, cluster_ir, path)

    @classmethod
    def _load_expansions(
        cls,
        registry: StdlibRegistry,
        expansions_root: Path,
    ) -> None:
        cls._validate_known_expansion_categories(expansions_root)
        if not expansions_root.exists():
            return
        for category in sorted(_EXPANSION_CATEGORIES):
            category_root = expansions_root / category
            for path in cls._discover(category_root):
                cls._load_expansion_file(
                    path=path,
                    category_root=category_root,
                    expected_category=category,
                    registry=registry,
                )

    @classmethod
    def _load_expansion_file(
        cls,
        path: Path,
        category_root: Path,
        expected_category: str,
        registry: StdlibRegistry,
    ) -> None:
        cls._validate_expansion_path(
            path=path,
            category_root=category_root,
            expected_category=expected_category,
        )
        try:
            ast = parse_chord_file(str(path))
            file_ir = IRBuilder().build_file_ir(ast)
            IRValidator().validate_file(file_ir)
        except Exception as exc:
            raise StdlibLoadError(path, exc) from exc

        if file_ir.personas or file_ir.clusters or file_ir.assemblies:
            raise ExpansionCategoryEnforcementError(path, expected="expansion", found="non-expansion")

        cls._register_profile_posture_definitions(registry=registry, file_ir=file_ir, source=path)

        namespace = cls._namespace_from_path(path, category_root)
        namespace_id = cls._expansion_namespace_id_from_path(path, category_root, expected_category)
        for expansion_ir in file_ir.expansions.values():
            if expansion_ir.category != expected_category:
                raise ExpansionCategoryMismatchError(
                    path=path,
                    expected=expected_category,
                    found=expansion_ir.category,
                )
            cls._enforce_declared_identity(
                path=path,
                collection_root=category_root,
                kind="expansion",
                declared_name=expansion_ir.name,
                declared_version=expansion_ir.version,
            )
            key = cls._expansion_registry_key(
                expected_category,
                namespace,
                expansion_ir.name,
                expansion_ir.version,
            )
            if key in registry.expansions:
                if cls._is_under_root(registry._expansion_sources[key], category_root):
                    raise StandardLibraryOverrideError("expansion")
                # Workspace layer intentionally overrides plugin-defined expansions
                # unless namespace locking is active.
                registry.replace_expansion(key, expansion_ir, path)
            else:
                registry.register_expansion(key, expansion_ir, path)
            if cls._is_namespace_locked(expansion_ir):
                registry._locked_expansion_namespaces.add(namespace_id)

    @classmethod
    def _load_plugin_persona_file(
        cls,
        path: Path,
        collection_root: Path,
        registry: StdlibRegistry,
        protected_namespace_ids: set[str],
        stdlib_root: Path,
    ) -> None:
        try:
            ast = parse_chord_file(str(path))
            file_ir = IRBuilder().build_file_ir(ast)
            IRValidator().validate_file(file_ir)
        except Exception as exc:
            raise StdlibLoadError(path, exc) from exc

        if file_ir.clusters:
            raise CategoryEnforcementError(path, expected="persona", found="cluster")

        cls._validate_file_governance_profiles(registry=registry, file_ir=file_ir, path=path)

        cls._register_profile_posture_definitions(registry=registry, file_ir=file_ir, source=path)

        namespace = cls._namespace_from_path(path, collection_root)
        namespace_id = cls._namespace_id_from_path(path, collection_root)
        cls._enforce_plugin_namespace_policy(namespace_id, path, protected_namespace_ids)

        for persona_ir in file_ir.personas.values():
            cls._enforce_declared_identity(
                path=path,
                collection_root=collection_root,
                kind="persona",
                declared_name=persona_ir.name,
                declared_version=persona_ir.version,
            )
            key = cls._qualified_key(namespace, persona_ir.name, persona_ir.version)
            if key in registry.personas:
                if cls._is_under_root(registry._persona_sources[key], stdlib_root):
                    raise StandardLibraryOverrideError("persona")
                raise PluginShadowingError(
                    kind="persona",
                    key=key,
                    existing=registry._persona_sources[key],
                    plugin_path=path,
                )
            registry.register_persona(key, persona_ir, path)

    @classmethod
    def _load_plugin_cluster_file(
        cls,
        path: Path,
        collection_root: Path,
        registry: StdlibRegistry,
        protected_namespace_ids: set[str],
        stdlib_root: Path,
    ) -> None:
        try:
            ast = parse_chord_file(str(path))
            file_ir = IRBuilder().build_file_ir(ast)
            IRValidator().validate_file(file_ir)
        except Exception as exc:
            raise StdlibLoadError(path, exc) from exc

        if file_ir.personas:
            raise CategoryEnforcementError(path, expected="cluster", found="persona")

        cls._validate_file_governance_profiles(registry=registry, file_ir=file_ir, path=path)

        cls._register_profile_posture_definitions(registry=registry, file_ir=file_ir, source=path)

        namespace = cls._namespace_from_path(path, collection_root)
        namespace_id = cls._namespace_id_from_path(path, collection_root)
        cls._enforce_plugin_namespace_policy(namespace_id, path, protected_namespace_ids)

        for cluster_ir in file_ir.clusters.values():
            cls._enforce_declared_identity(
                path=path,
                collection_root=collection_root,
                kind="cluster",
                declared_name=cluster_ir.name,
                declared_version=cluster_ir.version,
            )
            key = cls._qualified_key(namespace, cluster_ir.name, cluster_ir.version)
            if key in registry.clusters:
                if cls._is_under_root(registry._cluster_sources[key], stdlib_root):
                    raise StandardLibraryOverrideError("cluster")
                raise PluginShadowingError(
                    kind="cluster",
                    key=key,
                    existing=registry._cluster_sources[key],
                    plugin_path=path,
                )
            registry.register_cluster(key, cluster_ir, path)

    @classmethod
    def _load_plugin_expansions(
        cls,
        registry: StdlibRegistry,
        expansions_root: Path,
        protected_namespace_ids: set[str],
        stdlib_root: Path,
    ) -> None:
        cls._validate_known_expansion_categories(expansions_root)
        if not expansions_root.exists():
            return
        for category in sorted(_EXPANSION_CATEGORIES):
            category_root = expansions_root / category
            for path in cls._discover(category_root):
                cls._load_plugin_expansion_file(
                    path=path,
                    category_root=category_root,
                    expected_category=category,
                    registry=registry,
                    protected_namespace_ids=protected_namespace_ids,
                    stdlib_root=stdlib_root,
                )

    @classmethod
    def _load_plugin_expansion_file(
        cls,
        path: Path,
        category_root: Path,
        expected_category: str,
        registry: StdlibRegistry,
        protected_namespace_ids: set[str],
        stdlib_root: Path,
    ) -> None:
        cls._validate_expansion_path(
            path=path,
            category_root=category_root,
            expected_category=expected_category,
        )
        try:
            ast = parse_chord_file(str(path))
            file_ir = IRBuilder().build_file_ir(ast)
            IRValidator().validate_file(file_ir)
        except Exception as exc:
            raise StdlibLoadError(path, exc) from exc

        if file_ir.personas or file_ir.clusters or file_ir.assemblies:
            raise ExpansionCategoryEnforcementError(path, expected="expansion", found="non-expansion")

        cls._register_profile_posture_definitions(registry=registry, file_ir=file_ir, source=path)

        namespace = cls._namespace_from_path(path, category_root)
        namespace_id = cls._expansion_namespace_id_from_path(
            path,
            category_root,
            expected_category,
        )
        if namespace_id in protected_namespace_ids:
            raise PluginNamespaceProtectedError(namespace_id, path)
        if namespace_id in registry._locked_expansion_namespaces:
            raise ExpansionNamespaceProtectedError(namespace_id, path, "plugins")
        cls._enforce_workspace_namespace_policy(namespace_id, path, protected_namespace_ids)

        for expansion_ir in file_ir.expansions.values():
            if expansion_ir.category != expected_category:
                raise ExpansionCategoryMismatchError(path, expected_category, expansion_ir.category)

            cls._enforce_declared_identity(
                path=path,
                collection_root=category_root,
                kind="expansion",
                declared_name=expansion_ir.name,
                declared_version=expansion_ir.version,
            )
            key = cls._expansion_registry_key(
                expected_category,
                namespace,
                expansion_ir.name,
                expansion_ir.version,
            )
            if key in registry.expansions:
                if cls._is_under_root(registry._expansion_sources[key], stdlib_root):
                    raise StandardLibraryOverrideError("expansion")
                # Workspace layer intentionally overrides plugin-defined expansions
                # unless namespace locking is active.
                registry.replace_expansion(key, expansion_ir, path)
            else:
                registry.register_expansion(key, expansion_ir, path)
            if cls._is_namespace_locked(expansion_ir):
                registry._locked_expansion_namespaces.add(namespace_id)
            if cls._is_namespace_locked(expansion_ir):
                registry._locked_expansion_namespaces.add(namespace_id)
