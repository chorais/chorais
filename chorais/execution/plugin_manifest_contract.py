"""ECOS-CORE Stratum 1 — ADR-0101 Plugin Manifest contract.

Implements the Manifest as the authoritative admission artefact (ADR-0101 §5.3)
with the mandatory-namespace admissibility rule (§11). The Manifest is a
**carrier + admissibility rule**, not a schema: declaration content is reserved
for future ADRs and declaration schemas are explicitly not defined (§5.3, OQ-4).

Normative sources (ADR-0101, ratified 2026-10-27):

- §5.2  A Distribution is the deployable form of a Plugin; this ADR does not
        mandate a deployment format. The distribution descriptor below is
        therefore an opaque carrier.
- §5.3  Each Distribution contains a Manifest. The Manifest is the authoritative
        admission artefact: it describes Identity, Version, Metadata,
        Declarations, Registrations. The Manifest is authoritative; runtime-
        derived metadata is not authoritative.
- §5.4  A Distribution may register Providers, Memories, Scenas, Safety
        Components and future Registry Objects. Registrations are derived from
        Manifest content.
- §11   A Plugin Manifest that does not declare a namespace fails admissibility.
        The existing namespace-family model is adopted (stdlib, plugins,
        workspace, scena). Namespace membership does not define Plugin Identity;
        namespace authority and sub-namespace semantics are deferred to governance.

Admission mechanics remain owned by the admission substrate (`plugin_admission`);
this module defines only the Manifest carrier and its admissibility/authority
rules. This module sits outside the RegistryHub (ADR-0097).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

__all__ = [
    "NAMESPACE_FAMILIES",
    "MANIFEST_REGISTRATION_CATEGORIES",
    "PluginManifest",
    "ManifestAdmissibilityError",
    "ManifestAuthorityError",
    "validate_manifest_admissibility",
    "assert_manifest_authoritative",
]


# Existing namespace-family model adopted by §11. Namespace membership does not
# define Plugin Identity (§11); this set is the estate's existing family model
# (canonical_registry_contract.py invariant 4), consumed unchanged.
NAMESPACE_FAMILIES = ("stdlib", "plugins", "workspace", "scena")

# §5.4: categories a Distribution may register. The set is open to future
# Registry Objects; the admission pipeline treats unknown categories as payload
# passthrough rather than rejecting them (future Registry Objects are expected).
MANIFEST_REGISTRATION_CATEGORIES = (
    "provider",
    "memory",
    "scena",
    "safety",
    "pipe",
    "future",
)


class ManifestAdmissibilityError(ValueError):
    """Raised when a Manifest fails admissibility (e.g. §11 mandatory namespace)."""


class ManifestAuthorityError(RuntimeError):
    """Raised when runtime-derived metadata attempts to override Manifest content (§5.3)."""


@dataclass(frozen=True)
class PluginManifest:
    """The authoritative admission artefact for a Plugin (ADR-0101 §5.3).

    Carries Identity (``name@version``), the mandatory namespace declaration
    (§11), opaque metadata, opaque declarations (schemas reserved, §5.3/OQ-4),
    the registration set source (§5.4) and an opaque distribution descriptor
    (§5.2 — no deployment format mandated). Frozen: the admission artefact does
    not change underneath the admission pipeline.
    """

    name: str
    version: str
    namespace: str
    metadata: Mapping[str, Any] = field(default_factory=dict)
    declarations: Mapping[str, Any] = field(default_factory=dict)
    registrations: tuple[Mapping[str, Any], ...] = ()
    distribution: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ManifestAdmissibilityError("Manifest name must be a non-empty string")
        if not isinstance(self.version, str) or not self.version.strip():
            raise ManifestAdmissibilityError("Manifest version must be a non-empty string")


def validate_manifest_admissibility(manifest: PluginManifest) -> tuple[bool, list[str]]:
    """Validate Manifest admissibility. Returns ``(is_admissible, violations)``.

    Rules (ADR-0101):
    - name, version present (§5.3 identity/version description)
    - namespace declared and non-empty — a Manifest that does not declare a
      namespace fails admissibility (§11)
    - namespace belongs to the adopted namespace-family model (§11; sub-namespace
      semantics deferred to governance)
    """
    violations: list[str] = []
    if not manifest.name.strip():
        violations.append("manifest name is required (§5.3)")
    if not manifest.version.strip():
        violations.append("manifest version is required (§5.3)")
    if not isinstance(manifest.namespace, str) or not manifest.namespace.strip():
        violations.append("manifest does not declare a namespace — admission fails (§11)")
    elif manifest.namespace not in NAMESPACE_FAMILIES:
        violations.append(
            f"manifest namespace {manifest.namespace!r} is outside the adopted "
            f"namespace-family model {NAMESPACE_FAMILIES} (§11)"
        )
    return (len(violations) == 0, violations)


def assert_manifest_authoritative(
    manifest: PluginManifest,
    runtime_metadata: Mapping[str, Any],
) -> None:
    """Enforce Manifest authority over runtime-derived metadata (§5.3).

    Runtime-derived metadata may not override the Manifest's declared identity
    fields (name, version, namespace). Conflicting runtime values raise
    ManifestAuthorityError; absent or matching runtime values are accepted.
    """
    conflicts: list[str] = []
    if "name" in runtime_metadata and runtime_metadata["name"] != manifest.name:
        conflicts.append(
            f"name: manifest={manifest.name!r} runtime={runtime_metadata['name']!r}"
        )
    if "version" in runtime_metadata and runtime_metadata["version"] != manifest.version:
        conflicts.append(
            f"version: manifest={manifest.version!r} runtime={runtime_metadata['version']!r}"
        )
    if "namespace" in runtime_metadata and runtime_metadata["namespace"] != manifest.namespace:
        conflicts.append(
            f"namespace: manifest={manifest.namespace!r} runtime={runtime_metadata['namespace']!r}"
        )
    if conflicts:
        raise ManifestAuthorityError(
            "runtime-derived metadata may not override Manifest content (§5.3): "
            + "; ".join(conflicts)
        )