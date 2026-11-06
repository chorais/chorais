"""ECOS-CORE Stratum 2 — ADR-0102 Capability & Trait contract.

Implements the ratified Capability/Trait architecture (ADR-0102, ratified
2026-10-27 by AD-ADR-0102-RATIFICATION-01):

- Capability and Trait as distinct, non-identity architectural concepts
  (§4, §5.1–5.2, §6 anti-collapse).
- A controlled capability vocabulary operating as core + extensible (§7.2).
  Names SHALL NOT become uncontrolled free-form strings. Governance mechanics
  for vocabulary evolution are deferred (OQ-3/OQ-4); this module provides the
  rejection boundary only.
- The manifest capability-declaration surface (§7.3, §13): ADR-0101 §5.3
  records that Manifest declaration schemas are reserved for future ADRs;
  this module defines the reserved ``capabilities`` declaration convention on
  the existing opaque ``PluginManifest.declarations`` carrier without
  modifying the ADR-0101 module. This closes the estate gap ADR-0102 records
  ("Manifest-level capability declaration fields do not currently exist").
- Capability dependency expression without implementation references
  (§10.1–10.4, NR-5). No declaration location is adopted (OQ-7); dependencies
  are accepted at both carriers (manifest and registry-object metadata) and
  recorded distinctly.
- Hydration of manifest declarations into Registry Object capability
  metadata (§8, §13.1–13.2): identity preserved verbatim, no implicit
  capabilities (NR-7).

Normative boundaries honoured:

- NR-1  Capabilities describe functional outcomes, never implementations.
- NR-2  Traits describe implementation characteristics; they do not define
        capability identity and never constitute fulfilment in isolation.
- NR-3  Resources are architecturally distinct (BC-1) — none of this
        machinery touches Resource semantics (ADR-0103).
- NR-4  Capability declarations originate from Plugin-originated declarations
        and are attributable to an identifiable source; unattributed
        declarations are rejected.
- NR-6  Matching is a separate module (``capability_matching``); nothing here
        selects, resolves, or admits.
- NR-7  Hydration preserves Capability identity; no implicit capabilities.
- NR-8  No version compatibility semantics (ADR-0006 owns compatibility);
        no capability version model (OQ-8).
- §14A  No identity mechanism: this module creates no Capability identity.
        The estate's runtime-local ``CapabilityIdentity`` (persona routing,
        ``chorais/persona/capability_resolution.py``) is a separate mechanism
        recorded in the §13.3 surface-disposition record; it is not absorbed,
        extended, or renamed here.

This module sits outside the RegistryHub (ADR-0097). Enforcement surfaces
named by §13.3 are consumed by reference, not modified (see
CORE-D2-ADR-0102-SURFACE-DISPOSITIONS.md).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

__all__ = [
    "CORE_CAPABILITY_VOCABULARY",
    "MANIFEST_CAPABILITY_DECLARATIONS_KEY",
    "MANIFEST_DEPENDENCY_DECLARATIONS_KEY",
    "CAPABILITY_METADATA_KEY",
    "DEPENDENCY_METADATA_KEY",
    "RESOURCE_VOCABULARY_BOUNDARY_NOTE",
    "Capability",
    "CapabilityDeclaration",
    "CapabilityDependency",
    "Trait",
    "CapabilityAdmissibilityError",
    "CapabilityVocabularyError",
    "CapabilityProvenanceError",
    "CapabilityHydrationError",
    "CapabilityDeclarationError",
    "register_extensible_capability",
    "extensible_capability_names",
    "validate_capability_name",
    "assert_not_implementation_reference",
    "parse_manifest_capability_declarations",
    "parse_manifest_capability_dependencies",
    "parse_registry_object_capability_dependencies",
    "hydrate_capability_declarations",
    "assert_no_implicit_capabilities",
]


# §7.2: controlled vocabulary operating as core + extensible. The core set is
# the minimal illustrative core adopted for implementation; ADR-0102 §3A
# records illustrative spellings as non-normative and OQ-3/OQ-4 defer
# vocabulary governance. Names here follow the estate's kebab-case convention.
CORE_CAPABILITY_VOCABULARY = (
    "vector-storage",
    "text-generation",
    "text-embedding",
    "tool-invocation",
    "memory-persistence",
    "provider-invocation",
    "multi-turn-memory",
)

# §7.3/§8/§13: the reserved declaration convention on the ADR-0101 Manifest's
# opaque declarations carrier. The ADR-0101 module is not modified; this key
# convention is the flagship implementation surface ADR-0102 records as an
# estate gap.
MANIFEST_CAPABILITY_DECLARATIONS_KEY = "capabilities"
MANIFEST_DEPENDENCY_DECLARATIONS_KEY = "requires"

# §8/§13.2: Registry Object metadata keys carrying hydrated capability and
# dependency declarations, traceable to plugin origin via the ADR-0101
# plugin-origin stamp.
CAPABILITY_METADATA_KEY = "capabilities"
DEPENDENCY_METADATA_KEY = "requires_capabilities"

# §4/BC-1: recorded vocabulary-boundary note. Resources belong to ADR-0103 and
# are never expressible as capabilities or traits.
RESOURCE_VOCABULARY_BOUNDARY_NOTE = (
    "Resource is a separate dimension governed by ADR-0103 (§4); capability "
    "and trait declarations never describe environmental attributes."
)


class CapabilityAdmissibilityError(ValueError):
    """Raised when a capability declaration fails admissibility (NR-1, NR-4)."""


class CapabilityVocabularyError(ValueError):
    """Raised when a capability name is outside the controlled vocabulary (§7.2)."""


class CapabilityProvenanceError(ValueError):
    """Raised when a capability declaration lacks attributable source (NR-4)."""


class CapabilityHydrationError(RuntimeError):
    """Raised when hydration would violate NR-7 (identity loss / implicit capabilities)."""


class CapabilityDeclarationError(ValueError):
    """Raised when a declaration payload is structurally malformed."""


@dataclass(frozen=True)
class Capability:
    """A first-class, implementation-independent functional-outcome descriptor
    (§5.1, §7.1). Not an implementation name, not a registry identity, not a
    plugin identity, and not a versioned artefact (NR-8/OQ-8: no version
    component exists on this type)."""

    name: str
    description: str = ""

    def __post_init__(self) -> None:
        validate_capability_name(self.name)


@dataclass(frozen=True)
class Trait:
    """An implementation-characteristic descriptor (§5.2, §9). Descriptive
    only: does not define capability identity, does not satisfy capability
    requirements in isolation (NR-2), and carries no hierarchy position
    (§9.3 — no fixed trait hierarchy)."""

    name: str
    properties: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise CapabilityDeclarationError("trait name must be a non-empty string")


@dataclass(frozen=True)
class CapabilityDeclaration:
    """A plugin-originated capability declaration (NR-4, §7.3, §13).

    ``source`` records the attributable origin (the ADR-0101 plugin identity
    ``name@version`` of the declaring plugin). Unattributed declarations are
    rejected. ``declared_traits`` carries traits that describe *how* the
    declared capability is realised by this plugin; they never alter the
    capability itself (NR-2).
    """

    capability: str
    source: str
    description: str = ""
    declared_traits: tuple[Trait, ...] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.source, str) or not self.source.strip():
            raise CapabilityProvenanceError(
                "capability declaration requires an attributable source (NR-4)"
            )
        validate_capability_name(self.capability)


@dataclass(frozen=True)
class CapabilityDependency:
    """A capability-requirement dependency (§10.1–10.3, NR-5).

    Expressed through capabilities rather than implementations; an
    implementation-named dependency is rejected (RA-4). ``carrier`` records
    which of the two accepted declaration locations the dependency was read
    from (OQ-7 records no adopted location; both carriers are accepted and
    recorded distinctly). ``source`` preserves NR-4 attribution for the
    dependency declaration itself.
    """

    capability: str
    source: str
    carrier: str

    def __post_init__(self) -> None:
        if self.carrier not in ("manifest", "registry-object"):
            raise CapabilityDeclarationError(
                f"dependency carrier must be 'manifest' or 'registry-object', got {self.carrier!r}"
            )
        if not isinstance(self.source, str) or not self.source.strip():
            raise CapabilityProvenanceError(
                "dependency declaration requires an attributable source (NR-4)"
            )
        validate_capability_name(self.capability)


# §7.2: extensible vocabulary half. Registration is append-only and does not
# modify the core set; vocabulary governance mechanics remain deferred
# (OQ-3/OQ-4).
_EXTENSIBLE_CAPABILITY_NAMES: set[str] = set()


def register_extensible_capability(name: str) -> None:
    """Register a name into the extensible vocabulary half (§7.2).

    Open to future vocabulary growth without modifying the core set. Idempotent.
    """
    if not isinstance(name, str) or not name.strip():
        raise CapabilityVocabularyError("extensible capability name must be a non-empty string")
    _EXTENSIBLE_CAPABILITY_NAMES.add(name.strip())


def extensible_capability_names() -> tuple[str, ...]:
    """Return the currently registered extensible-vocabulary names (sorted)."""
    return tuple(sorted(_EXTENSIBLE_CAPABILITY_NAMES))


def validate_capability_name(name: str) -> None:
    """Enforce the controlled-vocabulary rule (§7.2).

    A capability name must be a member of the core or extensible vocabulary.
    Free-form strings are rejected. This is the primary NR-1 control: an
    implementation name (e.g. ``qdrant``) is not vocabulary and therefore
    cannot be declared as a capability.
    """
    if not isinstance(name, str) or not name.strip():
        raise CapabilityVocabularyError("capability name must be a non-empty string (§7.2)")
    if name not in CORE_CAPABILITY_VOCABULARY and name not in _EXTENSIBLE_CAPABILITY_NAMES:
        raise CapabilityVocabularyError(
            f"capability name {name!r} is outside the controlled vocabulary (§7.2); "
            "capability names SHALL NOT become uncontrolled free-form strings"
        )


def assert_not_implementation_reference(name: str) -> None:
    """Reject implementation-reference forms in capability positions (NR-1, RA-4).

    Vocabulary membership is the primary control; this adds loud rejection of
    version-qualified or implementation-reference spellings (e.g.
    ``qdrant@1.0``, ``vector-storage@1.2``) consistent with NR-8/OQ-8: no
    capability version model is created, so a versioned capability name is
    never admissible.
    """
    if "@" in name or ":" in name:
        raise CapabilityAdmissibilityError(
            f"capability reference {name!r} carries an implementation/version-qualified "
            "form (NR-1, RA-4, NR-8/OQ-8): dependencies are expressed through "
            "capabilities without reference to specific implementations or versions"
        )


def _trait_from(payload: Any) -> Trait:
    """Build a Trait from a manifest declaration entry (string or mapping form)."""
    if isinstance(payload, str):
        return Trait(name=payload)
    if isinstance(payload, Mapping):
        name = payload.get("name")
        if not isinstance(name, str) or not name.strip():
            raise CapabilityDeclarationError("trait declaration entry is missing a trait name")
        properties = payload.get("properties") or {}
        if not isinstance(properties, Mapping):
            raise CapabilityDeclarationError("trait properties must be a mapping")
        return Trait(name=name, properties=properties)
    raise CapabilityDeclarationError("trait declaration entries must be strings or mappings")


def parse_manifest_capability_declarations(manifest: Any) -> tuple[CapabilityDeclaration, ...]:
    """Parse the reserved manifest capability-declaration surface (§7.3, §13).

    Reads ``manifest.declarations[MANIFEST_CAPABILITY_DECLARATIONS_KEY]`` from
    the existing opaque ADR-0101 declarations carrier. Every parsed declaration
    is attributed to the declaring plugin's identity (``name@version``, NR-4)
    and vocabulary-validated (§7.2). Structurally malformed payloads raise
    :class:`CapabilityDeclarationError`; vocabulary or provenance violations
    raise their respective errors.
    """
    declarations = getattr(manifest, "declarations", None)
    if not isinstance(declarations, Mapping):
        raise CapabilityDeclarationError(
            "manifest declarations carrier is not a mapping; cannot parse capability declarations"
        )
    payload = declarations.get(MANIFEST_CAPABILITY_DECLARATIONS_KEY)
    if payload is None:
        return ()
    if not isinstance(payload, (list, tuple)):
        raise CapabilityDeclarationError(
            f"manifest declarations {MANIFEST_CAPABILITY_DECLARATIONS_KEY!r} must be a list "
            "of capability declaration entries"
        )
    plugin_identity = f"{manifest.name}@{manifest.version}"
    parsed: list[CapabilityDeclaration] = []
    for entry in payload:
        if isinstance(entry, str):
            parsed.append(CapabilityDeclaration(capability=entry, source=plugin_identity))
            continue
        if not isinstance(entry, Mapping):
            raise CapabilityDeclarationError(
                "capability declaration entries must be strings or mappings"
            )
        name = entry.get("capability") or entry.get("name")
        if not isinstance(name, str) or not name.strip():
            raise CapabilityDeclarationError(
                "capability declaration entry is missing a capability name"
            )
        description = entry.get("description") or ""
        traits_payload = entry.get("traits") or ()
        traits = tuple(_trait_from(trait_payload) for trait_payload in traits_payload)
        parsed.append(
            CapabilityDeclaration(
                capability=name,
                source=plugin_identity,
                description=str(description),
                declared_traits=traits,
            )
        )
    return tuple(parsed)


def parse_manifest_capability_dependencies(manifest: Any) -> tuple[CapabilityDependency, ...]:
    """Parse capability dependencies declared at the manifest carrier (§10).

    Reads ``manifest.declarations[MANIFEST_DEPENDENCY_DECLARATIONS_KEY]``.
    Dependencies are capability references, never implementation references
    (NR-5, RA-4). The carrier is recorded as ``"manifest"`` (OQ-7: no location
    is adopted; both carriers are accepted and recorded distinctly).
    """
    declarations = getattr(manifest, "declarations", None)
    if not isinstance(declarations, Mapping):
        raise CapabilityDeclarationError(
            "manifest declarations carrier is not a mapping; cannot parse capability dependencies"
        )
    payload = declarations.get(MANIFEST_DEPENDENCY_DECLARATIONS_KEY)
    if payload is None:
        return ()
    if isinstance(payload, str):
        payload = [payload]
    if not isinstance(payload, (list, tuple)):
        raise CapabilityDeclarationError(
            f"manifest declarations {MANIFEST_DEPENDENCY_DECLARATIONS_KEY!r} must be a "
            "capability reference or list of capability references"
        )
    plugin_identity = f"{manifest.name}@{manifest.version}"
    parsed: list[CapabilityDependency] = []
    for entry in payload:
        if not isinstance(entry, str) or not entry.strip():
            raise CapabilityDeclarationError(
                "capability dependency entries must be capability name strings"
            )
        assert_not_implementation_reference(entry)
        parsed.append(
            CapabilityDependency(
                capability=entry,
                source=plugin_identity,
                carrier="manifest",
            )
        )
    return tuple(parsed)


def parse_registry_object_capability_dependencies(
    registry_object_metadata: Mapping[str, Any],
    *,
    source: str,
) -> tuple[CapabilityDependency, ...]:
    """Parse capability dependencies declared at the registry-object carrier (§10).

    Reads ``registry_object_metadata[DEPENDENCY_METADATA_KEY]``. The carrier is
    recorded as ``"registry-object"`` (OQ-7: both carriers accepted, recorded
    distinctly). ``source`` must attribute the dependency to an identifiable
    origin (NR-4).
    """
    payload = registry_object_metadata.get(DEPENDENCY_METADATA_KEY)
    if payload is None:
        return ()
    if isinstance(payload, str):
        payload = [payload]
    if not isinstance(payload, (list, tuple)):
        raise CapabilityDeclarationError(
            f"registry-object metadata {DEPENDENCY_METADATA_KEY!r} must be a capability "
            "reference or list of capability references"
        )
    parsed: list[CapabilityDependency] = []
    for entry in payload:
        if not isinstance(entry, str) or not entry.strip():
            raise CapabilityDeclarationError(
                "capability dependency entries must be capability name strings"
            )
        assert_not_implementation_reference(entry)
        parsed.append(
            CapabilityDependency(
                capability=entry,
                source=source,
                carrier="registry-object",
            )
        )
    return tuple(parsed)


def hydrate_capability_declarations(
    manifest: Any,
    registry_object_metadata: Mapping[str, Any],
) -> Mapping[str, Any]:
    """Hydrate manifest capability declarations into Registry Object metadata
    (§8, §13.1–13.2).

    Follows the ADR-0101 hydration model: declarations originate from the
    Plugin Manifest and are hydrated onto Registry Object metadata under
    ``CAPABILITY_METADATA_KEY``. NR-7 invariants are enforced structurally:

    - capability names are preserved verbatim (identity preservation);
    - the hydrated set contains exactly the declared set — no capability
      appears in the output that was not declared at manifest level (no
      implicit capabilities);
    - each hydrated entry carries its plugin-origin attribution (NR-4 chain:
      Plugin → Manifest → Declaration → Hydration → Registry Object).

    The input metadata mapping is never mutated; a new mapping is returned.
    """
    declared = parse_manifest_capability_declarations(manifest)
    existing = registry_object_metadata.get(CAPABILITY_METADATA_KEY)
    if existing not in (None, (), [],):
        raise CapabilityHydrationError(
            "registry object metadata already carries hydrated capability declarations; "
            "hydration is a Plugin→Manifest→Registry Object step and does not re-hydrate"
        )
    hydrated: list[dict[str, Any]] = []
    declared_names: set[str] = set()
    for declaration in declared:
        if declaration.capability in declared_names:
            raise CapabilityHydrationError(
                f"manifest declares capability {declaration.capability!r} more than once; "
                "duplicate declarations are ambiguous and fail hydration"
            )
        declared_names.add(declaration.capability)
        hydrated.append(
            {
                "capability": declaration.capability,
                "description": declaration.description,
                "source": declaration.source,
                "declared_traits": [
                    {"name": trait.name, "properties": dict(trait.properties)}
                    for trait in declaration.declared_traits
                ],
            }
        )
    merged = dict(registry_object_metadata)
    merged[CAPABILITY_METADATA_KEY] = tuple(hydrated)
    return merged


def assert_no_implicit_capabilities(
    declared_capabilities: tuple[str, ...],
    hydrated_metadata: Mapping[str, Any],
) -> None:
    """Verify the NR-7 no-implicit-capabilities invariant post-hydration.

    Every capability present in hydrated Registry Object metadata must have
    been explicitly declared. Violations raise :class:`CapabilityHydrationError`.
    """
    hydrated = hydrated_metadata.get(CAPABILITY_METADATA_KEY, ())
    for entry in hydrated:
        name = entry.get("capability") if isinstance(entry, Mapping) else entry
        if name not in declared_capabilities:
            raise CapabilityHydrationError(
                f"implicit capability {name!r} detected in hydrated metadata (NR-7): "
                "hydration SHALL NOT create new Capabilities implicitly"
            )