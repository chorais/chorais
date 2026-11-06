"""ECOS-CORE Stratum 1 — ADR-0101 Plugin Admission substrate.

Implements the plugin-originated registration pipeline (ADR-0101 §5.4, §12) and
the Registry Object plugin-origin surfaces (§9), placed **outside the RegistryHub**
(§5.5, §12.3; ADR-0097: the RegistryHub does not host registration — it consumes
the resulting Registry Objects).

Normative sources (ADR-0101, ratified 2026-10-27):

- §5.4  A Distribution may register Providers, Memories, Scenas, Safety
        Components and future Registry Objects. Registrations are derived from
        Manifest content.
- §6.7  A Plugin's version is its deployment version. Plugin-contributed Registry
        Objects do not carry independent deployment versions — they inherit the
        Plugin version (§7).
- §9    Registry Objects preserve origin information describing: Distribution,
        Plugin Identity, Plugin Version from which they originated. Loss of
        plugin origin information is architecturally invalid. Enforcement
        semantics remain a future provenance/trust/integrity concern (ADR-0105).
- §12.1 Plugin admission is atomic: Admitted or Not Admitted. Partial admission
        is not a valid architecture state.
- §12.2 A Plugin's registrations enter the registry as a coherent set; partial
        registration states are admission failures.
- §13.4 Fabricated registry-object identities must remain explicitly
        distinguishable from resolved identities. This substrate never fabricates
        identities: every registration derives from Manifest content, and the
        estate's known fabrication source markers are consumed for
        identifiability checks.

Atomicity model: the pipeline performs all admissibility/derivation validation
*before* any write (fail-before-write), and commits registrations through an
injectable transactional sink whose ``apply`` is all-or-nothing. The default
in-memory sink demonstrates the transactional contract for validation; production
registration targets implement the same contract when wiring lands (§15 Negative
records that existing registration flows may require migration).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Sequence

from chorais.execution.plugin_identity_contract import (
    PluginIdentity,
    PluginIdentityError,
    composed_registry_object_address,
)
from chorais.execution.plugin_manifest_contract import (
    PluginManifest,
    ManifestAdmissibilityError,
    validate_manifest_admissibility,
)

__all__ = [
    "PLUGIN_ORIGIN_METADATA_KEY",
    "FABRICATED_SOURCE_MARKERS",
    "PluginOrigin",
    "PluginOriginLossError",
    "AtomicAdmissionError",
    "RegistrationRecord",
    "RegistrationEntry",
    "AdmissionOutcome",
    "PluginRegistrySink",
    "InMemoryPluginRegistrySink",
    "derive_registrations",
    "build_registration_entries",
    "admit_plugin",
    "plugin_origin_from_metadata",
    "assert_plugin_origin_preserved",
    "is_fabricated_source",
    "assert_fabrication_distinguishable",
]


# §9: origin information carried on every Plugin-originated Registry Object.
# Loss of plugin origin information is architecturally invalid (§9).
PLUGIN_ORIGIN_METADATA_KEY = "plugin_origin"

# §13.4: the estate's known fabricated-identity source markers (FB-3 estate
# conflict, ADR-0104 §11.5). Fabricated sources must remain explicitly
# identifiable; this substrate never emits them.
FABRICATED_SOURCE_MARKERS = ("runtime_hub_fallback",)


class PluginOriginLossError(RuntimeError):
    """Raised when a Plugin-originated Registry Object lacks its origin record (§9)."""


class AtomicAdmissionError(RuntimeError):
    """Raised when admission fails; the registry is left unchanged (§12.1–12.2)."""


@dataclass(frozen=True)
class PluginOrigin:
    """Plugin origin record carried on Plugin-originated Registry Objects (§9)."""

    distribution: str
    plugin_identity: str  # name@version
    plugin_name: str
    plugin_version: str
    namespace: str

    def to_metadata_dict(self) -> dict[str, str]:
        """Deterministic serialisation for metadata_extensions carriage."""
        return {
            "distribution": self.distribution,
            "namespace": self.namespace,
            "plugin_identity": self.plugin_identity,
            "plugin_name": self.plugin_name,
            "plugin_version": self.plugin_version,
        }

    @classmethod
    def from_metadata_dict(cls, record: Mapping[str, Any]) -> "PluginOrigin":
        required = ("distribution", "plugin_identity", "plugin_name", "plugin_version", "namespace")
        missing = [key for key in required if key not in record]
        if missing:
            raise PluginOriginLossError(
                f"plugin origin record is incomplete; missing fields: {sorted(missing)} (§9)"
            )
        return cls(
            distribution=str(record["distribution"]),
            plugin_identity=str(record["plugin_identity"]),
            plugin_name=str(record["plugin_name"]),
            plugin_version=str(record["plugin_version"]),
            namespace=str(record["namespace"]),
        )


def plugin_origin_from_metadata(metadata_extensions: Mapping[str, Any]) -> PluginOrigin:
    """Extract the Plugin origin record from Registry Object metadata (§9).

    Raises PluginOriginLossError when the origin record is absent — loss of
    plugin origin information is architecturally invalid (§9). Callers use this
    only for objects known to be Plugin-originated.
    """
    record = metadata_extensions.get(PLUGIN_ORIGIN_METADATA_KEY)
    if not isinstance(record, Mapping):
        raise PluginOriginLossError(
            f"Registry Object metadata carries no {PLUGIN_ORIGIN_METADATA_KEY!r} record — "
            "loss of plugin origin information is architecturally invalid (§9)"
        )
    return PluginOrigin.from_metadata_dict(record)


def assert_plugin_origin_preserved(metadata_extensions: Mapping[str, Any]) -> PluginOrigin:
    """Guard: a Plugin-originated Registry Object must carry complete origin info (§9)."""
    return plugin_origin_from_metadata(metadata_extensions)


def is_fabricated_source(source: str) -> bool:
    """True when *source* is a known fabricated-identity source marker (§13.4).

    Detection is marker-substring based, not exact-match: a source that
    embeds a fabricated marker anywhere in its identity must remain
    distinguishable (e.g. ``runtime_hub_fallback:acme.tools@1.2.0`` is a
    fabricated source, not a resolved one).
    """
    return any(marker in source for marker in FABRICATED_SOURCE_MARKERS)


def assert_fabrication_distinguishable(source: str) -> None:
    """Guard: fabricated sources must remain explicitly identifiable (§13.4).

    Raises AtomicAdmissionError if a fabricated source reaches the admission
    pipeline unmarked — fabricated identities must never masquerade as resolved.
    """
    if is_fabricated_source(source):
        raise AtomicAdmissionError(
            f"fabricated identity source {source!r} must remain explicitly "
            "distinguishable from resolved identities (§13.4); the admission "
            "pipeline never admits fabricated identities"
        )


@dataclass(frozen=True)
class RegistrationRecord:
    """A registration derived from Manifest content (§5.4)."""

    registration_name: str
    category: str
    payload: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RegistrationEntry:
    """A Registry Object prepared for admission, with inherited Plugin identity facts."""

    id: str
    category: str
    namespace: str
    version: str  # inherited Plugin version — no independent deployment version (§6.7)
    composed_address: str  # §7.1 composed form
    metadata_extensions: Mapping[str, Any]
    payload: Mapping[str, Any]


@dataclass(frozen=True)
class AdmissionOutcome:
    """Result of a plugin admission attempt (§12.1: Admitted or Not Admitted)."""

    admitted: bool
    plugin_identity: str
    registry_object_addresses: tuple[str, ...] = ()
    violations: tuple[str, ...] = ()


class PluginRegistrySink:
    """Transactional registration target contract (outside the RegistryHub, §12.3).

    ``apply`` must be all-or-nothing: either every entry enters, or nothing does
    and it raises. Partial application inside the sink is an admission failure
    (§12.2).
    """

    def apply(self, entries: Sequence[RegistrationEntry]) -> tuple[str, ...]:
        raise NotImplementedError


class InMemoryPluginRegistrySink(PluginRegistrySink):
    """Default transactional sink: staged, all-or-nothing, deterministic.

    Demonstrates the §12.1 atomicity contract for validation. Production
    registration targets implement the same contract at wiring time.
    """

    def __init__(self) -> None:
        self._objects: dict[str, RegistrationEntry] = {}

    def apply(self, entries: Sequence[RegistrationEntry]) -> tuple[str, ...]:
        # Fail-before-write: any duplicate composed address aborts the whole set.
        staged: dict[str, RegistrationEntry] = {}
        for entry in entries:
            if entry.composed_address in self._objects or entry.composed_address in staged:
                raise AtomicAdmissionError(
                    f"duplicate registry-object address during admission: "
                    f"{entry.composed_address!r} (§12.2 coherent-set violation)"
                )
            staged[entry.composed_address] = entry
        # Commit: all-or-nothing.
        self._objects.update(staged)
        return tuple(entry.composed_address for entry in entries)

    def get(self, composed_address: str) -> RegistrationEntry | None:
        return self._objects.get(composed_address)

    def remove(self, composed_address: str) -> bool:
        """Remove a registration. The Plugin Identity persists beyond registrations (§6.5)."""
        return self._objects.pop(composed_address, None) is not None

    def objects(self) -> tuple[RegistrationEntry, ...]:
        return tuple(self._objects[key] for key in sorted(self._objects))


def derive_registrations(manifest: PluginManifest) -> tuple[RegistrationRecord, ...]:
    """Derive the registration set from Manifest content (§5.4).

    Every registration record must carry a registration name and a category;
    anything else is an admission failure — no defaults, no fabrication.
    """
    records: list[RegistrationRecord] = []
    for index, spec in enumerate(manifest.registrations):
        if not isinstance(spec, Mapping):
            raise AtomicAdmissionError(
                f"manifest registration #{index} is not a mapping; registrations are "
                "derived from Manifest content (§5.4)"
            )
        registration_name = str(spec.get("name") or "").strip()
        category = str(spec.get("category") or "").strip()
        if not registration_name or not category:
            raise AtomicAdmissionError(
                f"manifest registration #{index} lacks a name or category; partial "
                "registration states are admission failures (§12.2)"
            )
        payload = dict(spec.get("payload") or {})
        records.append(
            RegistrationRecord(registration_name=registration_name, category=category, payload=payload)
        )
    return tuple(records)


def build_registration_entries(
    manifest: PluginManifest,
    identity: PluginIdentity,
    registrations: Sequence[RegistrationRecord],
) -> tuple[RegistrationEntry, ...]:
    """Build the coherent Registry Object set for admission.

    Version inheritance (§6.7/§7): every Plugin-originated Registry Object
    carries the Plugin version — never an independent deployment version.
    Origin stamping (§9): every entry carries the full plugin_origin record.
    """
    distribution_id = str(manifest.distribution.get("distribution_id") or f"dist:{manifest.name}")
    origin = PluginOrigin(
        distribution=distribution_id,
        plugin_identity=identity.qualified(),
        plugin_name=identity.name,
        plugin_version=identity.version,
        namespace=manifest.namespace,
    )
    entries: list[RegistrationEntry] = []
    for record in registrations:
        composed = composed_registry_object_address(
            namespace=manifest.namespace,
            plugin_name=identity.name,
            registration_name=record.registration_name,
            version=identity.version,
        )
        entries.append(
            RegistrationEntry(
                id=record.registration_name,
                category=record.category,
                namespace=manifest.namespace,
                version=identity.version,  # inherited (§6.7) — payload-declared versions are ignored
                composed_address=composed,
                metadata_extensions={PLUGIN_ORIGIN_METADATA_KEY: origin.to_metadata_dict()},
                payload=dict(record.payload),
            )
        )
    return tuple(entries)


def admit_plugin(
    manifest: PluginManifest,
    registry_sink: PluginRegistrySink,
) -> AdmissionOutcome:
    """Admit a Plugin atomically (§12.1–12.3).

    Sequence: admissibility validation (§11) → identity realisation (§6.4) →
    registration derivation (§5.4) → coherent-set construction (§12.2) →
    transactional commit via the sink (§12.3). Any failure leaves the registry
    unchanged and raises AtomicAdmissionError (loud, no partial state, no
    fabricated identities — §13.4).
    """
    # Fail-before-write 1: Manifest admissibility (§11).
    admissible, violations = validate_manifest_admissibility(manifest)
    if not admissible:
        raise ManifestAdmissibilityError(
            "manifest fails admissibility: " + "; ".join(violations)
        )

    # Identity realisation (§6.1–6.4). The realised identity is immutable.
    try:
        identity = PluginIdentity(name=manifest.name, version=manifest.version)
    except PluginIdentityError as exc:
        raise AtomicAdmissionError(f"plugin identity invalid at admission: {exc}") from exc
    identity = identity.with_admitted()

    # Fail-before-write 2: derivation and coherent-set construction.
    registrations = derive_registrations(manifest)
    entries = build_registration_entries(manifest, identity, registrations)
    for entry in entries:
        # §13.4: fabricated sources never enter through admission.
        payload_source = str(entry.payload.get("source") or "")
        assert_fabrication_distinguishable(payload_source)
        # §9: origin completeness before commit.
        assert_plugin_origin_preserved(entry.metadata_extensions)

    # Transactional commit (§12.1): all-or-nothing via the sink.
    addresses = registry_sink.apply(entries)
    return AdmissionOutcome(
        admitted=True,
        plugin_identity=identity.qualified(),
        registry_object_addresses=tuple(addresses),
    )