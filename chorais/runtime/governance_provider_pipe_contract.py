"""Provider & Pipe Governance Specification.

Canonical governance-only provider/pipe metadata and compatibility matrices.
This module is pure contract surface:
- no runtime behavior
- no evaluator integration
- no enforcement logic
- no implicit compatibility defaults
G-T1 governance schema versioning:
- removes legacy governance version identifiers from runtime metadata surfaces
- introduces canonical governance_schema_version for runtime compatibility
"""

from __future__ import annotations

from dataclasses import dataclass
import re
from types import MappingProxyType
from typing import Final, Literal, Mapping

# Canonical safety label domain for provider/pipe governance surfaces.
ProviderPipeSafetyLevel = Literal["safe", "restricted", "forbidden"]

# Canonical governance namespaces carried by provider/pipe contracts.
ALLOWED_GOVERNANCE_NAMESPACES: Final[tuple[str, ...]] = (
    "stdlib",
    "plugins",
    "workspace",
    "scena",
)

# G-T1 governance schema versioning.
GOVERNANCE_SCHEMA_FAMILY: Final[str] = "chorais-governance"
RUNTIME_GOVERNANCE_SCHEMA_VERSION: Final[str] = "chorais-governance:1.0.0"


@dataclass(frozen=True, slots=True)
class ProviderMetadata:
    # Canonical provider identifier used by governance and compatibility matrices.
    providerName: str
    # Canonical governance schema version used for runtime compatibility checks.
    governance_schema_version: str
    # Canonical namespace marker (no inferred/default namespace rules).
    namespace: str
    # Canonical governance identity for metadata completeness contracts.
    governanceId: str
    # Canonical capability tags for governance classification only.
    capabilityTags: tuple[str, ...] = ()
    # Canonical safety posture; X.9.x uses this in enforcement decisions.
    safetyLevel: ProviderPipeSafetyLevel = "safe"
    # Explicitly allowed persona identifiers for this provider.
    personaCompatibility: tuple[str, ...] = ()
    # Optional explicit cluster compatibility surface.
    clusterCompatibility: tuple[str, ...] | None = None
    # Canonical policy identifiers applied to this provider.
    policySet: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class PipeMetadata:
    # X.8.16 canonical pipe identifier used by governance and compatibility matrices.
    pipeName: str
    # Canonical governance schema version used for runtime compatibility checks.
    governance_schema_version: str
    # Canonical namespace marker (no inferred/default namespace rules).
    namespace: str
    # Canonical governance identity for metadata completeness contracts.
    governanceId: str
    # Canonical capability tags for governance classification only.
    capabilityTags: tuple[str, ...] = ()
    # Canonical safety posture; X.9.x uses this in enforcement decisions.
    safetyLevel: ProviderPipeSafetyLevel = "safe"
    # Explicitly allowed persona identifiers for this pipe.
    personaCompatibility: tuple[str, ...] = ()
    # Optional explicit cluster compatibility surface.
    clusterCompatibility: tuple[str, ...] | None = None
    # Canonical policy identifiers applied to this pipe.
    policySet: tuple[str, ...] = ()


# Canonical matrix type aliases for X.8.16 compatibility contracts.
ProviderPersonaCompatibilityMatrix = Mapping[str, tuple[str, ...]]
ProviderPipeCompatibilityMatrix = Mapping[str, tuple[str, ...]]
PipePersonaCompatibilityMatrix = Mapping[str, tuple[str, ...]]
PipeProviderCompatibilityMatrix = Mapping[str, tuple[str, ...]]
ProviderMetadataByName = Mapping[str, ProviderMetadata]
PipeMetadataByName = Mapping[str, PipeMetadata]

# X.8.16R remediation: explicit provider/pipe identifiers extracted from
# runtime/evaluator/registry surfaces.
X816R_DISCOVERED_PROVIDER_NAMES: Final[tuple[str, ...]] = ("openai",)
X816R_DISCOVERED_PIPE_NAMES: Final[tuple[str, ...]] = ("sanitize",)

# X.8.16 provider -> allowedPersonaIds matrix.
# Purpose: explicit governance compatibility declarations only.
# X.9.x use: enforcement validates provider-persona binding against this map.
# No behavioral semantics are defined here.
PROVIDER_PERSONA_COMPATIBILITY_MATRIX: Final[ProviderPersonaCompatibilityMatrix] = (
    MappingProxyType(
        {
            "openai": ("analyst@1.0",),
        }
    )
)

# X.8.16 provider -> allowedPipeNames matrix.
# Purpose: explicit governance compatibility declarations only.
# X.9.x use: enforcement validates provider-pipe combinations.
# No behavioral semantics are defined here.
PROVIDER_PIPE_COMPATIBILITY_MATRIX: Final[ProviderPipeCompatibilityMatrix] = MappingProxyType(
    {
        "openai": ("sanitize",),
    }
)

# X.8.16 pipe -> allowedPersonaIds matrix.
# Purpose: explicit governance compatibility declarations only.
# X.9.x use: enforcement validates pipe-persona binding against this map.
# No behavioral semantics are defined here.
PIPE_PERSONA_COMPATIBILITY_MATRIX: Final[PipePersonaCompatibilityMatrix] = MappingProxyType(
    {
        "sanitize": ("analyst@1.0",),
    }
)

# X.8.16 pipe -> allowedProviderNames matrix.
# Purpose: explicit governance compatibility declarations only.
# X.9.x use: enforcement validates pipe-provider combinations.
# No behavioral semantics are defined here.
PIPE_PROVIDER_COMPATIBILITY_MATRIX: Final[PipeProviderCompatibilityMatrix] = MappingProxyType(
    {
        "sanitize": ("openai",),
    }
)

# Canonical provider metadata population.
PROVIDER_METADATA_BY_NAME: Final[ProviderMetadataByName] = MappingProxyType(
    {
        "openai": ProviderMetadata(
            providerName="openai",
            governance_schema_version=RUNTIME_GOVERNANCE_SCHEMA_VERSION,
            namespace="workspace",
            governanceId="provider:openai",
            capabilityTags=("llm", "chat", "streaming"),
            safetyLevel="safe",
            personaCompatibility=("analyst@1.0",),
            clusterCompatibility=None,
            policySet=("default",),
        ),
    }
)

# Canonical pipe metadata population.
PIPE_METADATA_BY_NAME: Final[PipeMetadataByName] = MappingProxyType(
    {
        "sanitize": PipeMetadata(
            pipeName="sanitize",
            governance_schema_version=RUNTIME_GOVERNANCE_SCHEMA_VERSION,
            namespace="workspace",
            governanceId="pipe:sanitize",
            capabilityTags=("transform", "safety"),
            safetyLevel="safe",
            personaCompatibility=("analyst@1.0",),
            clusterCompatibility=None,
            policySet=("default",),
        ),
    }
)


def parse_governance_schema_version(value: str) -> tuple[str, int, int, int]:
    """Parse canonical governance schema version strings.

    Accepted format: "<family>:MAJOR.MINOR[.PATCH]"
    """

    raw = str(value or "").strip()
    if not raw:
        raise ValueError("governance_schema_version must be non-empty")
    family, sep, version_text = raw.partition(":")
    if sep != ":" or not family.strip() or not version_text.strip():
        raise ValueError(
            "governance_schema_version must be in '<family>:MAJOR.MINOR[.PATCH]' format"
        )
    if family.strip() != GOVERNANCE_SCHEMA_FAMILY:
        raise ValueError(
            f"unsupported governance schema family '{family.strip()}': expected '{GOVERNANCE_SCHEMA_FAMILY}'"
        )
    match = re.fullmatch(r"(\d+)\.(\d+)(?:\.(\d+))?", version_text.strip())
    if not match:
        raise ValueError(
            "governance_schema_version version component must be MAJOR.MINOR or MAJOR.MINOR.PATCH"
        )
    major = int(match.group(1))
    minor = int(match.group(2))
    patch = int(match.group(3) or "0")
    return (family.strip(), major, minor, patch)


def is_governance_schema_compatible(
    *,
    runtime_version: str,
    artifact_version: str,
) -> bool:
    """G-T1 semver compatibility: same major, runtime minor >= artifact minor."""

    _, runtime_major, runtime_minor, _ = parse_governance_schema_version(runtime_version)
    _, artifact_major, artifact_minor, _ = parse_governance_schema_version(artifact_version)
    if runtime_major != artifact_major:
        return False
    if runtime_minor < artifact_minor:
        return False
    return True


def assert_governance_schema_compatible(
    *,
    runtime_version: str,
    artifact_version: str,
) -> None:
    """Raise ValueError when governance schema versions are incompatible."""

    _, runtime_major, runtime_minor, _ = parse_governance_schema_version(runtime_version)
    _, artifact_major, artifact_minor, _ = parse_governance_schema_version(artifact_version)
    if runtime_major != artifact_major:
        raise ValueError(
            f"incompatible governance schema major: runtime={runtime_major}, artifact={artifact_major}"
        )
    if runtime_minor < artifact_minor:
        raise ValueError(
            "incompatible governance schema minor: "
            f"runtime={runtime_major}.{runtime_minor} must be >= artifact={artifact_major}.{artifact_minor}"
        )


__all__ = [
    "ALLOWED_GOVERNANCE_NAMESPACES",
    "GOVERNANCE_SCHEMA_FAMILY",
    "RUNTIME_GOVERNANCE_SCHEMA_VERSION",
    "ProviderPipeSafetyLevel",
    "ProviderMetadata",
    "PipeMetadata",
    "ProviderPersonaCompatibilityMatrix",
    "ProviderPipeCompatibilityMatrix",
    "ProviderMetadataByName",
    "PipePersonaCompatibilityMatrix",
    "PipeProviderCompatibilityMatrix",
    "PipeMetadataByName",
    "X816R_DISCOVERED_PROVIDER_NAMES",
    "X816R_DISCOVERED_PIPE_NAMES",
    "PROVIDER_PERSONA_COMPATIBILITY_MATRIX",
    "PROVIDER_PIPE_COMPATIBILITY_MATRIX",
    "PROVIDER_METADATA_BY_NAME",
    "PIPE_PERSONA_COMPATIBILITY_MATRIX",
    "PIPE_PROVIDER_COMPATIBILITY_MATRIX",
    "PIPE_METADATA_BY_NAME",
    "parse_governance_schema_version",
    "is_governance_schema_compatible",
    "assert_governance_schema_compatible",
]
